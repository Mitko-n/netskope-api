# Getting Started with `netskope-api`

## 1. Installation

Install `netskope-api` in editable mode from the workspace root:

```bash
pip install -e ./netskope-api
```

With dev tools (`pytest`, `ruff`):

```bash
pip install -e "./netskope-api[dev]"
```

---

## 2. Credentials Configuration

`NetskopeClient` reads credentials from the consolidated workspace `.credentials/config.ini` (copied from [`.credentials/config.ini.example`](../.credentials/config.ini.example)), defaulting to `profile="netskope"`:

```ini
[netskope]
tenant = your_tenant_name
token = your_api_token
description = Primary Netskope tenant

[netskope_sandbox]
base_url = https://your-sandbox.goskope.com
api_token = your_sandbox_api_token
```

- `tenant` can be either a short tenant name (`acme` → `https://acme.goskope.com`), a full hostname (`acme.goskope.com`), or a full URL.
- `token`, `api_token`, and `auth_token` are all accepted as the Bearer token key in INI profiles.
- Optional per-profile settings `timeout`, `max_retries`, and `verify_ssl` (`true`/`false`/CA bundle path) are also supported; explicit constructor arguments always override INI values.

---

## 3. First Client Call

```python
from netskope_api import NetskopeClient
from netskope_api.endpoints import Policy, Scim

with NetskopeClient(config_path="../../.credentials/config.ini") as client:
    url_lists = client.get(Policy.URLLIST)
    scim_users = client.get(Scim.USERS, params={"count": 5})
    print(f"URL lists: {len(url_lists)}, SCIM users: {len(scim_users.get('Resources', []))}")
```

You can also pass credentials directly:

```python
with NetskopeClient(tenant="acme", auth_token="your_api_token") as client:
    rules = client.get(Policy.NPA_RULES)
```

---

## 4. Path Parameters (`id`)

Endpoints with `{placeholder}` segments (or item-level IDs) accept `id=` as a scalar, a `Sequence`, or a `Mapping`:

```python
from netskope_api.endpoints import Drm, Nsiq, Policy

# Single placeholder or trailing ID
rule = client.get(Policy.NPA_RULES_BY_ID, id=42)

# Multiple placeholders via tuple/list (ordered)
labels = client.get(Drm.CONFIG_BY_VENDOR_BY_INSTANCE_LABELS, id=("box", "prod"))

# Multiple placeholders via dict (named)
recat = client.get(
    Nsiq.URL_RECATEGORIZATIONS_BY_ID_URLS_BY_URL_ID,
    id={"id": "req1", "url_id": "u2"},
)
```

---

## 5. Querying Events with `to_epoch_time()`

Event and alert endpoints expect Unix epoch timestamps in seconds:

```python
from netskope_api import NetskopeClient, to_epoch_time
from netskope_api.endpoints import Events

with NetskopeClient(config_path="../../.credentials/config.ini") as client:
    alerts = client.get(
        Events.DATA_ALERT,
        params={
            "starttime": to_epoch_time("now", subtract={"hours": 24}),
            "endtime": to_epoch_time("now"),
            "limit": 10,
        },
    )
```

---

## 6. Error Handling

```python
from netskope_api import AuthenticationError, NetskopeApiError, RateLimitError

try:
    data = client.get(Policy.URLLIST)
except AuthenticationError:
    print("Invalid or expired Netskope API token.")
except RateLimitError as exc:
    print(f"Rate limited: {exc}")
except NetskopeApiError as exc:
    print(f"API error ({exc.status_code}): {exc.message}")
```
