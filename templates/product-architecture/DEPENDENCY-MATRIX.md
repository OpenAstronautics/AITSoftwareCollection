# AIT-4L Dependency Matrix

Product: [name]  
Standard commit: [immutable Collection SHA]

| Source layer | May depend on | Must not depend on | Enforcement |
|---|---|---|---|
| PRODUCT | UI public components; PLATFORM contracts; product services/data | HOST internals; OS APIs; unrelated product internals | TypeScript import rules, service boundaries, code review |
| UI | React/framework, design tokens, generic utilities | PRODUCT, PLATFORM implementation, HOST | ESLint/import boundary |
| PLATFORM | Typed contracts, portable utilities, adapter registration interfaces | PRODUCT, UI, HOST implementation details | Package dependency graph and contract tests |
| HOST | PLATFORM contracts, approved OS/runtime APIs | PRODUCT domain logic, UI components, unrestricted shell/file/network access | Rust/module boundary, allowlists, native tests |

## Cross-layer exceptions

For each exception, record the caller, callee, reason, narrow interface, security impact, test, and expiry/review trigger.

## Build and dependency pins

Record package version, immutable source commit, archive digest, lockfile integrity, and offline provisioning method for each shared dependency.
