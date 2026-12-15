#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把 blobsaver.fxml 中的界面文案替换为简体中文(仅替换属性值,保持 XML 结构不变)"""

import io, sys, os

FXML = r"F:\AgentWork\blobsaver-master\src\main\resources\airsquared\blobsaver\app\blobsaver.fxml"

# 英文原文 -> 中文译文
# 术语处理:blob / SHSH / IPSW / ECID / APNonce / Generator / tsschecker 等
# 保留英文(或中文+英文),避免用户失去对领域术语的识别能力。
PAIRS = [
    # ---- 菜单栏 ----
    ('text="File"',                                  'text="文件"'),
    ('text="Export Saved Devices..."',               'text="导出已保存的设备..."'),
    ('text="Import Saved Devices"',                  'text="导入已保存的设备"'),
    ('text="From XML"',                              'text="从 XML 文件导入"'),
    ('text="From Older blobsaver Versions"',         'text="从旧版 blobsaver 导入"'),
    ('text="Save Device"',                           'text="保存当前设备"'),
    ('text="Remove Saved Device"',                   'text="删除已保存的设备"'),
    ('text="Check for Updates..."',                  'text="检查更新..."'),
    ('text="Uninstall..."',                          'text="卸载并清除数据..."'),
    ('text="View"',                                  'text="视图"'),
    ('text="Dark Mode"',                             'text="深色模式"'),
    ('text="Disabled"',                              'text="关闭"'),
    ('text="Sync With OS"',                          'text="跟随系统"'),
    ('text="Enabled"',                               'text="开启"'),
    ('text="Show Older Devices"',                    'text="显示已保存的旧设备"'),
    ('text="Show Background Settings"',              'text="显示后台设置"'),
    ('text="Window"',                                'text="窗口"'),
    ('text="Debug Log"',                             'text="调试日志"'),
    ('text="Help"',                                  'text="帮助"'),
    ('text="Check for Valid Blobs..."',              'text="检查 blob 是否有效..."'),
    ('text="Exit Recovery Mode..."',                 'text="退出恢复模式..."'),
    ('text="Disable Sending Analytics"',             'text="禁止发送匿名统计"'),
    ('text="Always Save New Blobs"',                 'text="始终保存新的 blob"'),
    ('text="blobsaver Help/Wiki"',                   'text="blobsaver 帮助 / Wiki"'),
    ('text="Send Feedback (Github Issue)"',          'text="反馈问题(Github Issue)"'),
    ('text="Send Feedback (Reddit PM)"',             'text="反馈问题(Reddit 私信)"'),
    ('text="Donate!"',                               'text="捐赠支持!"'),
    ('text="About"',                                 'text="关于"'),

    # ---- 设备信息区 ----
    ('text="ECID:"',                                 'text="ECID(设备唯一标识):"'),
    ('promptText="ECID"',                            'promptText="ECID"'),
    ('text="Read from device"',                      'text="从设备读取"'),
    ('text="Identifier"',                            'text="设备型号"'),
    ('text="Manually Specify Identifier:"',          'text="手动指定型号标识:"'),
    ('promptText="Identifier"',                      'promptText="型号标识"'),

    # ---- 版本区 ----
    ('text="Version"',                               'text="固件版本"'),
    ('text="All Signed Versions"',                   'text="所有已签名版本"'),
    ('text="Include Betas"',                         'text="包含测试版(Beta)"'),
    ('text="Manually Specify URL"',                  'text="手动指定链接"'),
    ('promptText="Version"',                         'promptText="固件版本"'),
    ('promptText="URL to .ipsw or build manifest .plist"',
     'promptText=".ipsw 或 build manifest(.plist)文件的链接"'),
    ('text="Get the download URL for the .ipsw from theiphonewiki.com/wiki/Beta_Firmware and paste it here"',
     'text="从 theiphonewiki.com/wiki/Beta_Firmware 获取 .ipsw 的下载链接,并粘贴到此处"'),

    # ---- 主板 / APNonce ----
    ('text="Internal Name/Board Configuration:"',    'text="内部名称 / 主板配置(Board Config):"'),
    ('promptText="Board Configuration"',             'promptText="主板配置"'),
    ('text="Specify APNonce:"',                       'text="指定 APNonce:"'),
    ('promptText="APNonce"',                         'promptText="APNonce"'),
    ('promptText="Generator (Optional)"',            'promptText="Generator(可选)"'),

    # ---- 保存位置 ----
    ('text="Location"',                              'text="保存位置"'),
    ('promptText="Path"',                            'promptText="保存路径"'),
    ('text="Click to see how to customize where blobs are saved"',
     'text="点击查看如何自定义 blob 的保存位置"'),

    # ---- 云端同步 ----
    ('text="Also save to TSS Saver"',                'text="同时保存到 TSS Saver"'),
    ('text="Also save to SHSH Host"',                'text="同时保存到 SHSH Host"'),

    # ---- 按钮 ----
    ('text="Go"',                                    'text="开始保存"'),
    ('text="Saved Devices"',                         'text="已保存的设备"'),
    ('text="Force check"',                           'text="立即检查"'),
    ('text="Change frequency"',                      'text="修改检查频率"'),
    ('text="Start background"',                      'text="启动后台任务"'),
    ('text="Auto-Save Settings"',                    'text="自动保存设置"'),
]

def main():
    with io.open(FXML, "r", encoding="utf-8", newline="") as f:
        text = f.read()

    changed, missing = 0, []
    for en, zh in PAIRS:
        # 用精确的属性片段匹配,避免误伤
        needle = en
        if needle in text:
            cnt = text.count(needle)
            text = text.replace(needle, zh)
            changed += cnt
        else:
            missing.append(en)

    with io.open(FXML, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    print("替换成功条目数: %d" % changed)
    if missing:
        print("未找到 (%d):" % len(missing))
        for m in missing:
            print("   ", m)
    else:
        print("全部条目均已匹配")

if __name__ == "__main__":
    main()
