# UI/UX Standard

Use recognizable navigation, central working views, and contextual inspection panels. Convey status, warnings, and errors with accessible text in addition to color. Use semantic, contrast-tested tokens and support both English and Chinese layouts.

## System appearance and saved preferences

AIT applications follow the operating system light or dark appearance by default when no explicit preference is stored. Explicit Light/Dark selections persist across restarts; returning to System resumes following OS changes. Independent complementary windows (such as an operator console and a display board) may maintain separate role preferences. See [ADR 0004](../decisions/0004-system-appearance.md).

## Status and window controls

Render a single themed status bar in the application footer reporting real connection, save, or recovery state. Keep the window title strip clean with application identity, menu triggers, flexible drag region, and native window controls bound to the owning window.

## Desktop window composition

See the [Tauri desktop UI contract](TAURI-DESKTOP-UI-CONTRACT.md) and [ADR 0006](../decisions/0006-tauri-desktop-shell.md).
