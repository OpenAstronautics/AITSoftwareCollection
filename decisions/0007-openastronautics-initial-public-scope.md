# ADR 0007 — OpenAstronautics Initial Public Scope

- **Status:** Accepted
- **Date:** 2026-12-24

## Decision

Establish the initial public release under the `OpenAstronautics` GitHub organization with exactly five independent repositories licensed under Apache-2.0:

1. `OpenAstronautics/AITSoftwareCollection` — homepage, AIT-4L standards, registries, and compatibility matrix.
2. `OpenAstronautics/ait-pulse` — L2 test-day coordination application (Control console, Server manager, read-only Board).
3. `OpenAstronautics/ait-toolbox` — L1 Windows launcher for manually registering and launching installed AIT Pulse desktop applications.
4. `OpenAstronautics/ait-ui` — shared React UI library (`@ait/ait-ui`).
5. `OpenAstronautics/ait-sdk` — shared platform SDK (`@ait/ait-sdk`) and Windows host crate (`ait-sdk-host`).

Future applications join the collection only through explicit review with independent repositories, synthetic demos, reproducible builds, and clear license boundaries.
