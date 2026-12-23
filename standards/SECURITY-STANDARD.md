# Security Standard

- Use synthetic data in all public source code, demos, templates, and tests. Keep credentials, real mission schedules, equipment topology, and telemetry out of Git.
- Bind local application services explicitly to loopback (`127.0.0.1`) unless an operator explicitly enables LAN listening with documented authentication controls.
- Enforce CSP, exact URL navigation allowlists, narrow typed IPC commands, upload size limits, and service-side authorization on every mutation.
- Resolve user-selected local files through OS native pickers, verify executable fingerprints before launch, and require explicit user confirmation before spawning registered programs.
- Avoid arbitrary shell execution, arbitrary URL fetching, or unrestricted filesystem proxies.
