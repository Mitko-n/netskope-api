# netskope-api

[![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)
[![Development Status: Beta 0.9.5](https://img.shields.io/badge/Status-Beta%200.9.5-orange.svg)](#)
[![Code Style: Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

Lightweight, synchronous Python 3.12+ client for the **Netskope REST API v2** (`/api/v2/...`) using schema-generated `StrEnum` endpoint classes.

## Features

- **52 `StrEnum` Endpoint Classes (993 Endpoints)**: Auto-generated from the Netskope OpenAPI v2 specification via `scripts/generate_endpoints.py` (e.g., `Policy.NPA_RULES`, `Events.DATA_ALERT`, `Scim.USERS`).
- **INI Profile Configuration**: Supports the consolidated workspace [`.credentials/config.ini`](.credentials/config.ini.example) (`[netskope]` default profile with `tenant`/`base_url` and `token`/`api_token`/`auth_token`) as well as explicit constructor arguments.
- **Resilient `httpx` Transport**: Safe methods retry on `429`, `502`, `503`, and `504` plus transient transport failures, with jittered exponential backoff and `Retry-After` support; mutations are not automatically retried.
- **Flexible Path Parameter Substitution**: `resolve_path()` supports single IDs, ordered sequences, and named `{placeholder}` mappings with URL-safe RFC 3986 encoding.
- **Opt-in Automatic Pagination**: `get_all()` collects records across configured offset/limit, cursor, SCIM, and page-based GET endpoints; regular `get()` remains a single request.
- **Epoch Time Helper**: Includes `to_epoch_time()` for converting ISO 8601 / common date strings or `"now"` (with optional `timedelta` subtraction) to Unix epoch seconds.
- **Typed Exception Hierarchy**: Maps HTTP 4xx/5xx and transport errors to `NetskopeApiError` subclasses (`AuthenticationError`, `RateLimitError`, `NotFoundError`, etc.).

The committed `endpoint_manifest.json` records the OpenAPI version and source hash. The source URL and retrieval timestamp remain `null` because they were not preserved with the original snapshot.

## Quick Start

```python
from netskope_api import NetskopeClient, to_epoch_time
from netskope_api.endpoints import Events, Policy, Scim

with NetskopeClient(config_path=".credentials/config.ini") as client:
    url_lists = client.get(Policy.URLLIST)
    scim_users = client.get(Scim.USERS, params={"count": 5})
    alerts = client.get(
        Events.DATA_ALERT,
        params={
            "starttime": to_epoch_time("now", subtract={"hours": 24}),
            "endtime": to_epoch_time("now"),
            "limit": 10,
        },
    )
```

## Endpoint metadata generation

The endpoint enums and offset/limit pagination metadata are generated from the vendor OpenAPI document:

```shell
python scripts/generate_endpoints.py
python scripts/generate_endpoints.py --check
```

The source document is excluded from version control. `endpoint_manifest.json` records its SHA-256 and generated-file hashes. When the source document is available, `--check` regenerates expected outputs in memory and detects schema drift; in a clean checkout without the vendor file, it verifies the committed generated files against the manifest but cannot recompute the source hash. CI runs the same check.

## Documentation

- **[Documentation Hub](docs/README.md)**
- **[Getting Started](docs/getting_started.md)**
- **[API Reference](docs/api_reference.md)**
- **[Architecture](docs/architecture.md)**
- **[Endpoints Reference](docs/endpoints_reference.md)**

## License & Notice

Licensed under the [MIT License](LICENSE) for original source code, tests, examples, and documentation. See [NOTICE](NOTICE) for exclusions covering third-party Netskope OpenAPI specifications (excluded from this repository), `.credentials/` data, and trademarks.
