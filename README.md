# blobsaver 简体中文汉化版（非官方）

这是 [airsquared/blobsaver](https://github.com/airsquared/blobsaver) **v3.6.0** 的简体中文界面汉化版本，面向中文用户，方便对照官方 Wiki 与教程使用。

- 原作者：**airsquared**
- 原始项目：https://github.com/airsquared/blobsaver
- 许可证：**GNU GPL v3.0**（见本仓库 [LICENSE](LICENSE)）
- 汉化：**TigerNap**（GitHub: [@tigernap](https://github.com/tigernap)）
- 修改日期：**2026-10-10**

## 本版本做了什么修改

> 依据 GPL-3.0 第 5(a) 条，此处声明：本版本基于原作者作品修改。

**仅替换界面文案（文本资源），未修改任何核心逻辑、未增删功能、未改动任何与设备通信、SHSH/blob 保存相关的代码路径。**

汉化范围：

- 全部菜单（文件 / 视图 / 窗口 / 帮助）
- 设备信息区：ECID、设备型号、固件版本、APNonce、保存位置
- 后台自动保存设置区
- 所有对话框、提示与错误信息
- 「帮助 → 关于」对话框内的汉化声明（署名为 GitHub 地址）

保留英文的专业术语：`ECID`、`APNonce`、`Generator`、`IPSW`、`SHSH`、`blob`、`Board Configuration`、`TSS Saver`、`SHSH Host`、`tsschecker` —— 便于对照官方文档，避免译名歧义。

## 下载与使用

1. 从本仓库 **Releases** 页面下载 `blobsaver-3.6.0-zh-CN.zip`；
2. 解压到任意位置，双击 `blobsaver.exe` 运行；
3. 程序自带精简 Java 运行时与全部依赖，无需另装 Java。

注意事项：

- 本程序**未经数字签名**，首次运行 Windows 可能提示“已保护你的电脑”，点「更多信息」→「仍要运行」即可；
- 读取 iOS 设备信息依赖 Apple 驱动，请先安装 iTunes 或 Apple Mobile Device Support（Windows 版）。

## 对应源码（GPL-3.0 要求）

本仓库提供获取完整对应源码的途径，任何人可按以下步骤完整复现本发行包：

1. 获取上游 v3.6.0 源码：https://github.com/airsquared/blobsaver
2. 应用汉化补丁：

   ```bash
   git apply blobsaver-zh.patch
   # 或： patch -p1 < blobsaver-zh.patch
   ```

3. 使用仓库内的 `build_zip.py` 与 Temurin JDK 25（jpackage + jlink）重新打包，即可得到与本发行包功能、界面一致的版本。

补丁实际修改的文件（仅界面文案，共 3 个）：

| 文件 | 修改行数 |
| --- | --- |
| `src/main/resources/airsquared/blobsaver/app/blobsaver.fxml` | 67 |
| `src/main/java/airsquared/blobsaver/app/Controller.java` | 58 |
| `src/main/java/airsquared/blobsaver/app/Utils.java` | 10 |

如对源码获取有任何疑问，请在本仓库开 Issue。

## 第三方组件

程序内置的 `lib/` 目录包含 `libimobiledevice`、`libcurl`、`libusbmuxd` 等开源组件，均按其自身许可证分发（多为 LGPL），相关声明随程序一同提供。如这些组件由其许可证要求提供可替换方式，用户可自行替换对应动态库文件。

## 免责声明

- 本汉化版为**非官方**版本，与原作者 airsquared 无关，未获其背书；
- 本程序按 **GPL-3.0** 分发，**不提供任何担保**，使用风险由使用者自行承担；
- 请遵守 Apple 相关服务条款与当地法律法规；因使用本程序造成的任何设备、数据或账号问题，作者不承担责任；
- 若原作者对本汉化版本有任何异议，请通过 Issues 联系，会第一时间处理或下架。
