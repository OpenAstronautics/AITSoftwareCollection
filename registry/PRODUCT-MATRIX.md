# Product Matrix

| Product | Level & License | Repository | Scope |
| --- | --- | --- | --- |
| **AIT Pulse** | L2 · Public · Apache-2.0 | [OpenAstronautics/ait-pulse](https://github.com/OpenAstronautics/ait-pulse) | Test-day schedule coordination across Control console, Server manager, and read-only Board. |
| **AIT Toolbox** | L1 · Public · Apache-2.0 | [OpenAstronautics/ait-toolbox](https://github.com/OpenAstronautics/ait-toolbox) | Optional Windows launcher for manually registering, verifying, and launching installed AIT Pulse desktop apps. |

Shared libraries registered in [shared-foundation.json](shared-foundation.json):

| Package | License | Repository | Purpose |
| --- | --- | --- | --- |
| `@ait/ait-ui` | Apache-2.0 | [OpenAstronautics/ait-ui](https://github.com/OpenAstronautics/ait-ui) | Reusable React UI controls, theme tokens, and desktop window chrome. |
| `@ait/ait-sdk` | Apache-2.0 | [OpenAstronautics/ait-sdk](https://github.com/OpenAstronautics/ait-sdk) | Typed platform capability contracts and desktop window/theme adapters. |
| `ait-sdk-host` | Apache-2.0 | [OpenAstronautics/ait-sdk](https://github.com/OpenAstronautics/ait-sdk) | Rust Windows host primitives for process lifecycle, picker grants, and WebView2 preflight. |

See [Compatibility matrix](COMPATIBILITY-MATRIX.md) for verified combinations and digests.
