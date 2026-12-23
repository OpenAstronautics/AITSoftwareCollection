# AIT Tauri Desktop UI Contract

Revision 1 · adopted · [ADR 0006](../decisions/0006-tauri-desktop-shell.md) · [profiles](tauri-desktop-profiles.json)

This companion to [UI/UX](UI-UX-STANDARD.md), [Desktop and Web](DESKTOP-WEB-STANDARD.md), and [AIT-4L](FOUR-LAYER-APPLICATION-ARCHITECTURE.md) defines desktop window layout and interaction expectations independently of any single product domain.

## Region contracts

| Region | Required behavior |
| --- | --- |
| Title strip | Exactly one per normal window (typically 32–36 logical pixels). Global navigation/menus at the leading edge, continuous drag region with concise identity, owning window minimize/maximize/close controls at the trailing edge. |
| Command strip | Product icon, work area name, and contextual actions below the title strip. |
| Navigation | Collapsible left panel for real destinations and settings; hide unavailable features. |
| Workspace | Residual width and height; recalculate timeline or table geometry on container resize. |
| Inspector | Collapsible right panel showing selected-item detail without mutating state on inspection. |
| Status | Single themed footer reporting save, recovery, and sync state with text. |

## Interactions

- Register only functioning commands with stable IDs and localized labels. Keep one menu popup active at a time with full keyboard navigation (`ArrowUp`/`ArrowDown`/`ArrowLeft`/`ArrowRight`/`Enter`/`Escape`) and focus restoration.
- Exclude interactive buttons, menus, and text inputs from window drag regions; double-clicking the drag region toggles maximize.
- Support narrow and wide viewports cleanly across all panel combinations.
- Default to System appearance, persist explicit choices, and keep observer/display roles strictly read-only at both IPC and service boundaries.

## Verification

Run `python scripts/check_desktop_contract.py` to validate the profile schema in [tauri-desktop-profiles.json](tauri-desktop-profiles.json). Runtime UI verification is performed independently in each adopting application repository.
