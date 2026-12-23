# ADR 0006 — Desktop Window and Workspace Contract

- **Status:** Accepted
- **Standards version:** 0.3.0

## Decision

Adopt the [Tauri desktop UI contract](../standards/TAURI-DESKTOP-UI-CONTRACT.md) and its [profile definitions](../standards/tauri-desktop-profiles.json) for desktop shell design and verification. Keep title strip, command strip, collapsible navigation, primary workspace, contextual inspector, and status footer distinct, with role-specific capability enforcement across operator and read-only display windows.

AIT Pulse is the initial adopting application. Reusable chrome and appearance primitives live in `OpenAstronautics/ait-ui` and `OpenAstronautics/ait-sdk`.
