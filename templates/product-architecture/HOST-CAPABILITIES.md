# Host Capabilities

Product: [name]  
Standard commit: [immutable Collection SHA]

| Capability | Web | LocalWeb | Desktop | Legacy/native | Contract and outcome |
|---|---|---|---|---|---|
| File open/save | | | | | Exact operation, type, size, cancellation and denial |
| Directory grant | | | | | Subject, operation, scope and lifetime |
| Windows/tray | | | | | Supported/unsupported outcome |
| Global hotkeys | | | | | Registration, conflict, trigger and release |
| Display/capture | | | | | Monitor identity, DPI, bounds and permission |
| Sidecar/process lifecycle | | | | | Readiness, identity, graceful drain and cleanup |
| Recovery | | | | | Revision, stale state and crash/restart behavior |

## Native command allowlist

| Command | Input schema | Authorization | Side effect | Failure outcomes | Test |
|---|---|---|---|---|---|
| | | | | | |

## Trust boundaries

Document renderer, adapter, native host, product service, local storage, and remote service boundaries. No arbitrary shell, arbitrary URL, or unrestricted file proxy.
