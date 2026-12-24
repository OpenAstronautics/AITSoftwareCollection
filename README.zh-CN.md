<p align="center">
  <img src="design/icon-family/vector/ait-collection.svg" width="72" height="72" alt="AIT">
</p>
<h1 align="center">AIT Software Collection</h1>
<p align="center">面向航天试验团队的开源工具集，用于本地排程、多人协作和现场进度展示。</p>
<p align="center">简体中文 · <a href="README.md">English</a></p>

## 软件目录

<p>
  <a href="https://github.com/OpenAstronautics/ait-pulse"><img align="left" src="design/icon-family/vector/ait-pulse.svg" width="64" height="64" alt="AIT Pulse"></a>
  <strong><a href="https://github.com/OpenAstronautics/ait-pulse">AIT Pulse</a></strong> · 试验排程与指挥<br>
  导入 Excel 计划，在甘特图上调整时段、跟踪任务进度。<br>
  <a href="https://github.com/OpenAstronautics/ait-pulse/blob/main/README.zh-CN.md#从源码构建windows-x64">构建指南</a> · <a href="https://github.com/OpenAstronautics/ait-pulse/releases">发行说明</a>
</p>

<p>
  <a href="https://github.com/OpenAstronautics/ait-toolbox"><img align="left" src="design/icon-family/vector/ait-toolbox.svg" width="64" height="64" alt="AIT Toolbox"></a>
  <strong><a href="https://github.com/OpenAstronautics/ait-toolbox">AIT Toolbox</a></strong> · 可选启动器<br>
  手动登记已安装的 Pulse 程序，核验文件指纹后从托盘启动。<br>
  <a href="https://github.com/OpenAstronautics/ait-toolbox/blob/main/README.zh-CN.md#从源码构建windows-x64">构建指南</a> · <a href="https://github.com/OpenAstronautics/ait-toolbox/releases">发行说明</a>
</p>

**第一次试用？** 构建 AIT Pulse 后，只需打开指挥端，载入内置演示。

**当前状态** · Windows 10/11 x64 · 源码发布，暂无签名安装包 · [兼容性矩阵](registry/COMPATIBILITY-MATRIX.md)

<details>
<summary><strong>三端协作</strong> · 指挥端、同步服务与只读看板</summary>

三端随 [AIT Pulse](https://github.com/OpenAstronautics/ait-pulse/blob/main/README.zh-CN.md) 一起发布，共用一个版本。

| 工作端 | 适用场景 |
| --- | --- |
| <img src="design/icon-family/vector/ait-pulse.svg" width="24" height="24" alt=""> **AIT Pulse** | 指挥人员编排任务、更新执行状态。 |
| <img src="design/icon-family/vector/ait-pulse-server.svg" width="24" height="24" alt=""> **AIT Pulse Server** | 管理设备配对和访问权限，在局域网内同步计划。 |
| <img src="design/icon-family/vector/ait-pulse-board.svg" width="24" height="24" alt=""> **AIT Pulse Board** | 在第二块屏幕或大厅投影上只读展示进度。 |

</details>

<details>
<summary><strong>开发者资源</strong> · 共享库、架构规范与本地校验</summary>

### 共享库

- [AIT UI](https://github.com/OpenAstronautics/ait-ui) 提供 React 组件、主题和桌面窗口控件。
- [AIT SDK](https://github.com/OpenAstronautics/ait-sdk) 提供 TypeScript 平台接口与 Windows 原生宿主库。

### 开发与维护

本仓库由 [OpenAstronautics](https://github.com/OpenAstronautics) 维护，收录产品目录、兼容记录与规范。各应用和共享库独立构建、独立发布。

- [产品与版本](registry/PRODUCT-MATRIX.md) · [应用登记](registry/applications.json) · [共享包版本与校验值](registry/shared-foundation.json)
- [应用架构](architecture/AIT-APPLICATION-ARCHITECTURE.md) · [AIT-4L 规范 v0.3.0](standards/FOUR-LAYER-APPLICATION-ARCHITECTURE.md) · [架构模板](templates/product-architecture/ARCHITECTURE.md)
- [全部规范](https://github.com/OpenAstronautics/AITSoftwareCollection/tree/main/standards) · [架构决策](https://github.com/OpenAstronautics/AITSoftwareCollection/tree/main/decisions) · [系列图标](design/icon-family/README.md)

修改目录或规范后，在本仓库根目录运行以下命令。

```bash
python scripts/validate_registry.py
python scripts/check_docs.py .
python scripts/check_desktop_contract.py
```

</details>

**许可证** · [Apache License 2.0](LICENSE) · [NOTICE](NOTICE)

示例仅使用合成数据。请勿提交真实试验计划、凭据或受限资料。
