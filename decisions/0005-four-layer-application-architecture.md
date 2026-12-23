# ADR 0005 — AIT Four-Layer Application Architecture (AIT-4L)

- **Status:** Accepted
- **Standards version:** 0.3.0

## Decision

Adopt AIT-4L as the normative implementation architecture with four responsibility layers:

1. **PRODUCT** — product-specific UI pages, domain workflows, services, persistence, and business authorization.
2. **UI** — generic reusable interface components (`OpenAstronautics/ait-ui`).
3. **PLATFORM** — typed cross-platform contracts and adapters (`OpenAstronautics/ait-sdk`).
4. **HOST** — narrow OS-specific implementations such as Tauri/Rust and `ait-sdk-host`.

Keep L1–L3 strictly for product scope classification; the two axes are independent. PRODUCT may consume UI and PLATFORM; HOST implements PLATFORM contracts; UI and PLATFORM must never depend on product code. Each product repository pins the Collection standard commit in `AGENTS.md` and maps its real source paths in `ARCHITECTURE.md`.
