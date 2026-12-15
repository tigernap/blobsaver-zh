# blobsaver 简体中文汉化版（非官方）

这是 [airsquared/blobsaver](https://github.com/airsquared/blobsaver) **v3.6.0** 的简体中文界面汉化版本，面向中文用户，方便对照官方 Wiki 与教程使用。

- 原作者：**airsquared**
- 原始项目：https://github.com/airsquared/blobsaver
- 许可证：**GNU GPL v3.0**（见本仓库 [LICENSE](LICENSE)）
- 汉化作者：**Tameless**（GitHub: [@tigernap](https://github.com/tigernap)）
- 修改日期：**2026-10-10**

## 本版本做了什么修改

> 依据 GPL-3.0 第 5(a) 条，此处声明：本版本基于原作者作品修改。

**仅替换界面文案（文本资源），未修改任何核心逻辑、未增删功能、未改动任何与设备通信、SHSH/blob 保存相关的代码路径。**

汉化范围：

- 全部菜单（文件 / 视图 / 窗口 / 帮助）
- 设备信息区：ECID、设备型号、固件版本、APNonce、保存位置
- 后台自动保存设置区
- 所有对话框、提示与错误信息

保留英文的专业术语：`ECID`、`APNonce`、`Generator`、`IPSW`、`SHSH`、`blob`、`Board Configuration`、`TSS Saver`、`SHSH Host`、`tsschecker` —— 便于对照官方文档，避免译名歧义。

## 下载与使用

1. 从本仓库 **Releases** 页面下载 `blobsaver-3.6.0-简体中文版.zip`；
2. 解压到任意位置，双击 `blobsaver.exe` 运行；
3. 程序自带精简 Java 运行时与全部依赖，无需另装 Java。

注意事项：

- 本程序**未经数字签名**，首次运行 Windows 可能提示“已保护你的电脑”，点「更多信息」→「仍要运行」即可；
- 读取 iOS 设备信息依赖 Apple 驱动，请先安装 iTunes 或 Apple Mobile Device Support（Windows 版）。

## 源码

本版本仅修改界面文本资源，配套的汉化源码/资源文件与构建说明将陆续补充到本仓库。在补充完成前，如需获取对应源码，请通过本仓库 **Issues** 联系作者，会尽快提供。

## 第三方组件

程序内置的 `lib/` 目录包含 `libimobiledevice`、`libcurl`、`libusbmuxd` 等开源组件，均按其自身许可证分发（多为 LGPL），相关声明随程序一同提供。如这些组件由其许可证要求提供可替换方式，用户可自行替换对应动态库文件。

## 免责声明

- 本汉化版为**非官方**版本，与原作者 airsquared 无关，未获其背书；
- 本程序按 **GPL-3.0** 分发，**不提供任何担保**，使用风险由使用者自行承担；
- 请遵守 Apple 相关服务条款与当地法律法规；因使用本程序造成的任何设备、数据或账号问题，作者不承担责任；
- 若原作者对本汉化版本有任何异议，请通过 Issues 联系，会第一时间处理或下架。
