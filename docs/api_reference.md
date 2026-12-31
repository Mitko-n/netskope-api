# Netskope API - API Reference

Complete technical reference for `netskope_api` (`NetskopeClient`, helpers, constants, and exceptions).

---

## `NetskopeClient`

```python
from netskope_api import NetskopeClient
```

### Constructor

```python
NetskopeClient(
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
)
```

| Parameter | Type | Default | Description |
|---|---|---|---|
| `tenant` | `str \| None` | `None` | Tenant short name (e.g. `"acme"` → `https://acme.goskope.com`), hostname, or URL. |
| `auth_token` | `str \| None` | `None` | Netskope REST API v2 Bearer token. |
| `base_url` | `str \| None` | `None` | Explicit base URL (overrides `tenant`; trailing `/api/v2` is stripped automatically). |
| `config_path` | `str \| PathLike[str] \| None` | `None` | Path to an INI configuration file (e.g. `.credentials/config.ini`). |
| `profile` | `str` | `"netskope"` | INI section name to read when `config_path` is provided. |
| `timeout` | `float \| None` | `30.0` | HTTP request timeout in seconds (`DEFAULT_TIMEOUT`, or INI `timeout` when omitted). |
| `max_retries` | `int \| None` | `5` | Maximum retry attempts for safe HTTP methods on transient statuses (`DEFAULT_MAX_RETRIES`, or INI `max_retries` when omitted). Must be `>= 0`. |
| `verify_ssl` | `bool \| str \| ssl.SSLContext \| None` | `True` | TLS verification setting (`DEFAULT_VERIFY_SSL`, or INI `verify_ssl` when omitted). CA bundle paths are converted to an `ssl.SSLContext` via `ssl.create_default_context(cafile=...)`. |
| `transport` | `httpx.BaseTransport \| None` | `None` | Optional custom `httpx` transport (e.g. `httpx.MockTransport` for unit tests); it is wrapped in the configured retry transport. Custom transports control their own TLS behavior. |
| `event_hooks` | `Mapping[str, Sequence[Callable[..., Any]]] \| None` | `None` | Optional HTTPX `request` and `response` hooks. Hooks may see the authorization header and response data; avoid logging credentials or sensitive bodies. |

For safe request/response logging without touching `client._client`, pass `event_hooks=` with `request` and/or `response` callables (track timing via `request.extensions["start_time"]` and log `url.path`, never `Authorization` headers or bodies). See [examples/event_hooks_audit.ipynb](../examples/event_hooks_audit.ipynb) and [examples/scripts/event_hooks_audit.py](../examples/scripts/event_hooks_audit.py).

### Lifecycle Methods

- `client.close() -> None`: Closes the underlying `httpx.Client` session.
- Context manager (`with NetskopeClient(...) as client:`): Automatically closes the session on exit.

### HTTP Methods

| Method | Signature | Description |
|---|---|---|
| `request` | `request(method, endpoint, *, id=None, params=None, json=None, data=None, files=None, headers=None) -> Any` | Core dispatcher; resolves path placeholders, strips `None` query params, sends request, maps errors, returns parsed JSON, text, or `None` on `204`/empty body. |
| `get` | `get(endpoint, *, id=None, params=None, headers=None) -> Any` | Send one HTTP `GET` request and return its response. |
| `get_all` | `get_all(endpoint, *, id=None, params=None, headers=None, max_pages=1000) -> list[Any]` | Fetch and combine records from every page for a configured GET endpoint. |
| `post` | `post(endpoint, *, id=None, params=None, json=None, data=None, files=None, headers=None) -> Any` | Send an HTTP `POST` request. |
| `put` | `put(endpoint, *, id=None, params=None, json=None, data=None, headers=None) -> Any` | Send an HTTP `PUT` request. |
| `patch` | `patch(endpoint, *, id=None, params=None, json=None, data=None, headers=None) -> Any` | Send an HTTP `PATCH` request. |
| `delete` | `delete(endpoint, *, id=None, params=None, json=None, headers=None) -> Any` | Send an HTTP `DELETE` request. |

### Automatic pagination

`get()` always makes one request. Use `get_all()` when you want the fetched records as a list:

```python
records = client.get_all(Events.DATA_ALERT, params={"limit": 100, "starttime": start, "endtime": end})
```

The client combines the record array and returns `list[Any]`; the API response envelope and pagination metadata are not included. It preserves the other query parameters and does not mutate the caller's mapping. Page sizes are bounded by documented endpoint maxima. `max_pages` defaults to `DEFAULT_MAX_PAGINATION_PAGES` (1000); if that cap is reached while another page may exist, the client raises `RuntimeError` instead of returning partial results.

Pagination is enabled only for endpoints with reviewed metadata: standard offset/limit endpoints with an unambiguous record array, VPE/VPEManager cursor lists, CASB access reviews, SCIM user/group lists, and the documented Nsiq, AiGuardrails, and EPDLP page-based lists. Event export iterators, limit-only endpoints, and endpoints with unknown or ambiguous pagination are not treated as fetch-all; `get_all()` raises `ValueError` for them. Use regular `get()` for a single response.

---

## Helpers & Constants

### `to_epoch_time(time_str=None, subtract=None) -> int`

Convert a timestamp string or `"now"` to a UTC Unix epoch integer (seconds).

- Supported string formats: ISO 8601 (`datetime.fromisoformat`), `%Y-%m-%d %H:%M:%S`, `%Y-%m-%d %H:%M`, `%Y-%m-%d`, `%m-%d-%y %H:%M`, `%m-%d-%Y %H:%M`.
- Naive datetimes are treated as UTC.
- `subtract`: Optional `dict[str, int]` passed as `timedelta(**subtract)` (e.g. `{"hours": 24}`).

### `resolve_path(endpoint: str, id: PathId = None) -> str`

Substitute `{placeholder}` segments in `endpoint` or append a trailing ID:

- `None` / `""`: Returns `endpoint` unchanged (raises `ValueError` if placeholders are present).
- `Mapping[str, Any]`: Substitutes named `{key}` placeholders.
- `Sequence[str | int]`: Substitutes positional placeholders, or appends `/a/b` when no placeholders exist.
- Scalar (`str | int`): Substitutes a single placeholder, or appends `/{id}`.
- All substituted values are RFC 3986 percent-encoded (`urllib.parse.quote(..., safe="")`).

### Module Constants (`netskope_api.client`)

- `DEFAULT_VERIFY_SSL = True`
- `DEFAULT_TIMEOUT = 30.0`
- `DEFAULT_MAX_RETRIES = 5`
- `DEFAULT_MAX_PAGINATION_PAGES = 1000`
- `RETRY_STATUSES = (429, 502, 503, 504)`

Only `GET`, `HEAD`, `OPTIONS`, and `TRACE` are retried. The default is five retries after the initial request; `max_retries=0` disables retries. Transient transport failures also retry for safe methods. Backoff is exponential with `backoff_factor=0.5`, full jitter (`backoff_jitter=1.0`), and a 120-second maximum; valid `Retry-After` headers take precedence. Mutating methods are not retried automatically.

---

## Exceptions (`netskope_api.exceptions`)

All exceptions inherit from `NetskopeApiError(message, *, status_code=None, response_body=None, request_url=None, error=None, code=None)`. `RateLimitError` additionally exposes `retry_after: float | None`.

| Exception Class | Trigger / HTTP Status |
|---|---|
| `BadRequestError` | `400` Bad Request |
| `AuthenticationError` | `401` Unauthorized |
| `AuthorizationError` | `403` Forbidden |
| `NotFoundError` | `404` Not Found |
| `ConflictError` | `409` Conflict |
| `UnprocessableEntityError` | `422` Unprocessable Entity |
| `RateLimitError` | `429` Too Many Requests (exposes `retry_after: float \| None` parsed from numeric or RFC 9110 HTTP-date `Retry-After`) |
| `InternalServerError` | `500` Internal Server Error |
| `BadGatewayError` | `502` Bad Gateway |
| `ServiceUnavailableError` | `503` Service Unavailable |
| `GatewayTimeoutError` | `504` Gateway Timeout |
| `NetskopeConnectionError` | `httpx.HTTPError` transport failure |
| `NetskopeTimeoutError` | `httpx.TimeoutException` |
