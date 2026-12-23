# AIT Application Architecture

Standards version 0.3.0.

## Product scope levels

| Level | Use when | Usual composition |
| --- | --- | --- |
| [L1 Micro App](MICRO-APP.md) | One focused task with bounded local state (e.g., AIT Toolbox). | Web UI, optional Tauri host, narrow native operations. |
| [L2 Engineering App](ENGINEERING-APP.md) | A focused engineering workflow with file exchange or durable local persistence (e.g., AIT Pulse). | Shared Web UI, Tauri host, optional local service and SQLite. |
| [L3 Engineering Workbench](ENGINEERING-WORKBENCH.md) | Multi-project lifecycle, substantial compute, candidate revisions, and independent validation. | Shared Web UI, Tauri host, modular service, transactional storage. |

Start at L1. Choose L2 when durable workflow state, multi-role coordination, or domain file exchange is needed. Choose L3 when multi-project compute and independent validation share versioned state. Record measured dependencies and operational constraints. Use a [platform exception](PLATFORM-EXCEPTIONS.md) when target OS or specialist native integration requires a different stack.

## Implementation responsibilities

The L1–L3 levels above describe product scope. They are independent of the four implementation responsibilities in the normative [AIT Four-Layer Application Architecture Standard (AIT-4L)](../standards/FOUR-LAYER-APPLICATION-ARCHITECTURE.md):

- **PRODUCT** — product pages, domain workflows, services, data, and business authorization.
- **UI** — reusable, domain-neutral interface components and shell behavior (`ait-ui`).
- **PLATFORM** — typed cross-platform contracts and Web/Desktop adapters (`ait-sdk`).
- **HOST** — narrow OS-specific implementations such as Tauri/Rust and native Windows operations.

A product can apply all four responsibilities without creating four separate packages. Web-only products may omit HOST. Each product maintains a real source-path mapping in its own `ARCHITECTURE.md`. See [shared UI and SDK boundaries](../decisions/0003-shared-ui-sdk-boundaries.md) and the [platform adapter contract](../standards/PLATFORM-ADAPTER-CONTRACT.md).
