<p align="center">
  <img src="design/icon-family/vector/ait-collection.svg" width="72" height="72" alt="AIT">
</p>
<h1 align="center">AIT Software Collection</h1>
<p align="center">Open-source tools for local scheduling and live coordination in spacecraft testing.</p>
<p align="center">English · <a href="README.zh-CN.md">简体中文</a></p>

## Applications

<p>
  <a href="https://github.com/OpenAstronautics/ait-pulse"><img align="left" src="design/icon-family/vector/ait-pulse.svg" width="64" height="64" alt="AIT Pulse"></a>
  <strong><a href="https://github.com/OpenAstronautics/ait-pulse">AIT Pulse</a></strong> · Test coordination<br>
  Import an Excel schedule, adjust tasks on a Gantt chart and track progress.<br>
  <a href="https://github.com/OpenAstronautics/ait-pulse#build-from-source-windows-x64">Build guide</a> · <a href="https://github.com/OpenAstronautics/ait-pulse/releases">Release notes</a>
</p>

<p>
  <a href="https://github.com/OpenAstronautics/ait-toolbox"><img align="left" src="design/icon-family/vector/ait-toolbox.svg" width="64" height="64" alt="AIT Toolbox"></a>
  <strong><a href="https://github.com/OpenAstronautics/ait-toolbox">AIT Toolbox</a></strong> · Optional launcher<br>
  Register installed Pulse apps, verify file fingerprints and launch from the tray.<br>
  <a href="https://github.com/OpenAstronautics/ait-toolbox#build-from-source-windows-x64">Build guide</a> · <a href="https://github.com/OpenAstronautics/ait-toolbox/releases">Release notes</a>
</p>

**New to Pulse?** Build Pulse and load the built-in demo in the Control console. No other app is needed.

**Status** · Windows 10/11 x64 · Source releases only, no signed installers · [Compatibility matrix](registry/COMPATIBILITY-MATRIX.md)

<details>
<summary><strong>Using Pulse together</strong> · Control, Server and read-only Board</summary>

All three roles share the same [AIT Pulse](https://github.com/OpenAstronautics/ait-pulse) version.

| Desktop app | When to use it |
| --- | --- |
| <img src="design/icon-family/vector/ait-pulse.svg" width="24" height="24" alt=""> **AIT Pulse** | Plan tasks and update their status in the Control console. |
| <img src="design/icon-family/vector/ait-pulse-server.svg" width="24" height="24" alt=""> **AIT Pulse Server** | Pair devices, manage access and sync schedules on a local network. |
| <img src="design/icon-family/vector/ait-pulse-board.svg" width="24" height="24" alt=""> **AIT Pulse Board** | Show read-only progress on a second monitor or projector. |

</details>

<details>
<summary><strong>Developer resources</strong> · Shared libraries, architecture and validation</summary>

### Shared libraries

- [AIT UI](https://github.com/OpenAstronautics/ait-ui) provides React components, themes and desktop window controls.
- [AIT SDK](https://github.com/OpenAstronautics/ait-sdk) provides TypeScript platform interfaces and a native Windows host library.

### Development and maintenance

[OpenAstronautics](https://github.com/OpenAstronautics) maintains the catalog, compatibility records and standards here. Each application and library builds and ships independently.

- [Products and versions](registry/PRODUCT-MATRIX.md) · [Application registry](registry/applications.json) · [Shared package versions and checksums](registry/shared-foundation.json)
- [Application architecture](architecture/AIT-APPLICATION-ARCHITECTURE.md) · [AIT-4L standard v0.3.0](standards/FOUR-LAYER-APPLICATION-ARCHITECTURE.md) · [Architecture template](templates/product-architecture/ARCHITECTURE.md)
- [All standards](https://github.com/OpenAstronautics/AITSoftwareCollection/tree/main/standards) · [Architecture decisions](https://github.com/OpenAstronautics/AITSoftwareCollection/tree/main/decisions) · [Icon family](design/icon-family/README.md)

After editing the catalog or standards, run these commands from the repository root.

```bash
python scripts/validate_registry.py
python scripts/check_docs.py .
python scripts/check_desktop_contract.py
```

</details>

**License** · [Apache License 2.0](LICENSE) · [NOTICE](NOTICE)

Use synthetic examples only. Keep real schedules, credentials and restricted data out of contributions.
