# ADR 0004 — System Appearance and Saved Overrides

- **Status:** Accepted

## Decision

AIT applications follow the operating system light or dark appearance by default when no explicit user override is saved. Explicit Light, Dark, or application-provided theme choices persist across restarts; returning to System resumes tracking OS changes.

Complementary windows with distinct roles (such as an operator console and a projection board) store independent preferences. See the [UI/UX standard](../standards/UI-UX-STANDARD.md).
