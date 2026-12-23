# L2 Engineering App

Use for focused engineering workflows with file exchange, SQLite persistence, or local coordination services, such as **AIT Pulse**. Prefer one shared frontend build per edition, a Tauri 2 host, and a bounded local service when spreadsheet exchange, durable state, or multi-client synchronization justifies it. Test versioned exchange formats and repeatable round trips with synthetic fixtures.

Report shared runtimes (such as Evergreen WebView2) separately from application payloads. See [platform exceptions](PLATFORM-EXCEPTIONS.md) when specialist native requirements require an alternative stack.
