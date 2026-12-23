# README Standard (Bilingual)

Status: v1.0 · Applies to all repositories registered in OpenAstronautics AIT Software Collection.

## 1. Files and language

- `README.md`: **English default**.
- `README.zh-CN.md`: **Simplified Chinese**, written idiomatically while keeping core facts equivalent.
- Both files cross-link each other near the top (`English · 简体中文` / `简体中文 · English`).

## 2. Required sections

Every product repository includes:

1. Brand icon (`assets/brand/<product>.svg`) and one-line positioning.
2. Language switch link.
3. **Status** (`当前状态`): current version, verification boundary, and explicit unsigned/release notice where applicable.
4. Capabilities and explicit non-goals / security boundaries.
5. Quick start & build instructions (never presenting a source dev server as an end-user installer).
6. Shared library and runtime dependencies.
7. **License** (`许可证`) and synthetic-data boundary.

Library and collection repositories replace installation sections with API/specification and consumption instructions.

## 3. Truthfulness and hygiene

- State only verified behavior; explicitly label unverified deployment modes.
- Never include host-specific absolute paths, credentials, or private repository references.
- Verify with `python scripts/check_docs.py <repo-path>`.
