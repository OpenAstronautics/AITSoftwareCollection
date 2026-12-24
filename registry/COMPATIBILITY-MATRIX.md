# Compatibility Matrix

Verified public release combination under **OpenAstronautics** (`2026-12-24`, Windows 10/11 x64, verbatim official Apache-2.0 LICENSE across all 5 repositories and all 3 shared archives):

| Product | Release & Commit | `@ait/ait-ui` | `@ait/ait-sdk` | `ait-sdk-host` | Verified Scope |
| --- | --- | --- | --- | --- | --- |
| **AIT Pulse** | [`v0.4.3`](https://github.com/OpenAstronautics/ait-pulse/releases/tag/v0.4.3) (`28e80614d6b3`) | `0.1.1` (`a11431bdcec2`) | `0.1.1` (`ed90c2224a64`) | N/A | Online `./bootstrap.ps1`, Vite shared bundle, exchange tests (5/5), Rust host tests (`tests::roles`). SCM service & signing open. |
| **AIT Toolbox** | [`v0.1.1`](https://github.com/OpenAstronautics/ait-toolbox/releases/tag/v0.1.1) (`cf89e81f03e1`) | `0.1.1` (`a11431bdcec2`) | `0.1.1` (`ed90c2224a64`) | `0.1.1` (`ed90c2224a64`) | Online `provision-shared.mjs --download`, web tests (3/3) + build, Rust workspace tests (36/36). Signing open. |

## Shared package digests (`v0.1.1`)

| Package | Asset | SHA-256 |
| --- | --- | --- |
| `@ait/ait-ui` | [`ait-ait-ui-0.1.1.tgz`](https://github.com/OpenAstronautics/ait-ui/releases/download/v0.1.1/ait-ait-ui-0.1.1.tgz) | `ce57c62aaa7a3389f6ef5aacda3586b608869918aa0229e5a5726ec12e1f5327` |
| `@ait/ait-sdk` | [`ait-ait-sdk-0.1.1.tgz`](https://github.com/OpenAstronautics/ait-sdk/releases/download/v0.1.1/ait-ait-sdk-0.1.1.tgz) | `cc14ef26bf2f4485026f981c6d7afb61c383caee32970f5625040bcfc5c2043f` |
| `ait-sdk-host` | [`ait-sdk-host-0.1.1.crate`](https://github.com/OpenAstronautics/ait-sdk/releases/download/v0.1.1/ait-sdk-host-0.1.1.crate) | `5681be6c2de98ba8aa8378262b62e81f8773d67ace7711364fe91c5b9bd302a0` |

Prior `v0.1.0` / `v0.4.2` releases remain preserved for traceability; new adopters should use the `v0.1.1` / `v0.4.3` combination above.

See [Product matrix](PRODUCT-MATRIX.md), [applications.json](applications.json), and [shared-foundation.json](shared-foundation.json).
