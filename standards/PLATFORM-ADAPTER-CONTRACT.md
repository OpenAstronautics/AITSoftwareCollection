# Platform Adapter Contract

This is a versioned behavioral contract belonging to the **PLATFORM** layer in [AIT-4L](FOUR-LAYER-APPLICATION-ARCHITECTURE.md). Products implement the capabilities they require.

| Surface | Contract |
| --- | --- |
| Capabilities | Advertise supported file dialogs, windows, recovery, and lifecycle operations with typed unsupported and cancelled outcomes. |
| Files | User selection grants an exact pathname and operation. Enforce type, size, revision, and path validation; write atomically. |
| Windows | Enforce read-only display roles both in native IPC and in the service layer. |
| Lifecycle | Versioned readiness, bounded startup failure, graceful shutdown, and managed process-tree cleanup. |
| Events | Use typed, window-scoped native actions and guard against stale selections. |
| Transport | Web uses same-origin HTTP; native routes typed allowlisted methods over authenticated local channels. No arbitrary shell, URL, or file proxy. |

## Shared implementation boundaries

`OpenAstronautics/ait-sdk` provides typed platform capability adapters (`@ait/ait-sdk`) and Windows native host helpers (`ait-sdk-host`), including verified executable launch, Windows Job Object process cleanup, single-use native picker grants, and non-GUI Evergreen WebView2 preflight diagnostics. Product protocols, authentication tokens, and domain authorization stay in each product repository.
