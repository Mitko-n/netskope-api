# Netskope API - Architecture

## 1. Layered Design

`netskope-api` uses a minimal, declarative architecture where domain-grouped `StrEnum` constants in `netskope_api.endpoints` pair directly with generic HTTP methods on `NetskopeClient`:

```mermaid
graph TB
    User["Consumer Code / Notebooks<br/>(NetskopeClient + endpoints.*)"] --> Client["NetskopeClient<br/>(netskope_api.client)"]
    Client --> PathRes["resolve_path()<br/>(Placeholder & ID Encoding)"]
    Client --> Transport["httpx.Client + RetryTransport<br/>(429, 502, 503, 504; safe methods)"]
    Client --> ExcMap["raise_for_status()<br/>(NetskopeApiError Hierarchy)"]
    Endpoints["52 StrEnum Classes<br/>(netskope_api.endpoints)"] --> Client
    Spec["Netskope OpenAPI v2 spec (local, excluded from Git)"] -.->|"scripts/generate_endpoints.py"| Endpoints
```

---

## 2. Base URL & Credential Resolution

1. **INI Profile Loading**: If `config_path` is supplied, `_load_ini_credentials()` reads `tenant`, `base_url`, and `auth_token` (or `api_token` / `token`) from the selected INI section (default `"netskope"`), stripping optional surrounding quotes.
2. **Explicit Overrides**: Explicit `tenant`, `base_url`, and `auth_token` constructor arguments take precedence over INI values.
3. **URL Normalization**: `_normalize_base_url()` expands short tenant names (`acme` → `https://acme.goskope.com`) and strips any trailing `/api/v2` suffix because all `StrEnum` endpoint values already start with `/api/v2/...`.

---

## 3. Request Lifecycle

1. `NetskopeClient.request()` passes the `StrEnum` endpoint and optional `id` to `resolve_path()`, which substitutes `{placeholder}` segments (from a scalar, `Sequence`, or `Mapping`) with `urllib.parse.quote(..., safe="")` encoding.
2. `httpx.Client` executes the request through `httpx_retries.RetryTransport`, automatically retrying `429`, `502`, `503`, and `504` responses on safe HTTP methods (up to `max_retries=5`) with exponential backoff while honoring `Retry-After`. A supplied custom transport is wrapped by the same retry policy.
3. Transport errors (`httpx.TimeoutException`, `httpx.HTTPError`) are wrapped into `NetskopeTimeoutError` and `NetskopeConnectionError`.
4. `204 No Content` or empty responses return `None` (after checking status). Otherwise, JSON is decoded (falling back to raw text) and validated via `raise_for_status()`.

---

## 4. Code Generation

Endpoint `StrEnum` classes and pagination metadata in `src/netskope_api/` are generated from a locally exported Netskope OpenAPI v2 specification (excluded from version control) using `scripts/generate_endpoints.py`. To refresh them from a newer Netskope tenant spec, run `python scripts/generate_endpoints.py` and `python scripts/generate_endpoints.py --check`. The check compares regenerated content and source provenance when the vendor spec is available; otherwise, it verifies generated-file hashes against `endpoint_manifest.json`.
