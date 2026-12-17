# nexus-python-client
Nexus Python Client provides automatically generated Python tools for accessing the DeepLynx Nexus data warehouse through its application programming interface. The package supports both Nexus API version 1 and version 2, letting users work with Nexus data directly from Python.

This repository contains an interim generated Python client. The source packages are generated
from the Nexus OpenAPI documents with `openapi-python-client`. Generated API and model modules
should not be hand-edited here: if the client shape is wrong, fix the Nexus API/OpenAPI contract
or the generator configuration, then regenerate. The one exception is a small set of documented
runtime compatibility patches, listed in
[NEXUS_OPENAPI_PROVENANCE.md](https://github.com/idaholab/nexus-python-client/blob/main/NEXUS_OPENAPI_PROVENANCE.md),
which will be removed once Nexus publishes corrected OpenAPI response schemas.

## Install

Install from PyPI:

```bash
python -m pip install deeplynx-nexus-client
```

To install the development version directly from GitHub:

```bash
python -m pip install "git+https://github.com/idaholab/nexus-python-client.git"
```

Or install from a local clone:

```bash
git clone https://github.com/idaholab/nexus-python-client.git
cd nexus-python-client
python -m pip install .
```

## Basic Usage

The distribution includes separate generated namespaces for both Nexus API versions:

- `deeplynx_nexus_client` targets Nexus V1 and preserves the existing import path.
- `deeplynx_nexus_v2_client` targets Nexus V2.

Set `base_url` to the matching versioned API root. Do not include the version a second
time in individual operation calls.

### V1

```python
from deeplynx_nexus_client import AuthenticatedClient
from deeplynx_nexus_client.api.organization import api_get_all_organizations

client = AuthenticatedClient(
    base_url="http://localhost:5000/api/v1",
    token="your-bearer-token",
    raise_on_unexpected_status=False,
)

response = api_get_all_organizations.sync_detailed(client=client, hide_archived=True)
if response.status_code != 200:
    raise RuntimeError(response.content.decode("utf-8"))

for organization in response.parsed or []:
    print(organization.id, organization.name)
```

### V2

```python
from deeplynx_nexus_v2_client import AuthenticatedClient
from deeplynx_nexus_v2_client.api.organization import api_get_all_organizations

client = AuthenticatedClient(
    base_url="http://localhost:5000/api/v2",
    token="your-bearer-token",
    raise_on_unexpected_status=False,
)

response = api_get_all_organizations.sync_detailed(
    client=client,
    hide_archived=True,
    page_number=1,
    page_size=100,
)
if response.status_code != 200:
    raise RuntimeError(response.content.decode("utf-8"))
```

For local auth-disabled development, use any non-empty token value:

```python
client = AuthenticatedClient(
    base_url="http://localhost:5000/api/v1",
    token="local-dev-auth-disabled",
    raise_on_unexpected_status=False,
)
```

## Examples

Run the quickstart example against a local auth-disabled Nexus API:

```bash
NEXUS_URL=http://localhost:5000/api/v1 \
NEXUS_ALLOW_AUTH_DISABLED=true \
python examples/quickstart.py
```

Use an existing bearer token:

```bash
NEXUS_URL=https://your-nexus-host/api/v1 \
NEXUS_AUTH_TOKEN=... \
python examples/quickstart.py
```

Use an API key and secret:

```bash
NEXUS_URL=https://your-nexus-host/api/v1 \
NEXUS_API_KEY=... \
NEXUS_API_SECRET=... \
python examples/quickstart.py
```

The example is read-only by default. To run the write workflow, provide an existing
organization and project:

```bash
NEXUS_ORG_ID=1 \
NEXUS_PROJECT_ID=1 \
NEXUS_ALLOW_AUTH_DISABLED=true \
python examples/quickstart.py
```

Created example resources are cleaned up by default. Set `NEXUS_EXAMPLE_CLEANUP=false`
to leave them in place for inspection.

## Versions

The version number mirrors the DeepLynx Nexus release the client was generated from. In
`0.8.0.0`, `0.8.0` is the Nexus release and the fourth number is the revision of this client for
that release. A new revision for the same Nexus release (for example a fix to the compatibility
patches) increases the fourth number; a new Nexus release starts again at its own version, for
example `0.9.0.0`. A suffix such as `rc1` marks a release candidate, which installers skip unless
asked for pre-releases (`pip install --pre`) or given an exact version.

## Release Provenance

This release is `deeplynx-nexus-client==0.8.0.1`, generated from Nexus `0.8.0`. It has the same
generated code as `0.8.0.0`; the only change is that two requirements are wider: `httpx` now
allows 0.29 (`httpx>=0.23.0,<0.30.0`) and `python-dateutil` has no upper limit
(`python-dateutil>=2.8.0`).

See [NEXUS_OPENAPI_PROVENANCE.md](https://github.com/idaholab/nexus-python-client/blob/main/NEXUS_OPENAPI_PROVENANCE.md)
for the Nexus tag and commit, OpenAPI document hashes, validation mode, and the compatibility
patches used to generate this interim client.

## License

Released under the MIT License; see
[LICENSE](https://github.com/idaholab/nexus-python-client/blob/main/LICENSE) and
[NOTICE.txt](https://github.com/idaholab/nexus-python-client/blob/main/NOTICE.txt). Every
Python source file carries the Battelle Energy Alliance, LLC copyright header.
