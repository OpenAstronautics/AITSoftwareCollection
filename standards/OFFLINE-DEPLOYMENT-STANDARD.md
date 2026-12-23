# Offline Deployment Standard

Target Windows x64 where declared in the product matrix. Tauri Windows applications use shared Evergreen WebView2 (with skip-mode installation where documented) and provide clear remediation steps when the runtime is absent. Packaged builds must not perform unexpected background downloads.

Document all runtime prerequisites, third-party notices, archive digests, and rollback/uninstall steps. For offline builds, record exact toolchains, npm and Cargo lockfiles, and shared package SHA-256 digests so consumers can verify and stage public release archives offline.
