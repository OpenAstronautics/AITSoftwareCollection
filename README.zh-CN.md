<p align="center">
  <img src="assets/collection-logo.svg" width="144" height="144" alt="AIT Software Collection Logo">
</p>

<h1 align="center">AIT Software Collection</h1>
<p align="center">面向航天工程的开源软件与工具集 — 本地优先的试验计划协作与进度展示</p>

<p align="center">
  <a href="architecture/AIT-APPLICATION-ARCHITECTURE.md"><img src="assets/badges/architecture.svg" alt="应用架构 · v0.3.0"></a>
  <a href="registry/PRODUCT-MATRIX.md"><img src="assets/badges/registry.svg" alt="产品登记 · L1–L3"></a>
  <a href="registry/COMPATIBILITY-MATRIX.md"><img src="assets/badges/compatibility.svg" alt="兼容性 · Windows 和 Web"></a>
</p>

<p align="center">
  简体中文 · <a href="README.md">English</a>
</p>

**AIT Software Collection** 为试验团队提供本地优先的计划协作和进度展示工具，由 [OpenAstronautics](https://github.com/OpenAstronautics) 开源维护。

## 快速开始

1. **试用 AIT Pulse** — 打开指挥端，载入内置合成演示，查看一组任务的时段、多单位协作与执行状态。
2. **连接现场看板（可选）** — 需要多人协作或第二块屏幕时，按 [`ait-pulse`](https://github.com/OpenAstronautics/ait-pulse) 部署指南配置 **AIT Pulse Server** 和只读 **AIT Pulse Board**。
3. **选用 AIT Toolbox（可选）** — 通过 [`ait-toolbox`](https://github.com/OpenAstronautics/ait-toolbox) 手动登记本机已安装的 Pulse 桌面程序，经指纹校验与明确确认后从窗口或系统托盘快速启动。

终端用户可直接运行 AIT Pulse，无需安装 AIT Toolbox、克隆本目录仓或自行编译共享库。

## 应用与共享库

| 仓库 | 分级 / 职责层 | 说明 |
| --- | --- | --- |
| [`OpenAstronautics/ait-pulse`](https://github.com/OpenAstronautics/ait-pulse) | L2 · 工程应用 | 核心应用：指挥端、Server 管理端与只读 Board 共用统一版本与发布说明。 |
| [`OpenAstronautics/ait-toolbox`](https://github.com/OpenAstronautics/ait-toolbox) | L1 · 微应用 | 可选 Windows 启动器：手动登记已安装的 AIT Pulse 桌面程序、校验文件指纹并确认启动。 |
| [`OpenAstronautics/ait-ui`](https://github.com/OpenAstronautics/ait-ui) | UI 共享界面层 | 领域无关的 React 通用组件、主题令牌与桌面窗口基础组件（`@ait/ait-ui`）。 |
| [`OpenAstronautics/ait-sdk`](https://github.com/OpenAstronautics/ait-sdk) | PLATFORM / HOST 层 | 类型化平台能力契约（`@ait/ait-sdk`）与 Windows 原生宿主基础库（`ait-sdk-host`）。 |

详情见 [产品矩阵](registry/PRODUCT-MATRIX.md)、[兼容性矩阵](registry/COMPATIBILITY-MATRIX.md)、[应用登记 JSON](registry/applications.json) 与 [共享包锁](registry/shared-foundation.json)。

## 四层实现架构（AIT-4L）

所有 AIT 仓库遵循两套相互独立的分类轴：

- **产品范围分级（L1–L3）**：[L1 微应用](architecture/MICRO-APP.md)、[L2 工程应用](architecture/ENGINEERING-APP.md)、[L3 工程工作台](architecture/ENGINEERING-WORKBENCH.md)。
- **实现职责分层（AIT-4L）**：**PRODUCT / UI / PLATFORM / HOST** 边界与依赖方向。

开发者与协作代理请先阅读 [AIT-4L 正式规范](standards/FOUR-LAYER-APPLICATION-ARCHITECTURE.md)、[应用架构概览](architecture/AIT-APPLICATION-ARCHITECTURE.md)、[ADR 0005](decisions/0005-four-layer-application-architecture.md) 与 [产品架构模板](templates/product-architecture/ARCHITECTURE.md)。

## 公共规范与架构决策

当前规范版本为 **0.3.0**。各产品与共享库以不可变 Git 提交固定所遵循的标准，并可完全独立构建与运行。

- **架构与分层** · [AIT-4L 四层架构规范](standards/FOUR-LAYER-APPLICATION-ARCHITECTURE.md) · [应用架构](architecture/AIT-APPLICATION-ARCHITECTURE.md) · [平台例外政策](architecture/PLATFORM-EXCEPTIONS.md)
- **界面与窗口** · [UI/UX 规范](standards/UI-UX-STANDARD.md) · [Tauri 桌面界面契约](standards/TAURI-DESKTOP-UI-CONTRACT.md) · [桌面角色配置](standards/tauri-desktop-profiles.json) · [双语 README 规范](standards/README-STANDARD.md)
- **平台与交付** · [桌面与 Web](standards/DESKTOP-WEB-STANDARD.md) · [平台适配契约](standards/PLATFORM-ADAPTER-CONTRACT.md) · [离线部署](standards/OFFLINE-DEPLOYMENT-STANDARD.md) · [仓库规范](standards/REPOSITORY-STANDARD.md)
- **安全与发行** · [安全规范](standards/SECURITY-STANDARD.md) · [发行规范](standards/RELEASE-STANDARD.md) · [验收规范](standards/QUALIFICATION-STANDARD.md)
- **架构决策（ADR）** · [0001 仓库边界](decisions/0001-collection-and-product-boundaries.md) · [0002 命名约定](decisions/0002-collection-repository-name.md) · [0003 共享库边界](decisions/0003-shared-ui-sdk-boundaries.md) · [0004 系统外观](decisions/0004-system-appearance.md) · [0005 AIT-4L](decisions/0005-four-layer-application-architecture.md) · [0006 桌面壳层](decisions/0006-tauri-desktop-shell.md) · [0007 首批开源范围](decisions/0007-openastronautics-initial-public-scope.md)

## 本地校验

```bash
python scripts/validate_registry.py
python scripts/check_docs.py .
python scripts/check_desktop_contract.py
```

## 当前状态

[OpenAstronautics](https://github.com/OpenAstronautics) 首批公开基线（**规范 v0.3.0**），登记两款应用（`ait-pulse` 与 `ait-toolbox`）和两套共享库（`ait-ui` 与 `ait-sdk`）。兼容组合按经过验证的源码提交与产物摘要记录；未签名安装包均在各自仓库中如实标注。

## 许可证与数据边界

本仓自有文档、脚本与原创品牌资产采用 [Apache License 2.0](LICENSE) 开源许可，详见 [NOTICE](NOTICE)。

本仓仅维护架构规范、产品目录、兼容记录、模板与品牌图标，不包含运行二进制与实际试验数据。所有示例、测试夹具和文档均使用合成数据，请勿提交真实任务排程、凭据或受限组织资料。

[系列图标体系](design/icon-family/README.md) · [Windows ICO 产物](design/icon-family/windows/README.md)
