# Netskope API - Endpoints Reference <a id="top"></a>

Complete catalog of all **52 domain `StrEnum` classes** and **993 endpoint constants** in `netskope_api.endpoints`, generated from the Netskope REST API v2 OpenAPI specification.

### Column Legend
- **Endpoint**: `StrEnum` member under `netskope_api.endpoints` (bold) and its `/api/v2/...` REST path.
- **Supported Methods**: HTTP verbs (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`) declared in the Netskope REST API v2 OpenAPI specification.
- **Method Signatures**: Corresponding `NetskopeClient` method invocations.
- **Description**: Operation summary from the OpenAPI specification.

---

## Table of Domains <a id="table-of-domains"></a>

| Domain Class | Endpoints | Import |
| --- | :---: | --- |
| [**`Adem`**](#adem) | 34 | `from netskope_api.endpoints import Adem` |
| [**`AiGuardrails`**](#aiguardrails) | 6 | `from netskope_api.endpoints import AiGuardrails` |
| [**`AiSecurity`**](#aisecurity) | 1 | `from netskope_api.endpoints import AiSecurity` |
| [**`Aibom`**](#aibom) | 3 | `from netskope_api.endpoints import Aibom` |
| [**`Aig`**](#aig) | 19 | `from netskope_api.endpoints import Aig` |
| [**`Airt`**](#airt) | 23 | `from netskope_api.endpoints import Airt` |
| [**`Analysis`**](#analysis) | 19 | `from netskope_api.endpoints import Analysis` |
| [**`AppAccess`**](#appaccess) | 7 | `from netskope_api.endpoints import AppAccess` |
| [**`Atp`**](#atp) | 12 | `from netskope_api.endpoints import Atp` |
| [**`Balkan`**](#balkan) | 6 | `from netskope_api.endpoints import Balkan` |
| [**`Casb`**](#casb) | 1 | `from netskope_api.endpoints import Casb` |
| [**`CasbApi`**](#casbapi) | 31 | `from netskope_api.endpoints import CasbApi` |
| [**`ClientConfiguration`**](#clientconfiguration) | 2 | `from netskope_api.endpoints import ClientConfiguration` |
| [**`DataLineage`**](#datalineage) | 6 | `from netskope_api.endpoints import DataLineage` |
| [**`DeepfakeDetection`**](#deepfakedetection) | 2 | `from netskope_api.endpoints import DeepfakeDetection` |
| [**`Dem`**](#dem) | 35 | `from netskope_api.endpoints import Dem` |
| [**`DeviceClassification`**](#deviceclassification) | 10 | `from netskope_api.endpoints import DeviceClassification` |
| [**`Devices`**](#devices) | 13 | `from netskope_api.endpoints import Devices` |
| [**`Discovery`**](#discovery) | 1 | `from netskope_api.endpoints import Discovery` |
| [**`Drm`**](#drm) | 2 | `from netskope_api.endpoints import Drm` |
| [**`Dspm`**](#dspm) | 45 | `from netskope_api.endpoints import Dspm` |
| [**`Enrollment`**](#enrollment) | 6 | `from netskope_api.endpoints import Enrollment` |
| [**`Epdlp`**](#epdlp) | 6 | `from netskope_api.endpoints import Epdlp` |
| [**`Events`**](#events) | 51 | `from netskope_api.endpoints import Events` |
| [**`ForwardProxy`**](#forwardproxy) | 11 | `from netskope_api.endpoints import ForwardProxy` |
| [**`Incidents`**](#incidents) | 21 | `from netskope_api.endpoints import Incidents` |
| [**`Infrastructure`**](#infrastructure) | 18 | `from netskope_api.endpoints import Infrastructure` |
| [**`Integrations`**](#integrations) | 1 | `from netskope_api.endpoints import Integrations` |
| [**`Ips`**](#ips) | 11 | `from netskope_api.endpoints import Ips` |
| [**`Marketplace`**](#marketplace) | 31 | `from netskope_api.endpoints import Marketplace` |
| [**`NsBrowser`**](#nsbrowser) | 36 | `from netskope_api.endpoints import NsBrowser` |
| [**`Nsiq`**](#nsiq) | 9 | `from netskope_api.endpoints import Nsiq` |
| [**`Platform`**](#platform) | 28 | `from netskope_api.endpoints import Platform` |
| [**`Policy`**](#policy) | 112 | `from netskope_api.endpoints import Policy` |
| [**`Profiles`**](#profiles) | 89 | `from netskope_api.endpoints import Profiles` |
| [**`ProxyAgentApi`**](#proxyagentapi) | 11 | `from netskope_api.endpoints import ProxyAgentApi` |
| [**`Rbac`**](#rbac) | 8 | `from netskope_api.endpoints import Rbac` |
| [**`Rbi`**](#rbi) | 19 | `from netskope_api.endpoints import Rbi` |
| [**`Reporting`**](#reporting) | 18 | `from netskope_api.endpoints import Reporting` |
| [**`Scim`**](#scim) | 9 | `from netskope_api.endpoints import Scim` |
| [**`Services`**](#services) | 104 | `from netskope_api.endpoints import Services` |
| [**`ShadowAi`**](#shadowai) | 12 | `from netskope_api.endpoints import ShadowAi` |
| [**`SmtpProxy`**](#smtpproxy) | 1 | `from netskope_api.endpoints import SmtpProxy` |
| [**`Spm`**](#spm) | 2 | `from netskope_api.endpoints import Spm` |
| [**`Steering`**](#steering) | 21 | `from netskope_api.endpoints import Steering` |
| [**`StreamingClient`**](#streamingclient) | 8 | `from netskope_api.endpoints import StreamingClient` |
| [**`Templates`**](#templates) | 1 | `from netskope_api.endpoints import Templates` |
| [**`UbaDataSvc`**](#ubadatasvc) | 2 | `from netskope_api.endpoints import UbaDataSvc` |
| [**`Ui`**](#ui) | 38 | `from netskope_api.endpoints import Ui` |
| [**`Users`**](#users) | 5 | `from netskope_api.endpoints import Users` |
| [**`Vpe`**](#vpe) | 13 | `from netskope_api.endpoints import Vpe` |
| [**`VpeManager`**](#vpemanager) | 13 | `from netskope_api.endpoints import VpeManager` |

---

### <a id="adem"></a>`Adem`

Import: `from netskope_api.endpoints import Adem`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Adem.DEVICEOSLIST`**<br><br>/api/v2/adem/deviceoslist | `GET` | `client.get(endpoint)` | Get a list of active devices' OSs. |
| **`Adem.IPLIST`**<br><br>/api/v2/adem/iplist | `GET` | `client.get(endpoint)` | Get a list of active IPs (default and max limit of 1000, sorted by IP). |
| **`Adem.POPLIST`**<br><br>/api/v2/adem/poplist | `GET` | `client.get(endpoint)` | Get a list of POPs used by active users. |
| **`Adem.TENANT_GETUSAGE`**<br><br>/api/v2/adem/tenant/getusage | `POST` | `client.post(endpoint, json=...)` | Get tenant usage metrics |
| **`Adem.USERLIST`**<br><br>/api/v2/adem/userlist | `GET` | `client.get(endpoint)` | Get a list of active users (default and max limit of 1000, sorted by name). |
| **`Adem.USERS_DEVICE_GETAGGREGATEDSCORES`**<br><br>/api/v2/adem/users/device/getaggregatedscores | `POST` | `client.post(endpoint, json=...)` | Get aggregated score for user's device score, network-traceroute score and application score |
| **`Adem.USERS_DEVICE_GETAGGREGATEDTRACEROUTE`**<br><br>/api/v2/adem/users/device/getaggregatedtraceroute | `POST` | `client.post(endpoint, json=...)` | Get traceroute information |
| **`Adem.USERS_DEVICE_GETDETAILS`**<br><br>/api/v2/adem/users/device/getdetails | `POST` | `client.post(endpoint, json=...)` | Get a user's device's details. |
| **`Adem.USERS_DEVICE_GETLIST`**<br><br>/api/v2/adem/users/device/getlist | `POST` | `client.post(endpoint, json=...)` | Get a user's accessed devices. |
| **`Adem.USERS_DEVICE_GETNETWORKLATENCY`**<br><br>/api/v2/adem/users/device/getnetworklatency | `POST` | `client.post(endpoint, json=...)` | Get network end-to-end latency |
| **`Adem.USERS_DEVICE_GETRCA`**<br><br>/api/v2/adem/users/device/getrca | `POST` | `client.post(endpoint, json=...)` | Get the user experience RCA for a specified user, device and time range. |
| **`Adem.USERS_GETAPPLICATIONS`**<br><br>/api/v2/adem/users/getapplications | `POST` | `client.post(endpoint, json=...)` | Get a list of applications used by active users, with scores when available. |
| **`Adem.USERS_GETENTITIES`**<br><br>/api/v2/adem/users/getentities | `POST` | `client.post(endpoint, json=...)` | Get a list of users with user specific data (default and max limit of 100, sorted by user score, asc or desc). |
| **`Adem.USERS_GETEVENTS`**<br><br>/api/v2/adem/users/getevents | `POST` | `client.post(endpoint, json=...)` | Get a user's device's device and network events. |
| **`Adem.USERS_GETGEOMETRICS`**<br><br>/api/v2/adem/users/getgeometrics | `POST` | `client.post(endpoint, json=...)` | Get locations with aggregate user data. |
| **`Adem.USERS_GETINFO`**<br><br>/api/v2/adem/users/getinfo | `POST` | `client.post(endpoint, json=...)` | Get latest drilldown details on one user. |
| **`Adem.USERS_GETLOCATIONS`**<br><br>/api/v2/adem/users/getlocations | `POST` | `client.post(endpoint, json=...)` | Get a list of active users' locations. |
| **`Adem.USERS_GETSUMMARY`**<br><br>/api/v2/adem/users/getsummary | `POST` | `client.post(endpoint, json=...)` | Get a summary of aggregate user data. |
| **`Adem.USERS_GETTRACEROUTE`**<br><br>/api/v2/adem/users/gettraceroute | `POST` | `client.post(endpoint, json=...)` | Get a user's device's traceroutes. |
| **`Adem.USERS_METRICS_DEVICE_GETPROCESSINFO`**<br><br>/api/v2/adem/users/metrics/device/getprocessinfo | `POST` | `client.post(endpoint, json=...)` | Get a user's device's process level resource usage time series metrics. |
| **`Adem.USERS_METRICS_GETAPPLICATION`**<br><br>/api/v2/adem/users/metrics/getapplication | `POST` | `client.post(endpoint, json=...)` | Get a user's device's application's round-trip-time time series metrics. |
| **`Adem.USERS_METRICS_GETDEVICE`**<br><br>/api/v2/adem/users/metrics/getdevice | `POST` | `client.post(endpoint, json=...)` | Get a user's device's health and resource usage time series metrics. |
| **`Adem.USERS_METRICS_GETEXPSCORE`**<br><br>/api/v2/adem/users/metrics/getexpscore | `POST` | `client.post(endpoint, json=...)` | Get a user's user/device/app experience score time series metrics. |
| **`Adem.USERS_METRICS_GETEXPSCORES`**<br><br>/api/v2/adem/users/metrics/getexpscores | `POST` | `client.post(endpoint, json=...)` | Get a user's predefined and private applications' experience score time series metrics |
| **`Adem.USERS_METRICS_GETNETSKOPEPROCESSINGTIME`**<br><br>/api/v2/adem/users/metrics/getnetskopeprocessingtime | `POST` | `client.post(endpoint, json=...)` | Get a user's device's last connected Netskope POP's processing-time time series metrics. |
| **`Adem.USERS_METRICS_GETNETWORK`**<br><br>/api/v2/adem/users/metrics/getnetwork | `POST` | `client.post(endpoint, json=...)` | Get a user's device's network time series metrics. |
| **`Adem.USERS_NPA_GETNETWORKPATHS`**<br><br>/api/v2/adem/users/npa/getnetworkpaths | `POST` | `client.post(endpoint, json=...)` | Get network paths and their stats for all npa connections for a user |
| **`Adem.USERS_NPA_GETNPAHOSTS`**<br><br>/api/v2/adem/users/npa/getnpahosts | `POST` | `client.post(endpoint, json=...)` | Get a list of npa hosts accessed by the user along with their scores |
| **`Adem.USERS_NPA_GETPATHMETRICS`**<br><br>/api/v2/adem/users/npa/getpathmetrics | `POST` | `client.post(endpoint, json=...)` | Get metrics for an NPA path from device to npaHost |
| **`Adem.USERS_NPA_GETPOLICYDROPSTATS`**<br><br>/api/v2/adem/users/npa/getpolicydropstats | `POST` | `client.post(endpoint, json=...)` | Get statistics of NPA sessions dropped at the gateway due to policy block |
| **`Adem.USERS_NPA_GETPUBLISHERMETRICS`**<br><br>/api/v2/adem/users/npa/getpublishermetrics | `POST` | `client.post(endpoint, json=...)` | Get NPA publisher metrics timeseries data, 10 publishers at a time |
| **`Adem.USERS_NPA_GETSEGMENTUSERS`**<br><br>/api/v2/adem/users/npa/getsegmentusers | `POST` | `client.post(endpoint, json=...)` | Get list of other users of the tenant that have used the same segment in the path |
| **`Adem.USERS_NPA_GETSEGMENTUSERSCOUNT`**<br><br>/api/v2/adem/users/npa/getsegmentuserscount | `POST` | `client.post(endpoint, json=...)` | Get count of other users of the tenant that have used the same segment in the path |
| **`Adem.USERS_NPA_GETSESSIONINFO`**<br><br>/api/v2/adem/users/npa/getsessioninfo | `POST` | `client.post(endpoint, json=...)` | Get user's npa sessions' info |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="aiguardrails"></a>`AiGuardrails`

Import: `from netskope_api.endpoints import AiGuardrails`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`AiGuardrails.CATEGORIES`**<br><br>/api/v2/aiguardrails/categories | `GET` | `client.get(endpoint)` | Get Categories |
| **`AiGuardrails.DETECTION_FALSEPOSITIVES`**<br><br>/api/v2/aiguardrails/detection/falsepositives | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List prompt false positive reports |
| **`AiGuardrails.EVALUATION`**<br><br>/api/v2/aiguardrails/evaluation | `POST` | `client.post(endpoint, json=...)` | Evaluate Text |
| **`AiGuardrails.EVALUATIONS`**<br><br>/api/v2/aiguardrails/evaluations | `GET` | `client.get(endpoint)` | List Evaluations |
| **`AiGuardrails.EVENTS_SETTINGS`**<br><br>/api/v2/aiguardrails/events/settings | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | Get Events Settings |
| **`AiGuardrails.LLM_SETTINGS`**<br><br>/api/v2/aiguardrails/llm/settings | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | Get LLM Settings |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="aisecurity"></a>`AiSecurity`

Import: `from netskope_api.endpoints import AiSecurity`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`AiSecurity.USAGE`**<br><br>/api/v2/aisecurity/usage | `GET` | `client.get(endpoint)` | Get Usage Data |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="aibom"></a>`Aibom`

Import: `from netskope_api.endpoints import Aibom`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Aibom.REPORTS_BY_TASKID`**<br><br>/api/v2/aibom/reports/{taskId} | `GET` | `client.get(endpoint, id=...)` | Retrieve a scan report by task ID |
| **`Aibom.SCANS`**<br><br>/api/v2/aibom/scans | `POST` | `client.post(endpoint, json=...)` | Submit a file artifact for AIBOM scanning |
| **`Aibom.SCANS_REPO`**<br><br>/api/v2/aibom/scans/repo | `POST` | `client.post(endpoint, json=...)` | Submit a git repository for AIBOM scanning |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="aig"></a>`Aig`

Import: `from netskope_api.endpoints import Aig`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Aig.AIPROVIDERS`**<br><br>/api/v2/aig/aiproviders | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List AI Providers |
| **`Aig.AIPROVIDERS_BY_ID`**<br><br>/api/v2/aig/aiproviders/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get an AI Provider. |
| **`Aig.AIPROVIDERS_BY_ID_APIKEYS`**<br><br>/api/v2/aig/aiproviders/{id}/apikeys | `GET`<br>`POST` | `client.get(endpoint, id=...)`<br>`client.post(endpoint, id=..., json=...)` | List AI provider API keys |
| **`Aig.AIPROVIDERS_BY_ID_APIKEYS_BY_KEYID`**<br><br>/api/v2/aig/aiproviders/{id}/apikeys/{keyId} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get an AI provider API key |
| **`Aig.APPLIANCES`**<br><br>/api/v2/aig/appliances | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List AI Gateway Appliances |
| **`Aig.APPLIANCES_CAPACITY`**<br><br>/api/v2/aig/appliances/capacity | `GET` | `client.get(endpoint)` | List AI Gateway Appliance Capacity |
| **`Aig.APPLIANCES_IMAGES`**<br><br>/api/v2/aig/appliances/images | `GET` | `client.get(endpoint)` | List AI Gateway VM images |
| **`Aig.APPLIANCES_BY_ID`**<br><br>/api/v2/aig/appliances/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get an AI Gateway Appliance |
| **`Aig.APPLIANCES_BY_ID_ENROLLMENTTOKENS`**<br><br>/api/v2/aig/appliances/{id}/enrollmenttokens | `POST` | `client.post(endpoint, id=..., json=...)` | Regenerate AI Gateway Appliance Enrollment Token |
| **`Aig.LICENSES`**<br><br>/api/v2/aig/licenses | `GET` | `client.get(endpoint)` | List AI Gateway Appliance Licenses |
| **`Aig.MCPSERVERS`**<br><br>/api/v2/aig/mcpservers | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List MCP Servers |
| **`Aig.MCPSERVERS_BY_ID`**<br><br>/api/v2/aig/mcpservers/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get an MCP Server. |
| **`Aig.RATELIMITS`**<br><br>/api/v2/aig/ratelimits | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Rate Limit Rules |
| **`Aig.RATELIMITS_BY_ID`**<br><br>/api/v2/aig/ratelimits/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a Rate Limit Rule |
| **`Aig.TOKENGROUPS`**<br><br>/api/v2/aig/tokengroups | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Token Groups |
| **`Aig.TOKENGROUPS_BY_ID`**<br><br>/api/v2/aig/tokengroups/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a Token Group |
| **`Aig.TOKENS`**<br><br>/api/v2/aig/tokens | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Tokens |
| **`Aig.TOKENS_BY_ID`**<br><br>/api/v2/aig/tokens/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a Token |
| **`Aig.UPGRADEPROFILES_BY_ID`**<br><br>/api/v2/aig/upgradeprofiles/{id} | `GET`<br>`PATCH` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)` | Get an upgrade profile |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="airt"></a>`Airt`

Import: `from netskope_api.endpoints import Airt`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Airt.PROMPT_CATEGORIES`**<br><br>/api/v2/airt/prompt/categories | `GET` | `client.get(endpoint)` | (Deprecated) Get supported prompt categories |
| **`Airt.PROMPT_LANGUAGES`**<br><br>/api/v2/airt/prompt/languages | `GET` | `client.get(endpoint)` | Get languages |
| **`Airt.PROMPT_MANIPULATIONS`**<br><br>/api/v2/airt/prompt/manipulations | `GET` | `client.get(endpoint)` | Get supported prompt manipulation techniques |
| **`Airt.PROMPT_OWASPS`**<br><br>/api/v2/airt/prompt/owasps | `GET` | `client.get(endpoint)` | Get OWASP Top 10 for LLM Applications |
| **`Airt.PROMPTSETS`**<br><br>/api/v2/airt/promptsets | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List predefined and custom prompt sets |
| **`Airt.PROMPTSETS_BY_ID`**<br><br>/api/v2/airt/promptsets/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a custom prompt set |
| **`Airt.PROMPTSETS_BY_ID_PROMPTS`**<br><br>/api/v2/airt/promptsets/{id}/prompts | `GET`<br>`PUT` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)` | List prompts in a custom prompt set |
| **`Airt.PROMPTSETS_BY_ID_PROMPTS_EXPORT`**<br><br>/api/v2/airt/promptsets/{id}/prompts/export | `GET` | `client.get(endpoint, id=...)` | Export all prompts in a custom prompt set as CSV or JSON |
| **`Airt.QUOTA`**<br><br>/api/v2/airt/quota | `GET` | `client.get(endpoint)` | Get AI Red Teaming prompt quota information for the current month |
| **`Airt.ROUNDS`**<br><br>/api/v2/airt/rounds | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List test rounds |
| **`Airt.ROUNDS_ESTIMATE`**<br><br>/api/v2/airt/rounds/estimate | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | (Deprecated) Estimate prompt requirements for test rounds |
| **`Airt.ROUNDS_BY_ID`**<br><br>/api/v2/airt/rounds/{id} | `DELETE` | `client.delete(endpoint, id=...)` | Cancel and/or delete a test round |
| **`Airt.ROUNDS_BY_ID_CASES`**<br><br>/api/v2/airt/rounds/{id}/cases | `GET` | `client.get(endpoint, id=...)` | List test cases for a round |
| **`Airt.ROUNDS_BY_ID_CASES_BY_CASEID_RERUN_COMPARISON`**<br><br>/api/v2/airt/rounds/{id}/cases/{caseid}/rerun/comparison | `GET` | `client.get(endpoint, id=...)` | Get rerun comparison for a single test case |
| **`Airt.ROUNDS_BY_ID_RERUN_BATCH`**<br><br>/api/v2/airt/rounds/{id}/rerun/batch | `POST` | `client.post(endpoint, id=..., json=...)` | Trigger a batch rerun for test cases |
| **`Airt.ROUNDS_BY_ID_RERUN_CASES`**<br><br>/api/v2/airt/rounds/{id}/rerun/cases | `GET` | `client.get(endpoint, id=...)` | List rerun cases for a round |
| **`Airt.ROUNDS_BY_ID_RERUN_ESTIMATE`**<br><br>/api/v2/airt/rounds/{id}/rerun/estimate | `GET` | `client.get(endpoint, id=...)` | Estimate rerun quota cost |
| **`Airt.ROUNDS_BY_ID_RERUN_PROGRESS`**<br><br>/api/v2/airt/rounds/{id}/rerun/progress | `GET` | `client.get(endpoint, id=...)` | Get rerun progress for a round |
| **`Airt.ROUNDS_BY_ID_RERUN_SUMMARY`**<br><br>/api/v2/airt/rounds/{id}/rerun/summary | `GET` | `client.get(endpoint, id=...)` | Get rerun summary for a round |
| **`Airt.ROUNDS_BY_ID_SUMMARY`**<br><br>/api/v2/airt/rounds/{id}/summary | `GET`<br>`PATCH` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)` | Get summary for a round |
| **`Airt.SUMMARY`**<br><br>/api/v2/airt/summary | `GET` | `client.get(endpoint)` | Get overall summary |
| **`Airt.TARGETS`**<br><br>/api/v2/airt/targets | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List all targets |
| **`Airt.TARGETS_BY_ID`**<br><br>/api/v2/airt/targets/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a target |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="analysis"></a>`Analysis`

Import: `from netskope_api.endpoints import Analysis`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Analysis.NPA`**<br><br>/api/v2/analysis/npa | `POST` | `client.post(endpoint, json=...)` | Create a new analysis |
| **`Analysis.NPA_FEEDBACK`**<br><br>/api/v2/analysis/npa/feedback | `POST` | `client.post(endpoint, json=...)` | Provide feedback on recommendations |
| **`Analysis.NPA_FEEDBACK_UNDO`**<br><br>/api/v2/analysis/npa/feedback/undo | `POST` | `client.post(endpoint, json=...)` | Undo feedback on a recommendation |
| **`Analysis.NPA_GENERATION_FEEDBACK`**<br><br>/api/v2/analysis/npa/generation/feedback | `POST` | `client.post(endpoint, json=...)` | Submit generation feedback |
| **`Analysis.NPA_GETRECOMMENDATIONCOUNT`**<br><br>/api/v2/analysis/npa/getrecommendationcount | `POST` | `client.post(endpoint, json=...)` | Get recommendation count for multiple object ids |
| **`Analysis.NPA_JOB`**<br><br>/api/v2/analysis/npa/job | `GET` | `client.get(endpoint)` | Get latest job details |
| **`Analysis.NPA_JOB_BY_ID_EXPORT`**<br><br>/api/v2/analysis/npa/job/{id}/export | `GET` | `client.get(endpoint, id=...)` | Export analysis report |
| **`Analysis.NPA_JOB_BY_ID_GENERATION_APPS`**<br><br>/api/v2/analysis/npa/job/{id}/generation/apps | `GET` | `client.get(endpoint, id=...)` | List generated private apps for a job |
| **`Analysis.NPA_JOB_BY_ID_GENERATION_APPS_BY_OBJECTID`**<br><br>/api/v2/analysis/npa/job/{id}/generation/apps/{objectid} | `PATCH` | `client.patch(endpoint, id=..., json=...)` | Partially update a generated private app |
| **`Analysis.NPA_JOB_BY_ID_GENERATION_POLICIES`**<br><br>/api/v2/analysis/npa/job/{id}/generation/policies | `GET` | `client.get(endpoint, id=...)` | List generated policies for a job |
| **`Analysis.NPA_JOB_BY_ID_GENERATION_POLICIES_BY_OBJECTID`**<br><br>/api/v2/analysis/npa/job/{id}/generation/policies/{objectid} | `PATCH` | `client.patch(endpoint, id=..., json=...)` | Partially update a generated policy |
| **`Analysis.NPA_JOB_BY_ID_METRICTYPES_BY_OBJECTTYPE_BY_OBJECTID`**<br><br>/api/v2/analysis/npa/job/{id}/metrictypes/{objecttype}/{objectid} | `GET` | `client.get(endpoint, id=...)` | Get metric types |
| **`Analysis.NPA_JOB_BY_ID_RECOMMENDATIONS_BY_OBJECTTYPE_SUMMARY`**<br><br>/api/v2/analysis/npa/job/{id}/recommendations/{objecttype}/summary | `GET` | `client.get(endpoint, id=...)` | Get recommendations summary |
| **`Analysis.NPA_JOB_BY_ID_RECOMMENDATIONS_BY_OBJECTTYPE_BY_OBJECTID_BY_METRICTYPE`**<br><br>/api/v2/analysis/npa/job/{id}/recommendations/{objecttype}/{objectid}/{metrictype} | `GET` | `client.get(endpoint, id=...)` | Get recommendations for an object |
| **`Analysis.NPA_JOBS`**<br><br>/api/v2/analysis/npa/jobs | `GET` | `client.get(endpoint)` | Get all analysis jobs |
| **`Analysis.NPA_NOTE`**<br><br>/api/v2/analysis/npa/note | `POST` | `client.post(endpoint, json=...)` | Add a note to a recommendation |
| **`Analysis.NPA_NOTIFICATION_CONFIG`**<br><br>/api/v2/analysis/npa/notification/config | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | Get notification configuration |
| **`Analysis.NPA_SCOPE`**<br><br>/api/v2/analysis/npa/scope | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get scope configurations |
| **`Analysis.NPA_SCOPE_BY_ID`**<br><br>/api/v2/analysis/npa/scope/{id} | `PATCH`<br>`DELETE` | `client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Partially update scope configuration |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="appaccess"></a>`AppAccess`

Import: `from netskope_api.endpoints import AppAccess`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`AppAccess.CASBAPI_APPS`**<br><br>/api/v2/appaccess/casbapi/apps | `GET` | `client.get(endpoint)` | Get all apps supported by CASB API. |
| **`AppAccess.CASBAPI_INSTANCES`**<br><br>/api/v2/appaccess/casbapi/instances | `GET` | `client.get(endpoint)` | Get all established SaaS connections used by CASB API. |
| **`AppAccess.TSSINCIDENTS_APPS`**<br><br>/api/v2/appaccess/tssincidents/apps | `GET` | `client.get(endpoint)` | Get all apps supported by Malware Retention. |
| **`AppAccess.TSSINCIDENTS_APPS_BY_NAME_AUTHFORM`**<br><br>/api/v2/appaccess/tssincidents/apps/{name}/authform | `GET` | `client.get(endpoint, id=...)` | Get the instance creation form. |
| **`AppAccess.TSSINCIDENTS_INSTANCES`**<br><br>/api/v2/appaccess/tssincidents/instances | `GET` | `client.get(endpoint)` | Get all established app connections used by Malware Retention. |
| **`AppAccess.TSSINCIDENTS_INSTANCES_BY_ID`**<br><br>/api/v2/appaccess/tssincidents/instances/{id} | `DELETE` | `client.delete(endpoint, id=...)` | Delete the app instance. |
| **`AppAccess.TSSINCIDENTS_INSTANCES_BY_ID_EDITFORM`**<br><br>/api/v2/appaccess/tssincidents/instances/{id}/editform | `GET` | `client.get(endpoint, id=...)` | Get the instance edit form. |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="atp"></a>`Atp`

Import: `from netskope_api.endpoints import Atp`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Atp.SCANS_FILESCAN`**<br><br>/api/v2/atp/scans/filescan | `POST` | `client.post(endpoint, json=...)` | Send file scan request to sandbox |
| **`Atp.SCANS_REPORTS_BY_JOBID`**<br><br>/api/v2/atp/scans/reports/{jobid} | `GET` | `client.get(endpoint, id=...)` | Get scan analysis report |
| **`Atp.TPAAS_SUBMISSION_SCAN`**<br><br>/api/v2/atp/tpaas/submission/scan | `POST` | `client.post(endpoint, json=...)` | Send file scan request to Threat Protection As a service |
| **`Atp.TPAAS_SUBMISSION_SCAN_LARGE`**<br><br>/api/v2/atp/tpaas/submission/scan_large | `POST` | `client.post(endpoint, json=...)` | Send large file scan request to Threat Protection As a service |
| **`Atp.TPAAS_SUBMISSION_BY_ID_PCAP`**<br><br>/api/v2/atp/tpaas/submission/{id}/pcap | `GET` | `client.get(endpoint, id=...)` | Get pcap file by submission_id |
| **`Atp.TPAAS_SUBMISSION_BY_ID_REPORTS`**<br><br>/api/v2/atp/tpaas/submission/{id}/reports | `GET` | `client.get(endpoint, id=...)` | Get malware report by submission_id |
| **`Atp.TPAAS_SUBMISSION_BY_ID_RESULT`**<br><br>/api/v2/atp/tpaas/submission/{id}/result | `GET` | `client.get(endpoint, id=...)` | Get scan result |
| **`Atp.TPAAS_SUBMISSION_BY_ID_SCREENSHOTS`**<br><br>/api/v2/atp/tpaas/submission/{id}/screenshots | `GET` | `client.get(endpoint, id=...)` | Get screenshots by submission_id |
| **`Atp.TPAAS_URLSCAN_SUBMISSION_SCAN`**<br><br>/api/v2/atp/tpaas/urlscan/submission/scan | `POST` | `client.post(endpoint, json=...)` | API to submit a URL for scanning |
| **`Atp.TPAAS_URLSCAN_BY_ARTIFACT_ID_ARTIFACT`**<br><br>/api/v2/atp/tpaas/urlscan/{artifact_id}/artifact | `GET` | `client.get(endpoint, id=...)` | Download artifact by ID |
| **`Atp.TPAAS_URLSCAN_BY_SUBMISSION_ID_ARTIFACTS`**<br><br>/api/v2/atp/tpaas/urlscan/{submission_id}/artifacts | `GET` | `client.get(endpoint, id=...)` | Retrieve artifact list for a submission |
| **`Atp.TPAAS_URLSCAN_BY_SUBMISSION_ID_REPORT`**<br><br>/api/v2/atp/tpaas/urlscan/{submission_id}/report | `GET` | `client.get(endpoint, id=...)` | Retrieve scan report of a URL |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="balkan"></a>`Balkan`

Import: `from netskope_api.endpoints import Balkan`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Balkan.NOTIFICATIONS`**<br><br>/api/v2/balkan/notifications | `GET` | `client.get(endpoint)` | Get user notifications |
| **`Balkan.NOTIFICATIONS_DISMISS`**<br><br>/api/v2/balkan/notifications/dismiss | `PATCH` | `client.patch(endpoint, json=...)` | Bulk dismiss notifications |
| **`Balkan.NOTIFICATIONS_MARKALLREAD`**<br><br>/api/v2/balkan/notifications/markallread | `PATCH` | `client.patch(endpoint, json=...)` | Mark all notifications as read for current user |
| **`Balkan.NOTIFICATIONS_BY_ID_ACKNOWLEDGE`**<br><br>/api/v2/balkan/notifications/{id}/acknowledge | `PATCH` | `client.patch(endpoint, id=..., json=...)` | Acknowledge notification |
| **`Balkan.NOTIFICATIONS_BY_ID_DISMISS`**<br><br>/api/v2/balkan/notifications/{id}/dismiss | `PATCH` | `client.patch(endpoint, id=..., json=...)` | Dismiss notification |
| **`Balkan.NOTIFICATIONS_BY_ID_MARKREAD`**<br><br>/api/v2/balkan/notifications/{id}/markread | `PATCH` | `client.patch(endpoint, id=..., json=...)` | Mark notification as read or unread |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="casb"></a>`Casb`

Import: `from netskope_api.endpoints import Casb`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Casb.APPINSTANCES`**<br><br>/api/v2/casb/appinstances | `GET` | `client.get(endpoint)` | Read All App Instances |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="casbapi"></a>`CasbApi`

Import: `from netskope_api.endpoints import CasbApi`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`CasbApi.ACCESSREVIEWS`**<br><br>/api/v2/casbapi/accessreviews | `GET` | `client.get(endpoint)` | List Access Reviews. |
| **`CasbApi.ACCESSREVIEWS_DISTINCTVALUES`**<br><br>/api/v2/casbapi/accessreviews/distinctvalues | `GET` | `client.get(endpoint)` | List distinct values for a filter field. |
| **`CasbApi.ACCESSREVIEWS_BY_ID`**<br><br>/api/v2/casbapi/accessreviews/{id} | `GET`<br>`PATCH` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)` | Get an Access Review by ID. |
| **`CasbApi.ACCESSREVIEWS_BY_ID_JUSTIFICATIONS_BY_JUSTIFICATIONID`**<br><br>/api/v2/casbapi/accessreviews/{id}/justifications/{justificationId} | `DELETE` | `client.delete(endpoint, id=...)` | Delete a justification from an Access Review. |
| **`CasbApi.APPS_BY_APP_INSTANCES_BY_INSTANCE_CALENDARS_BY_ID`**<br><br>/api/v2/casbapi/apps/{app}/instances/{instance}/calendars/{id} | `GET` | `client.get(endpoint, id=...)` | Get calendar information. |
| **`CasbApi.APPS_BY_APP_INSTANCES_BY_INSTANCE_CALENDARS_BY_ID_PERMISSIONS`**<br><br>/api/v2/casbapi/apps/{app}/instances/{instance}/calendars/{id}/permissions | `GET` | `client.get(endpoint, id=...)` | Get calendar permissions. |
| **`CasbApi.APPS_BY_APP_INSTANCES_BY_INSTANCE_CHATMESSAGES_BY_ID`**<br><br>/api/v2/casbapi/apps/{app}/instances/{instance}/chatmessages/{id} | `GET` | `client.get(endpoint, id=...)` | Get chat message information. |
| **`CasbApi.APPS_BY_APP_INSTANCES_BY_INSTANCE_CONVERSATIONS_BY_ID`**<br><br>/api/v2/casbapi/apps/{app}/instances/{instance}/conversations/{id} | `GET` | `client.get(endpoint, id=...)` | Get conversation information. |
| **`CasbApi.APPS_BY_APP_INSTANCES_BY_INSTANCE_DOMAINS`**<br><br>/api/v2/casbapi/apps/{app}/instances/{instance}/domains | `GET` | `client.get(endpoint, id=...)` | Get the domain names of the app instance. |
| **`CasbApi.APPS_BY_APP_INSTANCES_BY_INSTANCE_EMAILS_BY_ID`**<br><br>/api/v2/casbapi/apps/{app}/instances/{instance}/emails/{id} | `GET` | `client.get(endpoint, id=...)` | Get email information. |
| **`CasbApi.APPS_BY_APP_INSTANCES_BY_INSTANCE_EMAILS_BY_ID_CONTENT`**<br><br>/api/v2/casbapi/apps/{app}/instances/{instance}/emails/{id}/content | `GET` | `client.get(endpoint, id=...)` | Download a single email content. |
| **`CasbApi.APPS_BY_APP_INSTANCES_BY_INSTANCE_EMAILS_BY_ID_RECIPIENTS`**<br><br>/api/v2/casbapi/apps/{app}/instances/{instance}/emails/{id}/recipients | `GET` | `client.get(endpoint, id=...)` | Get email recipients. |
| **`CasbApi.APPS_BY_APP_INSTANCES_BY_INSTANCE_FILES_BATCH_CONTENT`**<br><br>/api/v2/casbapi/apps/{app}/instances/{instance}/files/batch/content | `POST` | `client.post(endpoint, id=..., json=...)` | Download multiple files' content packaged as a single ZIP archive. |
| **`CasbApi.APPS_BY_APP_INSTANCES_BY_INSTANCE_FILES_BY_ID`**<br><br>/api/v2/casbapi/apps/{app}/instances/{instance}/files/{id} | `GET` | `client.get(endpoint, id=...)` | Get file information. |
| **`CasbApi.APPS_BY_APP_INSTANCES_BY_INSTANCE_FILES_BY_ID_CONTENT`**<br><br>/api/v2/casbapi/apps/{app}/instances/{instance}/files/{id}/content | `GET` | `client.get(endpoint, id=...)` | Download a single file content. |
| **`CasbApi.APPS_BY_APP_INSTANCES_BY_INSTANCE_FILES_BY_ID_EXEMPTION`**<br><br>/api/v2/casbapi/apps/{app}/instances/{instance}/files/{id}/exemption | `POST`<br>`DELETE` | `client.post(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Set exemption for a file. |
| **`CasbApi.APPS_BY_APP_INSTANCES_BY_INSTANCE_FILES_BY_ID_EXTERNALEXPOSURE`**<br><br>/api/v2/casbapi/apps/{app}/instances/{instance}/files/{id}/externalexposure | `GET` | `client.get(endpoint, id=...)` | Download the external exposure information of a file in CSV. |
| **`CasbApi.APPS_BY_APP_INSTANCES_BY_INSTANCE_FILES_BY_ID_PERMISSIONS`**<br><br>/api/v2/casbapi/apps/{app}/instances/{instance}/files/{id}/permissions | `GET` | `client.get(endpoint, id=...)` | Get file permissions. |
| **`CasbApi.APPS_BY_APP_INSTANCES_BY_INSTANCE_FILES_BY_ID_VERSIONS`**<br><br>/api/v2/casbapi/apps/{app}/instances/{instance}/files/{id}/versions | `GET` | `client.get(endpoint, id=...)` | Get file versions. |
| **`CasbApi.APPS_BY_APP_INSTANCES_BY_INSTANCE_USERS`**<br><br>/api/v2/casbapi/apps/{app}/instances/{instance}/users | `GET` | `client.get(endpoint, id=...)` | downloads the billable users of given instance in the zipped CSV file. |
| **`CasbApi.INCIDENTS_LEGALHOLD`**<br><br>/api/v2/casbapi/incidents/legalhold | `GET` | `client.get(endpoint)` | Get list of matching legal hold incidents. |
| **`CasbApi.INCIDENTS_LEGALHOLD_BY_ID`**<br><br>/api/v2/casbapi/incidents/legalhold/{id} | `GET` | `client.get(endpoint, id=...)` | Get one legal hold incident. |
| **`CasbApi.INCIDENTS_LEGALHOLD_BY_ID_MARKPROCESSED`**<br><br>/api/v2/casbapi/incidents/legalhold/{id}/markprocessed | `POST` | `client.post(endpoint, id=..., json=...)` | Mark the legal hold incident processed. |
| **`CasbApi.INCIDENTS_QUARANTINE`**<br><br>/api/v2/casbapi/incidents/quarantine | `GET` | `client.get(endpoint)` | Get list of matching quarantine incidents. |
| **`CasbApi.INCIDENTS_QUARANTINE_BY_ID`**<br><br>/api/v2/casbapi/incidents/quarantine/{id} | `GET` | `client.get(endpoint, id=...)` | Get one quarantine incident. |
| **`CasbApi.INCIDENTS_QUARANTINE_BY_ID_BLOCK`**<br><br>/api/v2/casbapi/incidents/quarantine/{id}/block | `POST` | `client.post(endpoint, id=..., json=...)` | Block the quarantined resource, removing it from its original location. |
| **`CasbApi.INCIDENTS_QUARANTINE_BY_ID_RESTORE`**<br><br>/api/v2/casbapi/incidents/quarantine/{id}/restore | `POST` | `client.post(endpoint, id=..., json=...)` | Restore a quarantined resource to its original location. |
| **`CasbApi.PROFILES_LEGALHOLD`**<br><br>/api/v2/casbapi/profiles/legalhold | `GET` | `client.get(endpoint)` | Get list of matching legal hold profiles. |
| **`CasbApi.PROFILES_LEGALHOLD_BY_ID`**<br><br>/api/v2/casbapi/profiles/legalhold/{id} | `GET` | `client.get(endpoint, id=...)` | Get legal hold profile. |
| **`CasbApi.PROFILES_QUARANTINE`**<br><br>/api/v2/casbapi/profiles/quarantine | `GET` | `client.get(endpoint)` | Get list of matching quarantine profiles. |
| **`CasbApi.PROFILES_QUARANTINE_BY_ID`**<br><br>/api/v2/casbapi/profiles/quarantine/{id} | `GET` | `client.get(endpoint, id=...)` | Get one quarantine profile. |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="clientconfiguration"></a>`ClientConfiguration`

Import: `from netskope_api.endpoints import ClientConfiguration`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`ClientConfiguration.CLIENT_CONFIG_SWGGLOBALATTRIBUTES`**<br><br>/api/v2/clientconfiguration/client/config/swgglobalattributes | `GET`<br>`PATCH` | `client.get(endpoint)`<br>`client.patch(endpoint, json=...)` | Get SWG Global Attributes |
| **`ClientConfiguration.CLIENT_GSLBPOPS`**<br><br>/api/v2/clientconfiguration/client/gslbpops | `GET` | `client.get(endpoint)` | Get GSLB Elite POPs |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="datalineage"></a>`DataLineage`

Import: `from netskope_api.endpoints import DataLineage`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`DataLineage.ADMIN_STANCE`**<br><br>/api/v2/datalineage/admin/stance | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | Get the current soft-lineage stance for the tenant |
| **`DataLineage.GETFILE`**<br><br>/api/v2/datalineage/getfile | `POST` | `client.post(endpoint, json=...)` | Perform new search on object snapshots based on conditions. |
| **`DataLineage.GRAPH`**<br><br>/api/v2/datalineage/graph | `GET` | `client.get(endpoint)` | Traverse the DB to retrieve and return the lineage graph of the single focus file. |
| **`DataLineage.GRAPH_RESULT`**<br><br>/api/v2/datalineage/graph/result | `GET` | `client.get(endpoint)` | Fetch parts or all omitted results from previous calls to get lineage graph |
| **`DataLineage.ORIGIN`**<br><br>/api/v2/datalineage/origin | `GET` | `client.get(endpoint)` | Traverse the lineage graph to retrieve and return the origins of the given file |
| **`DataLineage.SEARCH_BY_KEY_RESULT`**<br><br>/api/v2/datalineage/search/{key}/result | `GET` | `client.get(endpoint, id=...)` | Get search result by key. Pagination is supported via query strings. |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="deepfakedetection"></a>`DeepfakeDetection`

Import: `from netskope_api.endpoints import DeepfakeDetection`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`DeepfakeDetection.LARGEPREDICTIONS`**<br><br>/api/v2/deepfakedetection/largepredictions | `POST` | `client.post(endpoint, json=...)` | Create Deepfake Detection (Large File) |
| **`DeepfakeDetection.PREDICTIONS`**<br><br>/api/v2/deepfakedetection/predictions | `POST` | `client.post(endpoint, json=...)` | Create Deepfake Detection |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="dem"></a>`Dem`

Import: `from netskope_api.endpoints import Dem`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Dem.ALERT_RECEIVER_TEMPLATES`**<br><br>/api/v2/dem/alert/receiver/templates | `GET` | `client.get(endpoint)` | Get message templates for notification receivers |
| **`Dem.ALERT_RECEIVERS`**<br><br>/api/v2/dem/alert/receivers | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Finds notification receivers/channels by query parameters |
| **`Dem.ALERT_RECEIVERS_GETSTATUS`**<br><br>/api/v2/dem/alert/receivers/getstatus | `POST` | `client.post(endpoint, json=...)` | Get the status of a notification receiver/channel |
| **`Dem.ALERT_RECEIVERS_BY_ID`**<br><br>/api/v2/dem/alert/receivers/{id} | `GET`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Find notification receiver/channel by ID |
| **`Dem.ALERT_RULES`**<br><br>/api/v2/dem/alert/rules | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Finds alert rules by query parameters |
| **`Dem.ALERT_RULES_ENTITIES`**<br><br>/api/v2/dem/alert/rules/entities | `GET` | `client.get(endpoint)` | Finds the scope entities for the specified alert type |
| **`Dem.ALERT_RULES_BY_ID`**<br><br>/api/v2/dem/alert/rules/{id} | `GET`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Find alert rule by ID |
| **`Dem.ALERTS_GETALERTS`**<br><br>/api/v2/dem/alerts/getalerts | `POST` | `client.post(endpoint, json=...)` | Finds alerts by query parameters |
| **`Dem.ALERTS_BY_ID`**<br><br>/api/v2/dem/alerts/{id} | `GET` | `client.get(endpoint, id=...)` | Find alert record by ID |
| **`Dem.ALERTS_BY_ID_ENTITIES`**<br><br>/api/v2/dem/alerts/{id}/entities | `GET` | `client.get(endpoint, id=...)` | Find details of entities impacted by the alert |
| **`Dem.ALERTS_BY_ID_GEOLOCATIONS`**<br><br>/api/v2/dem/alerts/{id}/geolocations | `GET` | `client.get(endpoint, id=...)` | Find geo locations impacted by the alert |
| **`Dem.APPPROBES`**<br><br>/api/v2/dem/appprobes | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get all app probes |
| **`Dem.APPPROBES_BY_ID`**<br><br>/api/v2/dem/appprobes/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get one app probe |
| **`Dem.APPPROBES_BY_ID_MOVE`**<br><br>/api/v2/dem/appprobes/{id}/move | `PATCH` | `client.patch(endpoint, id=..., json=...)` | Move App probe priority |
| **`Dem.APPPROBES_BY_ID_STATUS`**<br><br>/api/v2/dem/appprobes/{id}/status | `PATCH` | `client.patch(endpoint, id=..., json=...)` | Edit an app probe status |
| **`Dem.APPS`**<br><br>/api/v2/dem/apps | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get all apps |
| **`Dem.APPS_BY_ID`**<br><br>/api/v2/dem/apps/{id} | `PUT`<br>`DELETE` | `client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Edit an existing app profile |
| **`Dem.CONFIG_APPLICATIONS`**<br><br>/api/v2/dem/config/applications | `GET` | `client.get(endpoint)` | List of applications for DEM. |
| **`Dem.CONFIG_APPLICATIONS_BY_ID`**<br><br>/api/v2/dem/config/applications/{id} | `GET` | `client.get(endpoint, id=...)` | Get a single application for DEM. |
| **`Dem.CONFIG_GATEWAYS`**<br><br>/api/v2/dem/config/gateways | `GET` | `client.get(endpoint)` | List the gateways for DEM. |
| **`Dem.CONFIG_GATEWAYS_BY_ID`**<br><br>/api/v2/dem/config/gateways/{id} | `GET` | `client.get(endpoint, id=...)` | Get a single gateway for DEM. |
| **`Dem.CONFIG_SITES`**<br><br>/api/v2/dem/config/sites | `GET` | `client.get(endpoint)` | List of sites for DEM. |
| **`Dem.CONFIG_SITES_BY_ID`**<br><br>/api/v2/dem/config/sites/{id} | `GET` | `client.get(endpoint, id=...)` | Get a single site for DEM. |
| **`Dem.GLOBALSETTINGS`**<br><br>/api/v2/dem/globalsettings | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | Get DEM global setting |
| **`Dem.GLOBALSETTINGS_MONITOREDAPPS`**<br><br>/api/v2/dem/globalsettings/monitoredapps | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | Get DEM monitored applications and NPA hosts setting |
| **`Dem.MONITOREDAPPS`**<br><br>/api/v2/dem/monitoredapps | `GET` | `client.get(endpoint)` | Get all supported monitored apps |
| **`Dem.NETWORKPROBES`**<br><br>/api/v2/dem/networkprobes | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get multiple network probes |
| **`Dem.NETWORKPROBES_DEFAULT`**<br><br>/api/v2/dem/networkprobes/default | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | Get default network probe |
| **`Dem.NETWORKPROBES_BY_ID`**<br><br>/api/v2/dem/networkprobes/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get one network probe |
| **`Dem.NETWORKPROBES_BY_ID_MOVE`**<br><br>/api/v2/dem/networkprobes/{id}/move | `PATCH` | `client.patch(endpoint, id=..., json=...)` | Move network probe priority |
| **`Dem.NETWORKPROBES_BY_ID_STATUS`**<br><br>/api/v2/dem/networkprobes/{id}/status | `PATCH` | `client.patch(endpoint, id=..., json=...)` | Edit a network probe status |
| **`Dem.OPERATINGSYSTEMS`**<br><br>/api/v2/dem/operatingsystems | `GET` | `client.get(endpoint)` | Get all supported operating systems |
| **`Dem.QUERY_DEFINITIONS`**<br><br>/api/v2/dem/query/definitions | `GET` | `client.get(endpoint)` | Get the description of all available fields. |
| **`Dem.QUERY_GETDATASET`**<br><br>/api/v2/dem/query/getdataset | `POST` | `client.post(endpoint, json=...)` | Query RUM, Traceroute and HTTP Measures. |
| **`Dem.QUERY_GETENTITIES`**<br><br>/api/v2/dem/query/getentities | `POST` | `client.post(endpoint, json=...)` | Query Users |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="deviceclassification"></a>`DeviceClassification`

Import: `from netskope_api.endpoints import DeviceClassification`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`DeviceClassification.CLIENT_ONPREMDETECTION`**<br><br>/api/v2/deviceclassification/client/onpremdetection | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get on-prem detection labels |
| **`DeviceClassification.CLIENT_ONPREMDETECTION_BY_ID`**<br><br>/api/v2/deviceclassification/client/onpremdetection/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a on-prem detection label by ID |
| **`DeviceClassification.ONPREMDETECTION_STEERING`**<br><br>/api/v2/deviceclassification/onpremdetection/steering | `GET` | `client.get(endpoint)` | Get all steering config to on-prem detection labels mappings |
| **`DeviceClassification.ONPREMDETECTION_STEERING_BY_ID`**<br><br>/api/v2/deviceclassification/onpremdetection/steering/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get on-prem detection labels IDs associated with the given steering config |
| **`DeviceClassification.OPTIONS`**<br><br>/api/v2/deviceclassification/options | `GET` | `client.get(endpoint)` | Get predefined options |
| **`DeviceClassification.RULES`**<br><br>/api/v2/deviceclassification/rules | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get rules |
| **`DeviceClassification.RULES_BY_ID`**<br><br>/api/v2/deviceclassification/rules/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a rule |
| **`DeviceClassification.STEERING_ONPREMDETECTION_BY_ID`**<br><br>/api/v2/deviceclassification/steering/onpremdetection/{id} | `GET` | `client.get(endpoint, id=...)` | Get steering config IDs associated with the given on-prem detection label |
| **`DeviceClassification.TAGS`**<br><br>/api/v2/deviceclassification/tags | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get labels |
| **`DeviceClassification.TAGS_BY_ID`**<br><br>/api/v2/deviceclassification/tags/{id} | `GET`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a label |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="devices"></a>`Devices`

Import: `from netskope_api.endpoints import Devices`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Devices.DEVICE_TAGS`**<br><br>/api/v2/devices/device/tags | `POST` | `client.post(endpoint, json=...)` | Create a new tag |
| **`Devices.DEVICE_TAGS_BULKADD`**<br><br>/api/v2/devices/device/tags/bulkadd | `POST` | `client.post(endpoint, json=...)` | Bulk add tags to devices and/or device classifications |
| **`Devices.DEVICE_TAGS_BULKREMOVE`**<br><br>/api/v2/devices/device/tags/bulkremove | `POST` | `client.post(endpoint, json=...)` | Bulk remove tags from devices and/or device classifications |
| **`Devices.DEVICE_TAGS_BULKREPLACE`**<br><br>/api/v2/devices/device/tags/bulkreplace | `POST` | `client.post(endpoint, json=...)` | Bulk replace tags for devices and/or device classifications |
| **`Devices.DEVICE_TAGS_GETTAGS`**<br><br>/api/v2/devices/device/tags/gettags | `POST` | `client.post(endpoint, json=...)` | Query tags with various filters and pagination |
| **`Devices.DEVICE_TAGS_BY_ID`**<br><br>/api/v2/devices/device/tags/{id} | `PATCH`<br>`DELETE` | `client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Update a tag by ID |
| **`Devices.GETCLIENTLOGS`**<br><br>/api/v2/devices/getclientlogs | `POST` | `client.post(endpoint, json=...)` | Download clientlog |
| **`Devices.OTP`**<br><br>/api/v2/devices/otp | `GET` | `client.get(endpoint)` | Get device otp |
| **`Devices.SUPPORT_GETFAILCLOSESTATUS`**<br><br>/api/v2/devices/support/getfailclosestatus | `POST` | `client.post(endpoint, json=...)` | Get fail close setting. Unlimited clients amount for now. |
| **`Devices.SUPPORT_UPDATE`**<br><br>/api/v2/devices/support/update | `POST` | `client.post(endpoint, json=...)` | Update support parameter |
| **`Devices.SUPPORT_UPDATECLIENTSTATUS`**<br><br>/api/v2/devices/support/updateclientstatus | `POST` | `client.post(endpoint, json=...)` | Enable/disable traffic steering. Unlimited clients amount for now. |
| **`Devices.SUPPORT_UPDATEFAILCLOSESTATUS`**<br><br>/api/v2/devices/support/updatefailclosestatus | `POST` | `client.post(endpoint, json=...)` | Enable/disable fail close setting. Unlimited clients amount for now. |
| **`Devices.SUPPORTEDOS`**<br><br>/api/v2/devices/supportedos | `GET` | `client.get(endpoint)` | Get supporting os list |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="discovery"></a>`Discovery`

Import: `from netskope_api.endpoints import Discovery`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Discovery.UPLOADTOKEN`**<br><br>/api/v2/discovery/uploadtoken | `GET` | `client.get(endpoint)` | Get a token |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="drm"></a>`Drm`

Import: `from netskope_api.endpoints import Drm`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Drm.CONFIG_BY_VENDOR_BY_INSTANCE_LABELS`**<br><br>/api/v2/drm/config/{vendor}/{instance}/labels | `PATCH` | `client.patch(endpoint, id=..., json=...)` | Updates the label details in the DRM DB. |
| **`Drm.CONFIG_BY_VENDOR_BY_INSTANCE_LISTLABELS`**<br><br>/api/v2/drm/config/{vendor}/{instance}/listlabels | `GET` | `client.get(endpoint, id=...)` | List labels for the given instance |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="dspm"></a>`Dspm`

Import: `from netskope_api.endpoints import Dspm`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Dspm.ADMINISTRATION_INFRASTRUCTURECONNECTIONS`**<br><br>/api/v2/dspm/administration/infrastructureconnections | `GET` | `client.get(endpoint)` | List Infrastructure Connections |
| **`Dspm.ADMINISTRATION_INFRASTRUCTURECONNECTIONS_PLATFORMS`**<br><br>/api/v2/dspm/administration/infrastructureconnections/platforms | `GET` | `client.get(endpoint)` | List Infrastructure Connection Platforms |
| **`Dspm.ADMINISTRATION_SIDECARPOOLS`**<br><br>/api/v2/dspm/administration/sidecarpools | `GET` | `client.get(endpoint)` | List Sidecar Pools |
| **`Dspm.ADMINISTRATION_SIDECARPOOLS_APPLIANCE_BY_ID`**<br><br>/api/v2/dspm/administration/sidecarpools/appliance/{id} | `DELETE` | `client.delete(endpoint, id=...)` | Delete Sidecar Pool for a DLP Appliance |
| **`Dspm.CLASSIFICATIONMANAGEMENT_COLUMNS`**<br><br>/api/v2/dspm/classificationmanagement/columns | `GET` | `client.get(endpoint)` | List Classification Management Columns |
| **`Dspm.CLASSIFICATIONMANAGEMENT_COLUMNS_BY_ID`**<br><br>/api/v2/dspm/classificationmanagement/columns/{id} | `PUT` | `client.put(endpoint, id=..., json=...)` | Update Classification Management Column |
| **`Dspm.CLASSIFICATIONMANAGEMENT_DATATAGCATEGORIES`**<br><br>/api/v2/dspm/classificationmanagement/datatagcategories | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Data Tag Categories |
| **`Dspm.CLASSIFICATIONMANAGEMENT_DATATAGCATEGORIES_BY_ID`**<br><br>/api/v2/dspm/classificationmanagement/datatagcategories/{id} | `PUT`<br>`DELETE` | `client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Update Data Tag Category |
| **`Dspm.CLASSIFICATIONMANAGEMENT_DATATAGS`**<br><br>/api/v2/dspm/classificationmanagement/datatags | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Data Tags |
| **`Dspm.CLASSIFICATIONMANAGEMENT_DATATAGS_BY_ID`**<br><br>/api/v2/dspm/classificationmanagement/datatags/{id} | `PUT`<br>`DELETE` | `client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Update Data Tag |
| **`Dspm.CLASSIFICATIONMANAGEMENT_FILES`**<br><br>/api/v2/dspm/classificationmanagement/files | `GET` | `client.get(endpoint)` | List Classification Management Files |
| **`Dspm.CLASSIFICATIONMANAGEMENT_SENSITIVEDATATYPECATEGORIES`**<br><br>/api/v2/dspm/classificationmanagement/sensitivedatatypecategories | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Sensitive Data Type Category |
| **`Dspm.CLASSIFICATIONMANAGEMENT_SENSITIVEDATATYPECATEGORIES_BY_ID`**<br><br>/api/v2/dspm/classificationmanagement/sensitivedatatypecategories/{id} | `PUT`<br>`DELETE` | `client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Update Sensitive Data Type Category |
| **`Dspm.CLASSIFICATIONMANAGEMENT_SENSITIVEDATATYPES`**<br><br>/api/v2/dspm/classificationmanagement/sensitivedatatypes | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Sensitive Data Types |
| **`Dspm.CLASSIFICATIONMANAGEMENT_SENSITIVEDATATYPES_SENSITIVITYLEVELS`**<br><br>/api/v2/dspm/classificationmanagement/sensitivedatatypes/sensitivitylevels | `GET` | `client.get(endpoint)` | List Sensitivity Levels |
| **`Dspm.CLASSIFICATIONMANAGEMENT_SENSITIVEDATATYPES_BY_ID`**<br><br>/api/v2/dspm/classificationmanagement/sensitivedatatypes/{id} | `PUT`<br>`DELETE` | `client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Update Sensitive Data Type |
| **`Dspm.DATASTORES_ARCHIVED`**<br><br>/api/v2/dspm/datastores/archived | `GET` | `client.get(endpoint)` | List Archived Data Stores |
| **`Dspm.DATASTORES_CONNECTED`**<br><br>/api/v2/dspm/datastores/connected | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Connected Data Stores |
| **`Dspm.DATASTORES_CONNECTED_ABORTSCAN`**<br><br>/api/v2/dspm/datastores/connected/abortscan | `POST` | `client.post(endpoint, json=...)` | Abort Data Store Scan |
| **`Dspm.DATASTORES_CONNECTED_CHECKPERMISSIONS`**<br><br>/api/v2/dspm/datastores/connected/checkpermissions | `POST` | `client.post(endpoint, json=...)` | Submit Data Store Permissions Job |
| **`Dspm.DATASTORES_CONNECTED_CHECKPERMISSIONS_BY_ID`**<br><br>/api/v2/dspm/datastores/connected/checkpermissions/{id} | `GET` | `client.get(endpoint, id=...)` | Check Status of Data Store Permissions Job |
| **`Dspm.DATASTORES_CONNECTED_DATABASES`**<br><br>/api/v2/dspm/datastores/connected/databases | `GET` | `client.get(endpoint)` | List Data Store Databases |
| **`Dspm.DATASTORES_CONNECTED_DISCONNECT`**<br><br>/api/v2/dspm/datastores/connected/disconnect | `POST` | `client.post(endpoint, json=...)` | Disconnect Connected Data Store |
| **`Dspm.DATASTORES_CONNECTED_GETSCHEMAS`**<br><br>/api/v2/dspm/datastores/connected/getschemas | `POST` | `client.post(endpoint, json=...)` | Retrieve Databases And Schemas |
| **`Dspm.DATASTORES_CONNECTED_LDAPCONFIGS`**<br><br>/api/v2/dspm/datastores/connected/ldapconfigs | `GET` | `client.get(endpoint)` | List distinct LDAP configurations for connected data stores |
| **`Dspm.DATASTORES_CONNECTED_PRIVILEGERISKS`**<br><br>/api/v2/dspm/datastores/connected/privilegerisks | `GET` | `client.get(endpoint)` | Get data stores list with privilege risks. |
| **`Dspm.DATASTORES_CONNECTED_SCHEMAS`**<br><br>/api/v2/dspm/datastores/connected/schemas | `GET` | `client.get(endpoint)` | List Data Store Schemas |
| **`Dspm.DATASTORES_CONNECTED_STARTSCAN`**<br><br>/api/v2/dspm/datastores/connected/startscan | `POST` | `client.post(endpoint, json=...)` | Start Data Store Scan |
| **`Dspm.DATASTORES_CONNECTED_TABLES`**<br><br>/api/v2/dspm/datastores/connected/tables | `GET` | `client.get(endpoint)` | List Data Store Tables |
| **`Dspm.DATASTORES_CONNECTED_BY_DATASTOREID_USERS`**<br><br>/api/v2/dspm/datastores/connected/{dataStoreId}/users | `GET` | `client.get(endpoint, id=...)` | List datastore users and access information. |
| **`Dspm.DATASTORES_CONNECTED_BY_ID`**<br><br>/api/v2/dspm/datastores/connected/{id} | `PUT` | `client.put(endpoint, id=..., json=...)` | Update Connected Data Store |
| **`Dspm.DATASTORES_DISCOVERED`**<br><br>/api/v2/dspm/datastores/discovered | `GET` | `client.get(endpoint)` | List Discovered Data Stores |
| **`Dspm.DATASTORES_SERVICES`**<br><br>/api/v2/dspm/datastores/services | `GET` | `client.get(endpoint)` | List Data Store Services |
| **`Dspm.DEIDENTIFICATION_COLUMNS_BY_ID_SAMPLE`**<br><br>/api/v2/dspm/deidentification/columns/{id}/sample | `GET` | `client.get(endpoint, id=...)` | Get De-identification Sample Data |
| **`Dspm.DEIDENTIFICATION_COLUMNS_BY_ID_VIOLATIONSQUERY`**<br><br>/api/v2/dspm/deidentification/columns/{id}/violationsquery | `GET` | `client.get(endpoint, id=...)` | Get De-identification Violations Query |
| **`Dspm.DEIDENTIFICATION_EXPRESSIONS`**<br><br>/api/v2/dspm/deidentification/expressions | `GET` | `client.get(endpoint)` | List De-identification Expression Catalog |
| **`Dspm.DEIDENTIFICATION_LOOKUPS`**<br><br>/api/v2/dspm/deidentification/lookups | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List De-identification Lookups |
| **`Dspm.DEIDENTIFICATION_LOOKUPS_BY_ID`**<br><br>/api/v2/dspm/deidentification/lookups/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get De-identification Lookup by ID |
| **`Dspm.DEIDENTIFICATION_RULES`**<br><br>/api/v2/dspm/deidentification/rules | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List De-identification Rules |
| **`Dspm.DEIDENTIFICATION_RULES_BY_ID`**<br><br>/api/v2/dspm/deidentification/rules/{id} | `PUT`<br>`DELETE` | `client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Update De-identification Rule |
| **`Dspm.DEIDENTIFICATION_SIMULATE`**<br><br>/api/v2/dspm/deidentification/simulate | `POST` | `client.post(endpoint, json=...)` | Preview De-identification Rule |
| **`Dspm.FILES_BY_ID_ACCESSPATHS`**<br><br>/api/v2/dspm/files/{id}/accesspaths | `GET` | `client.get(endpoint, id=...)` | Get file access paths for a given file and identity. |
| **`Dspm.FILES_BY_ID_SUMMARY`**<br><br>/api/v2/dspm/files/{id}/summary | `GET` | `client.get(endpoint, id=...)` | Get file summary. |
| **`Dspm.INTERNAL_SENSITIVEFILES_INSIGHTS`**<br><br>/api/v2/dspm/internal/sensitivefiles/insights | `GET` | `client.get(endpoint)` | Sensitive files exposed insights |
| **`Dspm.INTERNAL_WIDGETS_SENSITIVEDATA_EXPOSED`**<br><br>/api/v2/dspm/internal/widgets/sensitivedata/exposed | `GET` | `client.get(endpoint)` | Top sensitive data exposed by DLP profile |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="enrollment"></a>`Enrollment`

Import: `from netskope_api.endpoints import Enrollment`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Enrollment.SECURE_CONFIG`**<br><br>/api/v2/enrollment/secure-config | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | Get secure config status |
| **`Enrollment.SECURE_ENROLLMENT`**<br><br>/api/v2/enrollment/secure-enrollment | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | Get secure enrollment status |
| **`Enrollment.TENANTNOTIFICATIONS`**<br><br>/api/v2/enrollment/tenantnotifications | `GET`<br>`POST`<br>`PUT`<br>`DELETE` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)`<br>`client.put(endpoint, json=...)`<br>`client.delete(endpoint)` | Get secure enrollment expiring token notification settings |
| **`Enrollment.TOKENSET`**<br><br>/api/v2/enrollment/tokenset | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Fetch token set |
| **`Enrollment.TOKENSET_BY_ID`**<br><br>/api/v2/enrollment/tokenset/{id} | `PATCH`<br>`DELETE` | `client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Update token |
| **`Enrollment.TOKENSET_BY_ID_BY_TYPE`**<br><br>/api/v2/enrollment/tokenset/{id}/{type} | `DELETE` | `client.delete(endpoint, id=...)` | Delete token type |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="epdlp"></a>`Epdlp`

Import: `from netskope_api.endpoints import Epdlp`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Epdlp.CONSTRAINTS`**<br><br>/api/v2/epdlp/constraints | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get Constraint Profiles |
| **`Epdlp.CONSTRAINTS_DEPLOY`**<br><br>/api/v2/epdlp/constraints/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy Constraints Profiles |
| **`Epdlp.CONSTRAINTS_BY_PROFILE_ID`**<br><br>/api/v2/epdlp/constraints/{profile_id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a Constraint Profile |
| **`Epdlp.CONSTRAINTS_BY_PROFILE_ID_REVERT`**<br><br>/api/v2/epdlp/constraints/{profile_id}/revert | `POST` | `client.post(endpoint, id=..., json=...)` | Revert a Constraint Profile. |
| **`Epdlp.DATALINEAGE_EXCLUSIONS`**<br><br>/api/v2/epdlp/datalineage/exclusions | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | Get data lineage exclusions |
| **`Epdlp.PING`**<br><br>/api/v2/epdlp/ping | `GET` | `client.get(endpoint)` | Get ms-epdlp health status |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="events"></a>`Events`

Import: `from netskope_api.endpoints import Events`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Events.DATA_ALERT`**<br><br>/api/v2/events/data/alert | `GET` | `client.get(endpoint)` | Get alerts generated by Netskope |
| **`Events.DATA_APPLICATION`**<br><br>/api/v2/events/data/application | `GET` | `client.get(endpoint)` | Get application events generated by Netskope |
| **`Events.DATA_AUDIT`**<br><br>/api/v2/events/data/audit | `GET` | `client.get(endpoint)` | Get audit events generated by Netskope |
| **`Events.DATA_INFRASTRUCTURE`**<br><br>/api/v2/events/data/infrastructure | `GET` | `client.get(endpoint)` | Get infrastructure events generated by Netskope |
| **`Events.DATA_NETWORK`**<br><br>/api/v2/events/data/network | `GET` | `client.get(endpoint)` | Get network events generated by Netskope |
| **`Events.DATA_PAGE`**<br><br>/api/v2/events/data/page | `GET` | `client.get(endpoint)` | Get page events generated by Netskope |
| **`Events.DATAEXPORT_ALERTS_COMPROMISEDCREDENTIAL`**<br><br>/api/v2/events/dataexport/alerts/compromisedcredential | `GET` | `client.get(endpoint)` | Export alerts generated by Netskope of type Compromised Credential |
| **`Events.DATAEXPORT_ALERTS_CONTENT`**<br><br>/api/v2/events/dataexport/alerts/content | `GET` | `client.get(endpoint)` | Export alerts generated by Netskope of type content |
| **`Events.DATAEXPORT_ALERTS_CTEP`**<br><br>/api/v2/events/dataexport/alerts/ctep | `GET` | `client.get(endpoint)` | Export alerts generated by Netskope of type ctep/ips/c2 |
| **`Events.DATAEXPORT_ALERTS_DEVICE`**<br><br>/api/v2/events/dataexport/alerts/device | `GET` | `client.get(endpoint)` | Export alerts generated by Netskope of type device |
| **`Events.DATAEXPORT_ALERTS_DLP`**<br><br>/api/v2/events/dataexport/alerts/dlp | `GET` | `client.get(endpoint)` | Export alerts generated by Netskope of type DLP |
| **`Events.DATAEXPORT_ALERTS_MALSITE`**<br><br>/api/v2/events/dataexport/alerts/malsite | `GET` | `client.get(endpoint)` | Export alerts generated by Netskope of type malsite |
| **`Events.DATAEXPORT_ALERTS_MALWARE`**<br><br>/api/v2/events/dataexport/alerts/malware | `GET` | `client.get(endpoint)` | Export alerts generated by Netskope of type malware |
| **`Events.DATAEXPORT_ALERTS_POLICY`**<br><br>/api/v2/events/dataexport/alerts/policy | `GET` | `client.get(endpoint)` | Export alerts generated by Netskope of type policy |
| **`Events.DATAEXPORT_ALERTS_QUARANTINE`**<br><br>/api/v2/events/dataexport/alerts/quarantine | `GET` | `client.get(endpoint)` | Export alerts generated by Netskope of type quarantine |
| **`Events.DATAEXPORT_ALERTS_REMEDIATION`**<br><br>/api/v2/events/dataexport/alerts/remediation | `GET` | `client.get(endpoint)` | Export alerts generated by Netskope of type remediation |
| **`Events.DATAEXPORT_ALERTS_SECURITYASSESSMENT`**<br><br>/api/v2/events/dataexport/alerts/securityassessment | `GET` | `client.get(endpoint)` | Export alerts generated by Netskope of type Security Assessment |
| **`Events.DATAEXPORT_ALERTS_UBA`**<br><br>/api/v2/events/dataexport/alerts/uba | `GET` | `client.get(endpoint)` | Export alerts generated by Netskope of type UBA |
| **`Events.DATAEXPORT_ALERTS_WATCHLIST`**<br><br>/api/v2/events/dataexport/alerts/watchlist | `GET` | `client.get(endpoint)` | Export alerts generated by Netskope of type watchlist |
| **`Events.DATAEXPORT_EVENTS_ALERT`**<br><br>/api/v2/events/dataexport/events/alert | `GET` | `client.get(endpoint)` | Export alerts generated by Netskope |
| **`Events.DATAEXPORT_EVENTS_APPLICATION`**<br><br>/api/v2/events/dataexport/events/application | `GET` | `client.get(endpoint)` | Export application events generated by Netskope |
| **`Events.DATAEXPORT_EVENTS_AUDIT`**<br><br>/api/v2/events/dataexport/events/audit | `GET` | `client.get(endpoint)` | Export audit events generated by Netskope |
| **`Events.DATAEXPORT_EVENTS_CONNECTION`**<br><br>/api/v2/events/dataexport/events/connection | `GET` | `client.get(endpoint)` | Export connection events generated by Netskope |
| **`Events.DATAEXPORT_EVENTS_ENDPOINT`**<br><br>/api/v2/events/dataexport/events/endpoint | `GET` | `client.get(endpoint)` | Export endpoint events generated by Netskope |
| **`Events.DATAEXPORT_EVENTS_INCIDENT`**<br><br>/api/v2/events/dataexport/events/incident | `GET` | `client.get(endpoint)` | Export DLP incidents generated by Netskope |
| **`Events.DATAEXPORT_EVENTS_INFRASTRUCTURE`**<br><br>/api/v2/events/dataexport/events/infrastructure | `GET` | `client.get(endpoint)` | Export infrastructure events generated by Netskope |
| **`Events.DATAEXPORT_EVENTS_NETWORK`**<br><br>/api/v2/events/dataexport/events/network | `GET` | `client.get(endpoint)` | Export network events generated by Netskope |
| **`Events.DATAEXPORT_EVENTS_PAGE`**<br><br>/api/v2/events/dataexport/events/page | `GET` | `client.get(endpoint)` | Export page events generated by Netskope |
| **`Events.DATAEXPORT_ITERATOR_BY_NAME`**<br><br>/api/v2/events/dataexport/iterator/{name} | `GET`<br>`POST`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.post(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get iterator status |
| **`Events.DATAEXPORT_ITERATOR_BY_NAME_EVENTS`**<br><br>/api/v2/events/dataexport/iterator/{name}/events | `GET` | `client.get(endpoint, id=...)` | Export events generated by Netskope |
| **`Events.DATASEARCH_ALERT`**<br><br>/api/v2/events/datasearch/alert | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get alert events. |
| **`Events.DATASEARCH_APPLICATION`**<br><br>/api/v2/events/datasearch/application | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get app events. |
| **`Events.DATASEARCH_CLIENTSTATUS`**<br><br>/api/v2/events/datasearch/clientstatus | `GET` | `client.get(endpoint)` | Get device status information. |
| **`Events.DATASEARCH_CLIENTSTATUSEVENT`**<br><br>/api/v2/events/datasearch/clientstatusevent | `GET` | `client.get(endpoint)` | Get client status (device status) information collected by Netskope |
| **`Events.DATASEARCH_DELETE_CLIENTSTATUS`**<br><br>/api/v2/events/datasearch/delete/clientstatus | `POST` | `client.post(endpoint, json=...)` | Delete client status entries |
| **`Events.DATASEARCH_EPDLP`**<br><br>/api/v2/events/datasearch/epdlp | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get epdlp events generated and collected by Clickhouse |
| **`Events.DATASEARCH_INCIDENT`**<br><br>/api/v2/events/datasearch/incident | `GET` | `client.get(endpoint)` | Get incident events. |
| **`Events.DATASEARCH_NETWORK`**<br><br>/api/v2/events/datasearch/network | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get network events. |
| **`Events.DATASEARCH_PAGE`**<br><br>/api/v2/events/datasearch/page | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get page events. |
| **`Events.LOGSTREAMING_LIST`**<br><br>/api/v2/events/logstreaming/list | `GET` | `client.get(endpoint)` | Gets the list of all streams and their details for the tenant. |
| **`Events.LOGSTREAMING_STREAM`**<br><br>/api/v2/events/logstreaming/stream | `POST` | `client.post(endpoint, json=...)` | Creates a new stream and adds the given object store and its access credential to the tenant stream. |
| **`Events.LOGSTREAMING_STREAM_BY_STREAMID`**<br><br>/api/v2/events/logstreaming/stream/{streamId} | `PUT`<br>`DELETE` | `client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Update the object store credential associated with a tenant stream. |
| **`Events.METRICS_TRANSACTIONEVENTS`**<br><br>/api/v2/events/metrics/transactionevents | `GET` | `client.get(endpoint)` | Get metrics for transaction events stored in PubSubLite |
| **`Events.TOKEN_TRANSACTION_EVENTS`**<br><br>/api/v2/events/token/transaction_events | `GET` | `client.get(endpoint)` | Retrieve subscription key and path for Netskope transaction events |
| **`Events.TSS_MALWARE_CHECKPOINT_SUMMARY`**<br><br>/api/v2/events/tss/malware/checkpoint/summary | `GET` | `client.get(endpoint)` | Get Check Point detection summary for a given file. |
| **`Events.TSS_MALWARE_ENGINES`**<br><br>/api/v2/events/tss/malware/engines | `GET` | `client.get(endpoint)` | Get malware engine detection flags for a file. |
| **`Events.TSS_MALWARE_HEURISTICS_DETAIL`**<br><br>/api/v2/events/tss/malware/heuristics/detail | `GET` | `client.get(endpoint)` | Get heuristics engine details for a given file. |
| **`Events.TSS_MALWARE_SANDBOX_COUNT`**<br><br>/api/v2/events/tss/malware/sandbox/count | `GET` | `client.get(endpoint)` | Return tss deepscan hit counts |
| **`Events.TSS_MALWARE_SANDBOX_DETAIL`**<br><br>/api/v2/events/tss/malware/sandbox/detail | `GET` | `client.get(endpoint)` | Get sandbox engine details for a given file. |
| **`Events.TSS_MALWARE_SKYATP_SUMMARY`**<br><br>/api/v2/events/tss/malware/skyatp/summary | `GET` | `client.get(endpoint)` | Get SkyATP detection summary for a given file. |
| **`Events.TSS_MALWARE_WILDFIRE_SUMMARY`**<br><br>/api/v2/events/tss/malware/wildfire/summary | `GET` | `client.get(endpoint)` | Get WildFire engine detection summary for a given file. |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="forwardproxy"></a>`ForwardProxy`

Import: `from netskope_api.endpoints import ForwardProxy`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`ForwardProxy.AUTH_GLOBALSETTINGS`**<br><br>/api/v2/forwardproxy/auth/globalsettings | `GET`<br>`PATCH` | `client.get(endpoint)`<br>`client.patch(endpoint, json=...)` | Get Forward Proxy Global settings |
| **`ForwardProxy.IDPACCOUNTS`**<br><br>/api/v2/forwardproxy/idpaccounts | `GET` | `client.get(endpoint)` | Get Forward proxy SAML and OIDC IDP accounts configured. By default number of IDP accounts retrieved will be limited to 10 |
| **`ForwardProxy.IDPACCOUNTS_REORDER`**<br><br>/api/v2/forwardproxy/idpaccounts/reorder | `POST` | `client.post(endpoint, json=...)` | Reorder IDP Accounts |
| **`ForwardProxy.OIDC_IDPACCOUNTS`**<br><br>/api/v2/forwardproxy/oidc/idpaccounts | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get Forward proxy OIDC IDP accounts configured. By default number of IDP accounts retrieved will be limited to 10 |
| **`ForwardProxy.OIDC_IDPACCOUNTS_BY_ID`**<br><br>/api/v2/forwardproxy/oidc/idpaccounts/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get Forward proxy OIDC IDP account by IDP id |
| **`ForwardProxy.SAML_IDPACCOUNTS`**<br><br>/api/v2/forwardproxy/saml/idpaccounts | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | get_saml_idp_accounts |
| **`ForwardProxy.SAML_IDPACCOUNTS_BY_ID`**<br><br>/api/v2/forwardproxy/saml/idpaccounts/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | get_saml_idp_account_by_id |
| **`ForwardProxy.SAML_IDPACCOUNTS_BY_ID_DOWNLOADMETADATA`**<br><br>/api/v2/forwardproxy/saml/idpaccounts/{id}/downloadmetadata | `GET` | `client.get(endpoint, id=...)` | Download SAML IDP Account Metadata file |
| **`ForwardProxy.SAML_NETSKOPESETTINGS_DOWNLOADCERTIFICATE`**<br><br>/api/v2/forwardproxy/saml/netskopesettings/downloadcertificate | `GET` | `client.get(endpoint)` | Download SAML Certificate |
| **`ForwardProxy.SAML_SAMLGROUPS`**<br><br>/api/v2/forwardproxy/saml/samlgroups | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | get_saml_group |
| **`ForwardProxy.SAML_SAMLGROUPS_BY_ID`**<br><br>/api/v2/forwardproxy/saml/samlgroups/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | get_saml_group_by_id |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="incidents"></a>`Incidents`

Import: `from netskope_api.endpoints import Incidents`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Incidents.ANOMALIES_GETANOMALIES`**<br><br>/api/v2/incidents/anomalies/getanomalies | `POST` | `client.post(endpoint, json=...)` | Get a list of anomalies |
| **`Incidents.ANOMALIES_BY_ID`**<br><br>/api/v2/incidents/anomalies/{id} | `GET` | `client.get(endpoint, id=...)` | Get the anomaly by anomalyId |
| **`Incidents.ANOMALIES_BY_ID_ALLOW`**<br><br>/api/v2/incidents/anomalies/{id}/allow | `POST` | `client.post(endpoint, id=..., json=...)` | Mark the anomaly as allowed by anomalyId |
| **`Incidents.DLPINCIDENTS_BY_ID_FORENSICS`**<br><br>/api/v2/incidents/dlpincidents/{id}/forensics | `GET` | `client.get(endpoint, id=...)` | Download Forensics |
| **`Incidents.DLPINCIDENTS_BY_ID_NOTES`**<br><br>/api/v2/incidents/dlpincidents/{id}/notes | `GET`<br>`POST` | `client.get(endpoint, id=...)`<br>`client.post(endpoint, id=..., json=...)` | Returns the list of notes for a given incident |
| **`Incidents.DLPINCIDENTS_BY_ID_NOTES_BY_NOTE_ID`**<br><br>/api/v2/incidents/dlpincidents/{id}/notes/{note_id} | `DELETE` | `client.delete(endpoint, id=...)` | Returns the delete note status |
| **`Incidents.DLPINCIDENTS_BY_ID_ORIGINALFILE`**<br><br>/api/v2/incidents/dlpincidents/{id}/originalfile | `GET` | `client.get(endpoint, id=...)` | Download Zipped Original File |
| **`Incidents.DLPINCIDENTS_BY_ID_SUBFILE`**<br><br>/api/v2/incidents/dlpincidents/{id}/subfile | `GET` | `client.get(endpoint, id=...)` | Download Zipped SubFile |
| **`Incidents.MALWAREANALYSIS_PCAP_BY_MD5`**<br><br>/api/v2/incidents/malwareanalysis/pcap/{md5} | `GET` | `client.get(endpoint, id=...)` | Get pcap file by md5 |
| **`Incidents.MALWAREANALYSIS_REPORTS_BY_MD5`**<br><br>/api/v2/incidents/malwareanalysis/reports/{md5} | `GET` | `client.get(endpoint, id=...)` | Get malware report by md5 |
| **`Incidents.MALWAREANALYSIS_SCREENSHOTS_BY_MD5`**<br><br>/api/v2/incidents/malwareanalysis/screenshots/{md5} | `GET` | `client.get(endpoint, id=...)` | Get screenshots by md5 |
| **`Incidents.TSSINCIDENTS_BY_ID_MALWAREFILE`**<br><br>/api/v2/incidents/tssincidents/{id}/malwarefile | `GET` | `client.get(endpoint, id=...)` | Download Password Protected Zipped Malware File |
| **`Incidents.UBA_GETUCI`**<br><br>/api/v2/incidents/uba/getuci | `POST` | `client.post(endpoint, json=...)` | Get a list of users confidence index |
| **`Incidents.UPDATE`**<br><br>/api/v2/incidents/update | `PATCH` | `client.patch(endpoint, json=...)` | Update incident object attributes |
| **`Incidents.USER_UCIIMPACT`**<br><br>/api/v2/incidents/user/uciimpact | `POST` | `client.post(endpoint, json=...)` | Ingest the uci impact |
| **`Incidents.USERS_GETACTIVEUCI`**<br><br>/api/v2/incidents/users/getactiveuci | `POST` | `client.post(endpoint, json=...)` | Search active user within recent two days. Either ratingRank or watchlist should be set in request. |
| **`Incidents.USERS_GETANOMALIES`**<br><br>/api/v2/incidents/users/getanomalies | `POST` | `client.post(endpoint, json=...)` | Get anomalies for the specific users and activity window or timeframe |
| **`Incidents.USERS_SCENARIOS`**<br><br>/api/v2/incidents/users/scenarios | `GET` | `client.get(endpoint)` | Get distinct key scenarios and sub-scenarios for a tenant |
| **`Incidents.USERS_UCI_RESET`**<br><br>/api/v2/incidents/users/uci/reset | `POST` | `client.post(endpoint, json=...)` | Reset users' UCI |
| **`Incidents.WATCHLISTS`**<br><br>/api/v2/incidents/watchlists | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List watchlist for tenant |
| **`Incidents.WATCHLISTS_BY_ID`**<br><br>/api/v2/incidents/watchlists/{id} | `GET`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get watchlist by id |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="infrastructure"></a>`Infrastructure`

Import: `from netskope_api.endpoints import Infrastructure`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Infrastructure.LBROKERS`**<br><br>/api/v2/infrastructure/lbrokers | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get list of local brokers objects |
| **`Infrastructure.LBROKERS_BROKERCONFIG`**<br><br>/api/v2/infrastructure/lbrokers/brokerconfig | `GET`<br>`POST`<br>`PUT` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)`<br>`client.put(endpoint, json=...)` | Get local broker hostname config |
| **`Infrastructure.LBROKERS_BY_ID`**<br><br>/api/v2/infrastructure/lbrokers/{id} | `GET`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a local broker |
| **`Infrastructure.LBROKERS_BY_ID_REGISTRATIONTOKEN`**<br><br>/api/v2/infrastructure/lbrokers/{id}/registrationtoken | `POST` | `client.post(endpoint, id=..., json=...)` | Generate and retrieve a token for local broker registration |
| **`Infrastructure.NPA_NAMEVALIDATION`**<br><br>/api/v2/infrastructure/npa/namevalidation | `GET` | `client.get(endpoint)` | Checks if the name provided is valid/duplicate or not. |
| **`Infrastructure.NPA_RESOURCE_VALIDATION_BY_RESOURCETYPE`**<br><br>/api/v2/infrastructure/npa/resource/validation/{resourcetype} | `POST` | `client.post(endpoint, id=..., json=...)` | Validate the values of multiple fields for specified resource type. |
| **`Infrastructure.NPA_SEARCH_BY_RESOURCETYPE`**<br><br>/api/v2/infrastructure/npa/search/{resourcetype} | `GET` | `client.get(endpoint, id=...)` | Returns a filtered list of specified resources based on the payload query. |
| **`Infrastructure.PUBLISHERS`**<br><br>/api/v2/infrastructure/publishers | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get list of publisher objects |
| **`Infrastructure.PUBLISHERS_ALERTSCONFIGURATION`**<br><br>/api/v2/infrastructure/publishers/alertsconfiguration | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | Get list of publisher alerts |
| **`Infrastructure.PUBLISHERS_BULK`**<br><br>/api/v2/infrastructure/publishers/bulk | `PUT` | `client.put(endpoint, json=...)` | Trigger bulk publisher update action |
| **`Infrastructure.PUBLISHERS_RELEASES`**<br><br>/api/v2/infrastructure/publishers/releases | `GET` | `client.get(endpoint)` | Get list of publisher release objects |
| **`Infrastructure.PUBLISHERS_BY_PUBLISHERID_COLLECTREMOTELOGS`**<br><br>/api/v2/infrastructure/publishers/{publisherId}/collectremotelogs | `POST` | `client.post(endpoint, id=..., json=...)` | Trigger remote log collection for a publisher |
| **`Infrastructure.PUBLISHERS_BY_PUBLISHER_ID`**<br><br>/api/v2/infrastructure/publishers/{publisher_id} | `GET`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a publisher |
| **`Infrastructure.PUBLISHERS_BY_PUBLISHER_ID_APPS`**<br><br>/api/v2/infrastructure/publishers/{publisher_id}/apps | `GET` | `client.get(endpoint, id=...)` | Get all private apps associated to a publisher |
| **`Infrastructure.PUBLISHERS_BY_PUBLISHER_ID_REGISTRATION_TOKEN`**<br><br>/api/v2/infrastructure/publishers/{publisher_id}/registration_token | `POST` | `client.post(endpoint, id=..., json=...)` | Generate and retrieve a token for publisher registration |
| **`Infrastructure.PUBLISHERUPGRADEPROFILES`**<br><br>/api/v2/infrastructure/publisherupgradeprofiles | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get list of publisher upgrade profile objects |
| **`Infrastructure.PUBLISHERUPGRADEPROFILES_BULK`**<br><br>/api/v2/infrastructure/publisherupgradeprofiles/bulk | `PUT` | `client.put(endpoint, json=...)` | Update the profile of multiple publishers |
| **`Infrastructure.PUBLISHERUPGRADEPROFILES_BY_EXTERNAL_ID`**<br><br>/api/v2/infrastructure/publisherupgradeprofiles/{external_id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a publisher upgrade profile |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="integrations"></a>`Integrations`

Import: `from netskope_api.endpoints import Integrations`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Integrations.PURVIEW_INSTANCES`**<br><br>/api/v2/integrations/purview/instances | `GET` | `client.get(endpoint)` | Get all established Microsoft Purview connections. |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="ips"></a>`Ips`

Import: `from netskope_api.endpoints import Ips`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Ips.AIAPISECURITY`**<br><br>/api/v2/ips/aiapisecurity | `POST` | `client.post(endpoint, json=...)` | Get AI API Security Alert page filter options |
| **`Ips.AIAPISECURITYCONFIG`**<br><br>/api/v2/ips/aiapisecurityconfig | `GET`<br>`PATCH` | `client.get(endpoint)`<br>`client.patch(endpoint, json=...)` | Get AI API Security Config |
| **`Ips.ALERTONLYMODE`**<br><br>/api/v2/ips/alertonlymode | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | Get Alert Only mode |
| **`Ips.ALLOWLIST`**<br><br>/api/v2/ips/allowlist | `GET`<br>`PATCH` | `client.get(endpoint)`<br>`client.patch(endpoint, json=...)` | Get IPS Allow List |
| **`Ips.DELETESIGNATUREOVERRIDES`**<br><br>/api/v2/ips/deletesignatureoverrides | `POST` | `client.post(endpoint, json=...)` | Remove Signature Overrides |
| **`Ips.GETSIGNATURELIST`**<br><br>/api/v2/ips/getsignaturelist | `POST` | `client.post(endpoint, json=...)` | Get signature list |
| **`Ips.NOTIFICATIONTEMPLATE`**<br><br>/api/v2/ips/notificationtemplate | `GET`<br>`PATCH` | `client.get(endpoint)`<br>`client.patch(endpoint, json=...)` | Get IPS User Notification Template |
| **`Ips.SIGNATUREOVERRIDES`**<br><br>/api/v2/ips/signatureoverrides | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | Get Signature Overrides |
| **`Ips.SIGNATUREREFERENCELIST`**<br><br>/api/v2/ips/signaturereferencelist | `GET` | `client.get(endpoint)` | Get signature reference list |
| **`Ips.STATUS`**<br><br>/api/v2/ips/status | `GET`<br>`PATCH` | `client.get(endpoint)`<br>`client.patch(endpoint, json=...)` | Get IPS feature status |
| **`Ips.THREATHUNTINGCONFIG`**<br><br>/api/v2/ips/threathuntingconfig | `GET`<br>`PATCH` | `client.get(endpoint)`<br>`client.patch(endpoint, json=...)` | Get Threat Hunting Config |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="marketplace"></a>`Marketplace`

Import: `from netskope_api.endpoints import Marketplace`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Marketplace.AGENT_ENTITLEMENTS_AGENT_ACCESS_AGREEMENTS`**<br><br>/api/v2/marketplace/agent-entitlements/agent-access/agreements | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Agreement status per programme |
| **`Marketplace.AGENT_ENTITLEMENTS_AGENT_ACCESS_GRANTS`**<br><br>/api/v2/marketplace/agent-entitlements/agent-access/grants | `GET` | `client.get(endpoint)` | List this tenant's grants |
| **`Marketplace.AGENT_ENTITLEMENTS_AGENT_ACCESS_GRANTS_BY_ID`**<br><br>/api/v2/marketplace/agent-entitlements/agent-access/grants/{id} | `PATCH` | `client.patch(endpoint, id=..., json=...)` | Deactivate a Lab or Beta grant |
| **`Marketplace.AGENT_ENTITLEMENTS_AGENT_ACCESS_GRANTS_BY_ID_EXTENSION`**<br><br>/api/v2/marketplace/agent-entitlements/agent-access/grants/{id}/extension | `POST` | `client.post(endpoint, id=..., json=...)` | Ask for more time on a running trial |
| **`Marketplace.AGENT_ENTITLEMENTS_AGENT_ACCESS_GRANTS_BY_ID_HISTORY`**<br><br>/api/v2/marketplace/agent-entitlements/agent-access/grants/{id}/history | `GET` | `client.get(endpoint, id=...)` | This tenant's trial history for one agent |
| **`Marketplace.AGENT_ENTITLEMENTS_AGENT_ACCESS_GRANTS_BY_ID_REACTIVATION`**<br><br>/api/v2/marketplace/agent-entitlements/agent-access/grants/{id}/reactivation | `POST` | `client.post(endpoint, id=..., json=...)` | Ask for a deactivated agent back |
| **`Marketplace.AGENT_ENTITLEMENTS_AGENT_ACCESS_REQUESTS`**<br><br>/api/v2/marketplace/agent-entitlements/agent-access/requests | `POST` | `client.post(endpoint, json=...)` | Raise a Beta/Lab access request |
| **`Marketplace.AGENT_ENTITLEMENTS_ALLOCATION`**<br><br>/api/v2/marketplace/agent-entitlements/allocation | `GET` | `client.get(endpoint)` | Get allocation summary |
| **`Marketplace.AGENT_ENTITLEMENTS_CATALOG_AGENTS_BY_SLUG_BY_SLUG`**<br><br>/api/v2/marketplace/agent-entitlements/catalog/agents-by-slug/{slug} | `GET` | `client.get(endpoint, id=...)` | Get an agent by slug |
| **`Marketplace.AGENT_ENTITLEMENTS_CATALOG_AGENTS_LIST`**<br><br>/api/v2/marketplace/agent-entitlements/catalog/agents/list | `POST` | `client.post(endpoint, json=...)` | List agents |
| **`Marketplace.AGENT_ENTITLEMENTS_CATALOG_AGENTS_BY_ID`**<br><br>/api/v2/marketplace/agent-entitlements/catalog/agents/{id} | `GET` | `client.get(endpoint, id=...)` | Get an agent by id |
| **`Marketplace.AGENT_ENTITLEMENTS_CATALOG_CATEGORIES_LIST`**<br><br>/api/v2/marketplace/agent-entitlements/catalog/categories/list | `POST` | `client.post(endpoint, json=...)` | List categories |
| **`Marketplace.AGENT_ENTITLEMENTS_CATALOG_CATEGORIES_BY_ID`**<br><br>/api/v2/marketplace/agent-entitlements/catalog/categories/{id} | `GET` | `client.get(endpoint, id=...)` | Get a category |
| **`Marketplace.AGENT_ENTITLEMENTS_CUSTOMER_LEVELS`**<br><br>/api/v2/marketplace/agent-entitlements/customer-levels | `GET` | `client.get(endpoint)` | Allocation/freemium entitlement flags for every levelled agent for the caller's account |
| **`Marketplace.AGENT_ENTITLEMENTS_EMPLOYEE_COUNTS`**<br><br>/api/v2/marketplace/agent-entitlements/employee-counts | `GET` | `client.get(endpoint)` | Get account-wide and per-agent employee counts |
| **`Marketplace.AGENT_ENTITLEMENTS_FEATURE_FLAGS`**<br><br>/api/v2/marketplace/agent-entitlements/feature-flags | `GET` | `client.get(endpoint)` | Resolve feature flags for the calling principal |
| **`Marketplace.AGENT_ENTITLEMENTS_LIMITS`**<br><br>/api/v2/marketplace/agent-entitlements/limits | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List credit limits |
| **`Marketplace.AGENT_ENTITLEMENTS_LIMITS_BATCH`**<br><br>/api/v2/marketplace/agent-entitlements/limits/batch | `POST` | `client.post(endpoint, json=...)` | Batch-upsert credit limits |
| **`Marketplace.AGENT_ENTITLEMENTS_LIMITS_PLANNED`**<br><br>/api/v2/marketplace/agent-entitlements/limits/planned | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | List planned (next-cycle) allocation changes |
| **`Marketplace.AGENT_ENTITLEMENTS_LIMITS_PLANNED_BY_AGENTSLUG`**<br><br>/api/v2/marketplace/agent-entitlements/limits/planned/{agentSlug} | `DELETE` | `client.delete(endpoint, id=...)` | Cancel an agent's planned allocation change |
| **`Marketplace.AGENT_ENTITLEMENTS_SUBSCRIPTION_STATUS`**<br><br>/api/v2/marketplace/agent-entitlements/subscription/status | `GET` | `client.get(endpoint)` | Whether the caller's account is a marketplace subscriber |
| **`Marketplace.AGENT_ENTITLEMENTS_UTILIZATION_AGENTS_LIST`**<br><br>/api/v2/marketplace/agent-entitlements/utilization/agents/list | `POST` | `client.post(endpoint, json=...)` | List utilization for the caller's account |
| **`Marketplace.AGENT_ENTITLEMENTS_UTILIZATION_AGENTS_BY_ID`**<br><br>/api/v2/marketplace/agent-entitlements/utilization/agents/{id} | `GET` | `client.get(endpoint, id=...)` | Rich per-agent utilization detail drill-in |
| **`Marketplace.AGENT_ENTITLEMENTS_UTILIZATION_AGENTS_BY_ID_DAILY`**<br><br>/api/v2/marketplace/agent-entitlements/utilization/agents/{id}/daily | `GET` | `client.get(endpoint, id=...)` | Per-day usage breakdown (Days-Above-Average expand) |
| **`Marketplace.AGENT_ENTITLEMENTS_UTILIZATION_AGENTS_BY_ID_PEAK_DAY`**<br><br>/api/v2/marketplace/agent-entitlements/utilization/agents/{id}/peak-day | `GET` | `client.get(endpoint, id=...)` | Peak-day observational detail (per-meter vs monthly average) |
| **`Marketplace.AGENT_ENTITLEMENTS_UTILIZATION_BETA_LAB_AGENTS_LIST`**<br><br>/api/v2/marketplace/agent-entitlements/utilization/beta-lab/agents/list | `POST` | `client.post(endpoint, json=...)` | List Lab & Beta usage rows |
| **`Marketplace.AGENT_ENTITLEMENTS_UTILIZATION_BETA_LAB_AGENTS_BY_SLUG`**<br><br>/api/v2/marketplace/agent-entitlements/utilization/beta-lab/agents/{slug} | `GET` | `client.get(endpoint, id=...)` | One agent's Lab & Beta usage detail |
| **`Marketplace.AGENT_ENTITLEMENTS_UTILIZATION_BETA_LAB_AGENTS_BY_SLUG_DAILY`**<br><br>/api/v2/marketplace/agent-entitlements/utilization/beta-lab/agents/{slug}/daily | `GET` | `client.get(endpoint, id=...)` | Per-day readings for one trial |
| **`Marketplace.AGENT_ENTITLEMENTS_UTILIZATION_BETA_LAB_AGENTS_BY_SLUG_PEAK_DAY`**<br><br>/api/v2/marketplace/agent-entitlements/utilization/beta-lab/agents/{slug}/peak-day | `GET` | `client.get(endpoint, id=...)` | What every meter did on the trial's busiest day |
| **`Marketplace.AGENT_ENTITLEMENTS_UTILIZATION_BETA_LAB_SUMMARY`**<br><br>/api/v2/marketplace/agent-entitlements/utilization/beta-lab/summary | `GET` | `client.get(endpoint)` | Lab & Beta summary cards |
| **`Marketplace.AGENT_ENTITLEMENTS_UTILIZATION_SUMMARY`**<br><br>/api/v2/marketplace/agent-entitlements/utilization/summary | `GET` | `client.get(endpoint)` | Portfolio utilization summary (list + header tiles) |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="nsbrowser"></a>`NsBrowser`

Import: `from netskope_api.endpoints import NsBrowser`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`NsBrowser.AIPROVIDERS`**<br><br>/api/v2/nsbrowser/aiproviders | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List AI providers ordered by id. |
| **`NsBrowser.AIPROVIDERS_MODELS`**<br><br>/api/v2/nsbrowser/aiproviders/models | `GET` | `client.get(endpoint)` | Lists the AI models accepted by AI provider settings, grouped by compatFamily. Use the returned compatFamily and model values when config... |
| **`NsBrowser.AIPROVIDERS_BY_ID`**<br><br>/api/v2/nsbrowser/aiproviders/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get an AI provider by id. |
| **`NsBrowser.AIPROVIDERS_BY_ID_CONFIGPOLICIES`**<br><br>/api/v2/nsbrowser/aiproviders/{id}/configpolicies | `GET` | `client.get(endpoint, id=...)` | List the configuration policies that reference an AI provider, ordered by policy name (case-insensitive), then policy id. |
| **`NsBrowser.CONFIGPOLICIES`**<br><br>/api/v2/nsbrowser/configpolicies | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get the list of browser configuration policies. |
| **`NsBrowser.CONFIGPOLICIES_BY_ID`**<br><br>/api/v2/nsbrowser/configpolicies/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get browser configuration policy with {id} |
| **`NsBrowser.CONFIGURATIONPOLICIES`**<br><br>/api/v2/nsbrowser/configurationpolicies | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Retrieves all browser configuration policies |
| **`NsBrowser.CONFIGURATIONPOLICIES_SUPPORTED`**<br><br>/api/v2/nsbrowser/configurationpolicies/supported | `GET` | `client.get(endpoint)` | List supported browser policies in a Configuration Policy |
| **`NsBrowser.CONFIGURATIONPOLICIES_BY_ID`**<br><br>/api/v2/nsbrowser/configurationpolicies/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get browser configuration policy with {id} |
| **`NsBrowser.DOWNLOADS`**<br><br>/api/v2/nsbrowser/downloads | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get the list of download authorizations for the Enterprise Browser |
| **`NsBrowser.DOWNLOADS_BY_ID`**<br><br>/api/v2/nsbrowser/downloads/{id} | `GET`<br>`PATCH` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)` | Get the Enterprise Browser download authorization with {id} |
| **`NsBrowser.EMAILTEMPLATES_CUSTOM`**<br><br>/api/v2/nsbrowser/emailtemplates/custom | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | Returns the customized template |
| **`NsBrowser.EMAILTEMPLATES_CUSTOMIZEIMAGE`**<br><br>/api/v2/nsbrowser/emailtemplates/customizeimage | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)`<br>`client.delete(endpoint)` | Get the customized image |
| **`NsBrowser.EMAILTEMPLATES_PREVIEW`**<br><br>/api/v2/nsbrowser/emailtemplates/preview | `GET` | `client.get(endpoint)` | Preview custom email template |
| **`NsBrowser.EMAILTEMPLATES_RESTORE`**<br><br>/api/v2/nsbrowser/emailtemplates/restore | `PUT` | `client.put(endpoint, json=...)` | Restore an email template to the default one |
| **`NsBrowser.EXTENSIONPOLICIES`**<br><br>/api/v2/nsbrowser/extensionpolicies | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Retrieves all browser extension policies |
| **`NsBrowser.EXTENSIONPOLICIES_BY_ID`**<br><br>/api/v2/nsbrowser/extensionpolicies/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get browser extension policy with {id} |
| **`NsBrowser.EXTENSIONS`**<br><br>/api/v2/nsbrowser/extensions | `GET` | `client.get(endpoint)` | Retrieve extension metadata. ids to retrieve have to be passed as URL parameters. The format is string containing different extensions se... |
| **`NsBrowser.EXTENSIONS_POLICIES`**<br><br>/api/v2/nsbrowser/extensions/policies | `GET`<br>`POST`<br>`PUT` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)`<br>`client.put(endpoint, json=...)` | List all extension governance policies for the tenant with state visibility. |
| **`NsBrowser.EXTENSIONS_POLICIES_DEPLOY`**<br><br>/api/v2/nsbrowser/extensions/policies/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy all pending extension governance policy changes for the tenant. Promotes pending to active; deletes policies marked with delete_on... |
| **`NsBrowser.EXTENSIONS_POLICIES_BY_ID`**<br><br>/api/v2/nsbrowser/extensions/policies/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a single extension governance policy by ID with full state details. |
| **`NsBrowser.EXTENSIONS_SELFHOSTED`**<br><br>/api/v2/nsbrowser/extensions/selfhosted | `PUT` | `client.put(endpoint, json=...)` | Add or update a self-hosted extension via update manifest URL. |
| **`NsBrowser.EXTENSIONS_SELFHOSTED_BY_ID_REFRESH`**<br><br>/api/v2/nsbrowser/extensions/selfhosted/{id}/refresh | `POST` | `client.post(endpoint, id=..., json=...)` | Refresh metadata for a self-hosted extension. |
| **`NsBrowser.FALLBACKACTIONS`**<br><br>/api/v2/nsbrowser/fallbackactions | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | Return fallback action configuration for the Enterprise Browser client |
| **`NsBrowser.HOMEPAGES`**<br><br>/api/v2/nsbrowser/homepages | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get the list of all configured home pages |
| **`NsBrowser.HOMEPAGES_BY_ID`**<br><br>/api/v2/nsbrowser/homepages/{id} | `GET`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get specific home page by {id} |
| **`NsBrowser.INVITE`**<br><br>/api/v2/nsbrowser/invite | `POST` | `client.post(endpoint, json=...)` | Invite a list of users, by means of a user list, user groups, or OU (organizational unit). Reponse ok if User exists. |
| **`NsBrowser.INVITEDGROUPS`**<br><br>/api/v2/nsbrowser/invitedgroups | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | ListInvitedGroups returns a list with invited groups/OU for the tenant. |
| **`NsBrowser.INVITEDGROUPS_BY_ID`**<br><br>/api/v2/nsbrowser/invitedgroups/{id} | `PATCH`<br>`DELETE` | `client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | PatchInvitedGroup applies a partial update to an invited group/OU. |
| **`NsBrowser.LICENSES`**<br><br>/api/v2/nsbrowser/licenses | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint)`<br>`client.patch(endpoint, json=...)`<br>`client.delete(endpoint)` | Get the license information of the users |
| **`NsBrowser.LICENSESETTINGS`**<br><br>/api/v2/nsbrowser/licensesettings | `GET` | `client.get(endpoint)` | Get total licenses for the tenant |
| **`NsBrowser.POLICIES`**<br><br>/api/v2/nsbrowser/policies | `GET`<br>`POST`<br>`PUT` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)`<br>`client.put(endpoint, json=...)` | List browser protection policies |
| **`NsBrowser.POLICIES_DEPLOY`**<br><br>/api/v2/nsbrowser/policies/deploy | `POST` | `client.post(endpoint, json=...)` | Copy all pending attributes to the active attributes |
| **`NsBrowser.POLICIES_BY_ID`**<br><br>/api/v2/nsbrowser/policies/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get browser protection policy with {id} |
| **`NsBrowser.PROXYSETTINGS`**<br><br>/api/v2/nsbrowser/proxysettings | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | Return proxy settings for the Enterprise Browser client |
| **`NsBrowser.TENANTVISIBILITY`**<br><br>/api/v2/nsbrowser/tenantvisibility | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | Get whether the calling tenant is visible in email-based tenant discovery (enabled by default) |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="nsiq"></a>`Nsiq`

Import: `from netskope_api.endpoints import Nsiq`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Nsiq.RETROHUNT_IOC_GETINFO`**<br><br>/api/v2/nsiq/retrohunt/ioc/getinfo | `POST` | `client.post(endpoint, json=...)` | Get sample information in batch |
| **`Nsiq.RETROHUNT_IOC_INFO`**<br><br>/api/v2/nsiq/retrohunt/ioc/info | `GET` | `client.get(endpoint)` | Get single sample information |
| **`Nsiq.RETROHUNT_IOC_REPORT`**<br><br>/api/v2/nsiq/retrohunt/ioc/report | `GET` | `client.get(endpoint)` | Get sample report |
| **`Nsiq.URL_RECATEGORIZATIONS`**<br><br>/api/v2/nsiq/url/recategorizations | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List the re-categorization requests |
| **`Nsiq.URL_RECATEGORIZATIONS_REQUESTS`**<br><br>/api/v2/nsiq/url/recategorizations/requests | `GET` | `client.get(endpoint)` | Query re-categorization requests with filters |
| **`Nsiq.URL_RECATEGORIZATIONS_REQUESTS_BY_REQUESTID`**<br><br>/api/v2/nsiq/url/recategorizations/requests/{requestid} | `GET` | `client.get(endpoint, id=...)` | Get a re-categorization request by ID |
| **`Nsiq.URL_RECATEGORIZATIONS_BY_ID`**<br><br>/api/v2/nsiq/url/recategorizations/{id} | `GET` | `client.get(endpoint, id=...)` | Get the re-categorization request details by id |
| **`Nsiq.URL_RECATEGORIZATIONS_BY_ID_URLS_BY_URL_ID`**<br><br>/api/v2/nsiq/url/recategorizations/{id}/urls/{url_id} | `GET` | `client.get(endpoint, id=...)` | Get the status of the url under a re-categorization request by id |
| **`Nsiq.URLLOOKUP`**<br><br>/api/v2/nsiq/urllookup | `POST` | `client.post(endpoint, json=...)` | Bulk query for urls, given list of urls, will return all urls query result. Limit to be 100 urls at most |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="platform"></a>`Platform`

Import: `from netskope_api.endpoints import Platform`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Platform.ADMINACCESSDOMAINS`**<br><br>/api/v2/platform/adminaccessdomains | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | Get a list of admin domains |
| **`Platform.ADMINISTRATION_SCIM_ME`**<br><br>/api/v2/platform/administration/scim/Me | `GET`<br>`PUT`<br>`PATCH` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)`<br>`client.patch(endpoint, json=...)` | Get current authenticated user |
| **`Platform.ADMINISTRATION_SCIM_RESOURCE_TYPES`**<br><br>/api/v2/platform/administration/scim/ResourceTypes | `GET` | `client.get(endpoint)` | SCIM Resource Types |
| **`Platform.ADMINISTRATION_SCIM_RESOURCE_TYPES_BY_ID`**<br><br>/api/v2/platform/administration/scim/ResourceTypes/{id} | `GET` | `client.get(endpoint, id=...)` | SCIM Resource Type |
| **`Platform.ADMINISTRATION_SCIM_SCHEMAS`**<br><br>/api/v2/platform/administration/scim/Schemas | `GET` | `client.get(endpoint)` | SCIM Schema |
| **`Platform.ADMINISTRATION_SCIM_SCHEMAS_BY_ID`**<br><br>/api/v2/platform/administration/scim/Schemas/{id} | `GET` | `client.get(endpoint, id=...)` | SCIM Schema |
| **`Platform.ADMINISTRATION_SCIM_SERVICE_PROVIDER_CONFIG`**<br><br>/api/v2/platform/administration/scim/ServiceProviderConfig | `GET` | `client.get(endpoint)` | SCIM Service Provider Config |
| **`Platform.ADMINISTRATION_SCIM_USERS`**<br><br>/api/v2/platform/administration/scim/Users | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Gets all Admin Users |
| **`Platform.ADMINISTRATION_SCIM_USERS_BY_ID`**<br><br>/api/v2/platform/administration/scim/Users/{id} | `GET`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get User by id |
| **`Platform.ADMINISTRATION_SUPPORTADMIN_SETTINGS`**<br><br>/api/v2/platform/administration/supportadmin/settings | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get Status of Support Admin Settings |
| **`Platform.ADMINISTRATION_USERS_GENERALSETTINGS`**<br><br>/api/v2/platform/administration/users/generalsettings | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get global settings |
| **`Platform.ADMINISTRATION_USERS_BY_USERUUID_MFACONFIGS`**<br><br>/api/v2/platform/administration/users/{useruuid}/mfaconfigs | `GET` | `client.get(endpoint, id=...)` | Get MFA configs for user |
| **`Platform.ADMINISTRATION_USERS_BY_USERUUID_RESETMFA`**<br><br>/api/v2/platform/administration/users/{useruuid}/resetmfa | `POST` | `client.post(endpoint, id=..., json=...)` | Reset MFA of user |
| **`Platform.AUTH_SETTINGS_GLOBAL`**<br><br>/api/v2/platform/auth/settings/global | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | Retrieves Global Authentication Settings |
| **`Platform.CONTRACTS`**<br><br>/api/v2/platform/contracts | `GET` | `client.get(endpoint)` | Get Contracts |
| **`Platform.CUSTOMROLES`**<br><br>/api/v2/platform/customroles | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | [Deprecated] Get all custom roles |
| **`Platform.CUSTOMROLES_BY_ROLE_ID`**<br><br>/api/v2/platform/customroles/{role_id} | `GET`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.delete(endpoint, id=...)` | [Deprecated] Get custom role by id |
| **`Platform.DNSRESOLVER_RESOLVER_IP`**<br><br>/api/v2/platform/dnsresolver/resolver/ip | `GET` | `client.get(endpoint)` | Get resolver IPs |
| **`Platform.DNSRESOLVER_TENANT_IP_LIST`**<br><br>/api/v2/platform/dnsresolver/tenant/ip/list | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get tenant IP list |
| **`Platform.DNSRESOLVER_TENANT_IP_LIST_BY_ID`**<br><br>/api/v2/platform/dnsresolver/tenant/ip/list/{id} | `GET`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get tenant IP list by id |
| **`Platform.OAUTH2_TOKEN`**<br><br>/api/v2/platform/oauth2/token | `POST` | `client.post(endpoint, json=...)` | Generate OAuth2 Access Token (RFC 6749) |
| **`Platform.OAUTH2_TOKEN_GENERATE`**<br><br>/api/v2/platform/oauth2/token/generate | `POST` | `client.post(endpoint, json=...)` | Generate OAuth2 Access Token |
| **`Platform.ROLES`**<br><br>/api/v2/platform/roles | `GET` | `client.get(endpoint)` | [Deprecated] Find all predefined roles |
| **`Platform.ROLES_BY_ROLE_ID`**<br><br>/api/v2/platform/roles/{role_id} | `GET` | `client.get(endpoint, id=...)` | [Deprecated] Predefined role by id |
| **`Platform.ROLESV2`**<br><br>/api/v2/platform/rolesv2 | `GET` | `client.get(endpoint)` | [Deprecated] All predefined v2 roles |
| **`Platform.ROLESV2_BY_ROLE_ID`**<br><br>/api/v2/platform/rolesv2/{role_id} | `GET` | `client.get(endpoint, id=...)` | [Deprecated] Get predefined v2 roles by id |
| **`Platform.SSOCONFIG_IDPACCOUNTS`**<br><br>/api/v2/platform/ssoconfig/idpaccounts | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get a list of all IDP accounts configured for SSO |
| **`Platform.SSOCONFIG_IDPACCOUNTS_BY_ID`**<br><br>/api/v2/platform/ssoconfig/idpaccounts/{id} | `PATCH`<br>`DELETE` | `client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Partial update an existing IDP account for SSO. |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="policy"></a>`Policy`

Import: `from netskope_api.endpoints import Policy`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Policy.AIG_ACCESS_GROUPS`**<br><br>/api/v2/policy/aig/access/groups | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Access Policy Groups |
| **`Policy.AIG_ACCESS_GROUPS_BY_ID`**<br><br>/api/v2/policy/aig/access/groups/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get an Access Policy Group |
| **`Policy.AIG_ACCESS_GROUPS_BY_ID_MOVE`**<br><br>/api/v2/policy/aig/access/groups/{id}/move | `POST` | `client.post(endpoint, id=..., json=...)` | Move an Access Policy Group |
| **`Policy.AIG_ACCESS_RULES`**<br><br>/api/v2/policy/aig/access/rules | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Access Policy Rules |
| **`Policy.AIG_ACCESS_RULES_APPLIED`**<br><br>/api/v2/policy/aig/access/rules/applied | `GET` | `client.get(endpoint)` | List Applied Access Policy Rules |
| **`Policy.AIG_ACCESS_RULES_CRITERIA_SCHEMA`**<br><br>/api/v2/policy/aig/access/rules/criteria/schema | `POST` | `client.post(endpoint, json=...)` | Get Access Policy Rule Criteria JSON Schema |
| **`Policy.AIG_ACCESS_RULES_DEPLOY`**<br><br>/api/v2/policy/aig/access/rules/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy Access Policy Rules |
| **`Policy.AIG_ACCESS_RULES_BY_ID`**<br><br>/api/v2/policy/aig/access/rules/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get an Access Policy Rule |
| **`Policy.AIG_ACCESS_RULES_BY_ID_MOVE`**<br><br>/api/v2/policy/aig/access/rules/{id}/move | `POST` | `client.post(endpoint, id=..., json=...)` | Move an Access Policy Rule |
| **`Policy.AIG_ACCESS_RULES_BY_ID_REVERT`**<br><br>/api/v2/policy/aig/access/rules/{id}/revert | `POST` | `client.post(endpoint, id=..., json=...)` | Revert an Access Policy Rule |
| **`Policy.AIG_ACCESS_RULES_BY_ID_VERSIONS_BY_VERSIONID`**<br><br>/api/v2/policy/aig/access/rules/{id}/versions/{versionid} | `GET` | `client.get(endpoint, id=...)` | Get Access Policy Rule applied version |
| **`Policy.AIG_AIGUARDRAILS_GROUPS`**<br><br>/api/v2/policy/aig/aiguardrails/groups | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List AI Guardrails Policy Groups |
| **`Policy.AIG_AIGUARDRAILS_GROUPS_BY_ID`**<br><br>/api/v2/policy/aig/aiguardrails/groups/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get an AI Guardrails Policy Group |
| **`Policy.AIG_AIGUARDRAILS_GROUPS_BY_ID_MOVE`**<br><br>/api/v2/policy/aig/aiguardrails/groups/{id}/move | `POST` | `client.post(endpoint, id=..., json=...)` | Move an AI Guardrails Policy Group |
| **`Policy.AIG_AIGUARDRAILS_RULES`**<br><br>/api/v2/policy/aig/aiguardrails/rules | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List AI Guardrails Policy Rules |
| **`Policy.AIG_AIGUARDRAILS_RULES_APPLIED`**<br><br>/api/v2/policy/aig/aiguardrails/rules/applied | `GET` | `client.get(endpoint)` | List Applied AI Guardrails Policy Rules |
| **`Policy.AIG_AIGUARDRAILS_RULES_CRITERIA_SCHEMA`**<br><br>/api/v2/policy/aig/aiguardrails/rules/criteria/schema | `POST` | `client.post(endpoint, json=...)` | Get AI Guardrails Policy Rule Criteria JSON Schema |
| **`Policy.AIG_AIGUARDRAILS_RULES_DEPLOY`**<br><br>/api/v2/policy/aig/aiguardrails/rules/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy AI Guardrails Policy Rules |
| **`Policy.AIG_AIGUARDRAILS_RULES_BY_ID`**<br><br>/api/v2/policy/aig/aiguardrails/rules/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get an AI Guardrails Policy Rule |
| **`Policy.AIG_AIGUARDRAILS_RULES_BY_ID_MOVE`**<br><br>/api/v2/policy/aig/aiguardrails/rules/{id}/move | `POST` | `client.post(endpoint, id=..., json=...)` | Move an AI Guardrails Policy Rule |
| **`Policy.AIG_AIGUARDRAILS_RULES_BY_ID_REVERT`**<br><br>/api/v2/policy/aig/aiguardrails/rules/{id}/revert | `POST` | `client.post(endpoint, id=..., json=...)` | Revert an AI Guardrails Policy Rule |
| **`Policy.AIG_AIGUARDRAILS_RULES_BY_ID_VERSIONS_BY_VERSIONID`**<br><br>/api/v2/policy/aig/aiguardrails/rules/{id}/versions/{versionid} | `GET` | `client.get(endpoint, id=...)` | Get AI Guardrails Policy Rule applied version |
| **`Policy.AIG_CUSTOMMETA`**<br><br>/api/v2/policy/aig/custommeta | `GET`<br>`PATCH` | `client.get(endpoint)`<br>`client.patch(endpoint, json=...)` | Get Policy Custom Meta |
| **`Policy.AIG_DLP_GROUPS`**<br><br>/api/v2/policy/aig/dlp/groups | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List DLP Policy Groups |
| **`Policy.AIG_DLP_GROUPS_BY_ID`**<br><br>/api/v2/policy/aig/dlp/groups/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a DLP Policy Group |
| **`Policy.AIG_DLP_GROUPS_BY_ID_MOVE`**<br><br>/api/v2/policy/aig/dlp/groups/{id}/move | `POST` | `client.post(endpoint, id=..., json=...)` | Move a DLP Policy Group |
| **`Policy.AIG_DLP_RULES`**<br><br>/api/v2/policy/aig/dlp/rules | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List DLP Policy Rules |
| **`Policy.AIG_DLP_RULES_APPLIED`**<br><br>/api/v2/policy/aig/dlp/rules/applied | `GET` | `client.get(endpoint)` | List Applied DLP Policy Rules |
| **`Policy.AIG_DLP_RULES_CRITERIA_SCHEMA`**<br><br>/api/v2/policy/aig/dlp/rules/criteria/schema | `POST` | `client.post(endpoint, json=...)` | Get DLP Policy Rule Criteria JSON Schema |
| **`Policy.AIG_DLP_RULES_DEPLOY`**<br><br>/api/v2/policy/aig/dlp/rules/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy DLP Policy Rules |
| **`Policy.AIG_DLP_RULES_BY_ID`**<br><br>/api/v2/policy/aig/dlp/rules/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a DLP Policy Rule |
| **`Policy.AIG_DLP_RULES_BY_ID_MOVE`**<br><br>/api/v2/policy/aig/dlp/rules/{id}/move | `POST` | `client.post(endpoint, id=..., json=...)` | Move a DLP Policy Rule |
| **`Policy.AIG_DLP_RULES_BY_ID_REVERT`**<br><br>/api/v2/policy/aig/dlp/rules/{id}/revert | `POST` | `client.post(endpoint, id=..., json=...)` | Revert a DLP Policy Rule |
| **`Policy.AIG_DLP_RULES_BY_ID_VERSIONS_BY_VERSIONID`**<br><br>/api/v2/policy/aig/dlp/rules/{id}/versions/{versionid} | `GET` | `client.get(endpoint, id=...)` | Get DLP Policy Rule applied version |
| **`Policy.AIG_FEATURECONFIGS`**<br><br>/api/v2/policy/aig/featureconfigs | `GET`<br>`PATCH` | `client.get(endpoint)`<br>`client.patch(endpoint, json=...)` | Get Policy Feature Config |
| **`Policy.AIG_THREATPROTECTION_GROUPS`**<br><br>/api/v2/policy/aig/threatprotection/groups | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Threat Protection Policy Groups |
| **`Policy.AIG_THREATPROTECTION_GROUPS_BY_ID`**<br><br>/api/v2/policy/aig/threatprotection/groups/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a Threat Protection Policy Group |
| **`Policy.AIG_THREATPROTECTION_GROUPS_BY_ID_MOVE`**<br><br>/api/v2/policy/aig/threatprotection/groups/{id}/move | `POST` | `client.post(endpoint, id=..., json=...)` | Move a Threat Protection Policy Group |
| **`Policy.AIG_THREATPROTECTION_RULES`**<br><br>/api/v2/policy/aig/threatprotection/rules | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Threat Protection Policy Rules |
| **`Policy.AIG_THREATPROTECTION_RULES_APPLIED`**<br><br>/api/v2/policy/aig/threatprotection/rules/applied | `GET` | `client.get(endpoint)` | List Applied Threat Protection Policy Rules |
| **`Policy.AIG_THREATPROTECTION_RULES_CRITERIA_SCHEMA`**<br><br>/api/v2/policy/aig/threatprotection/rules/criteria/schema | `POST` | `client.post(endpoint, json=...)` | Get Threat Protection Policy Rule Criteria JSON Schema |
| **`Policy.AIG_THREATPROTECTION_RULES_DEPLOY`**<br><br>/api/v2/policy/aig/threatprotection/rules/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy Threat Protection Policy Rules |
| **`Policy.AIG_THREATPROTECTION_RULES_BY_ID`**<br><br>/api/v2/policy/aig/threatprotection/rules/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a Threat Protection Policy Rule |
| **`Policy.AIG_THREATPROTECTION_RULES_BY_ID_MOVE`**<br><br>/api/v2/policy/aig/threatprotection/rules/{id}/move | `POST` | `client.post(endpoint, id=..., json=...)` | Move a Threat Protection Policy Rule |
| **`Policy.AIG_THREATPROTECTION_RULES_BY_ID_REVERT`**<br><br>/api/v2/policy/aig/threatprotection/rules/{id}/revert | `POST` | `client.post(endpoint, id=..., json=...)` | Revert a Threat Protection Policy Rule |
| **`Policy.AIG_THREATPROTECTION_RULES_BY_ID_VERSIONS_BY_VERSIONID`**<br><br>/api/v2/policy/aig/threatprotection/rules/{id}/versions/{versionid} | `GET` | `client.get(endpoint, id=...)` | Get Threat Protection Policy Rule applied version |
| **`Policy.DNS_DEFAULTS`**<br><br>/api/v2/policy/dns/defaults | `GET`<br>`PATCH` | `client.get(endpoint)`<br>`client.patch(endpoint, json=...)` | Get tenant DNS defaults configuration. |
| **`Policy.DOMAINFRONTINGS`**<br><br>/api/v2/policy/domainfrontings | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get Domain Fronting exceptions |
| **`Policy.DOMAINFRONTINGS_BY_ID`**<br><br>/api/v2/policy/domainfrontings/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get Domain Fronting exceptions by ID |
| **`Policy.EPAIS_CONFIGURATIONS`**<br><br>/api/v2/policy/epais/configurations | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Endpoint AI Security Policy Configurations |
| **`Policy.EPAIS_CONFIGURATIONS_BULK`**<br><br>/api/v2/policy/epais/configurations/bulk | `POST` | `client.post(endpoint, json=...)` | Bulk enable, disable, delete, or revert Endpoint AI Security Policy Configurations |
| **`Policy.EPAIS_CONFIGURATIONS_BY_ID`**<br><br>/api/v2/policy/epais/configurations/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get an Endpoint AI Security Policy Configuration |
| **`Policy.EPAIS_CONFIGURATIONS_BY_ID_REVERT`**<br><br>/api/v2/policy/epais/configurations/{id}/revert | `POST` | `client.post(endpoint, id=..., json=...)` | Revert an Endpoint AI Security Policy Configuration. |
| **`Policy.EPAIS_GROUPS`**<br><br>/api/v2/policy/epais/groups | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Endpoint AI Security Policy Groups |
| **`Policy.EPAIS_GROUPS_BY_ID`**<br><br>/api/v2/policy/epais/groups/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get an Endpoint AI Security Policy Group |
| **`Policy.EPAIS_GROUPS_BY_ID_MOVE`**<br><br>/api/v2/policy/epais/groups/{id}/move | `POST` | `client.post(endpoint, id=..., json=...)` | Move an Endpoint AI Security Policy Group |
| **`Policy.EPAIS_RULES`**<br><br>/api/v2/policy/epais/rules | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Endpoint AI Security Policy Rules |
| **`Policy.EPAIS_RULES_AGGREGATION`**<br><br>/api/v2/policy/epais/rules/aggregation | `GET` | `client.get(endpoint)` | Get rule counts aggregated by criteria.ai_agent_ids, criteria.ai_agent_exes, criteria.activities, group_id, or configuration_id |
| **`Policy.EPAIS_RULES_APPLIED`**<br><br>/api/v2/policy/epais/rules/applied | `GET` | `client.get(endpoint)` | List the applied version of Endpoint AI Security Policy Rules |
| **`Policy.EPAIS_RULES_BULK`**<br><br>/api/v2/policy/epais/rules/bulk | `POST` | `client.post(endpoint, json=...)` | Bulk enable, disable, delete, or revert Endpoint AI Security Policy Rules |
| **`Policy.EPAIS_RULES_DEPLOY`**<br><br>/api/v2/policy/epais/rules/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy Endpoint AI Security Policy Rules |
| **`Policy.EPAIS_RULES_OPTIONS`**<br><br>/api/v2/policy/epais/rules/options | `GET` | `client.get(endpoint)` | Get valid criteria values for Endpoint AI Security Policy Rules |
| **`Policy.EPAIS_RULES_BY_ID`**<br><br>/api/v2/policy/epais/rules/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get an Endpoint AI Security Policy Rule |
| **`Policy.EPAIS_RULES_BY_ID_MOVE`**<br><br>/api/v2/policy/epais/rules/{id}/move | `POST` | `client.post(endpoint, id=..., json=...)` | Move an Endpoint AI Security Policy Rule |
| **`Policy.EPAIS_RULES_BY_ID_REVERT`**<br><br>/api/v2/policy/epais/rules/{id}/revert | `POST` | `client.post(endpoint, id=..., json=...)` | Revert an Endpoint AI Security Policy Rule. |
| **`Policy.EPAIS_RULES_BY_ID_VERSIONS_BY_VERSIONID`**<br><br>/api/v2/policy/epais/rules/{id}/versions/{versionid} | `GET` | `client.get(endpoint, id=...)` | Get the applied version of an Endpoint AI Security Policy Rule |
| **`Policy.FALLBACK_GROUPS`**<br><br>/api/v2/policy/fallback/groups | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Fallback Policy Groups |
| **`Policy.FALLBACK_GROUPS_BY_ID`**<br><br>/api/v2/policy/fallback/groups/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a Fallback Policy Group |
| **`Policy.FALLBACK_GROUPS_BY_ID_MOVE`**<br><br>/api/v2/policy/fallback/groups/{id}/move | `POST` | `client.post(endpoint, id=..., json=...)` | Move a Fallback Policy Group |
| **`Policy.FALLBACK_GROUPS_BY_ID_PIN`**<br><br>/api/v2/policy/fallback/groups/{id}/pin | `POST` | `client.post(endpoint, id=..., json=...)` | Pin or unpin a Fallback Policy Group |
| **`Policy.FALLBACK_RULES`**<br><br>/api/v2/policy/fallback/rules | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Fallback Policy Rules |
| **`Policy.FALLBACK_RULES_APPLIED`**<br><br>/api/v2/policy/fallback/rules/applied | `GET` | `client.get(endpoint)` | List the applied version of Fallback Policy Rules |
| **`Policy.FALLBACK_RULES_CAPABILITIES`**<br><br>/api/v2/policy/fallback/rules/capabilities | `GET` | `client.get(endpoint)` | Get capabilities for all fallback types |
| **`Policy.FALLBACK_RULES_DEPLOY`**<br><br>/api/v2/policy/fallback/rules/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy Fallback Policy Rules |
| **`Policy.FALLBACK_RULES_BY_ID`**<br><br>/api/v2/policy/fallback/rules/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a Fallback Policy Rule |
| **`Policy.FALLBACK_RULES_BY_ID_MOVE`**<br><br>/api/v2/policy/fallback/rules/{id}/move | `POST` | `client.post(endpoint, id=..., json=...)` | Move a Fallback Policy Rule |
| **`Policy.FALLBACK_RULES_BY_ID_REVERT`**<br><br>/api/v2/policy/fallback/rules/{id}/revert | `POST` | `client.post(endpoint, id=..., json=...)` | Revert a Fallback Policy Rule. |
| **`Policy.FALLBACK_RULES_BY_ID_VERSIONS_BY_VERSIONID`**<br><br>/api/v2/policy/fallback/rules/{id}/versions/{versionid} | `GET` | `client.get(endpoint, id=...)` | Get the applied version of a Fallback Policy Rule |
| **`Policy.FASTPATH_GROUPS`**<br><br>/api/v2/policy/fastpath/groups | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Fast Path Policy Groups |
| **`Policy.FASTPATH_GROUPS_BY_ID`**<br><br>/api/v2/policy/fastpath/groups/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a Fast Path Policy Group |
| **`Policy.FASTPATH_GROUPS_BY_ID_MOVE`**<br><br>/api/v2/policy/fastpath/groups/{id}/move | `POST` | `client.post(endpoint, id=..., json=...)` | Move a Fast Path Policy Group |
| **`Policy.FASTPATH_GROUPS_BY_ID_PIN`**<br><br>/api/v2/policy/fastpath/groups/{id}/pin | `POST` | `client.post(endpoint, id=..., json=...)` | Pin or unpin a Fast Path Policy Group |
| **`Policy.FASTPATH_RULES`**<br><br>/api/v2/policy/fastpath/rules | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Fast Path Policy Rules |
| **`Policy.FASTPATH_RULES_APPLIED`**<br><br>/api/v2/policy/fastpath/rules/applied | `GET` | `client.get(endpoint)` | List the applied version of Fast Path Policy Rules |
| **`Policy.FASTPATH_RULES_DEPLOY`**<br><br>/api/v2/policy/fastpath/rules/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy Fast Path Policy Rules |
| **`Policy.FASTPATH_RULES_BY_ID`**<br><br>/api/v2/policy/fastpath/rules/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a Fast Path Policy Rule |
| **`Policy.FASTPATH_RULES_BY_ID_MOVE`**<br><br>/api/v2/policy/fastpath/rules/{id}/move | `POST` | `client.post(endpoint, id=..., json=...)` | Move a Fast Path Policy Rule |
| **`Policy.FASTPATH_RULES_BY_ID_REVERT`**<br><br>/api/v2/policy/fastpath/rules/{id}/revert | `POST` | `client.post(endpoint, id=..., json=...)` | Revert a Fast Path Policy Rule. |
| **`Policy.FASTPATH_RULES_BY_ID_VERSIONS_BY_VERSIONID`**<br><br>/api/v2/policy/fastpath/rules/{id}/versions/{versionid} | `GET` | `client.get(endpoint, id=...)` | Get the applied version of a Fast Path Policy Rule |
| **`Policy.INTERNETACCESS_DEFAULTACTION`**<br><br>/api/v2/policy/internetaccess/defaultaction | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | Get Default Actions for Policy Types |
| **`Policy.INTERNETACCESS_GROUPS`**<br><br>/api/v2/policy/internetaccess/groups | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Internet Access Policy Groups |
| **`Policy.INTERNETACCESS_GROUPS_BY_ID`**<br><br>/api/v2/policy/internetaccess/groups/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get an Internet Access Policy Group |
| **`Policy.INTERNETACCESS_GROUPS_BY_ID_MOVE`**<br><br>/api/v2/policy/internetaccess/groups/{id}/move | `POST` | `client.post(endpoint, id=..., json=...)` | Move an Internet Access Policy Group |
| **`Policy.INTERNETACCESS_GROUPS_BY_ID_PIN`**<br><br>/api/v2/policy/internetaccess/groups/{id}/pin | `POST` | `client.post(endpoint, id=..., json=...)` | Pin or unpin an Internet Access Policy Group |
| **`Policy.INTERNETACCESS_RULES`**<br><br>/api/v2/policy/internetaccess/rules | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Internet Access Policy Rules |
| **`Policy.INTERNETACCESS_RULES_APPLIED`**<br><br>/api/v2/policy/internetaccess/rules/applied | `GET` | `client.get(endpoint)` | List the applied version of Internet Access Policy Rules |
| **`Policy.INTERNETACCESS_RULES_DEPLOY`**<br><br>/api/v2/policy/internetaccess/rules/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy Internet Access Policy Rules |
| **`Policy.INTERNETACCESS_RULES_SCHEMA`**<br><br>/api/v2/policy/internetaccess/rules/schema | `GET` | `client.get(endpoint)` | Get the JSON Schema for Internet Access Policy Rules |
| **`Policy.INTERNETACCESS_RULES_BY_ID`**<br><br>/api/v2/policy/internetaccess/rules/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get an Internet Access Policy Rule |
| **`Policy.INTERNETACCESS_RULES_BY_ID_MOVE`**<br><br>/api/v2/policy/internetaccess/rules/{id}/move | `POST` | `client.post(endpoint, id=..., json=...)` | Move an Internet Access Policy Rule |
| **`Policy.INTERNETACCESS_RULES_BY_ID_REVERT`**<br><br>/api/v2/policy/internetaccess/rules/{id}/revert | `POST` | `client.post(endpoint, id=..., json=...)` | Revert an Internet Access Policy Rule. |
| **`Policy.INTERNETACCESS_RULES_BY_ID_VERSIONS_BY_VERSIONID`**<br><br>/api/v2/policy/internetaccess/rules/{id}/versions/{versionid} | `GET` | `client.get(endpoint, id=...)` | Get the applied version of an Internet Access Policy Rule |
| **`Policy.NPA_POLICYGROUPS`**<br><br>/api/v2/policy/npa/policygroups | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get list of npa policy groups |
| **`Policy.NPA_POLICYGROUPS_BY_ID`**<br><br>/api/v2/policy/npa/policygroups/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a npa policy group |
| **`Policy.NPA_RULES`**<br><br>/api/v2/policy/npa/rules | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get list of npa policies |
| **`Policy.NPA_RULES_BY_ID`**<br><br>/api/v2/policy/npa/rules/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a npa policy |
| **`Policy.SSLDECRYPTION_DEFAULTS`**<br><br>/api/v2/policy/ssldecryption/defaults | `GET`<br>`PATCH` | `client.get(endpoint)`<br>`client.patch(endpoint, json=...)` | Get the default SSL decryption certificate |
| **`Policy.URLLIST`**<br><br>/api/v2/policy/urllist | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get all applied and pending URL lists |
| **`Policy.URLLIST_DEPLOY`**<br><br>/api/v2/policy/urllist/deploy | `POST` | `client.post(endpoint, json=...)` | Apply pending URL list changes. |
| **`Policy.URLLIST_FILE`**<br><br>/api/v2/policy/urllist/file | `POST` | `client.post(endpoint, json=...)` | Upload multiple configurations via a JSON file |
| **`Policy.URLLIST_BY_ID`**<br><br>/api/v2/policy/urllist/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get URL list by ID. |
| **`Policy.URLLIST_BY_ID_BY_ACTION`**<br><br>/api/v2/policy/urllist/{id}/{action} | `PATCH` | `client.patch(endpoint, id=..., json=...)` | Patch URL list |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="profiles"></a>`Profiles`

Import: `from netskope_api.endpoints import Profiles`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Profiles.ACCESSPROXIES`**<br><br>/api/v2/profiles/accessproxies | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get Access Proxy Profiles |
| **`Profiles.ACCESSPROXIES_DEPLOY`**<br><br>/api/v2/profiles/accessproxies/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy Access Proxy Profiles |
| **`Profiles.ACCESSPROXIES_BY_ID`**<br><br>/api/v2/profiles/accessproxies/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get an Access Proxy |
| **`Profiles.ACCESSPROXIES_BY_ID_REVERT`**<br><br>/api/v2/profiles/accessproxies/{id}/revert | `POST` | `client.post(endpoint, id=..., json=...)` | Revert an Access Proxy Profile. |
| **`Profiles.ACCESSPROXIES_BY_ID_VERSIONS_BY_VERSIONID`**<br><br>/api/v2/profiles/accessproxies/{id}/versions/{versionid} | `GET` | `client.get(endpoint, id=...)` | Get the applied version of an Access Proxy Profile |
| **`Profiles.AIAGENTGUARDRAILS`**<br><br>/api/v2/profiles/aiagentguardrails | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List AI Agent Guardrail Profiles |
| **`Profiles.AIAGENTGUARDRAILS_CATEGORIES`**<br><br>/api/v2/profiles/aiagentguardrails/categories | `GET` | `client.get(endpoint)` | List AI Agent Guardrail Categories |
| **`Profiles.AIAGENTGUARDRAILS_DEPLOY`**<br><br>/api/v2/profiles/aiagentguardrails/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy AI Agent Guardrail Profile Changes |
| **`Profiles.AIAGENTGUARDRAILS_BY_ID`**<br><br>/api/v2/profiles/aiagentguardrails/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get an AI Agent Guardrail Profile |
| **`Profiles.AIAGENTGUARDRAILS_BY_ID_REVERT`**<br><br>/api/v2/profiles/aiagentguardrails/{id}/revert | `POST` | `client.post(endpoint, id=..., json=...)` | Revert an AI Agent Guardrail Profile |
| **`Profiles.AIAGENTGUARDRAILS_BY_ID_VERSIONS_BY_VERSIONID`**<br><br>/api/v2/profiles/aiagentguardrails/{id}/versions/{versionid} | `GET` | `client.get(endpoint, id=...)` | Get the applied version of an AI Agent Guardrail Profile |
| **`Profiles.AIAGENTS`**<br><br>/api/v2/profiles/aiagents | `GET` | `client.get(endpoint)` | List AI Agents |
| **`Profiles.AIGUARDRAILS`**<br><br>/api/v2/profiles/aiguardrails | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get Multiple Profiles |
| **`Profiles.AIGUARDRAILS_CUSTOMTOPIC`**<br><br>/api/v2/profiles/aiguardrails/customtopic | `POST` | `client.post(endpoint, json=...)` | Create Custom Topic |
| **`Profiles.AIGUARDRAILS_CUSTOMTOPIC_BY_ID`**<br><br>/api/v2/profiles/aiguardrails/customtopic/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get Custom Topic |
| **`Profiles.AIGUARDRAILS_CUSTOMTOPICS`**<br><br>/api/v2/profiles/aiguardrails/customtopics | `GET` | `client.get(endpoint)` | List Custom Topics |
| **`Profiles.AIGUARDRAILS_CUSTOMTOPICS_DEPLOY`**<br><br>/api/v2/profiles/aiguardrails/customtopics/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy Pending Custom Topics |
| **`Profiles.AIGUARDRAILS_CUSTOMTOPICS_REVERT`**<br><br>/api/v2/profiles/aiguardrails/customtopics/revert | `POST` | `client.post(endpoint, json=...)` | Revert Pending Custom Topics |
| **`Profiles.AIGUARDRAILS_DEPLOY`**<br><br>/api/v2/profiles/aiguardrails/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy Multiple Profiles |
| **`Profiles.AIGUARDRAILS_GETSTATUS`**<br><br>/api/v2/profiles/aiguardrails/getstatus | `POST` | `client.post(endpoint, json=...)` | Get Multiple Profiles Status |
| **`Profiles.AIGUARDRAILS_REVERT`**<br><br>/api/v2/profiles/aiguardrails/revert | `POST` | `client.post(endpoint, json=...)` | Revert Multiple Profiles |
| **`Profiles.AIGUARDRAILS_BY_ID`**<br><br>/api/v2/profiles/aiguardrails/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Read Single Profile |
| **`Profiles.CONSTRAINTS_STORAGE`**<br><br>/api/v2/profiles/constraints/storage | `GET` | `client.get(endpoint)` | Read All Storage Constraints |
| **`Profiles.CONSTRAINTS_USER`**<br><br>/api/v2/profiles/constraints/user | `GET` | `client.get(endpoint)` | Fetch All User Constraints |
| **`Profiles.CUSTOMCATEGORIES`**<br><br>/api/v2/profiles/customcategories | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get Custom Categories |
| **`Profiles.CUSTOMCATEGORIES_DEPLOY`**<br><br>/api/v2/profiles/customcategories/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy Custom Categories |
| **`Profiles.CUSTOMCATEGORIES_BY_ID`**<br><br>/api/v2/profiles/customcategories/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a Custom Category |
| **`Profiles.CUSTOMCATEGORIES_BY_ID_REVERT`**<br><br>/api/v2/profiles/customcategories/{id}/revert | `POST` | `client.post(endpoint, id=..., json=...)` | Revert a Custom Category. |
| **`Profiles.CUSTOMCATEGORIES_BY_ID_VERSIONS_BY_VERSION`**<br><br>/api/v2/profiles/customcategories/{id}/versions/{version} | `GET` | `client.get(endpoint, id=...)` | Get the applied version of a Custom Category |
| **`Profiles.DESTINATIONS`**<br><br>/api/v2/profiles/destinations | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get Destination Profiles |
| **`Profiles.DESTINATIONS_DEPLOY`**<br><br>/api/v2/profiles/destinations/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy Destination Profiles |
| **`Profiles.DESTINATIONS_GETEVALUATION`**<br><br>/api/v2/profiles/destinations/getevaluation | `POST` | `client.post(endpoint, json=...)` | Evaluate Destination Profiles for a given URL |
| **`Profiles.DESTINATIONS_MIGRATE`**<br><br>/api/v2/profiles/destinations/migrate | `POST` | `client.post(endpoint, json=...)` | Migrate a URL List by creating a new Destination Profile |
| **`Profiles.DESTINATIONS_BY_ID`**<br><br>/api/v2/profiles/destinations/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a Destination Profile |
| **`Profiles.DESTINATIONS_BY_ID_MIGRATE`**<br><br>/api/v2/profiles/destinations/{id}/migrate | `PATCH` | `client.patch(endpoint, id=..., json=...)` | Migrate a URL List by overriding an existing Destination Profile |
| **`Profiles.DESTINATIONS_BY_ID_REVERT`**<br><br>/api/v2/profiles/destinations/{id}/revert | `POST` | `client.post(endpoint, id=..., json=...)` | Revert a Destination Profile. |
| **`Profiles.DESTINATIONS_BY_ID_VALUES`**<br><br>/api/v2/profiles/destinations/{id}/values | `PATCH` | `client.patch(endpoint, id=..., json=...)` | Operate on values field |
| **`Profiles.DESTINATIONS_BY_ID_VERSIONS_BY_IDENTIFIER`**<br><br>/api/v2/profiles/destinations/{id}/versions/{identifier} | `GET` | `client.get(endpoint, id=...)` | Get the applied version of a Destination Profile |
| **`Profiles.DNS`**<br><br>/api/v2/profiles/dns | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get all DNS Profiles. |
| **`Profiles.DNS_DEPLOY`**<br><br>/api/v2/profiles/dns/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy DNS Profiles. |
| **`Profiles.DNS_DOMAINCATEGORIES`**<br><br>/api/v2/profiles/dns/domaincategories | `GET` | `client.get(endpoint)` | Get all DNS Domain Categories. |
| **`Profiles.DNS_INHERITANCEGROUPS`**<br><br>/api/v2/profiles/dns/inheritancegroups | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get all Inheritance Groups. |
| **`Profiles.DNS_INHERITANCEGROUPS_DEPLOY`**<br><br>/api/v2/profiles/dns/inheritancegroups/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy DNS Inheritance Groups. |
| **`Profiles.DNS_INHERITANCEGROUPS_BY_ID`**<br><br>/api/v2/profiles/dns/inheritancegroups/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a Inheritance Group. |
| **`Profiles.DNS_RECORDTYPES`**<br><br>/api/v2/profiles/dns/recordtypes | `GET` | `client.get(endpoint)` | Get all DNS Record Types. |
| **`Profiles.DNS_TUNNELS`**<br><br>/api/v2/profiles/dns/tunnels | `GET` | `client.get(endpoint)` | Get all DNS Tunnels. |
| **`Profiles.DNS_BY_ID`**<br><br>/api/v2/profiles/dns/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a DNS Profile. |
| **`Profiles.DOMAINS`**<br><br>/api/v2/profiles/domains | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List all domain profiles. |
| **`Profiles.DOMAINS_DEPLOY`**<br><br>/api/v2/profiles/domains/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy the pending changes to active domain profiles. |
| **`Profiles.DOMAINS_BY_ID`**<br><br>/api/v2/profiles/domains/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get the specified domain profile. |
| **`Profiles.DOMAINS_BY_ID_DATA`**<br><br>/api/v2/profiles/domains/{id}/data | `PATCH` | `client.patch(endpoint, id=..., json=...)` | Update the specified domain profile data. |
| **`Profiles.DOMAINS_BY_ID_REVERT`**<br><br>/api/v2/profiles/domains/{id}/revert | `POST` | `client.post(endpoint, id=..., json=...)` | Revert pending changes for the specified domain profile. |
| **`Profiles.FASTPATHAPP`**<br><br>/api/v2/profiles/fastpathapp | `GET` | `client.get(endpoint)` | Get all Fast Path Apps. |
| **`Profiles.FASTPATHAPP_BY_ID`**<br><br>/api/v2/profiles/fastpathapp/{id} | `GET` | `client.get(endpoint, id=...)` | Get a Fast Path Apps. |
| **`Profiles.FILES`**<br><br>/api/v2/profiles/files | `GET` | `client.get(endpoint)` | Get all file profiles |
| **`Profiles.FORENSIC_AWS_INSTANCES_BY_NAME_VALIDATION`**<br><br>/api/v2/profiles/forensic/aws/instances/{name}/validation | `POST` | `client.post(endpoint, id=..., json=...)` | validate the aws bucket |
| **`Profiles.FORENSIC_AZURE_INSTANCES_BY_NAME_VALIDATION`**<br><br>/api/v2/profiles/forensic/azure/instances/{name}/validation | `POST` | `client.post(endpoint, id=..., json=...)` | Validate the azure storage account & container name |
| **`Profiles.FORENSIC_BOX_INSTANCES_BY_NAME_VALIDATION`**<br><br>/api/v2/profiles/forensic/box/instances/{name}/validation | `POST` | `client.post(endpoint, id=..., json=...)` | Validate the box user's email id |
| **`Profiles.FORENSIC_GDRIVE_INSTANCES_BY_NAME_VALIDATION`**<br><br>/api/v2/profiles/forensic/gdrive/instances/{name}/validation | `POST` | `client.post(endpoint, id=..., json=...)` | Validate the google drive admin email id |
| **`Profiles.FORENSIC_GOOGLECLOUD_INSTANCES_BY_NAME_VALIDATION`**<br><br>/api/v2/profiles/forensic/googlecloud/instances/{name}/validation | `POST` | `client.post(endpoint, id=..., json=...)` | Validate the Google Cloud Storage bucket |
| **`Profiles.FORENSIC_SHAREPOINT_INSTANCES_BY_NAME_GETSITEID`**<br><br>/api/v2/profiles/forensic/sharepoint/instances/{name}/getsiteid | `POST` | `client.post(endpoint, id=..., json=...)` | Retrieve the siteid for the given sharepoint site url |
| **`Profiles.HEADERS`**<br><br>/api/v2/profiles/headers | `GET` | `client.get(endpoint)` | This API gets the list of all HTTP Header Profiles |
| **`Profiles.LISTS`**<br><br>/api/v2/profiles/lists | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Return all list objects, recommended to restrict the fields returned with &fields=id,name,description |
| **`Profiles.LISTS_BY_ID`**<br><br>/api/v2/profiles/lists/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get single list resource by ID |
| **`Profiles.MALWARE_AZURE_INSTANCES_BY_NAME_VALIDATION`**<br><br>/api/v2/profiles/malware/azure/instances/{name}/validation | `POST` | `client.post(endpoint, id=..., json=...)` | Validate the azure storage account & container name |
| **`Profiles.MALWARERETENTION_PROFILES`**<br><br>/api/v2/profiles/malwareretention/profiles | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Find all profiles for given tenant |
| **`Profiles.MALWARERETENTION_PROFILES_ENABLED`**<br><br>/api/v2/profiles/malwareretention/profiles/enabled | `GET` | `client.get(endpoint)` | Find enabled profile for given tenant |
| **`Profiles.MALWARERETENTION_PROFILES_OPERATIONS`**<br><br>/api/v2/profiles/malwareretention/profiles/operations | `POST` | `client.post(endpoint, json=...)` | Enables/Disables a profile |
| **`Profiles.MALWARERETENTION_PROFILES_BY_ID`**<br><br>/api/v2/profiles/malwareretention/profiles/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Find malware retention profile by profile_id |
| **`Profiles.NETWORKS`**<br><br>/api/v2/profiles/networks | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get Network Profiles |
| **`Profiles.NETWORKS_DEPLOY`**<br><br>/api/v2/profiles/networks/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy Network Profiles |
| **`Profiles.NETWORKS_BY_ID`**<br><br>/api/v2/profiles/networks/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a Network Profile |
| **`Profiles.NETWORKS_BY_ID_REVERT`**<br><br>/api/v2/profiles/networks/{id}/revert | `POST` | `client.post(endpoint, id=..., json=...)` | Revert a Network Profile. |
| **`Profiles.NETWORKS_BY_ID_VALUES`**<br><br>/api/v2/profiles/networks/{id}/values | `PATCH` | `client.patch(endpoint, id=..., json=...)` | Operate on values field |
| **`Profiles.NETWORKS_BY_ID_VERSIONS_BY_VERSIONID`**<br><br>/api/v2/profiles/networks/{id}/versions/{versionid} | `GET` | `client.get(endpoint, id=...)` | Get the applied version of a Network Profile |
| **`Profiles.QUARANTINES`**<br><br>/api/v2/profiles/quarantines | `GET` | `client.get(endpoint)` | List all next-gen app instance's quarantine profile. |
| **`Profiles.QUARANTINES_BY_ID`**<br><br>/api/v2/profiles/quarantines/{id} | `GET` | `client.get(endpoint, id=...)` | Get the specified next-gen app instance's quarantine profile. |
| **`Profiles.REMOTEPROXIES`**<br><br>/api/v2/profiles/remoteproxies | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Remote Proxies |
| **`Profiles.REMOTEPROXIES_APPLIED`**<br><br>/api/v2/profiles/remoteproxies/applied | `GET` | `client.get(endpoint)` | List applied remote proxy profiles with JQL filter |
| **`Profiles.REMOTEPROXIES_DEPLOY`**<br><br>/api/v2/profiles/remoteproxies/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy Remote Proxy Changes |
| **`Profiles.REMOTEPROXIES_BY_ID`**<br><br>/api/v2/profiles/remoteproxies/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a Remote Proxy |
| **`Profiles.REMOTEPROXIES_BY_ID_REVERT`**<br><br>/api/v2/profiles/remoteproxies/{id}/revert | `POST` | `client.post(endpoint, id=..., json=...)` | Revert a Remote Proxy |
| **`Profiles.REMOTEPROXIES_BY_ID_VERSIONS_BY_VERSIONID`**<br><br>/api/v2/profiles/remoteproxies/{id}/versions/{versionid} | `GET` | `client.get(endpoint, id=...)` | Get the applied version of a Remote Proxy |
| **`Profiles.SERVICEOBJECTS`**<br><br>/api/v2/profiles/serviceobjects | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get a subset of Service Profiles restricted by offset, limit, and filter. The returned profiles can be filtered by one or more attributes. |
| **`Profiles.SERVICEOBJECTS_DEPLOY`**<br><br>/api/v2/profiles/serviceobjects/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy pending Service Profile changes. |
| **`Profiles.SERVICEOBJECTS_BY_ID`**<br><br>/api/v2/profiles/serviceobjects/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a Service Profile by given ID |
| **`Profiles.SERVICEOBJECTS_BY_ID_REVERT`**<br><br>/api/v2/profiles/serviceobjects/{id}/revert | `POST` | `client.post(endpoint, id=..., json=...)` | Revert a Service Profile by given ID. |
| **`Profiles.SERVICEOBJECTS_BY_ID_VERSIONS_BY_IDENTIFIER`**<br><br>/api/v2/profiles/serviceobjects/{id}/versions/{identifier} | `GET` | `client.get(endpoint, id=...)` | Get the previous version of a Service Profile by given ID |
| **`Profiles.USERS`**<br><br>/api/v2/profiles/users | `GET` | `client.get(endpoint)` | List all user profiles. |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="proxyagentapi"></a>`ProxyAgentApi`

Import: `from netskope_api.endpoints import ProxyAgentApi`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`ProxyAgentApi.ATTACHMENTS`**<br><br>/api/v2/proxyagentapi/attachments | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List a chat's pending attachments |
| **`ProxyAgentApi.ATTACHMENTS_CHUNKS`**<br><br>/api/v2/proxyagentapi/attachments/chunks | `POST` | `client.post(endpoint, json=...)` | Upload one chunk of an attachment |
| **`ProxyAgentApi.ATTACHMENTS_STATUS`**<br><br>/api/v2/proxyagentapi/attachments/status | `GET` | `client.get(endpoint)` | Check whether attachments still exist |
| **`ProxyAgentApi.ATTACHMENTS_BY_ID`**<br><br>/api/v2/proxyagentapi/attachments/{id} | `DELETE` | `client.delete(endpoint, id=...)` | Delete an attachment |
| **`ProxyAgentApi.ATTACHMENTS_BY_ID_COMMIT`**<br><br>/api/v2/proxyagentapi/attachments/{id}/commit | `POST` | `client.post(endpoint, id=..., json=...)` | Commit an uploaded attachment |
| **`ProxyAgentApi.CHAT_HISTORY`**<br><br>/api/v2/proxyagentapi/chat/history | `GET` | `client.get(endpoint)` | Retrieve all chat threads for a specific agent and user |
| **`ProxyAgentApi.CHAT_BY_ID_HISTORY`**<br><br>/api/v2/proxyagentapi/chat/{id}/history | `GET`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.delete(endpoint, id=...)` | Retrieve paginated message history for a specific chat session |
| **`ProxyAgentApi.FEEDBACK`**<br><br>/api/v2/proxyagentapi/feedback | `POST` | `client.post(endpoint, json=...)` | Submit feedback for an agent response |
| **`ProxyAgentApi.FILES_BY_AGENT_BY_CHATID_BY_FILEID`**<br><br>/api/v2/proxyagentapi/files/{agent}/{chatid}/{fileid} | `GET` | `client.get(endpoint, id=...)` | Download a file an agent published for the calling user |
| **`ProxyAgentApi.INVOKE`**<br><br>/api/v2/proxyagentapi/invoke | `POST` | `client.post(endpoint, json=...)` | Invoke an agent |
| **`ProxyAgentApi.INVOKE_STREAM`**<br><br>/api/v2/proxyagentapi/invoke/stream | `POST` | `client.post(endpoint, json=...)` | Invoke an agent and stream the run as SSE |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="rbac"></a>`Rbac`

Import: `from netskope_api.endpoints import Rbac`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Rbac.APIGROUPS_PAGEMAPPING`**<br><br>/api/v2/rbac/apigroups/pagemapping | `GET` | `client.get(endpoint)` | Get rbac v2 pages to v3 apigroup mapping |
| **`Rbac.LABELS`**<br><br>/api/v2/rbac/labels | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get list of all labels |
| **`Rbac.LABELS_BY_ID`**<br><br>/api/v2/rbac/labels/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get label by ID |
| **`Rbac.ROLES`**<br><br>/api/v2/rbac/roles | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get list of all Roles |
| **`Rbac.ROLES_CONFIG`**<br><br>/api/v2/rbac/roles/config | `GET` | `client.get(endpoint)` | Get config for creating roles |
| **`Rbac.ROLES_ME`**<br><br>/api/v2/rbac/roles/me | `GET` | `client.get(endpoint)` | Get Roles detail |
| **`Rbac.ROLES_NAME`**<br><br>/api/v2/rbac/roles/name | `GET` | `client.get(endpoint)` | Get names of requested Roles |
| **`Rbac.ROLES_BY_RID`**<br><br>/api/v2/rbac/roles/{rid} | `GET`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get Roles detail |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="rbi"></a>`Rbi`

Import: `from netskope_api.endpoints import Rbi`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Rbi.APPLICATIONS`**<br><br>/api/v2/rbi/applications | `GET` | `client.get(endpoint)` | Returns a list of application names and account types required for certain applications. |
| **`Rbi.BROWSERS_SUPPORTED`**<br><br>/api/v2/rbi/browsers/supported | `GET` | `client.get(endpoint)` | Returns a list of supported browsers. |
| **`Rbi.CATEGORIES_DEFAULT`**<br><br>/api/v2/rbi/categories/default | `GET` | `client.get(endpoint)` | Returns a list of the categories that are isolated by default. |
| **`Rbi.CDR`**<br><br>/api/v2/rbi/cdr | `GET`<br>`PATCH` | `client.get(endpoint)`<br>`client.patch(endpoint, json=...)` | Retrieve CDR configuration. |
| **`Rbi.CDR_DEFAULT`**<br><br>/api/v2/rbi/cdr/default | `PUT` | `client.put(endpoint, json=...)` | Reset CDR configuration to factory defaults. |
| **`Rbi.CDR_TESTCONFIG`**<br><br>/api/v2/rbi/cdr/testconfig | `GET` | `client.get(endpoint)` | Test CDR vendor connectivity. |
| **`Rbi.CDR_VENDORS`**<br><br>/api/v2/rbi/cdr/vendors | `GET` | `client.get(endpoint)` | Retrieve available CDR vendors. |
| **`Rbi.CDR_BY_ID`**<br><br>/api/v2/rbi/cdr/{id} | `DELETE` | `client.delete(endpoint, id=...)` | Delete a CDR vendor configuration. |
| **`Rbi.CLOUDSTORAGE`**<br><br>/api/v2/rbi/cloudstorage | `GET`<br>`PATCH` | `client.get(endpoint)`<br>`client.patch(endpoint, json=...)` | Retrieve cloudstorage configuration. |
| **`Rbi.CLOUDSTORAGE_DEFAULT`**<br><br>/api/v2/rbi/cloudstorage/default | `POST` | `client.post(endpoint, json=...)` | Restore cloud storage configuration to the default values. |
| **`Rbi.CLOUDSTORAGE_INVALIDATE`**<br><br>/api/v2/rbi/cloudstorage/invalidate | `POST` | `client.post(endpoint, json=...)` | Reset cloudstorage data for a tenant. |
| **`Rbi.TEMPLATES`**<br><br>/api/v2/rbi/templates | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Returns a list of templates that match the query parameters. |
| **`Rbi.TEMPLATES_DEFAULT`**<br><br>/api/v2/rbi/templates/default | `GET` | `client.get(endpoint)` | Returns the contents of the default template. |
| **`Rbi.TEMPLATES_DEPLOY`**<br><br>/api/v2/rbi/templates/deploy | `POST` | `client.post(endpoint, json=...)` | Deploys pending changes for the specified templates. |
| **`Rbi.TEMPLATES_DIFFS`**<br><br>/api/v2/rbi/templates/diffs | `GET` | `client.get(endpoint)` | Returns pending changes for all templates. |
| **`Rbi.TEMPLATES_REVERT`**<br><br>/api/v2/rbi/templates/revert | `POST` | `client.post(endpoint, json=...)` | Discards pending changes for the specified templates. |
| **`Rbi.TEMPLATES_BY_ID`**<br><br>/api/v2/rbi/templates/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Returns exising template specified by id. |
| **`Rbi.TEMPLATES_BY_ID_DEFAULT`**<br><br>/api/v2/rbi/templates/{id}/default | `POST` | `client.post(endpoint, id=..., json=...)` | Restores the template specified by id to the default template values (pending deploy). |
| **`Rbi.TEMPLATES_BY_ID_DIFFS`**<br><br>/api/v2/rbi/templates/{id}/diffs | `GET` | `client.get(endpoint, id=...)` | Returns pending changes for the template specified by id. |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="reporting"></a>`Reporting`

Import: `from netskope_api.endpoints import Reporting`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Reporting.AA_REPORTS`**<br><br>/api/v2/reporting/aa/reports | `GET` | `client.get(endpoint)` | Fetch all user's accessible reports with optional filtering by report name. The search will check if report name contains the given name. |
| **`Reporting.AA_REPORTS_BY_REPORTID_WIDGETS`**<br><br>/api/v2/reporting/aa/reports/{reportid}/widgets | `GET` | `client.get(endpoint, id=...)` | Get widgets for a specific report |
| **`Reporting.AA_REPORTS_BY_REPORTID_WIDGETS_BY_WIDGETID`**<br><br>/api/v2/reporting/aa/reports/{reportid}/widgets/{widgetid} | `GET` | `client.get(endpoint, id=...)` | Get data for a specific widget within a report |
| **`Reporting.AA_REPORTS_BY_REPORTID_WIDGETS_BY_WIDGETID_ASYNC`**<br><br>/api/v2/reporting/aa/reports/{reportid}/widgets/{widgetid}/async | `POST` | `client.post(endpoint, id=..., json=...)` | Create async query task for a specific widget within a report |
| **`Reporting.AA_TASKS_BY_TASKID_RESULT`**<br><br>/api/v2/reporting/aa/tasks/{taskid}/result | `GET` | `client.get(endpoint, id=...)` | Get async query task results |
| **`Reporting.AA_TASKS_BY_TASKID_STATUS`**<br><br>/api/v2/reporting/aa/tasks/{taskid}/status | `GET` | `client.get(endpoint, id=...)` | Get async query task status |
| **`Reporting.AA_WIDGETS`**<br><br>/api/v2/reporting/aa/widgets | `GET` | `client.get(endpoint)` | Fetch all user's accessible widgets with optional filtering by widget name. The search will check if widget name contains the given name. |
| **`Reporting.AA_WIDGETS_BY_WIDGETID`**<br><br>/api/v2/reporting/aa/widgets/{widgetid} | `GET` | `client.get(endpoint, id=...)` | Get data for a specific widget |
| **`Reporting.AA_WIDGETS_BY_WIDGETID_ASYNC`**<br><br>/api/v2/reporting/aa/widgets/{widgetid}/async | `POST` | `client.post(endpoint, id=..., json=...)` | Create async query task for a specific widget |
| **`Reporting.ER_REPORTS`**<br><br>/api/v2/reporting/er/reports | `GET` | `client.get(endpoint)` | Fetch all user's accessible reports with optional filtering by report name. The search will check if report name contains the given name. |
| **`Reporting.ER_REPORTS_BY_REPORTID_WIDGETS`**<br><br>/api/v2/reporting/er/reports/{reportid}/widgets | `GET` | `client.get(endpoint, id=...)` | Get widgets for a specific report |
| **`Reporting.ER_REPORTS_BY_REPORTID_WIDGETS_BY_WIDGETID`**<br><br>/api/v2/reporting/er/reports/{reportid}/widgets/{widgetid} | `GET` | `client.get(endpoint, id=...)` | Get data for a specific widget within a report |
| **`Reporting.ER_REPORTS_BY_REPORTID_WIDGETS_BY_WIDGETID_ASYNC`**<br><br>/api/v2/reporting/er/reports/{reportid}/widgets/{widgetid}/async | `POST` | `client.post(endpoint, id=..., json=...)` | Create async query task for a specific widget within a report |
| **`Reporting.ER_TASKS_BY_TASKID_RESULT`**<br><br>/api/v2/reporting/er/tasks/{taskid}/result | `GET` | `client.get(endpoint, id=...)` | Get async query task results |
| **`Reporting.ER_TASKS_BY_TASKID_STATUS`**<br><br>/api/v2/reporting/er/tasks/{taskid}/status | `GET` | `client.get(endpoint, id=...)` | Get async query task status |
| **`Reporting.ER_WIDGETS`**<br><br>/api/v2/reporting/er/widgets | `GET` | `client.get(endpoint)` | Fetch all user's accessible widgets with optional filtering by widget name. The search will check if widget name contains the given name. |
| **`Reporting.ER_WIDGETS_BY_WIDGETID`**<br><br>/api/v2/reporting/er/widgets/{widgetid} | `GET` | `client.get(endpoint, id=...)` | Get data for a specific widget |
| **`Reporting.ER_WIDGETS_BY_WIDGETID_ASYNC`**<br><br>/api/v2/reporting/er/widgets/{widgetid}/async | `POST` | `client.post(endpoint, id=..., json=...)` | Create async query task for a specific widget |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="scim"></a>`Scim`

Import: `from netskope_api.endpoints import Scim`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Scim.GROUPS`**<br><br>/api/v2/scim/Groups | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get SCIM Groups |
| **`Scim.GROUPS_BY_ID`**<br><br>/api/v2/scim/Groups/{id} | `GET`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get SCIM Group by {id} |
| **`Scim.RESOURCE_TYPES`**<br><br>/api/v2/scim/ResourceTypes | `GET` | `client.get(endpoint)` | List Resoure Types |
| **`Scim.RESOURCE_TYPES_BY_NAME`**<br><br>/api/v2/scim/ResourceTypes/{name} | `GET` | `client.get(endpoint, id=...)` | Find Resource Type by name |
| **`Scim.SCHEMAS`**<br><br>/api/v2/scim/Schemas | `GET` | `client.get(endpoint)` | Get all schemas of a tenant with paging |
| **`Scim.SCHEMAS_BY_ID`**<br><br>/api/v2/scim/Schemas/{id} | `GET`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get schema for {id} |
| **`Scim.SERVICE_PROVIDER_CONFIG`**<br><br>/api/v2/scim/ServiceProviderConfig | `GET` | `client.get(endpoint)` | Service Provider Config |
| **`Scim.USERS`**<br><br>/api/v2/scim/Users | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get Scim Users |
| **`Scim.USERS_BY_ID`**<br><br>/api/v2/scim/Users/{id} | `GET`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get the Scim User |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="services"></a>`Services`

Import: `from netskope_api.endpoints import Services`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Services.AUTHENTICATION_MTLS`**<br><br>/api/v2/services/authentication/mtls | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List CA certificates |
| **`Services.AUTHENTICATION_MTLS_VALIDATE`**<br><br>/api/v2/services/authentication/mtls/validate | `POST` | `client.post(endpoint, json=...)` | Verify a PEM |
| **`Services.AUTHENTICATION_MTLS_BY_ID`**<br><br>/api/v2/services/authentication/mtls/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a CA certificate |
| **`Services.BANDWIDTHCONTROL_DEPLOY`**<br><br>/api/v2/services/bandwidthcontrol/deploy | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get bandwidth control pending changes |
| **`Services.BANDWIDTHCONTROL_LINKS`**<br><br>/api/v2/services/bandwidthcontrol/links | `POST`<br>`PATCH` | `client.post(endpoint, json=...)`<br>`client.patch(endpoint, json=...)` | Create bandwidth control links |
| **`Services.BANDWIDTHCONTROL_LINKS_DELETELINKS`**<br><br>/api/v2/services/bandwidthcontrol/links/deletelinks | `POST` | `client.post(endpoint, json=...)` | Delete bandwidth control links |
| **`Services.BANDWIDTHCONTROL_LINKS_GETLINKS`**<br><br>/api/v2/services/bandwidthcontrol/links/getlinks | `POST` | `client.post(endpoint, json=...)` | Get bandwidth control links list |
| **`Services.BANDWIDTHCONTROL_LINKS_BY_ID`**<br><br>/api/v2/services/bandwidthcontrol/links/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get bandwidth control link |
| **`Services.BANDWIDTHCONTROL_POLICIES`**<br><br>/api/v2/services/bandwidthcontrol/policies | `POST`<br>`PATCH` | `client.post(endpoint, json=...)`<br>`client.patch(endpoint, json=...)` | Create bandwidth control policies |
| **`Services.BANDWIDTHCONTROL_POLICIES_DELETEPOLICIES`**<br><br>/api/v2/services/bandwidthcontrol/policies/deletepolicies | `POST` | `client.post(endpoint, json=...)` | Delete bandwidth control policies |
| **`Services.BANDWIDTHCONTROL_POLICIES_GETPOLICIES`**<br><br>/api/v2/services/bandwidthcontrol/policies/getpolicies | `POST` | `client.post(endpoint, json=...)` | Get bandwidth control policies list |
| **`Services.BANDWIDTHCONTROL_POLICIES_BY_ID`**<br><br>/api/v2/services/bandwidthcontrol/policies/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get bandwidth control policy |
| **`Services.BANDWIDTHCONTROL_TRAFFICCLASSES`**<br><br>/api/v2/services/bandwidthcontrol/trafficclasses | `GET`<br>`POST`<br>`PATCH` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)`<br>`client.patch(endpoint, json=...)` | Get bandwidth control trafficclasses list |
| **`Services.BANDWIDTHCONTROL_TRAFFICCLASSES_DELETECLASSES`**<br><br>/api/v2/services/bandwidthcontrol/trafficclasses/deleteclasses | `POST` | `client.post(endpoint, json=...)` | Delete bandwidth control trafficclasses |
| **`Services.BANDWIDTHCONTROL_TRAFFICCLASSES_BY_ID`**<br><br>/api/v2/services/bandwidthcontrol/trafficclasses/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get bandwidth control traffic class |
| **`Services.BANDWIDTHCONTROL_TRAFFICCLASSRULES`**<br><br>/api/v2/services/bandwidthcontrol/trafficclassrules | `POST`<br>`PATCH` | `client.post(endpoint, json=...)`<br>`client.patch(endpoint, json=...)` | Create bandwidth control traffic class rules |
| **`Services.BANDWIDTHCONTROL_TRAFFICCLASSRULES_DELETERULES`**<br><br>/api/v2/services/bandwidthcontrol/trafficclassrules/deleterules | `POST` | `client.post(endpoint, json=...)` | Delete bandwidth control traffic class rules |
| **`Services.BANDWIDTHCONTROL_TRAFFICCLASSRULES_GETRULES`**<br><br>/api/v2/services/bandwidthcontrol/trafficclassrules/getrules | `POST` | `client.post(endpoint, json=...)` | Get bandwidth control traffic class rule list |
| **`Services.BANDWIDTHCONTROL_TRAFFICCLASSRULES_BY_ID`**<br><br>/api/v2/services/bandwidthcontrol/trafficclassrules/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get bandwidth control traffic class rule |
| **`Services.CASBINLINE_APPINSTANCE`**<br><br>/api/v2/services/casbinline/appinstance | `POST`<br>`PUT` | `client.post(endpoint, json=...)`<br>`client.put(endpoint, json=...)` | Create or Delete one or multiple app instances |
| **`Services.CASBINLINE_CONSTRAINTS_DEPLOY`**<br><br>/api/v2/services/casbinline/constraints/deploy | `POST` | `client.post(endpoint, json=...)` | Apply (Deploy) Pending Changes for Constraint Profiles based on the profile type. |
| **`Services.CASBINLINE_CONSTRAINTS_GETPENDINGCHANGES`**<br><br>/api/v2/services/casbinline/constraints/getpendingchanges | `POST` | `client.post(endpoint, json=...)` | Get Pending Change Differences for Constraint Profile based on the profile type |
| **`Services.CASBINLINE_CONSTRAINTS_GETPROFILES`**<br><br>/api/v2/services/casbinline/constraints/getprofiles | `POST` | `client.post(endpoint, json=...)` | List All Constraint Profiles based on the profile type. |
| **`Services.CASBINLINE_CONSTRAINTS_STORAGE`**<br><br>/api/v2/services/casbinline/constraints/storage | `POST` | `client.post(endpoint, json=...)` | Create a Storage Constraint Profile |
| **`Services.CASBINLINE_CONSTRAINTS_STORAGE_INSTANCES`**<br><br>/api/v2/services/casbinline/constraints/storage/instances | `GET` | `client.get(endpoint)` | Get list of IaaS instances/accounts for storage constraints. |
| **`Services.CASBINLINE_CONSTRAINTS_STORAGE_INSTANCES_BY_INSTANCE_NAME_BUCKETS`**<br><br>/api/v2/services/casbinline/constraints/storage/instances/{instance_name}/buckets | `GET` | `client.get(endpoint, id=...)` | Get list of buckets for a specific instance/account. |
| **`Services.CASBINLINE_CONSTRAINTS_STORAGE_REGIONS`**<br><br>/api/v2/services/casbinline/constraints/storage/regions | `GET` | `client.get(endpoint)` | Get list of regions in which the storage exists for filtering. |
| **`Services.CASBINLINE_CONSTRAINTS_STORAGE_BY_ID`**<br><br>/api/v2/services/casbinline/constraints/storage/{id} | `PATCH`<br>`DELETE` | `client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Update a Storage Constraint Profile |
| **`Services.CASBINLINE_CONSTRAINTS_USERS`**<br><br>/api/v2/services/casbinline/constraints/users | `POST` | `client.post(endpoint, json=...)` | Create a User Constraint Profile |
| **`Services.CASBINLINE_CONSTRAINTS_USERS_BY_ID`**<br><br>/api/v2/services/casbinline/constraints/users/{id} | `PATCH`<br>`DELETE` | `client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Update a User Constraint Profile |
| **`Services.CASBINLINE_DATA`**<br><br>/api/v2/services/casbinline/data | `GET` | `client.get(endpoint)` | Get data for instance names, IDs, applications, or connector-support apps |
| **`Services.CASBINLINE_GETAPPINSTANCES`**<br><br>/api/v2/services/casbinline/getappinstances | `POST` | `client.post(endpoint, json=...)` | Get the list of app instances with filtering and sorting options |
| **`Services.CASBINLINE_GETDETAILS`**<br><br>/api/v2/services/casbinline/getdetails | `POST` | `client.post(endpoint, json=...)` | Get CASB inline details for instances or constraints |
| **`Services.CASBINLINE_INSTANCESUPPORTEDAPPS`**<br><br>/api/v2/services/casbinline/instancesupportedapps | `GET` | `client.get(endpoint)` | Get the list of instance supported applications |
| **`Services.CASBINLINE_SKOPEIT_GETAPPLICATIONSDATA`**<br><br>/api/v2/services/casbinline/skopeit/getapplicationsdata | `POST` | `client.post(endpoint, json=...)` | Get the list of applications and their app instances data. |
| **`Services.CCI_APP`**<br><br>/api/v2/services/cci/app | `GET` | `client.get(endpoint)` | Get CCI related application information based on the apps/category/ccl/connector/discovered/domain/ids/tag. |
| **`Services.CCI_APP_DETAILS`**<br><br>/api/v2/services/cci/app/details | `GET` | `client.get(endpoint)` | Get the attributes and all the detailed info for an application |
| **`Services.CCI_APPCONNECTORS_ACTIVITIES`**<br><br>/api/v2/services/cci/appconnectors/activities | `GET` | `client.get(endpoint)` | Effective per-activity enablement state for one app connector |
| **`Services.CCI_APPCONNECTORS_DATA`**<br><br>/api/v2/services/cci/appconnectors/data | `GET` | `client.get(endpoint)` | App connector dropdown data for the UI |
| **`Services.CCI_APPCONNECTORS_GETDETAILS`**<br><br>/api/v2/services/cci/appconnectors/getdetails | `POST` | `client.post(endpoint, json=...)` | Filtered, sorted, paginated list of app connectors |
| **`Services.CCI_APPCONNECTORS_SUMMARY`**<br><br>/api/v2/services/cci/appconnectors/summary | `GET` | `client.get(endpoint)` | App connector enablement counts for the tenant |
| **`Services.CCI_APPS_ALL`**<br><br>/api/v2/services/cci/apps/all | `GET` | `client.get(endpoint)` | Get the list of all current_name of the applications. |
| **`Services.CCI_DATA`**<br><br>/api/v2/services/cci/data | `GET` | `client.get(endpoint)` | Get list of CCI related data |
| **`Services.CCI_DOMAIN`**<br><br>/api/v2/services/cci/domain | `GET` | `client.get(endpoint)` | Get the steering & discovery domains for the application/id. |
| **`Services.CCI_MCPSERVER_APP_BY_ID`**<br><br>/api/v2/services/cci/mcpserver/app/{id} | `GET` | `client.get(endpoint, id=...)` | Get the list of mcpserver initial data for filter option. |
| **`Services.CCI_MCPSERVER_GETDETAILS`**<br><br>/api/v2/services/cci/mcpserver/getdetails | `POST` | `client.post(endpoint, json=...)` | Get the list of mcpserver initial data for filter option. |
| **`Services.CCI_MCPSERVER_INIT`**<br><br>/api/v2/services/cci/mcpserver/init | `GET` | `client.get(endpoint)` | Get the list of mcpserver initial data for filter option. |
| **`Services.CCI_PDF`**<br><br>/api/v2/services/cci/pdf | `GET` | `client.get(endpoint)` | Get the CCI pdf report data for the application/id. |
| **`Services.CCI_TAGS`**<br><br>/api/v2/services/cci/tags | `GET`<br>`POST`<br>`DELETE` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)`<br>`client.delete(endpoint)` | Get tags for the list of applications/ids. |
| **`Services.CCI_TAGS_ALL`**<br><br>/api/v2/services/cci/tags/all | `GET` | `client.get(endpoint)` | Get the list of all tag names associated with the tenant. |
| **`Services.CCI_TAGS_RULES`**<br><br>/api/v2/services/cci/tags/rules | `GET` | `client.get(endpoint)` | Get tag_rules associated with the tenant OR get the tag_rules related data for the specific tagname. |
| **`Services.CCI_TAGS_SUPPORTEDATTRIBUTES`**<br><br>/api/v2/services/cci/tags/supportedattributes | `GET` | `client.get(endpoint)` | Get the supported CCI attributes data used for the rule based tags. |
| **`Services.CCI_TAGS_BY_TAG`**<br><br>/api/v2/services/cci/tags/{tag} | `PATCH` | `client.patch(endpoint, id=..., json=...)` | Update existing tag to the list of applications/ids. This API also helps in updating/adding the attribute rules to the static / dynamical... |
| **`Services.CLOUDTAP_USAGE`**<br><br>/api/v2/services/cloudtap/usage | `GET` | `client.get(endpoint)` | Get Cloudtap data transfer usage amount for the tenant, within an interval of dates, and accumulates the result into chunks |
| **`Services.CLOUDTAP_USAGE_SUM`**<br><br>/api/v2/services/cloudtap/usage/sum | `GET` | `client.get(endpoint)` | Get Cloudtap data transfer usage amount for the tenant, within an interval of dates, and accumulates the result |
| **`Services.DLP_APPLIANCE_DETAILS_BY_DEVICESERIAL`**<br><br>/api/v2/services/dlp/appliance/details/{deviceserial} | `GET` | `client.get(endpoint, id=...)` | Get appliance details |
| **`Services.DLP_APPLIANCE_IMAGEOPTIONS`**<br><br>/api/v2/services/dlp/appliance/imageoptions | `GET` | `client.get(endpoint)` | Get appliance image share options |
| **`Services.DLP_APPLIANCE_IMAGES`**<br><br>/api/v2/services/dlp/appliance/images | `POST` | `client.post(endpoint, json=...)` | Share an appliance image |
| **`Services.DLP_APPLIANCE_UPGRADES_BY_DEVICESERIAL`**<br><br>/api/v2/services/dlp/appliance/upgrades/{deviceserial} | `GET`<br>`PUT` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)` | Get appliance upgrade information |
| **`Services.DLP_CLASSIFIERS_CUSTOM`**<br><br>/api/v2/services/dlp/classifiers/custom | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get all custom classifiers |
| **`Services.DLP_CLASSIFIERS_CUSTOM_BY_ID`**<br><br>/api/v2/services/dlp/classifiers/custom/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get single custom classifier by its ID |
| **`Services.DLP_CLASSIFIERS_CUSTOM_BY_ID_FILES`**<br><br>/api/v2/services/dlp/classifiers/custom/{id}/files | `GET`<br>`POST`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.post(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get valid files by classifier ID |
| **`Services.DLP_CLASSIFIERS_CUSTOM_BY_ID_FILES_TEST`**<br><br>/api/v2/services/dlp/classifiers/custom/{id}/files/test | `POST` | `client.post(endpoint, id=..., json=...)` | Upload and test raw file for custom classifier by ID |
| **`Services.DLP_CLASSIFIERS_CUSTOM_BY_ID_FILES_BY_KEY`**<br><br>/api/v2/services/dlp/classifiers/custom/{id}/files/{key} | `DELETE` | `client.delete(endpoint, id=...)` | Delete a file for a custom classifier |
| **`Services.DLP_CLASSIFIERS_CUSTOM_BY_ID_GETUPLOADSTATUS`**<br><br>/api/v2/services/dlp/classifiers/custom/{id}/getuploadstatus | `POST` | `client.post(endpoint, id=..., json=...)` | Check custom classifier artifact upload status with given file name |
| **`Services.DLP_CLASSIFIERS_CUSTOM_BY_ID_HASHES`**<br><br>/api/v2/services/dlp/classifiers/custom/{id}/hashes | `POST` | `client.post(endpoint, id=..., json=...)` | Upload hash file for custom classifier by ID |
| **`Services.DLP_CLASSIFIERS_CUSTOM_BY_ID_MODELEVAL`**<br><br>/api/v2/services/dlp/classifiers/custom/{id}/modeleval | `GET`<br>`POST` | `client.get(endpoint, id=...)`<br>`client.post(endpoint, id=..., json=...)` | Get custom classifier model data |
| **`Services.DLP_CLASSIFIERS_CUSTOM_BY_ID_PROFILES`**<br><br>/api/v2/services/dlp/classifiers/custom/{id}/profiles | `POST` | `client.post(endpoint, id=..., json=...)` | set profiles for a given custom classifier |
| **`Services.DLP_CLASSIFIERS_CUSTOM_BY_ID_RESETEVAL`**<br><br>/api/v2/services/dlp/classifiers/custom/{id}/reseteval | `POST` | `client.post(endpoint, id=..., json=...)` | Reset evaluation quota to default |
| **`Services.DLP_CLASSIFIERS_LLM_FILE_CATEGORIES`**<br><br>/api/v2/services/dlp/classifiers/llm/file/categories | `GET` | `client.get(endpoint)` | Get all LLM predefined categories |
| **`Services.DLP_CLASSIFIERS_PREDEFINED`**<br><br>/api/v2/services/dlp/classifiers/predefined | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | Get all predefined classifiers |
| **`Services.DLP_DATA_ENTITIES`**<br><br>/api/v2/services/dlp/data/entities | `GET` | `client.get(endpoint)` | Retrieve Entity Data |
| **`Services.DLP_DATA_FILECATEGORIES`**<br><br>/api/v2/services/dlp/data/filecategories | `GET` | `client.get(endpoint)` | Retrieve File Categories Data |
| **`Services.DLP_EDM_FILE_APPLY_BY_FILEID`**<br><br>/api/v2/services/dlp/edm/file/apply/{fileid} | `POST` | `client.post(endpoint, id=..., json=...)` | Apply a staged file to an EDM file |
| **`Services.DLP_EDM_FILE_STAGING`**<br><br>/api/v2/services/dlp/edm/file/staging | `POST` | `client.post(endpoint, json=...)` | Create an EDM staging file |
| **`Services.DLP_EDM_FILE_STAGING_LIST`**<br><br>/api/v2/services/dlp/edm/file/staging/list | `GET` | `client.get(endpoint)` | Get all existing staged/staging EDM files |
| **`Services.DLP_EDM_FILE_STAGING_BY_FILEID`**<br><br>/api/v2/services/dlp/edm/file/staging/{fileid} | `GET`<br>`POST`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.post(endpoint, id=..., json=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get status of a staging file |
| **`Services.DLP_EDM_FILES`**<br><br>/api/v2/services/dlp/edm/files | `GET` | `client.get(endpoint)` | Search Edm Files |
| **`Services.DLP_EDM_FILES_UPLOAD`**<br><br>/api/v2/services/dlp/edm/files/upload | `POST` | `client.post(endpoint, json=...)` | Upload Edm File |
| **`Services.DLP_EDM_FILES_BY_ID`**<br><br>/api/v2/services/dlp/edm/files/{id} | `GET`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.delete(endpoint, id=...)` | Retrieve Edm File |
| **`Services.DLP_EDM_FILES_BY_ID_COLUMNGROUPS`**<br><br>/api/v2/services/dlp/edm/files/{id}/columngroups | `GET`<br>`PUT` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)` | Retrieve Edm File Column Group |
| **`Services.DLP_ENTITIES_DATAIDENTIFIERS`**<br><br>/api/v2/services/dlp/entities/dataidentifiers | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Search Data Identifiers |
| **`Services.DLP_ENTITIES_DATAIDENTIFIERS_VALIDATE`**<br><br>/api/v2/services/dlp/entities/dataidentifiers/validate | `POST` | `client.post(endpoint, json=...)` | Validate Regex Pattern |
| **`Services.DLP_ENTITIES_DATAIDENTIFIERS_BY_ID`**<br><br>/api/v2/services/dlp/entities/dataidentifiers/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Retrieve Data Identifier |
| **`Services.DLP_ENTITIES_DICTIONARIES`**<br><br>/api/v2/services/dlp/entities/dictionaries | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Search Dictionaries |
| **`Services.DLP_ENTITIES_DICTIONARIES_DOWNLOAD_BY_ID`**<br><br>/api/v2/services/dlp/entities/dictionaries/download/{id} | `GET` | `client.get(endpoint, id=...)` | Download Dictionary File |
| **`Services.DLP_ENTITIES_DICTIONARIES_BY_ID`**<br><br>/api/v2/services/dlp/entities/dictionaries/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Retrieve Dictionary |
| **`Services.DLP_FILEPROFILES`**<br><br>/api/v2/services/dlp/fileprofiles | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Retrieve File Profiles |
| **`Services.DLP_FILEPROFILES_BY_ID`**<br><br>/api/v2/services/dlp/fileprofiles/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Retrieve File Profile |
| **`Services.DLP_FINGERPRINTS`**<br><br>/api/v2/services/dlp/fingerprints | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get all fingerprint groups |
| **`Services.DLP_FINGERPRINTS_BY_ID`**<br><br>/api/v2/services/dlp/fingerprints/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get single fingerprint group by its ID |
| **`Services.DLP_FINGERPRINTS_BY_ID_FILES`**<br><br>/api/v2/services/dlp/fingerprints/{id}/files | `GET`<br>`POST`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.post(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get valid files by group ID |
| **`Services.DLP_FINGERPRINTS_BY_ID_FILES_TEST`**<br><br>/api/v2/services/dlp/fingerprints/{id}/files/test | `POST` | `client.post(endpoint, id=..., json=...)` | Upload and test a raw file for a fingerprint group by ID |
| **`Services.DLP_FINGERPRINTS_BY_ID_FILES_BY_KEY`**<br><br>/api/v2/services/dlp/fingerprints/{id}/files/{key} | `DELETE` | `client.delete(endpoint, id=...)` | Delete a file for a fingerprint group |
| **`Services.DLP_FINGERPRINTS_BY_ID_GETUPLOADSTATUS`**<br><br>/api/v2/services/dlp/fingerprints/{id}/getuploadstatus | `POST` | `client.post(endpoint, id=..., json=...)` | Check fingerprint artifact upload status with given file name |
| **`Services.DLP_FINGERPRINTS_BY_ID_HASHES`**<br><br>/api/v2/services/dlp/fingerprints/{id}/hashes | `POST` | `client.post(endpoint, id=..., json=...)` | Upload hash file for fingerprint group by ID |
| **`Services.DLP_FINGERPRINTS_BY_ID_PROFILES`**<br><br>/api/v2/services/dlp/fingerprints/{id}/profiles | `POST` | `client.post(endpoint, id=..., json=...)` | set profiles for a given fingeprint group |
| **`Services.DLP_PROFILES`**<br><br>/api/v2/services/dlp/profiles | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Search Dlp Profiles |
| **`Services.DLP_PROFILES_DEPLOY`**<br><br>/api/v2/services/dlp/profiles/deploy | `POST` | `client.post(endpoint, json=...)` | Deploy Pending Changes |
| **`Services.DLP_PROFILES_BY_ID`**<br><br>/api/v2/services/dlp/profiles/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Retrieve Dlp Profile |
| **`Services.DLP_RULES_COLUMNCLASSIFICATION`**<br><br>/api/v2/services/dlp/rules/columnclassification | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Search Dlp Columnclassification Rules |
| **`Services.DLP_RULES_COLUMNCLASSIFICATION_BY_ID`**<br><br>/api/v2/services/dlp/rules/columnclassification/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Retrieve Dlp Column Classification Rule |
| **`Services.DLP_RULES_CONTENT`**<br><br>/api/v2/services/dlp/rules/content | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Search Dlp Content Rules |
| **`Services.DLP_RULES_CONTENT_BY_ID`**<br><br>/api/v2/services/dlp/rules/content/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Retrieve Dlp Content Rule |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="shadowai"></a>`ShadowAi`

Import: `from netskope_api.endpoints import ShadowAi`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`ShadowAi.COLLECTORS`**<br><br>/api/v2/shadowai/collectors | `GET` | `client.get(endpoint)` | List VPE/collector instances |
| **`ShadowAi.COLLECTORS_BY_ID_INSTALL`**<br><br>/api/v2/shadowai/collectors/{id}/install | `GET` | `client.get(endpoint, id=...)` | Get sensor install command for a collector |
| **`ShadowAi.CREDENTIALS`**<br><br>/api/v2/shadowai/credentials | `GET` | `client.get(endpoint)` | List active cluster credentials |
| **`ShadowAi.CREDENTIALS_POLICY`**<br><br>/api/v2/shadowai/credentials/policy | `GET` | `client.get(endpoint)` | Get the tenant cluster credential policy |
| **`ShadowAi.CREDENTIALS_REVOCATIONS`**<br><br>/api/v2/shadowai/credentials/revocations | `POST` | `client.post(endpoint, json=...)` | Create a credential revocation |
| **`ShadowAi.CREDENTIALS_ROTATIONS`**<br><br>/api/v2/shadowai/credentials/rotations | `POST` | `client.post(endpoint, json=...)` | Create a credential rotation |
| **`ShadowAi.CREDENTIALS_BY_ID_REVOCATIONS`**<br><br>/api/v2/shadowai/credentials/{id}/revocations | `POST` | `client.post(endpoint, id=..., json=...)` | Revoke one credential by id |
| **`ShadowAi.SENSORS`**<br><br>/api/v2/shadowai/sensors | `GET` | `client.get(endpoint)` | List sensors (paginated) |
| **`ShadowAi.SENSORS_SUMMARY`**<br><br>/api/v2/shadowai/sensors/summary | `GET` | `client.get(endpoint)` | Get sensor counts grouped by state |
| **`ShadowAi.SENSORS_BY_ID`**<br><br>/api/v2/shadowai/sensors/{id} | `GET` | `client.get(endpoint, id=...)` | Get sensor by ID |
| **`ShadowAi.SENSORS_BY_ID_DECOMMISSION`**<br><br>/api/v2/shadowai/sensors/{id}/decommission | `POST` | `client.post(endpoint, id=..., json=...)` | Decommission a sensor (irreversible) |
| **`ShadowAi.SENSORS_BY_ID_HEALTH`**<br><br>/api/v2/shadowai/sensors/{id}/health | `GET` | `client.get(endpoint, id=...)` | Get sensor health status |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="smtpproxy"></a>`SmtpProxy`

Import: `from netskope_api.endpoints import SmtpProxy`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`SmtpProxy.IPALLOWLIST_VALIDATE`**<br><br>/api/v2/smtpproxy/ipallowlist/validate | `POST` | `client.post(endpoint, json=...)` | Validate IP addresses against shared tenant IPs |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="spm"></a>`Spm`

Import: `from netskope_api.endpoints import Spm`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Spm.STATS_DISCONNECTEDINSTANCES`**<br><br>/api/v2/spm/stats/disconnectedinstances | `GET` | `client.get(endpoint)` | Get disconnected instances count for a tenant |
| **`Spm.BY_APP_PRIVILEGEDPERMISSIONS`**<br><br>/api/v2/spm/{app}/privilegedpermissions | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get privileged permissions for an app |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="steering"></a>`Steering`

Import: `from netskope_api.endpoints import Steering`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Steering.APPS_PRIVATE`**<br><br>/api/v2/steering/apps/private | `GET`<br>`POST`<br>`DELETE` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)`<br>`client.delete(endpoint)` | Get list of private applications |
| **`Steering.APPS_PRIVATE_DISCOVERYSETTINGS`**<br><br>/api/v2/steering/apps/private/discoverysettings | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get App discovery settings for the tenant. |
| **`Steering.APPS_PRIVATE_GETPOLICYINUSE`**<br><br>/api/v2/steering/apps/private/getpolicyinuse | `POST` | `client.post(endpoint, json=...)` | Retrieve number of policy in use for specified private apps |
| **`Steering.APPS_PRIVATE_GETPUBLICHOST`**<br><br>/api/v2/steering/apps/private/getpublichost | `POST` | `client.post(endpoint, json=...)` | Generate public host for a private app based on its host value |
| **`Steering.APPS_PRIVATE_PUBLISHERS`**<br><br>/api/v2/steering/apps/private/publishers | `PUT`<br>`PATCH`<br>`DELETE` | `client.put(endpoint, json=...)`<br>`client.patch(endpoint, json=...)`<br>`client.delete(endpoint)` | Replace private apps and publishers association with the new mapping from the request (bulk operation). |
| **`Steering.APPS_PRIVATE_TAGS`**<br><br>/api/v2/steering/apps/private/tags | `GET`<br>`POST`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)`<br>`client.put(endpoint, json=...)`<br>`client.patch(endpoint, json=...)`<br>`client.delete(endpoint)` | Get list of private app tags |
| **`Steering.APPS_PRIVATE_TAGS_GETPOLICYINUSE`**<br><br>/api/v2/steering/apps/private/tags/getpolicyinuse | `POST` | `client.post(endpoint, json=...)` | Retrieve number of policy in use for specified tags |
| **`Steering.APPS_PRIVATE_TAGS_BY_TAG_ID`**<br><br>/api/v2/steering/apps/private/tags/{tag_id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get private apps associated with tag specified in tag id |
| **`Steering.APPS_PRIVATE_BY_PRIVATE_APP_ID`**<br><br>/api/v2/steering/apps/private/{private_app_id} | `GET`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a private application |
| **`Steering.CLOUDEXPLICITPROXY_HTTPS`**<br><br>/api/v2/steering/cloudexplicitproxy/https | `GET`<br>`PUT` | `client.get(endpoint)`<br>`client.put(endpoint, json=...)` | Get configration for Cloud Explicit Proxy HTTPS |
| **`Steering.EXPRESSCONNECT_SITES`**<br><br>/api/v2/steering/expressconnect/sites | `GET` | `client.get(endpoint)` | Get all Express Connect sites. |
| **`Steering.EXPRESSCONNECT_SITES_BY_SITE_ID`**<br><br>/api/v2/steering/expressconnect/sites/{site_id} | `GET`<br>`PATCH` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)` | Get a Express Connect site. |
| **`Steering.GRE_POPS`**<br><br>/api/v2/steering/gre/pops | `GET` | `client.get(endpoint)` | Get GRE points of presence(POPs) list |
| **`Steering.GRE_POPS_BY_ID`**<br><br>/api/v2/steering/gre/pops/{id} | `GET` | `client.get(endpoint, id=...)` | Get GRE point of presence(POP) |
| **`Steering.GRE_TUNNELS`**<br><br>/api/v2/steering/gre/tunnels | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get GRE tunnels list |
| **`Steering.GRE_TUNNELS_BY_ID`**<br><br>/api/v2/steering/gre/tunnels/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get GRE tunnel |
| **`Steering.IPSEC_POPS`**<br><br>/api/v2/steering/ipsec/pops | `GET` | `client.get(endpoint)` | Get IPSec points of presence(POPs) list |
| **`Steering.IPSEC_POPS_BY_ID`**<br><br>/api/v2/steering/ipsec/pops/{id} | `GET` | `client.get(endpoint, id=...)` | Get IPSec point of presence(POP) |
| **`Steering.IPSEC_TUNNELS`**<br><br>/api/v2/steering/ipsec/tunnels | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Get IPSec tunnels list |
| **`Steering.IPSEC_TUNNELS_BY_ID`**<br><br>/api/v2/steering/ipsec/tunnels/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get IPSec tunnel |
| **`Steering.SECUREREPO_TOKENS`**<br><br>/api/v2/steering/securerepo/tokens | `GET` | `client.get(endpoint)` | Get NPA repository access tokens and domain configuration |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="streamingclient"></a>`StreamingClient`

Import: `from netskope_api.endpoints import StreamingClient`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`StreamingClient.CLIENTS`**<br><br>/api/v2/streamingclient/clients | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Streaming Clients |
| **`StreamingClient.CLIENTS_BY_ID`**<br><br>/api/v2/streamingclient/clients/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a Streaming Client |
| **`StreamingClient.CLIENTS_BY_ID_TOKEN`**<br><br>/api/v2/streamingclient/clients/{id}/token | `GET` | `client.get(endpoint, id=...)` | Get Client JWT Token |
| **`StreamingClient.DESTINATIONS`**<br><br>/api/v2/streamingclient/destinations | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Streaming Destinations |
| **`StreamingClient.DESTINATIONS_BY_ID`**<br><br>/api/v2/streamingclient/destinations/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a Streaming Destination |
| **`StreamingClient.FORMATS`**<br><br>/api/v2/streamingclient/formats | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | Retrieve a list of Formats |
| **`StreamingClient.FORMATS_BY_ID`**<br><br>/api/v2/streamingclient/formats/{id} | `GET`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Retrieve a single Format |
| **`StreamingClient.INSTALLER`**<br><br>/api/v2/streamingclient/installer | `GET` | `client.get(endpoint)` | Get Default Streaming Client Installer |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="templates"></a>`Templates`

Import: `from netskope_api.endpoints import Templates`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Templates.USERNOTIFICATIONS`**<br><br>/api/v2/templates/usernotifications | `GET` | `client.get(endpoint)` | Gets the list of User Notification Template |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="ubadatasvc"></a>`UbaDataSvc`

Import: `from netskope_api.endpoints import UbaDataSvc`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`UbaDataSvc.REPEATABLE_DEMO`**<br><br>/api/v2/ubadatasvc/repeatableDemo | `POST` | `client.post(endpoint, json=...)` | Repeatable Demo trigger operation |
| **`UbaDataSvc.USER_UCI`**<br><br>/api/v2/ubadatasvc/user/uci | `POST` | `client.post(endpoint, json=...)` | Get single user's confidence index |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="ui"></a>`Ui`

Import: `from netskope_api.endpoints import Ui`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Ui.CASBAPI_APPS`**<br><br>/api/v2/ui/casbapi/apps | `GET` | `client.get(endpoint)` | List SaaS Apps that support Next-Gen CASB API Protection |
| **`Ui.CASBAPI_APPS_DATASOURCES`**<br><br>/api/v2/ui/casbapi/apps/datasources | `GET` | `client.get(endpoint)` | Get the dashboard chart data-source registry |
| **`Ui.CASBAPI_APPS_BY_NAME`**<br><br>/api/v2/ui/casbapi/apps/{name} | `GET` | `client.get(endpoint, id=...)` | Get a SaaS App |
| **`Ui.CASBAPI_APPS_BY_NAME_INSTANCES`**<br><br>/api/v2/ui/casbapi/apps/{name}/instances | `GET` | `client.get(endpoint, id=...)` | List SaaS App instances connected to Next-Gen CASB API Protection |
| **`Ui.CASBAPI_APPS_BY_NAME_INSTANCES_BY_INSTANCENAME`**<br><br>/api/v2/ui/casbapi/apps/{name}/instances/{instancename} | `GET` | `client.get(endpoint, id=...)` | Get a SaaS Instance |
| **`Ui.CASBAPI_DASHBOARD`**<br><br>/api/v2/ui/casbapi/dashboard | `POST` | `client.post(endpoint, json=...)` | Get dashboard data for specified resource type and specified chart |
| **`Ui.CASBAPI_DASHBOARD_EXPORT`**<br><br>/api/v2/ui/casbapi/dashboard/export | `GET` | `client.get(endpoint)` | Export dashboard to a PDF file. |
| **`Ui.CASBAPI_DASHBOARD_EXPORT_EMAIL`**<br><br>/api/v2/ui/casbapi/dashboard/export/email | `POST` | `client.post(endpoint, json=...)` | Export dashboard to a PDF file via email. |
| **`Ui.CASBAPI_DASHBOARD_EXPORT_SCHEDULE`**<br><br>/api/v2/ui/casbapi/dashboard/export/schedule | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List dashboard export schedule. |
| **`Ui.CASBAPI_DASHBOARD_EXPORT_SCHEDULE_BY_ID`**<br><br>/api/v2/ui/casbapi/dashboard/export/schedule/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a dashboard export schedule. |
| **`Ui.CASBAPI_INVENTORY_RESOURCES`**<br><br>/api/v2/ui/casbapi/inventory/resources | `GET` | `client.get(endpoint)` | List resources of a resource type |
| **`Ui.CASBAPI_INVENTORY_RESOURCES_COUNT`**<br><br>/api/v2/ui/casbapi/inventory/resources/count | `GET` | `client.get(endpoint)` | Get total count for resources of a resource type |
| **`Ui.CASBAPI_INVENTORY_RESOURCES_EXPORT`**<br><br>/api/v2/ui/casbapi/inventory/resources/export | `GET` | `client.get(endpoint)` | Export resources to a CSV file. |
| **`Ui.CASBAPI_INVENTORY_RESOURCES_FIELDVALUES`**<br><br>/api/v2/ui/casbapi/inventory/resources/fieldvalues | `GET` | `client.get(endpoint)` | Get possible values of a field |
| **`Ui.CASBAPI_INVENTORY_RESOURCES_BY_TYPE_BY_APP_BY_INSTANCE_BY_ID`**<br><br>/api/v2/ui/casbapi/inventory/resources/{type}/{app}/{instance}/{id} | `GET` | `client.get(endpoint, id=...)` | Get details of a single resource |
| **`Ui.CASBAPI_INVENTORY_RESOURCES_BY_TYPE_BY_APP_BY_INSTANCE_BY_ID_DLPVIOLATIONS`**<br><br>/api/v2/ui/casbapi/inventory/resources/{type}/{app}/{instance}/{id}/dlpviolations | `GET` | `client.get(endpoint, id=...)` | Get recent DLP Violations of a resource. |
| **`Ui.CASBAPI_INVENTORY_RESOURCES_BY_TYPE_BY_APP_BY_INSTANCE_BY_ID_EMAILATTACHMENTS`**<br><br>/api/v2/ui/casbapi/inventory/resources/{type}/{app}/{instance}/{id}/emailattachments | `GET` | `client.get(endpoint, id=...)` | Get attachments of a email resource. |
| **`Ui.CASBAPI_INVENTORY_RESOURCES_BY_TYPE_BY_APP_BY_INSTANCE_BY_ID_EMAILEXTERNALDOMAINS`**<br><br>/api/v2/ui/casbapi/inventory/resources/{type}/{app}/{instance}/{id}/emailexternaldomains | `GET` | `client.get(endpoint, id=...)` | Get external domains of a email resource. |
| **`Ui.CASBAPI_INVENTORY_RESOURCES_BY_TYPE_BY_APP_BY_INSTANCE_BY_ID_EMAILRECIPIENTS`**<br><br>/api/v2/ui/casbapi/inventory/resources/{type}/{app}/{instance}/{id}/emailrecipients | `GET` | `client.get(endpoint, id=...)` | Get recipients of a email resource. |
| **`Ui.CASBAPI_INVENTORY_RESOURCES_BY_TYPE_BY_APP_BY_INSTANCE_BY_ID_RECENTACTIVITIES`**<br><br>/api/v2/ui/casbapi/inventory/resources/{type}/{app}/{instance}/{id}/recentactivities | `GET` | `client.get(endpoint, id=...)` | Get recent activities of a resource. |
| **`Ui.CASBAPI_INVENTORY_RESOURCETYPES`**<br><br>/api/v2/ui/casbapi/inventory/resourcetypes | `GET` | `client.get(endpoint)` | List all resource types |
| **`Ui.CASBAPI_INVENTORY_RESOURCETYPES_BY_ID`**<br><br>/api/v2/ui/casbapi/inventory/resourcetypes/{id} | `GET` | `client.get(endpoint, id=...)` | Get details of a resource type |
| **`Ui.CASBAPI_POLICIES_ALERTSCOUNT`**<br><br>/api/v2/ui/casbapi/policies/alertscount | `GET` | `client.get(endpoint)` | Get alerts count for policies. |
| **`Ui.CASBAPI_POLICIES_GETDOMAINS`**<br><br>/api/v2/ui/casbapi/policies/getdomains | `POST` | `client.post(endpoint, json=...)` | Get domains for policy domains filters. |
| **`Ui.CASBAPI_POLICIES_GETUSERNAMES`**<br><br>/api/v2/ui/casbapi/policies/getusernames | `POST` | `client.post(endpoint, json=...)` | Get user names for policy users filters. |
| **`Ui.CASBAPI_USERENTITLEMENT_RETROSCAN`**<br><br>/api/v2/ui/casbapi/userentitlement/retroscan | `GET` | `client.get(endpoint)` | List retroscan usage per each app-instance pair |
| **`Ui.CASBAPI_USERENTITLEMENT_RETROSCAN_EXPORT`**<br><br>/api/v2/ui/casbapi/userentitlement/retroscan/export | `GET` | `client.get(endpoint)` | Export retroscan usage to a CSV file. |
| **`Ui.CASBAPI_USERENTITLEMENT_RETROSCAN_EXPORT_SCHEDULE`**<br><br>/api/v2/ui/casbapi/userentitlement/retroscan/export/schedule | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List Retroscan usage export schedule. |
| **`Ui.CASBAPI_USERENTITLEMENT_RETROSCAN_EXPORT_SCHEDULE_BY_ID`**<br><br>/api/v2/ui/casbapi/userentitlement/retroscan/export/schedule/{id} | `GET`<br>`PUT`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a retroscan usage export schedule. |
| **`Ui.CASBAPI_USERENTITLEMENT_RETROSCAN_BY_APP_EXPORT`**<br><br>/api/v2/ui/casbapi/userentitlement/retroscan/{app}/export | `GET` | `client.get(endpoint, id=...)` | Export retroscan usage on app to a CSV file. |
| **`Ui.CASBAPI_USERENTITLEMENT_USAGEREPORT`**<br><br>/api/v2/ui/casbapi/userentitlement/usagereport | `GET` | `client.get(endpoint)` | List usage report for all app-instance pairs from both Classic/Next Gen |
| **`Ui.CASBAPI_USERENTITLEMENT_USAGEREPORT_EXPORT`**<br><br>/api/v2/ui/casbapi/userentitlement/usagereport/export | `GET` | `client.get(endpoint)` | Export usage report to a CSV file. |
| **`Ui.NOTIFICATIONS`**<br><br>/api/v2/ui/notifications | `GET` | `client.get(endpoint)` | Get user notifications |
| **`Ui.NOTIFICATIONS_DISMISS`**<br><br>/api/v2/ui/notifications/dismiss | `PATCH` | `client.patch(endpoint, json=...)` | Bulk dismiss notifications |
| **`Ui.NOTIFICATIONS_MARKALLREAD`**<br><br>/api/v2/ui/notifications/markallread | `PATCH` | `client.patch(endpoint, json=...)` | Mark all notifications as read for current user |
| **`Ui.NOTIFICATIONS_BY_ID_ACKNOWLEDGE`**<br><br>/api/v2/ui/notifications/{id}/acknowledge | `PATCH` | `client.patch(endpoint, id=..., json=...)` | Acknowledge notification |
| **`Ui.NOTIFICATIONS_BY_ID_DISMISS`**<br><br>/api/v2/ui/notifications/{id}/dismiss | `PATCH` | `client.patch(endpoint, id=..., json=...)` | Dismiss notification |
| **`Ui.NOTIFICATIONS_BY_ID_MARKREAD`**<br><br>/api/v2/ui/notifications/{id}/markread | `PATCH` | `client.patch(endpoint, id=..., json=...)` | Mark notification as read or unread |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="users"></a>`Users`

Import: `from netskope_api.endpoints import Users`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Users.ATTRIBUTES`**<br><br>/api/v2/users/attributes | `GET` | `client.get(endpoint)` | List attribute names and associated values |
| **`Users.ATTRIBUTES_BY_NAME`**<br><br>/api/v2/users/attributes/{name} | `GET` | `client.get(endpoint, id=...)` | Get attribute values associated with a custom attribute name |
| **`Users.COUNTS`**<br><br>/api/v2/users/counts | `GET` | `client.get(endpoint)` | Get count of resources such as users, groups and OUs of a tenant |
| **`Users.GETGROUPS`**<br><br>/api/v2/users/getgroups | `POST` | `client.post(endpoint, json=...)` | Get groups of a tenant with filtering, paging, projections |
| **`Users.GETUSERS`**<br><br>/api/v2/users/getusers | `POST` | `client.post(endpoint, json=...)` | Get users of a tenant with filtering, paging, projections |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="vpe"></a>`Vpe`

Import: `from netskope_api.endpoints import Vpe`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`Vpe.GROUPS`**<br><br>/api/v2/vpe/groups | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List VPE groups |
| **`Vpe.GROUPS_BY_ID`**<br><br>/api/v2/vpe/groups/{id} | `GET`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a VPE group |
| **`Vpe.IMAGES_BY_HYPERVISOR`**<br><br>/api/v2/vpe/images/{hypervisor} | `GET` | `client.get(endpoint, id=...)` | List available VPE images |
| **`Vpe.IMAGES_BY_HYPERVISOR_BY_VERSION`**<br><br>/api/v2/vpe/images/{hypervisor}/{version} | `GET` | `client.get(endpoint, id=...)` | Download a VPE image |
| **`Vpe.NODES`**<br><br>/api/v2/vpe/nodes | `GET` | `client.get(endpoint)` | List VPE nodes |
| **`Vpe.NODES_BY_ID`**<br><br>/api/v2/vpe/nodes/{id} | `GET`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a VPE node |
| **`Vpe.PLATFORMTEMPLATES`**<br><br>/api/v2/vpe/platformtemplates | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List VPE platform templates |
| **`Vpe.PLATFORMTEMPLATES_BY_ID`**<br><br>/api/v2/vpe/platformtemplates/{id} | `GET`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a VPE platform template |
| **`Vpe.SERVICETEMPLATEMETAS`**<br><br>/api/v2/vpe/servicetemplatemetas | `GET` | `client.get(endpoint)` | List all VPE service template metas |
| **`Vpe.SERVICETEMPLATES`**<br><br>/api/v2/vpe/servicetemplates | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List VPE service templates |
| **`Vpe.SERVICETEMPLATES_BY_ID`**<br><br>/api/v2/vpe/servicetemplates/{id} | `GET`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a VPE service template |
| **`Vpe.TOKENS`**<br><br>/api/v2/vpe/tokens | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List VPE registration tokens |
| **`Vpe.TOKENS_BY_ID`**<br><br>/api/v2/vpe/tokens/{id} | `DELETE` | `client.delete(endpoint, id=...)` | Delete (revoke) a VPE registration token |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---

### <a id="vpemanager"></a>`VpeManager`

Import: `from netskope_api.endpoints import VpeManager`

| Endpoint | Supported Methods | Method Signatures | Description |
| --- | :--- | :--- | --- |
| **`VpeManager.GROUPS`**<br><br>/api/v2/vpemanager/groups | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List VPE groups |
| **`VpeManager.GROUPS_BY_ID`**<br><br>/api/v2/vpemanager/groups/{id} | `GET`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a VPE group |
| **`VpeManager.IMAGES_BY_HYPERVISOR`**<br><br>/api/v2/vpemanager/images/{hypervisor} | `GET` | `client.get(endpoint, id=...)` | List available VPE images |
| **`VpeManager.IMAGES_BY_HYPERVISOR_BY_VERSION`**<br><br>/api/v2/vpemanager/images/{hypervisor}/{version} | `GET` | `client.get(endpoint, id=...)` | Download a VPE image |
| **`VpeManager.NODES`**<br><br>/api/v2/vpemanager/nodes | `GET` | `client.get(endpoint)` | List VPE nodes |
| **`VpeManager.NODES_BY_ID`**<br><br>/api/v2/vpemanager/nodes/{id} | `GET`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a VPE node |
| **`VpeManager.PLATFORMTEMPLATES`**<br><br>/api/v2/vpemanager/platformtemplates | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List VPE platform templates |
| **`VpeManager.PLATFORMTEMPLATES_BY_ID`**<br><br>/api/v2/vpemanager/platformtemplates/{id} | `GET`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a VPE platform template |
| **`VpeManager.SERVICETEMPLATEMETAS`**<br><br>/api/v2/vpemanager/servicetemplatemetas | `GET` | `client.get(endpoint)` | List all VPE service template metas |
| **`VpeManager.SERVICETEMPLATES`**<br><br>/api/v2/vpemanager/servicetemplates | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List VPE service templates |
| **`VpeManager.SERVICETEMPLATES_BY_ID`**<br><br>/api/v2/vpemanager/servicetemplates/{id} | `GET`<br>`PUT`<br>`PATCH`<br>`DELETE` | `client.get(endpoint, id=...)`<br>`client.put(endpoint, id=..., json=...)`<br>`client.patch(endpoint, id=..., json=...)`<br>`client.delete(endpoint, id=...)` | Get a VPE service template |
| **`VpeManager.TOKENS`**<br><br>/api/v2/vpemanager/tokens | `GET`<br>`POST` | `client.get(endpoint)`<br>`client.post(endpoint, json=...)` | List VPE registration tokens |
| **`VpeManager.TOKENS_BY_ID`**<br><br>/api/v2/vpemanager/tokens/{id} | `DELETE` | `client.delete(endpoint, id=...)` | Delete (revoke) a VPE registration token |

[↑ Back to Table of Domains](#table-of-domains) &nbsp;•&nbsp; [↑ Back to Top](#top)

---
