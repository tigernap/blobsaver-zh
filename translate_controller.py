#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把 Controller.java 中面向用户的运行时文案替换为简体中文。

只改字符串字面量,不改任何逻辑。
特别注意: 绝不能动 switch/case 的枚举名、URL、文件路径、以及用于 UI 比对的字符串常量
(如 new ButtonType("Libraries Used") 之后 case "Libraries Repo" 依赖它保持一致)。
"""

import io

SRC = r"F:\AgentWork\blobsaver-master\src\main\java\airsquared\blobsaver\app\Controller.java"

# (原文, 译文) —— 必须保持 Java 字符串字面量语义
PAIRS = [
    # 绑定式动态菜单文本
    ('.then("Hide Background Settings").otherwise("Show Background Settings")',
     '.then("隐藏后台设置").otherwise("显示后台设置")'),
    ('.then("Select Devices").otherwise("Saved Devices")',
     '.then("选择设备").otherwise("已保存的设备")'),
    ('.then("Back").otherwise("Auto-Save Settings")',
     '.then("返回").otherwise("自动保存设置")'),
    ('deleteDeviceMenu.textProperty().bind(Bindings.concat("Remove ",',
     'deleteDeviceMenu.textProperty().bind(Bindings.concat("删除设备 ",'),
    ('.then("Saved Device")', '.then("已保存的设备")'),
    ('.orElse("Version")', '.orElse("固件版本")'),

    # 文件选择器
    ('chooser.setTitle("Choose an IPSW or Build Manifest file")',
     'chooser.setTitle("选择 IPSW 或 Build Manifest 文件")'),
    ('new FileChooser.ExtensionFilter("IPSW files, Plist files", "*.ipsw", "*.plist")',
     'new FileChooser.ExtensionFilter("IPSW 文件、Plist 文件", "*.ipsw", "*.plist")'),
    ('new FileChooser.ExtensionFilter("XML File", "*.xml")',
     'new FileChooser.ExtensionFilter("XML 文件", "*.xml")'),

    # 设备命名
    ('textInputDialog.setTitle("Name Device")',
     'textInputDialog.setTitle("为设备命名")'),
    ('textInputDialog.setHeaderText("Name Device")',
     'textInputDialog.setHeaderText("为设备命名")'),
    ('textInputDialog.setContentText("Please enter a name for the device:")',
     'textInputDialog.setContentText("请输入该设备的名称:")'),
    ('Utils.showConfirmAlert("Are you sure you would like to remove the device \\"" + device + "\\"?"',
     'Utils.showConfirmAlert("确定要删除设备 \\"" + device + "\\" 吗?"'),

    # 保存路径提示
    ('new ButtonType("Open URL")', 'new ButtonType("打开链接")'),
    ('alert.setTitle("Tips: Blob File Directory")',
     'alert.setTitle("提示:blob 文件保存目录")'),
    ('alert.setHeaderText("Tips")', 'alert.setHeaderText("提示")'),

    # IPSW 链接帮助
    ('alert.setTitle("Help: IPSW URL")',
     'alert.setTitle("帮助:IPSW 链接")'),
    ('alert.setHeaderText("Help")', 'alert.setHeaderText("帮助")'),

    # 关于页 —— ButtonType 文案与后面的 case 标签必须一致
    ('new ButtonType("Libraries Used")', 'new ButtonType("所用库")'),
    ('new ButtonType("License")', 'new ButtonType("许可协议")'),
    ('new ButtonType("GitHub Repo")', 'new ButtonType("GitHub 仓库")'),
    ('alert.setTitle("About")', 'alert.setTitle("关于")'),
    ('case "GitHub Repo" ->', 'case "GitHub 仓库" ->'),
    ('case "Libraries Used" ->', 'case "所用库" ->'),

    # 后台任务按钮
    ('startBackgroundButton.setText("Stop background")',
     'startBackgroundButton.setText("停止后台任务")'),
    ('startBackgroundButton.setText("Start background")',
     'startBackgroundButton.setText("启动后台任务")'),
    ('createTSS("Testing device...")', 'createTSS("正在检测设备...")'),

    # 检查频率
    ('alert.setTitle("Frequency to check for new blobs")',
     'alert.setTitle("检查新 blob 的频率")'),
    ('alert.setHeaderText("Frequency to check")',
     'alert.setHeaderText("检查频率")'),

    # 后台任务相关提示
    ('Utils.showInfoAlert("You will need to restart the background for changes to take effect.", new ButtonType("Stop Background"))',
     'Utils.showInfoAlert("需要重启后台任务,更改才会生效。", new ButtonType("停止后台任务"))'),
    ('Utils.showInfoAlert("A background saving task has been scheduled. You can now quit this application, and blobs will continue to be saved at the interval you set.")',
     'Utils.showInfoAlert("后台保存任务已排定。现在可以关闭本程序,blob 会按你设定的间隔继续保存。")'),
    ('Utils.showUnreportableError("Background saving is not enabled. Try again with the debug log open to check for any errors.")',
     'Utils.showUnreportableError("后台保存未启用。请打开调试日志重试,查看具体错误。")'),

    # 清除数据 / 导入
    ('Utils.showConfirmAlert("Are you sure you would like to clear all blobsaver data?")',
     'Utils.showConfirmAlert("确定要清除 blobsaver 的全部数据吗?")'),
    ('Utils.showInfoAlert("The application data has been removed. \\nThe application will now exit.")',
     'Utils.showInfoAlert("应用数据已被清除。\\n程序即将退出。")'),
    ('Utils.showUnreportableError("There was an error importing the preferences. " +\n                        "Ensure that the right file is selected and the file isn\'t damaged.")',
     'Utils.showUnreportableError("导入配置时出错。" +\n                        "请确认已选中正确的文件,且文件未损坏。")'),
    ('Utils.showConfirmAlert("Continuing will import all presets into saved devices from blobsaver version 2.5.5 and older.")',
     'Utils.showConfirmAlert("继续将把 blobsaver 2.5.5 及更早版本中的全部预设导入为已保存的设备。")'),

    # 原生库加载失败
    ('Utils.showUnreportableError("Unable to load native libraries. Ensure you have libimobiledevice installed and as libimobiledevice.so. If it is installed under a different name, try creating a symlink.")',
     'Utils.showUnreportableError("无法加载原生库。请确认已安装 libimobiledevice 且文件名为 libimobiledevice.so。若文件名不同,请尝试创建符号链接。")'),

    # APNonce 读取确认框
    ('alert1.setHeaderText("Read APNonce from connected device")',
     'alert1.setHeaderText("从已连接设备读取 APNonce")'),
    ('alert2.setHeaderText("Read APNonce from connected device")',
     'alert2.setHeaderText("从已连接设备读取 APNonce")'),
    ('"Your device will enter recovery mode while retrieving the APNonce and will automatically reboot to normal mode when complete."',
     '"读取 APNonce 期间设备将进入恢复模式,完成后会自动重启回正常模式。"'),

    # 保存变量提示
    ('"You are using the ${Name} variable but no saved device has been selected. Maybe you forgot to save or select the device first?"',
     '"你使用了 ${Name} 变量,但当前没有选中任何已保存的设备。是否忘了先保存或选择设备?"'),

    # 保存过程
    ('createTSS("Saving blobs...")', 'createTSS("正在保存 blob...")'),
    ('runningAlert.setHeaderText("Saving blobs...              ")',
     'runningAlert.setHeaderText("正在保存 blob...              ")'),

    # 通用错误
    ('Utils.showReportableError("An unknown error occurred.", Utils.exceptionToString(e))',
     'Utils.showReportableError("发生未知错误。", Utils.exceptionToString(e))'),
    ('Utils.showReportableError("An unknown error occurred.", Utils.exceptionToString(task.getException()))',
     'Utils.showReportableError("发生未知错误。", Utils.exceptionToString(task.getException()))'),
    ('Utils.showReportableError("An unknown error occurred.", Utils.exceptionToString(t))',
     'Utils.showReportableError("发生未知错误。", Utils.exceptionToString(t))'),
]

def main():
    with io.open(SRC, "r", encoding="utf-8", newline="") as f:
        text = f.read()

    ok, missing = 0, []
    for en, zh in PAIRS:
        if en in text:
            text = text.replace(en, zh)
            ok += 1
        else:
            missing.append(en[:70])

    with io.open(SRC, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    print("替换成功: %d / %d" % (ok, len(PAIRS)))
    if missing:
        print("未匹配 (%d):" % len(missing))
        for m in missing:
            print("   ", m)

if __name__ == "__main__":
    main()
