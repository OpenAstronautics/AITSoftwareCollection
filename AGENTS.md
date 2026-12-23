# Collection Agent Instructions

This repository maintains the public architecture standards, application and shared-library registries, compatibility records, templates, and cross-repository decisions for **AIT Software Collection** under OpenAstronautics.

## Core boundaries

- Keep product and library repositories independent. Do not turn this collection into a monorepo or add Git submodules.
- Each product repository owns its source code, versioning, CI, releases, and verification. Products and shared libraries build and run independently of this collection.
- Keep all examples, fixtures, and documentation synthetic. Never commit real operational schedules, credentials, personal host paths, or binary release artifacts.
- Keep `README.md` (English default) and `README.zh-CN.md` (Simplified Chinese) factually aligned.

## Mandatory AIT-4L entry

Before modifying architecture standards or reviewing product architecture maps, read:

- [AIT Four-Layer Application Architecture Standard (AIT-4L)](standards/FOUR-LAYER-APPLICATION-ARCHITECTURE.md)
- [AIT Application Architecture](architecture/AIT-APPLICATION-ARCHITECTURE.md)

Preserve the two independent classification axes:

1. **L1–L3** classify product scope (Micro App, Engineering App, Engineering Workbench).
2. **PRODUCT / UI / PLATFORM / HOST** define code ownership and dependency boundaries.

The shared implementation libraries under this collection are `OpenAstronautics/ait-ui` and `OpenAstronautics/ait-sdk`. Adding another shared repository or changing normative layer ownership requires an ADR.

## Verification

Run the repository validators after any edit:

```bash
python scripts/validate_registry.py
python scripts/check_docs.py .
python scripts/check_desktop_contract.py
```
