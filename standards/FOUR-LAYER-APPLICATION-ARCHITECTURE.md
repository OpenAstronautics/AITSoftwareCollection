# AIT Four-Layer Application Architecture Standard (AIT-4L)

**Standards version:** 0.3.0  
**Status:** Normative  
**Applies to:** OpenAstronautics AIT Software Collection applications and shared libraries, subject to documented platform exceptions.

## 1. Purpose

AIT-4L defines where product behavior, reusable interface components, cross-platform contracts, and operating-system-specific implementations belong. Its purpose is to keep Web and Desktop surfaces aligned on one product implementation wherever practical, reduce duplicate UI and platform code, and prevent ordinary product changes from spreading across shared libraries and native hosts unnecessarily.

AIT-4L is an architecture and dependency standard. It is not a new framework, monorepo, runtime, or requirement to create four packages in every repository.

## 2. Two independent classification axes

- **Product levels L1–L3** describe product scope and workflow complexity: Micro App, Engineering App, and Engineering Workbench.
- **AIT-4L implementation layers** describe code ownership and dependency boundaries: PRODUCT, UI, PLATFORM, and HOST.

These axes are independent. An L1 Micro App can use all four responsibilities, while a Web-only product may omit HOST.

## 3. The four implementation layers

| Layer | Ownership | Belongs here | Does not belong here |
| --- | --- | --- | --- |
| **PRODUCT** | Individual product repository | Product-specific pages and workflows, domain rules, state, data models, validation, persistence, application services, product APIs, and product-specific authorization decisions | Generic cross-product shell components, reusable OS primitives, direct OS API calls from UI pages |
| **UI** | Shared interface library (`OpenAstronautics/ait-ui`) | Design tokens, accessible generic controls, workbench shell, navigation, title/status bars, panels, command surfaces, theme primitives, reusable layout and interaction behavior | Product domain rules, product persistence, native OS calls, product-specific service protocols |
| **PLATFORM** | Shared platform library (`OpenAstronautics/ait-sdk`) | Typed capability contracts, Web/Desktop adapter interfaces, typed errors and outcomes, file/directory grant semantics, transport abstractions, readiness and lifecycle contracts, reusable diagnostics | Product business logic, product UI, arbitrary shell/file/network proxying |
| **HOST** | Product desktop host and shared native primitives (`ait-sdk-host`) | Tauri/Rust integration, OS APIs, native dialogs, tray, windows, process supervision, and narrow native command handlers | Product domain decisions, business validation, UI composition, unrestricted shell or filesystem access |

### 3.1 PRODUCT

PRODUCT owns the behavior that makes the application a particular AIT product: product-specific pages, local services, domain models, databases, import/export rules, and business authorization. A product page composes generic UI components and calls typed PLATFORM contracts rather than invoking OS APIs directly.

### 3.2 UI

UI owns reusable, domain-neutral interface behavior implemented in `OpenAstronautics/ait-ui`. Components receive product data and callbacks through explicit props or typed interfaces and never import product modules, reach into product databases, start sidecars, or decide product permissions.

### 3.3 PLATFORM

PLATFORM owns cross-platform contracts and reusable adapter behavior implemented in `OpenAstronautics/ait-sdk`. Contracts represent capabilities and outcomes explicitly (`supported`, `unsupported`, `cancelled`, `denied`, `stale`, `failed` where applicable). Product services, domain endpoints, and business authorization remain PRODUCT responsibilities.

### 3.4 HOST

HOST owns the smallest possible operating-system-specific implementation. Tauri 2 with Rust is the default Desktop host for React/Web applications. HOST operations must be typed, allowlisted, bounded, and attributable to the invoking window/role. File and directory grants are scoped to an exact subject, operation, and lifetime. Process launches verify executable identity and manage lifecycle cleanup.

## 4. Dependency and trust rules

```text
PRODUCT ───────► UI
   │
   └──────────► PLATFORM contracts ◄──────── HOST implementation
```

| From | To | Rule |
| --- | --- | --- |
| PRODUCT | UI | Allowed; consume generic shared components |
| PRODUCT | PLATFORM | Allowed; use typed product-facing contracts |
| HOST | PLATFORM | Allowed; implement the relevant contracts |
| UI | PRODUCT | Forbidden |
| UI | HOST | Forbidden |
| UI | PLATFORM implementation | Forbidden; UI remains platform-neutral |
| PLATFORM | PRODUCT | Forbidden |
| PRODUCT | HOST internals or OS APIs | Forbidden |

Additional rules:

1. Product-specific API schemas, data formats, database models, and service authorization remain in the product repository.
2. Native commands must be narrow, typed, allowlisted, and validated at the product/host boundary.
3. Renderer visibility or disabled buttons are not authorization; the authoritative service or HOST enforces every grant.
4. Shared packages must not accumulate product-specific logic.
5. Adding another shared UI, SDK, contract, or runtime repository requires an ADR.

## 5. Web and Desktop parity

- Maintain one PRODUCT implementation where workflows are shared across surfaces.
- Build frontend assets once per edition and verify exact asset digests.
- Declare genuine platform differences as capabilities or explicit unsupported outcomes rather than forking business rules.

## 6. Shared implementation and licensing

The shared implementation repositories are `OpenAstronautics/ait-ui` and `OpenAstronautics/ait-sdk` under Apache-2.0 (see [ADR 0003](../decisions/0003-shared-ui-sdk-boundaries.md)). Consumers pin exact released versions, source commits, archive SHA-256 digests, and lockfile integrity.

## 7. Product architecture record

Each product repository maintains:

- A product-scoped `AGENTS.md` pinning this standard by immutable Collection commit.
- An `ARCHITECTURE.md` mapping real source paths, services, packages, adapters, and host commands to AIT-4L.
- Explicit documentation of host capabilities, trust boundaries, and any platform exceptions.

Use the templates under `templates/product-architecture/`. Do not copy this full standard into every product repository.

## 8. Verification policy

| Changed area | Minimum relevant checks |
| --- | --- |
| PRODUCT | Domain unit tests, affected service tests, affected UI interaction tests |
| UI | Shared component tests, TypeScript/CSS build, accessibility and gallery smoke checks |
| PLATFORM | Contract/type tests, adapter tests, authorization negative tests, lifecycle tests |
| HOST | Rust unit/integration tests, native capability and process/grant cleanup checks |
| Documentation only | Markdown/link checks and JSON schema validation |
