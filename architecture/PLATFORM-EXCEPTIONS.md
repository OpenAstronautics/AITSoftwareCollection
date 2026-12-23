# Platform Exceptions

Alternative native stacks (such as Qt, Avalonia, or specialist rendering/capture toolkits) are permissible when target OS support, hardware integration, low-latency capture, or licensing constraints make the default React/Tauri route unsuitable.

Any product adopting a platform exception must record:

- The concrete requirement and target operating systems.
- Why the default React/Tauri route is unsuitable and which alternatives were measured.
- Clear PRODUCT / UI / PLATFORM / HOST boundaries, data formats, and license constraints.
- Exact verification scope and review trigger.

No active platform exceptions are registered in the initial two-application OpenAstronautics scope.
