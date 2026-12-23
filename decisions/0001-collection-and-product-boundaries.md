# ADR 0001 — Collection and Product Boundaries

- **Status:** Accepted

## Decision

`AITSoftwareCollection` owns cross-repository architecture standards, product/library registries, compatibility records, templates, and shared design guidelines. Individual product and library repositories own source implementation, dependency locks, CI, versioning, releases, and verification.

Products reference an immutable Collection commit and remain independently buildable and runnable. Monorepos and Git submodules are avoided so each application and library evolves on its own release cadence.
