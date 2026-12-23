# ADR 0003 — Shared UI and SDK Repositories

- **Status:** Accepted

## Decision

Maintain exactly two shared implementation repositories under `OpenAstronautics`, both licensed under Apache-2.0:

- **`OpenAstronautics/ait-ui`** (`@ait/ait-ui`): Domain-neutral React interface primitives, theme tokens, and desktop chrome components.
- **`OpenAstronautics/ait-sdk`** (`@ait/ait-sdk` and Rust crate `ait-sdk-host`): Typed platform capability adapters, window/desktop contracts, and Windows native process/file-grant/preflight helpers.

Shared packages are distributed as versioned GitHub Release archives (`.tgz` and `.crate`) accompanied by SHA-256 checksums and exact public Git commit provenance. Applications pin exact package versions and digests in their own repositories and verify them before building. Product domain logic and service protocols remain strictly inside product repositories.
