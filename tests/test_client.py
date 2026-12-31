"""Unit tests for NetskopeClient, path resolution, and error handling."""

from __future__ import annotations

import ssl
from pathlib import Path

import httpx
import pytest

from netskope_api import (
    AuthenticationError,
    NetskopeClient,
    NetskopeConnectionError,
    NetskopeTimeoutError,
    NotFoundError,
    RateLimitError,
    ServiceUnavailableError,
    to_epoch_time,
)
from netskope_api.client import resolve_path
from netskope_api.endpoints import AiGuardrails, CasbApi, Drm, Epdlp, Events, Nsiq, Policy, Scim, Vpe


def test_resolve_path_variants() -> None:
    assert resolve_path(Events.DATA_ALERT) == "/api/v2/events/data/alert"
    assert resolve_path(Policy.NPA_RULES_BY_ID, id=42) == "/api/v2/policy/npa/rules/42"
    assert (
        resolve_path(Drm.CONFIG_BY_VENDOR_BY_INSTANCE_LABELS, id=("box", "prod 1"))
        == "/api/v2/drm/config/box/prod%201/labels"
    )
    assert (
        resolve_path(Nsiq.URL_RECATEGORIZATIONS_BY_ID_URLS_BY_URL_ID, id={"id": "req1", "url_id": "u2"})
        == "/api/v2/nsiq/url/recategorizations/req1/urls/u2"
    )


def test_resolve_path_missing_raises() -> None:
    with pytest.raises(ValueError, match="Missing path parameter"):
        resolve_path(Policy.NPA_RULES_BY_ID)

    with pytest.raises(ValueError, match="Missing path parameter"):
        resolve_path(Drm.CONFIG_BY_VENDOR_BY_INSTANCE_LABELS, id={"vendor": "box"})


def test_client_base_url_normalization() -> None:
    transport = httpx.MockTransport(lambda request: httpx.Response(200, json={"ok": True}))
    with NetskopeClient(tenant="acme", auth_token="tok", transport=transport) as c1:
        assert c1.base_url == "https://acme.goskope.com"

    with NetskopeClient(base_url="https://acme.goskope.com/api/v2/", auth_token="tok", transport=transport) as c2:
        assert c2.base_url == "https://acme.goskope.com"


def test_client_get_post_delete_and_auth_header() -> None:
    seen: list[tuple[str, str, str | None]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append((request.method, str(request.url), request.headers.get("authorization")))
        if request.method == "DELETE":
            return httpx.Response(204)
        return httpx.Response(200, json={"status": "ok"})

    with NetskopeClient(tenant="acme", auth_token="secret-token", transport=httpx.MockTransport(handler)) as client:
        res_get = client.get(Events.DATA_ALERT, params={"limit": 10})
        res_post = client.post(Policy.NPA_RULES, json={"rule_name": "test"})
        res_del = client.delete(Policy.NPA_RULES_BY_ID, id="99")

    assert res_get == {"status": "ok"}
    assert res_post == {"status": "ok"}
    assert res_del is None
    assert seen == [
        ("GET", "https://acme.goskope.com/api/v2/events/data/alert?limit=10", "Bearer secret-token"),
        ("POST", "https://acme.goskope.com/api/v2/policy/npa/rules", "Bearer secret-token"),
        ("DELETE", "https://acme.goskope.com/api/v2/policy/npa/rules/99", "Bearer secret-token"),
    ]


def test_custom_transport_retries_with_retry_after_header() -> None:
    attempts = 0

    def handler(request: httpx.Request) -> httpx.Response:
        nonlocal attempts
        attempts += 1
        if attempts == 1:
            return httpx.Response(503, headers={"Retry-After": "0"}, request=request)
        return httpx.Response(200, json={"status": "ok"}, request=request)

    with NetskopeClient(
        tenant="acme",
        auth_token="tok",
        max_retries=1,
        transport=httpx.MockTransport(handler),
    ) as client:
        assert client.get(Events.DATA_ALERT) == {"status": "ok"}

    assert attempts == 2


def test_custom_transport_retry_exhaustion_preserves_http_error() -> None:
    attempts = 0

    def handler(request: httpx.Request) -> httpx.Response:
        nonlocal attempts
        attempts += 1
        return httpx.Response(503, json={"message": "unavailable"}, request=request)

    with (
        NetskopeClient(
            tenant="acme",
            auth_token="tok",
            max_retries=1,
            transport=httpx.MockTransport(handler),
        ) as client,
        pytest.raises(ServiceUnavailableError),
    ):
        client.get(Events.DATA_ALERT)

    assert attempts == 2


@pytest.mark.parametrize(
    ("transport_error", "client_error"),
    [
        (httpx.ReadTimeout("timed out"), NetskopeTimeoutError),
        (httpx.ConnectError("connection refused"), NetskopeConnectionError),
    ],
)
def test_custom_transport_network_error_mapping(
    transport_error: httpx.HTTPError,
    client_error: type[Exception],
) -> None:
    def handler(_request: httpx.Request) -> httpx.Response:
        raise transport_error

    with (
        NetskopeClient(
            tenant="acme",
            auth_token="tok",
            max_retries=0,
            transport=httpx.MockTransport(handler),
        ) as client,
        pytest.raises(client_error),
    ):
        client.get(Events.DATA_ALERT)


def test_get_handles_empty_and_non_json_success_responses() -> None:
    def no_content(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(204)

    with NetskopeClient(
        tenant="acme", auth_token="tok", max_retries=0, transport=httpx.MockTransport(no_content)
    ) as client:
        assert client.get(Events.DATA_ALERT) is None

    def plain_text(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, text="accepted")

    with NetskopeClient(tenant="acme", auth_token="tok", transport=httpx.MockTransport(plain_text)) as client:
        assert client.get(Events.DATA_ALERT) == "accepted"


def test_request_strips_none_params() -> None:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json={"result": []})

    with NetskopeClient(tenant="acme", auth_token="tok", transport=httpx.MockTransport(handler)) as client:
        client.request("GET", Events.DATA_ALERT, params={"limit": 10, "offset": None, "query": None})

    assert dict(seen[0].url.params) == {"limit": "10"}


def test_verify_accepts_ssl_context() -> None:
    with NetskopeClient(tenant="acme", auth_token="tok", verify_ssl=ssl.create_default_context()):
        pass


def test_verify_accepts_ca_bundle_path() -> None:
    import warnings

    ca_file = ssl.get_default_verify_paths().cafile
    if ca_file is None or not Path(ca_file).is_file():
        pytest.skip("No system CA bundle is available for this Python environment")

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always", DeprecationWarning)
        with NetskopeClient(tenant="acme", auth_token="tok", verify_ssl=ca_file):
            pass
    assert not [w for w in caught if issubclass(w.category, DeprecationWarning) and "httpx" in (w.filename or "")]


def test_get_all_paginates_offset_limit_without_mutating_params() -> None:
    seen: list[dict[str, str]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        params = dict(request.url.params)
        seen.append(params)
        if params["offset"] == "0":
            return httpx.Response(200, json={"ok": 1, "result": [{"id": 1}, {"id": 2}]})
        return httpx.Response(200, json={"ok": 1, "result": [{"id": 3}]})

    params = {"limit": 2, "query": "status=active"}
    with NetskopeClient(tenant="acme", auth_token="tok", transport=httpx.MockTransport(handler)) as client:
        records = client.get_all(Events.DATA_ALERT, params=params)

    assert records == [{"id": 1}, {"id": 2}, {"id": 3}]
    assert [page["offset"] for page in seen] == ["0", "2"]
    assert all(page["query"] == "status=active" for page in seen)
    assert params == {"limit": 2, "query": "status=active"}


def test_get_all_uses_safe_default_page_size() -> None:
    seen: list[dict[str, str]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(dict(request.url.params))
        return httpx.Response(200, json={"ok": 1, "result": []})

    with NetskopeClient(tenant="acme", auth_token="tok", transport=httpx.MockTransport(handler)) as client:
        assert client.get_all(Events.DATA_ALERT) == []

    assert seen == [{"offset": "0", "limit": "100"}]


def test_get_all_paginates_vpe_cursors() -> None:
    seen_cursors: list[str | None] = []

    def handler(request: httpx.Request) -> httpx.Response:
        cursor = request.url.params.get("cursor")
        seen_cursors.append(cursor)
        if cursor is None:
            return httpx.Response(
                200,
                json={
                    "data": [{"id": 1}],
                    "pagination": {"hasMore": True, "nextCursor": "next-token"},
                },
            )
        return httpx.Response(
            200,
            json={"data": [{"id": 2}], "pagination": {"hasMore": False, "nextCursor": None}},
        )

    with NetskopeClient(tenant="acme", auth_token="tok", transport=httpx.MockTransport(handler)) as client:
        records = client.get_all(Vpe.NODES, params={"limit": 1})

    assert records == [{"id": 1}, {"id": 2}]
    assert seen_cursors == [None, "next-token"]


def test_get_all_paginates_access_review_sort_cursor() -> None:
    seen: list[dict[str, str]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        params = dict(request.url.params)
        seen.append(params)
        if "cursorid" not in params:
            return httpx.Response(
                200,
                json={
                    "accessReviews": [{"id": "a"}],
                    "nextCursorCreatedAt": 123,
                    "nextCursorId": "b",
                },
            )
        return httpx.Response(200, json={"accessReviews": [{"id": "b"}]})

    with NetskopeClient(tenant="acme", auth_token="tok", transport=httpx.MockTransport(handler)) as client:
        records = client.get_all(CasbApi.ACCESSREVIEWS, params={"limit": 1})

    assert records == [{"id": "a"}, {"id": "b"}]
    assert seen[1]["cursorcreatedat"] == "123"
    assert seen[1]["cursorid"] == "b"


def test_get_all_paginates_scim_start_index() -> None:
    seen: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        start_index = request.url.params["startIndex"]
        seen.append(start_index)
        resources = [{"id": "1"}, {"id": "2"}] if start_index == "1" else [{"id": "3"}]
        return httpx.Response(
            200,
            json={"Resources": resources, "itemsPerPage": len(resources), "totalResults": 3},
        )

    with NetskopeClient(tenant="acme", auth_token="tok", transport=httpx.MockTransport(handler)) as client:
        records = client.get_all(Scim.USERS, params={"count": 2})

    assert records == [{"id": "1"}, {"id": "2"}, {"id": "3"}]
    assert seen == ["1", "3"]


def test_get_all_paginates_page_and_size() -> None:
    seen_pages: list[str] = []
    seen_sizes: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        page = request.url.params["page"]
        seen_pages.append(page)
        seen_sizes.append(request.url.params["size"])
        has_next = page == "1"
        return httpx.Response(
            200,
            json={
                "data": [{"id": int(page)}],
                "pagination": {"hasNext": has_next},
            },
        )

    with NetskopeClient(tenant="acme", auth_token="tok", transport=httpx.MockTransport(handler)) as client:
        records = client.get_all(
            AiGuardrails.DETECTION_FALSEPOSITIVES,
            params={"size": 101},
        )

    assert records == [{"id": 1}, {"id": 2}]
    assert seen_pages == ["1", "2"]
    assert seen_sizes == ["100", "100"]


def test_get_all_paginates_zero_based_epdlp_pages() -> None:
    seen_pages: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        page = int(request.url.params["page"])
        seen_pages.append(str(page))
        items = [{"id": 1}, {"id": 2}] if page == 0 else [{"id": 3}, {"id": 4}] if page == 1 else [{"id": 5}]
        return httpx.Response(200, json={"items": items, "total_count": 5})

    with NetskopeClient(tenant="acme", auth_token="tok", transport=httpx.MockTransport(handler)) as client:
        records = client.get_all(Epdlp.CONSTRAINTS, params={"per_page": 2})

    assert records == [{"id": 1}, {"id": 2}, {"id": 3}, {"id": 4}, {"id": 5}]
    assert seen_pages == ["0", "1", "2"]


def test_get_all_rejects_unconfigured_endpoint() -> None:
    called = False

    def handler(_request: httpx.Request) -> httpx.Response:
        nonlocal called
        called = True
        return httpx.Response(200, json={"ok": True})

    with (
        NetskopeClient(tenant="acme", auth_token="tok", transport=httpx.MockTransport(handler)) as client,
        pytest.raises(ValueError, match="not configured"),
    ):
        client.get_all(Events.DATAEXPORT_ITERATOR_BY_NAME_EVENTS, id="iterator")

    assert not called


def test_get_all_enforces_max_pages() -> None:
    def handler(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, json={"ok": 1, "result": [{"id": 1}]})

    with (
        NetskopeClient(tenant="acme", auth_token="tok", transport=httpx.MockTransport(handler)) as client,
        pytest.raises(RuntimeError, match="max_pages=1"),
    ):
        client.get_all(
            Events.DATA_ALERT,
            params={"limit": 1},
            max_pages=1,
        )


@pytest.mark.parametrize(
    ("status_code", "exc_type"),
    [
        (401, AuthenticationError),
        (404, NotFoundError),
        (429, RateLimitError),
    ],
)
def test_client_error_mapping(status_code: int, exc_type: type[Exception]) -> None:
    transport = httpx.MockTransport(
        lambda request: httpx.Response(status_code, json={"message": "boom", "error": "test_error", "code": "E1"})
    )
    with NetskopeClient(tenant="acme", auth_token="tok", max_retries=0, transport=transport) as client:
        with pytest.raises(exc_type) as exc_info:
            client.get(Events.DATA_ALERT)
        assert exc_info.value.status_code == status_code  # type: ignore[attr-defined]
        assert exc_info.value.error == "test_error"  # type: ignore[attr-defined]
        assert exc_info.value.code == "E1"  # type: ignore[attr-defined]


def test_to_epoch_time() -> None:
    assert to_epoch_time("2026-01-01 00:00:00") == 1767225600
    assert to_epoch_time("2026-01-01 01:00:00", subtract={"hours": 1}) == 1767225600


def test_client_config_ini_and_overrides(tmp_path) -> None:
    cfg = tmp_path / "config.ini"
    cfg.write_text(
        "[netskope]\nTENANT = \"ini-tenant\"\nTOKEN = 'ini-token'\n\n"
        "[sandbox]\nbase_url = https://sbx.goskope.com/api/v2\napi_token = sbx-token\n",
        encoding="utf-8",
    )

    seen_auth: list[str | None] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen_auth.append(request.headers.get("authorization"))
        return httpx.Response(200, json={"ok": True})

    with NetskopeClient(config_path=cfg, transport=httpx.MockTransport(handler)) as c1:
        assert c1.base_url == "https://ini-tenant.goskope.com"
        c1.get(Events.DATA_ALERT)

    with NetskopeClient(config_path=cfg, profile="sandbox", transport=httpx.MockTransport(handler)) as c2:
        assert c2.base_url == "https://sbx.goskope.com"
        c2.get(Events.DATA_ALERT)

    # Explicit parameters override config.ini values.
    with NetskopeClient(
        tenant="override-tenant",
        auth_token="override-token",
        config_path=cfg,
        transport=httpx.MockTransport(handler),
    ) as c3:
        assert c3.base_url == "https://override-tenant.goskope.com"
        c3.get(Events.DATA_ALERT)

    assert seen_auth == [
        "Bearer ini-token",
        "Bearer sbx-token",
        "Bearer override-token",
    ]


def test_client_config_ini_errors(tmp_path) -> None:
    with pytest.raises(FileNotFoundError):
        NetskopeClient(config_path=tmp_path / "missing.ini")

    cfg = tmp_path / "config.ini"
    cfg.write_text("[tenant]\ntenant = acme\n", encoding="utf-8")

    with pytest.raises(ValueError, match="Profile 'other' not found"):
        NetskopeClient(config_path=cfg, profile="other")

    with pytest.raises(ValueError, match="auth_token"):
        NetskopeClient(config_path=cfg, profile="tenant")


def test_deviceclassification_default_limit_and_rate_limit_retry_after() -> None:
    seen_limits: list[str | None] = []

    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/api/v2/deviceclassification/rules":
            seen_limits.append(request.url.params.get("limit"))
            return httpx.Response(200, json=[{"id": 1}])
        return httpx.Response(429, headers={"Retry-After": "12.5"}, json={"message": "throttled"})

    with NetskopeClient(
        tenant="acme", auth_token="tok", max_retries=0, transport=httpx.MockTransport(handler)
    ) as client:
        records = client.get_all("/api/v2/deviceclassification/rules")
        assert records == [{"id": 1}]
        assert seen_limits == ["100"]

        with pytest.raises(RateLimitError) as exc_info:
            client.get(Events.DATA_ALERT)
        assert exc_info.value.retry_after == 12.5


def test_phase3_ini_options_response_body_and_http_date(tmp_path) -> None:
    from datetime import UTC, datetime, timedelta
    from email.utils import format_datetime

    cfg = tmp_path / "netskope.ini"
    cfg.write_text(
        "[netskope]\ntenant = acme\nauth_token = tok\ntimeout = 15.0\nmax_retries = 2\nverify_ssl = false\n",
        encoding="utf-8",
    )
    with NetskopeClient(config_path=cfg) as c:
        assert c.timeout == 15.0
        assert c.max_retries == 2
    with NetskopeClient(config_path=cfg, timeout=5.0, max_retries=0, verify_ssl=True) as c2:
        assert c2.timeout == 5.0
        assert c2.max_retries == 0

    future_http_date = format_datetime(datetime.now(UTC) + timedelta(seconds=60), usegmt=True)

    def handler(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(429, headers={"Retry-After": future_http_date}, json={"message": "slow"})

    with NetskopeClient(
        tenant="acme", auth_token="tok", max_retries=0, transport=httpx.MockTransport(handler)
    ) as client:
        with pytest.raises(RateLimitError) as rl:
            client.get(Events.DATA_ALERT)
        assert rl.value.retry_after is not None and rl.value.retry_after > 0
        assert rl.value.response_body == {"message": "slow"}


def test_retry_policy_no_500_with_backoff_and_safe_methods() -> None:
    from netskope_api import NetskopeApiError
    from netskope_api.client import RETRY_STATUSES

    assert 500 not in RETRY_STATUSES
    assert RETRY_STATUSES == (429, 502, 503, 504)

    calls: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        calls.append(request.method)
        status = 500 if request.method == "GET" else 503
        return httpx.Response(status, json={"message": "err"})

    with NetskopeClient(
        tenant="acme", auth_token="tok", max_retries=2, transport=httpx.MockTransport(handler)
    ) as client:
        retry = client._client._transport.retry  # type: ignore[attr-defined]
        assert retry.backoff_factor == 0.5
        assert retry.backoff_jitter == 1.0
        assert retry.max_backoff_wait == 120.0
        assert "POST" not in retry.allowed_methods
        with pytest.raises(NetskopeApiError):
            client.get(Events.DATA_ALERT)
        with pytest.raises(NetskopeApiError):
            client.post("/api/v2/custom/action", json={"a": 1})

    assert calls == ["GET", "POST"]


def test_event_hooks_observe_request_and_response() -> None:
    observed: list[tuple[str, str | int]] = []
    hooks = {
        "request": [lambda request: observed.append(("request", request.method))],
        "response": [lambda response: observed.append(("response", response.status_code))],
    }

    with NetskopeClient(
        tenant="acme",
        auth_token="tok",
        transport=httpx.MockTransport(lambda request: httpx.Response(200, json={"data": []})),
        event_hooks=hooks,
    ) as client:
        assert client.get(Events.DATA_ALERT) == {"data": []}

    assert observed == [("request", "GET"), ("response", 200)]

    with pytest.raises(ValueError, match="Unsupported HTTP event hook"):
        NetskopeClient(tenant="acme", auth_token="tok", event_hooks={"invalid": [lambda _: None]})
