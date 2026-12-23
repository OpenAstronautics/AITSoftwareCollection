# Repository Standard

Use kebab-case for product and library repositories (`ait-pulse`, `ait-toolbox`, `ait-ui`, `ait-sdk`). The top-level collection uses `AITSoftwareCollection` ([ADR 0002](../decisions/0002-collection-repository-name.md)).

Every repository provides:

- `LICENSE` (Apache-2.0) and `NOTICE`.
- Bilingual `README.md` and `README.zh-CN.md`.
- Repository-scoped `AGENTS.md` and `ARCHITECTURE.md` pinning the Collection standards commit.
- Independent reproducible builds, lockfiles, and synthetic test fixtures.
- Clean `.gitignore` excluding build outputs, caches, databases, logs, and credentials.

## Shared packages

Applications consume released `@ait/ait-ui`, `@ait/ait-sdk`, and `ait-sdk-host` archives pinned by version, source commit, SHA-256 digest, and lockfile integrity. See [ADR 0003](../decisions/0003-shared-ui-sdk-boundaries.md).
