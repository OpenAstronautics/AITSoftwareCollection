# Product Architecture

> Copy this file into the product repository as ARCHITECTURE.md. Replace every placeholder. Pin the normative AIT-4L standard to an immutable Collection commit.

## Product identity

- Product:
- Product level: L1 / L2 / L3
- Repository:
- Current main SHA:
- Supported editions: Web / LocalWeb / Desktop / Portable / Legacy
- License and visibility:
- AIT-4L standard commit:

## Layer map

| AIT-4L layer | Actual source paths/packages/services | Owner | Notes |
|---|---|---|---|
| PRODUCT | | Product repository | Product pages, domain, services, persistence |
| UI | | ait-ui or public/local equivalent | Generic interface only |
| PLATFORM | | ait-sdk or public/local adapter | Typed contracts and adapters |
| HOST | | Tauri/Rust/native or N/A | OS-specific implementation |

## Runtime and data flow

Describe Web, LocalWeb, Desktop and Legacy entry points. Identify the frontend build, API/service boundary, storage owner, adapter selection, native IPC, Sidecar lifecycle, and data trust boundaries.

## Product invariants

List the domain rules, authorization decisions, data integrity constraints, and recovery guarantees that must remain identical across editions.

## Exceptions

| Exception | Requirement | Evidence | Scope | Review trigger |
|---|---|---|---|---|
| None / record each exception | | | | |

## Verification

List the exact commands and tests for changed layers. Distinguish deterministic tests, packaged native tests, external platform qualification, and release qualification.
