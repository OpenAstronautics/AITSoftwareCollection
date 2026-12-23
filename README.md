<p align="center">
  <img src="assets/collection-logo.svg" width="144" height="144" alt="AIT Software Collection Logo">
</p>

<h1 align="center">AIT Software Collection</h1>
<p align="center">Open-source software and engineering tools for astronautics — local-first test-day scheduling and progress display</p>

<p align="center">
  <a href="architecture/AIT-APPLICATION-ARCHITECTURE.md"><img src="assets/badges/architecture.svg" alt="Application architecture · v0.3.0"></a>
  <a href="registry/PRODUCT-MATRIX.md"><img src="assets/badges/registry.svg" alt="Product registry · L1–L3"></a>
  <a href="registry/COMPATIBILITY-MATRIX.md"><img src="assets/badges/compatibility.svg" alt="Compatibility · Windows and Web"></a>
</p>

<p align="center">
  English · <a href="README.zh-CN.md">简体中文</a>
</p>

**AIT Software Collection** provides local-first schedule coordination and live progress display tools for test teams, maintained under [OpenAstronautics](https://github.com/OpenAstronautics).

## Quick start

1. **Try AIT Pulse** — Open the Pulse Control console, load the built-in synthetic demo, and explore task intervals, multi-unit participation, and live status updates.
2. **Connect a live Board (optional)** — For multi-operator collaboration or a second screen, configure **AIT Pulse Server** and the read-only **AIT Pulse Board** using the deployment guide in [`ait-pulse`](https://github.com/OpenAstronautics/ait-pulse).
3. **Use AIT Toolbox (optional)** — Register already-installed Pulse desktop executables on Windows and launch them with explicit confirmation from the window or system tray via [`ait-toolbox`](https://github.com/OpenAstronautics/ait-toolbox).

End users can run AIT Pulse directly without installing AIT Toolbox, cloning this collection, or compiling shared libraries.

## Applications and shared libraries

| Repository | Scope | Role |
| --- | --- | --- |
| [`OpenAstronautics/ait-pulse`](https://github.com/OpenAstronautics/ait-pulse) | L2 · Engineering App | Core application: Control console, Server manager, and read-only Board sharing one version and release cadence. |
| [`OpenAstronautics/ait-toolbox`](https://github.com/OpenAstronautics/ait-toolbox) | L1 · Micro App | Optional Windows launcher for manually registering, fingerprint-verifying, and launching installed AIT Pulse desktop applications. |
| [`OpenAstronautics/ait-ui`](https://github.com/OpenAstronautics/ait-ui) | UI Layer | Reusable, domain-neutral React components, theme tokens, and desktop chrome primitives (`@ait/ait-ui`). |
| [`OpenAstronautics/ait-sdk`](https://github.com/OpenAstronautics/ait-sdk) | PLATFORM / HOST Layer | Typed platform capability contracts (`@ait/ait-sdk`) and Windows native host primitives (`ait-sdk-host`). |

See [Product matrix](registry/PRODUCT-MATRIX.md), [Compatibility matrix](registry/COMPATIBILITY-MATRIX.md), [Application registry](registry/applications.json), and [Shared foundation lock](registry/shared-foundation.json).

## Four-layer implementation architecture (AIT-4L)

All AIT repositories follow two independent classification axes:

- **Product scope levels (L1–L3)**: [L1 Micro App](architecture/MICRO-APP.md), [L2 Engineering App](architecture/ENGINEERING-APP.md), [L3 Engineering Workbench](architecture/ENGINEERING-WORKBENCH.md).
- **Implementation layers (AIT-4L)**: **PRODUCT / UI / PLATFORM / HOST** responsibility boundaries.

Start with the [normative AIT-4L standard](standards/FOUR-LAYER-APPLICATION-ARCHITECTURE.md), [AIT Application Architecture](architecture/AIT-APPLICATION-ARCHITECTURE.md), [ADR 0005](decisions/0005-four-layer-application-architecture.md), and [product architecture template](templates/product-architecture/ARCHITECTURE.md).

## Shared standards and decisions

Current standards version **0.3.0**. Product and library repositories pin this collection by immutable Git commit and build independently.

- **Architecture** · [AIT-4L standard](standards/FOUR-LAYER-APPLICATION-ARCHITECTURE.md) · [Application architecture](architecture/AIT-APPLICATION-ARCHITECTURE.md) · [Platform exceptions](architecture/PLATFORM-EXCEPTIONS.md)
- **Interface & shell** · [UI/UX standard](standards/UI-UX-STANDARD.md) · [Tauri desktop UI contract](standards/TAURI-DESKTOP-UI-CONTRACT.md) · [Desktop profiles](standards/tauri-desktop-profiles.json) · [README standard](standards/README-STANDARD.md)
- **Platform & delivery** · [Desktop and Web](standards/DESKTOP-WEB-STANDARD.md) · [Platform adapter contract](standards/PLATFORM-ADAPTER-CONTRACT.md) · [Offline deployment](standards/OFFLINE-DEPLOYMENT-STANDARD.md) · [Repository standard](standards/REPOSITORY-STANDARD.md)
- **Security & release** · [Security standard](standards/SECURITY-STANDARD.md) · [Release standard](standards/RELEASE-STANDARD.md) · [Qualification standard](standards/QUALIFICATION-STANDARD.md)
- **Decisions (ADRs)** · [0001 Boundaries](decisions/0001-collection-and-product-boundaries.md) · [0002 Naming](decisions/0002-collection-repository-name.md) · [0003 Shared UI & SDK](decisions/0003-shared-ui-sdk-boundaries.md) · [0004 Appearance](decisions/0004-system-appearance.md) · [0005 AIT-4L](decisions/0005-four-layer-application-architecture.md) · [0006 Desktop shell](decisions/0006-tauri-desktop-shell.md) · [0007 Public scope](decisions/0007-openastronautics-initial-public-scope.md)

## Validation

```bash
python scripts/validate_registry.py
python scripts/check_docs.py .
python scripts/check_desktop_contract.py
```

## Status

Initial public baseline (**standards v0.3.0**) under [OpenAstronautics](https://github.com/OpenAstronautics), registering two applications (`ait-pulse` and `ait-toolbox`) and two shared libraries (`ait-ui` and `ait-sdk`). Compatibility entries are recorded per verified source commit and artifact digest. Unsigned engineering releases are explicitly labeled in each product repository.

## License and data boundary

Licensed under the [Apache License, Version 2.0](LICENSE). See [NOTICE](NOTICE).

This repository holds architecture standards, registries, compatibility records, templates, and brand assets — no runtime binaries or operational telemetry. All examples, fixtures, and documentation use synthetic data only. Never submit real mission schedules, credentials, or restricted organizational data.

[Application icon family](design/icon-family/README.md) · [Windows ICO set](design/icon-family/windows/README.md)
