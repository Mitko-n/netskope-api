"""Core synchronous Netskope REST API v2 client using declarative StrEnum endpoints."""

from __future__ import annotations

import configparser
import logging
import re
import ssl
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from email.utils import parsedate_to_datetime
from os import PathLike
from pathlib import Path
from types import TracebackType
from typing import Any, Final, Self
from urllib.parse import quote

import httpx
from httpx_retries import Retry, RetryTransport

from ._pagination_specs import OFFSET_LIMIT_SPECS
from .exceptions import NetskopeConnectionError, NetskopeTimeoutError, raise_for_status

logger = logging.getLogger(__name__)

type ClientEventHooks = Mapping[str, Sequence[Callable[..., Any]]]

DEFAULT_VERIFY_SSL: Final[bool] = True
DEFAULT_TIMEOUT: Final[float] = 30.0
DEFAULT_MAX_RETRIES: Final[int] = 5
RETRY_STATUSES: Final[tuple[int, ...]] = (429, 502, 503, 504)
_PLACEHOLDER_RE: Final[re.Pattern[str]] = re.compile(r"\{([^}/]+)\}")
DEFAULT_MAX_PAGINATION_PAGES: Final[int] = 1000
_VPE_CURSOR_RESOURCES: Final[tuple[str, ...]] = (
    "nodes",
    "tokens",
    "platformtemplates",
    "servicetemplates",
    "servicetemplatemetas",
    "groups",
)
_VPE_CURSOR_ENDPOINTS: Final[frozenset[str]] = frozenset(
    f"/api/v2/{domain}/{resource}" for domain in ("vpe", "vpemanager") for resource in _VPE_CURSOR_RESOURCES
)
_SCIM_ENDPOINTS: Final[frozenset[str]] = frozenset(
    {
        "/api/v2/scim/Users",
        "/api/v2/scim/Groups",
        "/api/v2/platform/administration/scim/Users",
    }
)

type PathId = str | int | Mapping[str, Any] | Sequence[str | int] | None


@dataclass(frozen=True, slots=True)
class _PageSpec:
    collection_path: tuple[str, ...]
    page_param: str
    page_size_param: str
    first_page: int
    default_page_size: int | None
    maximum_page_size: int | None = None
    has_next_path: tuple[str, ...] | None = None
    total_path: tuple[str, ...] | None = None


_PAGE_SPECS: Final[dict[str, _PageSpec]] = {
    "/api/v2/nsiq/url/recategorizations/requests": _PageSpec(
        collection_path=("data",),
        page_param="page",
        page_size_param="size",
        first_page=1,
        default_page_size=20,
        maximum_page_size=100,
        has_next_path=("pagination", "hasNext"),
    ),
    "/api/v2/aiguardrails/detection/falsepositives": _PageSpec(
        collection_path=("data",),
        page_param="page",
        page_size_param="size",
        first_page=1,
        default_page_size=10,
        maximum_page_size=100,
        has_next_path=("pagination", "hasNext"),
    ),
    "/api/v2/epdlp/constraints": _PageSpec(
        collection_path=("items",),
        page_param="page",
        page_size_param="per_page",
        first_page=0,
        default_page_size=None,
        maximum_page_size=None,
        total_path=("total_count",),
    ),
}


def _read_path(payload: Any, path: tuple[str, ...]) -> tuple[bool, Any]:
    """Read a nested mapping path without treating missing keys as null values."""
    value = payload
    for part in path:
        if not isinstance(value, Mapping) or part not in value:
            return False, None
        value = value[part]
    return True, value


def _records_from(payload: Any, path: tuple[str, ...]) -> list[Any]:
    """Extract the configured record collection from one API response."""
    found, records = _read_path(payload, path)
    if path == () and isinstance(payload, list):
        return payload
    if not found or not isinstance(records, list):
        raise ValueError(f"Paginated response is missing its record collection at {path!r}")
    return records


def _pagination_int(value: Any, name: str, *, minimum: int) -> int:
    """Validate an integer pagination value supplied by the caller or API."""
    match value:
        case bool():
            raise ValueError(f"Pagination parameter '{name}' must be an integer >= {minimum}")
        case int():
            result = value
        case str():
            try:
                result = int(value)
            except ValueError as exc:
                raise ValueError(f"Pagination parameter '{name}' must be an integer >= {minimum}") from exc
        case _:
            raise ValueError(f"Pagination parameter '{name}' must be an integer >= {minimum}")
    if result < minimum:
        raise ValueError(f"Pagination parameter '{name}' must be an integer >= {minimum}")
    return result


def _optional_total(payload: Any, paths: tuple[tuple[str, ...], ...]) -> int | None:
    """Read a documented total count when one is present in the response."""
    for path in paths:
        found, value = _read_path(payload, path)
        if found and value is not None:
            return _pagination_int(value, ".".join(path), minimum=0)
    return None


def to_epoch_time(
    time_str: str | None = None,
    subtract: dict[str, int] | None = None,
) -> int:
    """Convert a time string or `'now'` to a Unix epoch timestamp in seconds."""
    if not time_str or time_str == "now":
        dt = datetime.now(UTC)
    else:
        try:
            dt = datetime.fromisoformat(time_str)
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=UTC)
        except ValueError:
            for fmt in (
                "%Y-%m-%d %H:%M:%S",
                "%Y-%m-%d %H:%M",
                "%Y-%m-%d",
                "%m-%d-%y %H:%M",
                "%m-%d-%Y %H:%M",
            ):
                try:
                    dt = datetime.strptime(time_str, fmt).replace(tzinfo=UTC)
                    break
                except ValueError:
                    continue
            else:
                raise ValueError(f"Unsupported time string format: '{time_str}'")

    if subtract:
        dt -= timedelta(**subtract)

    return int(dt.timestamp())


def resolve_path(endpoint: str, id: PathId = None) -> str:
    """Substitute `{placeholder}` segments in an endpoint path or append a single ID."""
    placeholders = _PLACEHOLDER_RE.findall(endpoint)

    if id is None or id == "":
        if placeholders:
            raise ValueError(f"Missing path parameter(s) {placeholders} for endpoint '{endpoint}'")
        return endpoint

    if isinstance(id, Mapping):
        missing = [name for name in placeholders if name not in id]
        if missing:
            raise ValueError(f"Missing path parameter(s) {missing} for endpoint '{endpoint}'")
        return _PLACEHOLDER_RE.sub(lambda m: quote(str(id[m.group(1)]), safe=""), endpoint)

    if isinstance(id, Sequence) and not isinstance(id, (str, bytes, bytearray)):
        if not id:
            if placeholders:
                raise ValueError(f"Missing path parameter(s) {placeholders} for endpoint '{endpoint}'")
            return endpoint
        if placeholders:
            if len(id) != len(placeholders):
                raise ValueError(f"Expected {len(placeholders)} path parameter(s) for '{endpoint}', got {len(id)}")
            values = iter(quote(str(v), safe="") for v in id)
            return _PLACEHOLDER_RE.sub(lambda _m: next(values), endpoint)
        joined = "/".join(quote(str(v), safe="") for v in id)
        return f"{endpoint.rstrip('/')}/{joined}"

    encoded = quote(str(id), safe="")
    if placeholders:
        if len(placeholders) != 1:
            raise ValueError(f"Endpoint '{endpoint}' requires {len(placeholders)} path parameters: {placeholders}")
        return _PLACEHOLDER_RE.sub(encoded, endpoint)

    return f"{endpoint.rstrip('/')}/{encoded}"


def _normalize_base_url(tenant: str | None, base_url: str | None) -> str:
    """Build the tenant root URL without a trailing `/api/v2` suffix."""
    if base_url:
        url = base_url.strip().rstrip("/")
    elif tenant:
        cleaned = tenant.strip()
        if cleaned.startswith(("http://", "https://")):
            url = cleaned.rstrip("/")
        else:
            host = cleaned if cleaned.endswith(".goskope.com") else f"{cleaned}.goskope.com"
            url = f"https://{host}"
    else:
        raise ValueError("Either 'tenant' or 'base_url' must be provided.")

    # Enum values already begin with '/api/v2/...'; strip if caller passed it in base_url.
    url = url.removesuffix("/api/v2")
    return url


def _clean_params(params: Mapping[str, Any] | None) -> dict[str, Any] | None:
    """Remove None values from query parameters."""
    if not params:
        return None
    cleaned = {k: v for k, v in params.items() if v is not None}
    return cleaned or None


def _parse_verify_ssl(value: str | None) -> bool | str:
    """Parse INI verify_ssl value as bool or CA bundle file path."""
    cleaned = _strip_ini_quotes(value) or ""
    if not cleaned:
        return DEFAULT_VERIFY_SSL
    lowered = cleaned.lower()
    if lowered in {"true", "1", "yes"}:
        return True
    if lowered in {"false", "0", "no"}:
        return False
    return cleaned


def _resolve_ssl_verify(value: bool | str | ssl.SSLContext) -> bool | ssl.SSLContext:
    """Convert CA bundle file paths to an SSLContext to avoid httpx deprecation warnings."""
    if isinstance(value, str):
        return ssl.create_default_context(cafile=value)
    return value


def _normalize_event_hooks(
    event_hooks: ClientEventHooks | None,
) -> dict[str, list[Callable[..., Any]]] | None:
    """Copy HTTPX event hooks and reject unsupported event names."""
    if event_hooks is None:
        return None
    unknown_events = set(event_hooks) - {"request", "response"}
    if unknown_events:
        raise ValueError(f"Unsupported HTTP event hook(s): {sorted(unknown_events)}")
    return {event: list(hooks) for event, hooks in event_hooks.items()}


def _parse_retry_after(value: str | None) -> float | None:
    """Parse a numeric or RFC 9110 HTTP-date Retry-After header into non-negative seconds."""
    if not value:
        return None
    stripped = value.strip()
    if not stripped:
        return None
    try:
        return max(0.0, float(stripped))
    except ValueError:
        pass
    try:
        dt = parsedate_to_datetime(stripped)
    except (TypeError, ValueError):
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=UTC)
    return max(0.0, (dt - datetime.now(UTC)).total_seconds())


def _strip_ini_quotes(value: str | None) -> str | None:
    """Strip optional matching surrounding quotes from an INI value."""
    if value is None:
        return None
    stripped = value.strip()
    if len(stripped) >= 2 and stripped[0] == stripped[-1] and stripped[0] in ("'", '"'):
        return stripped[1:-1]
    return stripped


def _load_ini_credentials(
    config_path: str | PathLike[str],
    profile: str,
) -> dict[str, Any]:
    """Load tenant, base_url, auth_token, and optional timeout/max_retries/verify_ssl from an INI profile."""
    resolved_path = Path(config_path).expanduser()
    if not resolved_path.is_file():
        raise FileNotFoundError(f"Config file not found: {config_path}")
    parser = configparser.ConfigParser()
    parser.read(resolved_path, encoding="utf-8")
    if profile not in parser or (profile == "DEFAULT" and not parser.defaults()):
        raise ValueError(f"Profile '{profile}' not found in {config_path}")
    section = parser[profile]
    raw_timeout = _strip_ini_quotes(section.get("timeout"))
    raw_max_retries = _strip_ini_quotes(section.get("max_retries"))
    raw_verify = _strip_ini_quotes(section.get("verify_ssl"))
    return {
        "tenant": _strip_ini_quotes(section.get("tenant")),
        "base_url": _strip_ini_quotes(section.get("base_url")),
        "auth_token": _strip_ini_quotes(section.get("auth_token") or section.get("api_token") or section.get("token")),
        "timeout": float(raw_timeout) if raw_timeout else None,
        "max_retries": int(raw_max_retries) if raw_max_retries else None,
        "verify_ssl": _parse_verify_ssl(raw_verify) if raw_verify is not None else None,
    }


class NetskopeClient:
    """Unified Netskope REST API v2 client accepting `StrEnum` endpoints."""

    def __init__(
        self,
        tenant: str | None = None,
        auth_token: str | None = None,
        *,
        base_url: str | None = None,
        config_path: str | PathLike[str] | None = None,
        profile: str = "netskope",
        timeout: float | None = None,
        max_retries: int | None = None,
        verify_ssl: bool | str | ssl.SSLContext | None = None,
        transport: httpx.BaseTransport | None = None,
        event_hooks: ClientEventHooks | None = None,
    ) -> None:
        ini: dict[str, Any] = {}
        if config_path is not None:
            ini = _load_ini_credentials(config_path, profile)
            tenant = tenant or ini.get("tenant")
            base_url = base_url or ini.get("base_url")
            auth_token = auth_token or ini.get("auth_token")

        if not auth_token:
            raise ValueError("'auth_token' must be provided explicitly or via config file.")

        effective_timeout = (
            timeout if timeout is not None else (ini["timeout"] if ini.get("timeout") is not None else DEFAULT_TIMEOUT)
        )
        effective_max_retries = (
            max_retries
            if max_retries is not None
            else (ini["max_retries"] if ini.get("max_retries") is not None else DEFAULT_MAX_RETRIES)
        )
        if effective_max_retries < 0:
            raise ValueError("max_retries must be non-negative")
        effective_verify: bool | str | ssl.SSLContext = (
            verify_ssl
            if verify_ssl is not None
            else (ini["verify_ssl"] if ini.get("verify_ssl") is not None else DEFAULT_VERIFY_SSL)
        )

        self.profile = profile
        self.base_url = _normalize_base_url(tenant, base_url)
        self.timeout = effective_timeout
        self.max_retries = effective_max_retries
        retry = Retry(
            total=effective_max_retries,
            allowed_methods=frozenset({"HEAD", "GET", "OPTIONS", "TRACE"}),
            status_forcelist=RETRY_STATUSES,
            backoff_factor=0.5,
            backoff_jitter=1.0,
            max_backoff_wait=120.0,
            respect_retry_after_header=True,
        )
        transport_to_retry = (
            transport if transport is not None else httpx.HTTPTransport(verify=_resolve_ssl_verify(effective_verify))
        )
        effective_transport = RetryTransport(
            transport=transport_to_retry,
            retry=retry,
        )
        self._client = httpx.Client(
            base_url=self.base_url,
            headers={
                "Authorization": f"Bearer {auth_token}",
                "Accept": "application/json",
            },
            timeout=effective_timeout,
            transport=effective_transport,
            event_hooks=_normalize_event_hooks(event_hooks),
        )

    def close(self) -> None:
        """Close the underlying HTTP client."""
        self._client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        self.close()

    def request(
        self,
        method: str,
        endpoint: str,
        *,
        id: PathId = None,
        params: Mapping[str, Any] | None = None,
        json: Any = None,
        data: Any = None,
        files: Any = None,
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        """Execute an HTTP request against a Netskope endpoint and return parsed JSON or text."""
        path = resolve_path(str(endpoint), id=id)
        try:
            response = self._client.request(
                method.upper(),
                path,
                params=_clean_params(params),
                json=json,
                data=data,
                files=files,
                headers=headers,
            )
        except httpx.TimeoutException as exc:
            raise NetskopeTimeoutError(f"Request timed out: {exc}", request_url=path) from exc
        except httpx.HTTPError as exc:
            raise NetskopeConnectionError(f"HTTP connection error: {exc}", request_url=path) from exc

        retry_after = _parse_retry_after(response.headers.get("Retry-After"))
        if response.status_code == 204 or not response.content:
            raise_for_status(response.status_code, request_url=str(response.url), retry_after=retry_after)
            return None

        try:
            payload = response.json()
        except ValueError:
            payload = response.text

        raise_for_status(
            response.status_code,
            response_body=payload,
            request_url=str(response.url),
            retry_after=retry_after,
        )
        return payload

    def get(
        self,
        endpoint: str,
        *,
        id: PathId = None,
        params: Mapping[str, Any] | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        """Send a single HTTP GET request."""
        return self.request("GET", endpoint, id=id, params=params, headers=headers)

    def get_all(
        self,
        endpoint: str,
        *,
        id: PathId = None,
        params: Mapping[str, Any] | None = None,
        headers: Mapping[str, str] | None = None,
        max_pages: int = DEFAULT_MAX_PAGINATION_PAGES,
    ) -> list[Any]:
        """Fetch all records from a GET endpoint with a supported pagination scheme."""
        if isinstance(max_pages, bool) or not isinstance(max_pages, int) or max_pages < 1:
            raise ValueError("max_pages must be a positive integer")

        route = str(endpoint)
        query = dict(params or {})

        if route in OFFSET_LIMIT_SPECS:
            collection_path, default_offset, default_limit, maximum_limit = OFFSET_LIMIT_SPECS[route]
            offset = _pagination_int(query.get("offset", default_offset), "offset", minimum=0)
            limit = _pagination_int(query.get("limit", default_limit), "limit", minimum=1)
            if maximum_limit is not None:
                limit = min(limit, maximum_limit)
            return self._get_all_offset_limit(endpoint, id, query, headers, collection_path, offset, limit, max_pages)

        if route in _VPE_CURSOR_ENDPOINTS:
            return self._get_all_vpe_cursor(endpoint, id, query, headers, max_pages)

        if route == "/api/v2/casbapi/accessreviews":
            return self._get_all_access_reviews(endpoint, id, query, headers, max_pages)

        if route in _SCIM_ENDPOINTS:
            return self._get_all_scim(endpoint, id, query, headers, max_pages)

        page_spec = _PAGE_SPECS.get(route)
        if page_spec is not None:
            return self._get_all_pages(endpoint, id, query, headers, page_spec, max_pages)

        raise ValueError(
            f"Automatic pagination is not configured for GET endpoint '{route}'. "
            "Use get() for a single response or add reviewed pagination metadata for this endpoint."
        )

    def _get_all_offset_limit(
        self,
        endpoint: str,
        id: PathId,
        params: dict[str, Any],
        headers: Mapping[str, str] | None,
        collection_path: tuple[str, ...],
        offset: int,
        limit: int,
        max_pages: int,
    ) -> list[Any]:
        records: list[Any] = []
        initial_offset = offset
        for page_number in range(max_pages):
            page_params = {**params, "offset": offset, "limit": limit}
            response = self.request("GET", endpoint, id=id, params=page_params, headers=headers)
            page_records = _records_from(response, collection_path)
            records.extend(page_records)
            total = _optional_total(response, (("total",), ("totalCount",), ("total_count",)))
            if total is not None:
                if initial_offset + len(records) >= total:
                    return records
                if not page_records:
                    raise RuntimeError(f"Pagination returned an empty page before total records for '{endpoint}'")
            elif len(page_records) < limit:
                return records
            if page_number == max_pages - 1:
                break
            offset += len(page_records)
        raise RuntimeError(f"Pagination exceeded max_pages={max_pages} for '{endpoint}'")

    def _get_all_vpe_cursor(
        self,
        endpoint: str,
        id: PathId,
        params: dict[str, Any],
        headers: Mapping[str, str] | None,
        max_pages: int,
    ) -> list[Any]:
        records: list[Any] = []
        limit = _pagination_int(params.get("limit", 100), "limit", minimum=1)
        limit = min(limit, 1000)
        cursor = params.get("cursor")
        seen_cursors: set[str] = set()
        if cursor is not None:
            if not isinstance(cursor, str) or not cursor:
                raise ValueError("Pagination parameter 'cursor' must be a non-empty string")
            seen_cursors.add(cursor)

        for page_number in range(max_pages):
            page_params = {**params, "limit": limit}
            if cursor is not None:
                page_params["cursor"] = cursor
            response = self.request("GET", endpoint, id=id, params=page_params, headers=headers)
            records.extend(_records_from(response, ("data",)))
            has_more, more_value = _read_path(response, ("pagination", "hasMore"))
            next_found, next_cursor = _read_path(response, ("pagination", "nextCursor"))
            if has_more and more_value is False:
                return records
            if not next_found or next_cursor is None:
                if has_more and more_value is True:
                    raise ValueError("VPE response reports more pages but omits pagination.nextCursor")
                return records
            if not isinstance(next_cursor, str) or not next_cursor:
                raise ValueError("VPE response pagination.nextCursor must be a non-empty string or null")
            if next_cursor in seen_cursors:
                raise RuntimeError(f"VPE pagination returned a repeated cursor for '{endpoint}'")
            if page_number == max_pages - 1:
                break
            seen_cursors.add(next_cursor)
            cursor = next_cursor
        raise RuntimeError(f"Pagination exceeded max_pages={max_pages} for '{endpoint}'")

    def _get_all_access_reviews(
        self,
        endpoint: str,
        id: PathId,
        params: dict[str, Any],
        headers: Mapping[str, str] | None,
        max_pages: int,
    ) -> list[Any]:
        records: list[Any] = []
        limit = _pagination_int(params.get("limit", 50), "limit", minimum=1)
        limit = min(limit, 500)
        sort_by = params.get("sortby", "createdAt")
        if not isinstance(sort_by, str):
            raise ValueError("Access review pagination requires a supported string sortby value")
        cursor_name = {
            "createdAt": "nextCursorCreatedAt",
            "childObjectCount": "nextCursorChildObjectCount",
        }.get(sort_by)
        if cursor_name is None:
            raise ValueError("Access review pagination supports sortby='createdAt' or 'childObjectCount'")
        cursor_param = "cursorcreatedat" if sort_by == "createdAt" else "cursorchildobjectcount"
        cursor: Any = params.get(cursor_param)
        cursor_id = params.get("cursorid")
        seen_cursors: set[tuple[Any, Any]] = set()
        if cursor is not None or cursor_id is not None:
            if cursor is None or cursor_id is None:
                raise ValueError("Access review cursors must include both the sort cursor and cursorid")
            if isinstance(cursor, bool) or not isinstance(cursor, (int, str)) or not isinstance(cursor_id, str):
                raise ValueError("Access review cursor values have invalid types")
            seen_cursors.add((cursor, cursor_id))

        for page_number in range(max_pages):
            page_params = {**params, "limit": limit}
            if cursor is not None and cursor_id is not None:
                page_params[cursor_param] = cursor
                page_params["cursorid"] = cursor_id
            response = self.request("GET", endpoint, id=id, params=page_params, headers=headers)
            records.extend(_records_from(response, ("accessReviews",)))
            next_cursor = response.get(cursor_name) if isinstance(response, Mapping) else None
            next_id = response.get("nextCursorId") if isinstance(response, Mapping) else None
            if next_cursor is None and next_id is None:
                return records
            if next_cursor is None or next_id is None:
                raise ValueError("Access review response contains an incomplete next-page cursor")
            if isinstance(next_cursor, bool) or not isinstance(next_cursor, (int, str)) or not isinstance(next_id, str):
                raise ValueError("Access review response contains cursor values with invalid types")
            next_pair = (next_cursor, next_id)
            if next_pair in seen_cursors:
                raise RuntimeError("Access review pagination returned a repeated cursor")
            if page_number == max_pages - 1:
                break
            seen_cursors.add(next_pair)
            cursor, cursor_id = next_pair
        raise RuntimeError(f"Pagination exceeded max_pages={max_pages} for '{endpoint}'")

    def _get_all_scim(
        self,
        endpoint: str,
        id: PathId,
        params: dict[str, Any],
        headers: Mapping[str, str] | None,
        max_pages: int,
    ) -> list[Any]:
        records: list[Any] = []
        start_index = _pagination_int(params.get("startIndex", 1), "startIndex", minimum=1)
        count = _pagination_int(params.get("count", 100), "count", minimum=1)
        initial_index = start_index

        for page_number in range(max_pages):
            page_params = {**params, "startIndex": start_index, "count": count}
            response = self.request("GET", endpoint, id=id, params=page_params, headers=headers)
            page_records = _records_from(response, ("Resources",))
            records.extend(page_records)
            total = _optional_total(response, (("totalResults",),))
            if total is not None:
                if initial_index - 1 + len(records) >= total:
                    return records
                if not page_records:
                    raise RuntimeError(f"SCIM pagination returned an empty page before totalResults for '{endpoint}'")
            elif len(page_records) < count:
                return records
            if page_number == max_pages - 1:
                break
            start_index += len(page_records)
        raise RuntimeError(f"Pagination exceeded max_pages={max_pages} for '{endpoint}'")

    def _get_all_pages(
        self,
        endpoint: str,
        id: PathId,
        params: dict[str, Any],
        headers: Mapping[str, str] | None,
        spec: _PageSpec,
        max_pages: int,
    ) -> list[Any]:
        records: list[Any] = []
        page = _pagination_int(params.get(spec.page_param, spec.first_page), spec.page_param, minimum=0)
        if page < spec.first_page:
            raise ValueError(f"Pagination parameter '{spec.page_param}' must be >= {spec.first_page}")
        default_size = spec.default_page_size
        requested_size = params.get(spec.page_size_param, default_size)
        if requested_size is None:
            raise ValueError(f"Pagination parameter '{spec.page_size_param}' must be provided")
        page_size = _pagination_int(requested_size, spec.page_size_param, minimum=1)
        if spec.maximum_page_size is not None:
            page_size = min(page_size, spec.maximum_page_size)
        initial_page = page
        for page_number in range(max_pages):
            page_params = {**params, spec.page_param: page, spec.page_size_param: page_size}
            response = self.request("GET", endpoint, id=id, params=page_params, headers=headers)
            page_records = _records_from(response, spec.collection_path)
            records.extend(page_records)
            if spec.has_next_path is not None:
                found, has_next = _read_path(response, spec.has_next_path)
                if found and isinstance(has_next, bool):
                    if not has_next:
                        return records
                    if page_number == max_pages - 1:
                        break
                    page += 1
                    continue
            total = _optional_total(response, (spec.total_path,) if spec.total_path else ())
            consumed = (initial_page - spec.first_page) * page_size + len(records)
            if total is not None:
                if consumed >= total:
                    return records
                if not page_records:
                    raise RuntimeError(f"Pagination returned an empty page before total records for '{endpoint}'")
            elif len(page_records) < page_size:
                return records
            if page_number == max_pages - 1:
                break
            page += 1
        raise RuntimeError(f"Pagination exceeded max_pages={max_pages} for '{endpoint}'")

    def post(
        self,
        endpoint: str,
        *,
        id: PathId = None,
        params: Mapping[str, Any] | None = None,
        json: Any = None,
        data: Any = None,
        files: Any = None,
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        """Send an HTTP POST request."""
        return self.request("POST", endpoint, id=id, params=params, json=json, data=data, files=files, headers=headers)

    def put(
        self,
        endpoint: str,
        *,
        id: PathId = None,
        params: Mapping[str, Any] | None = None,
        json: Any = None,
        data: Any = None,
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        """Send an HTTP PUT request."""
        return self.request("PUT", endpoint, id=id, params=params, json=json, data=data, headers=headers)

    def patch(
        self,
        endpoint: str,
        *,
        id: PathId = None,
        params: Mapping[str, Any] | None = None,
        json: Any = None,
        data: Any = None,
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        """Send an HTTP PATCH request."""
        return self.request("PATCH", endpoint, id=id, params=params, json=json, data=data, headers=headers)

    def delete(
        self,
        endpoint: str,
        *,
        id: PathId = None,
        params: Mapping[str, Any] | None = None,
        json: Any = None,
        headers: Mapping[str, str] | None = None,
    ) -> Any:
        """Send an HTTP DELETE request."""
        return self.request("DELETE", endpoint, id=id, params=params, json=json, headers=headers)


__all__ = [
    "DEFAULT_MAX_PAGINATION_PAGES",
    "DEFAULT_MAX_RETRIES",
    "DEFAULT_TIMEOUT",
    "RETRY_STATUSES",
    "NetskopeClient",
    "PathId",
    "resolve_path",
    "to_epoch_time",
]
