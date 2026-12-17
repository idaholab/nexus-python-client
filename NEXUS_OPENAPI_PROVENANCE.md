# Nexus OpenAPI Provenance

## Package

- Distribution: `deeplynx-nexus-client`
- V1 import package: `deeplynx_nexus_client`
- V2 import package: `deeplynx_nexus_v2_client`
- Version: `0.8.0.1` (Nexus `0.8.0`, client revision 1). The generated code is the same as in
  `0.8.0.0` and the release candidate `0.8.0.0rc1`. The only changes from `0.8.0.0` are two
  requirements in `pyproject.toml`, both defaults of the openapi-python-client 0.28.4 template:
  `httpx` widened from `>=0.23.0,<0.29.0` to `>=0.23.0,<0.30.0` (so the package installs next to
  `httpx` 0.29), and `python-dateutil` from `>=2.8.0,<3.0.0` to `>=2.8.0` (3.0.0 and 4.0.0 exist).
- Generated at: `2026-09-30T18:25:11Z`. The same generated code was first distributed as the
  interim version `2026.9.30a1`, which sorts higher than `0.8.0.0`; a pip environment that
  has that interim version installed must uninstall it before installing this release.
- Generator: `openapi-python-client 0.28.4`

## Inputs

- Nexus tag: `0.8.0`
- Nexus commit: `7a3e359421245b4d84d8fc5c5da5fd681fcdd4c9`

## OpenAPI Artifacts

- Raw V1 SHA-256: `c3bf1a8319b42102b8bb491d11ec76d85f9e9b6f22ffb1732a17d377dfa20e7c`
- Prepared V1 SHA-256: `c58ee82556d53140ad22c9e0d16899b8dcb7e015b28a90da3199c29f04eaf2b2`
- Raw V2 SHA-256: `0109eba6971228c6260bb65d01c64db323db78bab1f2c6bbc2b0c56ae0373f32`
- Prepared V2 SHA-256: `228548e845be6783cca06fe521fc91c080403119d2e37b3b017665b8f7a3ac64`

The prepared documents remove the matching `/api/v1` or `/api/v2` prefix from every
operation path and append it to each server URL. This preserves the established client
usage in which callers pass a versioned `base_url` while keeping V1 and V2 in separate
generated Python namespaces.

## Validation

- Both OpenAPI documents were generated from the exact Nexus `0.8.0` source tree.
- Both Python namespaces were generated without generator warnings.
- Static import, compile, package metadata, and wheel/sdist checks passed before tagging.
- Live contract tests ran against a local Docker build of Nexus `0.8.0` with backend
  authentication disabled. With the documented compatibility overlay, V1 completed
  with 35 passed and 1 expected failure; V2 completed with 33 passed, 2 expected
  version-specific skips, and 1 expected failure.

The V1 and V2 contracts differ materially. V1 contains 343 operations and V2 contains
368 operations, including 36 V2-only and 11 V1-only operation IDs. Consumers should
import the namespace matching the API version they call.

## Nexus 0.8.0 Runtime Compatibility

Live testing found several responses that do not match the generated OpenAPI schemas.
This interim release includes focused compatibility patches so those responses remain
usable without changing the generated public method signatures:

- V1 and V2 `UserResponseDto.last_login` accept JSON `null`.
- V1 and V2 query pagination models normalize `items: null` to an empty list.
- V2 OAuth application listing, record filtering, advanced queries, records by tag,
  and historical-record listing accept either the documented array or the pagination
  envelope returned by Nexus `0.8.0`. Pagination envelopes are unwrapped to their
  `items` arrays to preserve the generated return types.

These changes should be removed after Nexus publishes corrected OpenAPI response
schemas. Project unarchive remains a Nexus `0.8.0` backend issue: an archive followed
by an unarchive returns `400` because the archived project is not found during request
processing. The client cannot safely compensate for that behavior.

## Post-generation changes

After generation (and after the compatibility patches above), a copyright header,
`# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.`, was added at the
top of every Python source file. It is a comment and does not change behavior.
