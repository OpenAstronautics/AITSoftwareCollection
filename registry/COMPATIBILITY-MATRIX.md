# Compatibility Matrix

Verified public release combination under **OpenAstronautics** (`2026-12-24`, Windows 10/11 x64):

| Product | Release & Commit | `@ait/ait-ui` | `@ait/ait-sdk` | `ait-sdk-host` | Verified Scope |
| --- | --- | --- | --- | --- | --- |
| **AIT Pulse** | [`v0.4.2`](https://github.com/OpenAstronautics/ait-pulse/releases/tag/v0.4.2) (`6a61a0143249`) | `0.1.0` (`a85e667f4e6b`) | `0.1.0` (`e21bea1cfadb`) | N/A | Clean public bootstrap, Vite shared bundle, exchange/Rust/fixtures/network-concurrency tests, 3 desktop roles + user-session build. SCM service & signing open. |
| **AIT Toolbox** | [`v0.1.0`](https://github.com/OpenAstronautics/ait-toolbox/releases/tag/v0.1.0) (`ca533ca19e78`) | `0.1.0` (`a85e667f4e6b`) | `0.1.0` (`e21bea1cfadb`) | `0.1.0` (`e21bea1cfadb`) | Clean public download/verify of all 3 shared packages, web build/tests, Rust workspace tests (Pulse group, worker exclusion, legacy catalog coexistence), release build & live preflight. Signing open. |

## Shared package digests (`v0.1.0`)

| Package | Asset | SHA-256 |
| --- | --- | --- |
| `@ait/ait-ui` | [`ait-ait-ui-0.1.0.tgz`](https://github.com/OpenAstronautics/ait-ui/releases/download/v0.1.0/ait-ait-ui-0.1.0.tgz) | `5d9c5e3a6644bf16f7c7ef4011ff0ac62c236b7a86370888934bc5c9afa7eb72` |
| `@ait/ait-sdk` | [`ait-ait-sdk-0.1.0.tgz`](https://github.com/OpenAstronautics/ait-sdk/releases/download/v0.1.0/ait-ait-sdk-0.1.0.tgz) | `a2d51d1ad4a7993cddb580f208bfb9d707ec633494e7508468636e1a1d924805` |
| `ait-sdk-host` | [`ait-sdk-host-0.1.0.crate`](https://github.com/OpenAstronautics/ait-sdk/releases/download/v0.1.0/ait-sdk-host-0.1.0.crate) | `3118654bd30d01faa8a5f323dc73ef455b4ceb3ac151bcf6873889af7f9f42cc` |

See [Product matrix](PRODUCT-MATRIX.md), [applications.json](applications.json), and [shared-foundation.json](shared-foundation.json).
