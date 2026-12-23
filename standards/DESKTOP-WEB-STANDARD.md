# Desktop and Web Standard

Use one UI and domain implementation where surfaces overlap. Build once per edition and record the digests of delivered assets. Put OS behavior behind a narrow typed adapter, bundle local assets, and document Web, local-service, and native trust boundaries explicitly.

## AIT-4L implementation boundary

Apply the normative [AIT-4L standard](FOUR-LAYER-APPLICATION-ARCHITECTURE.md). PRODUCT owns domain workflows and product pages; UI owns generic reusable components; PLATFORM owns typed Web/Desktop contracts; HOST owns narrow OS implementations.

## Desktop window composition

See the [Tauri desktop UI contract](TAURI-DESKTOP-UI-CONTRACT.md) and [ADR 0006](../decisions/0006-tauri-desktop-shell.md) for role profiles, menu behavior, collapsible navigation, contextual inspectors, and native window controls.
