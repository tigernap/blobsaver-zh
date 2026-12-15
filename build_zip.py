#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把已验证可用的汉化版 blobsaver 打包成 zip"""
import os, zipfile, time

SRC = r"D:\Program Files (Dior)\blobsaver"
DST = r"F:\AgentWork\blobsaver-3.6.0-简体中文版.zip"

README = """blobsaver 3.6.0 简体中文汉化版
=====================================

使用方法
--------
解压到任意位置后，双击 blobsaver.exe 即可运行。
程序自带精简 Java 运行时和全部依赖，不需要额外安装任何环境。

注意：首次运行时 Windows 可能提示"已保护你的电脑"，
      点击「更多信息」→「仍要运行」即可（因为程序未经数字签名，只需放行一次）。

硬件需求
--------
读取设备信息依赖 Apple 驱动，请先安装 iTunes 或 Apple Mobile Device Support。

汉化范围
--------
- 全部菜单（文件 / 视图 / 窗口 / 帮助）
- 设备信息区：ECID、设备型号、固件版本、APNonce、保存位置
- 后台自动保存设置区
- 所有对话框、提示与错误信息

保留英文的专业术语：ECID、APNonce、Generator、IPSW、SHSH、blob、
Board Configuration、TSS Saver、SHSH Host、tsschecker ——
这是为了方便你对照官方 Wiki 和教程，避免译名不一致产生歧义。

原始版权
--------
blobsaver 原作者 airsquared，许可协议 GNU GPL v3.0-only。
本版本仅替换界面文案，功能与原版完全一致，未修改任何核心逻辑。
原始 LICENSE 见 blobsaver/LICENSE 或 libraries_used.txt 目录内文件。

关于本汉化
----------
汉化作者：Tameless
联系方式：ha02r89@gmail.com

此汉化仅为方便中文用户使用。除界面文案翻译外，未对软件做任何功能修改，
核心逻辑与原版完全一致。

如原作者对此汉化版本有任何异议，可通过上述邮箱联系，我会第一时间删除。
程序内「帮助 → 关于」对话框中同样载明以上信息。

构建信息
--------
来源版本：v3.6.0（GitHub master 分支）
构建工具：Temurin JDK 25 + jpackage + jlink
打包时间：%(date)s
""" % {"date": time.strftime("%%Y-%%m-%%d")}

def build():
    files = []
    for root, dirs, fnames in os.walk(SRC):
        for fn in fnames:
            files.append(os.path.join(root, fn))
    total = len(files)
    print("待压缩文件数: %d" % total)

    with zipfile.ZipFile(DST, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        z.writestr("blobsaver/README.txt",
                   README.replace("%Y-%m-%d", time.strftime("%Y-%m-%d")))
        for i, f in enumerate(files, 1):
            rel = os.path.relpath(f, SRC)
            z.write(f, os.path.join("blobsaver", rel))
            if i % 50 == 0 or i == total:
                print("  %d/%d" % (i, total))

    size = os.path.getsize(DST)
    print("完成: %s (%.1f MB)" % (DST, size / 1048576))

if __name__ == "__main__":
    build()
