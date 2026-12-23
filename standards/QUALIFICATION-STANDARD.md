# Qualification Standard

Record exact Git commit SHA, artifact SHA-256, commands/exit codes, host OS, runtime versions, and observed behavior. Use `PASS`, `PARTIAL`, `HOLD`, `FAIL`, and `NOT_RUN`.

## Evidence levels

| Level | Evidence |
| --- | --- |
| Q0 | Clean source, pinned dependency locks, and reproducible build inputs. |
| Q1 | Deterministic unit, contract, and service tests using synthetic fixtures. |
| Q2 | Packaged Windows verification covering core workflows, negative/permission checks, data isolation, and clean process teardown. |
| Q3 | Multi-environment OS/runtime matrix, installer/upgrade/uninstall, and long-running stability checks. |
| Q4 | Code signing and organizational deployment sign-off where required by adopters. |

Distinguish verified capabilities from unverified deployment variants (for example, user-session execution vs. Windows SCM service registration).
