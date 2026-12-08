# xiaomi-projector-home-replace

> 状态：早期探索，机制已实测通过，完整桌面尚未完成。

## 这是什么

**让红米投影仪 5 Pro 开机直接进入第三方桌面**。

不刷机、不 root、不改系统分区，**没有变砖风险**。系统桌面原样保留，按 Home 键随时回去。

> 理论上适用于其他小米/红米投影仪及电视，但目前只实测了 5 Pro，见「限制」。

## 原理

系统设置里有个 **设置 → 信号源设置 → 开机源**，选项里除了系统桌面、HDMI等等，其实还有**一些第三方软件**。

这些包名被硬编码为一份白名单，只要设备上安装了这些软件，这些软件就会显示在开机源里。
在 1.11.13 的 Redmi 投影仪 5 Pro 上，有 8 个白名单软件：

```
com.xiaodianshi.tv.yst     云视听小电视
com.ktcp.video             云视听极光
com.tencent.karaoketv      全民K歌TV
com.dangbei.dbmusic        当贝音乐
com.gitvdemo.video         电视家
com.netease.cloudmusic.tv  网易云音乐TV
com.cibn.tv                央视频TV
com.hunantv.license        芒果TV
```

所以：**把桌面 App 打包成其中一个本机上未安装的软件的包名**，它就会出现在「开机源」里，
开机时被系统自动启动。

整个过程**不碰「默认桌面」**，系统始终认为桌面还是小米桌面，
因此不会触发「换默认桌面导致开机卡死」的问题。

## 实测

Redmi 投影仪 5 Pro / Android 13 / 固件 1.11.13

| 步骤 | 结果 |
|---|---|
| 自建 APK，`applicationId = com.ktcp.video`（本机未装） | ✅ 安装成功 |
| 设置 → 开机源 → 列表中出现该应用 | ✅ |
| 选中、重启 | ✅ **开机直接进入该 App** |
| 按 Home | ✅ 回到 `com.mitv.tvhome` |
| `sys.boot_completed` | ✅ `1`，无崩溃 |

`dumpsys role` 中 HOME 始终是 `com.mitv.tvhome`，从未切换。

## 怎么试

> ⚠️ **先确认你的设备能进 Recovery。** 这里是新发现的路径，别人没踩过。

**1. 确认包名可用**（已安装就停手，别覆盖别人的应用）

```bash
adb shell pm list packages | grep <包名>
```

**2. 装你的 App**（`applicationId` 用白名单里那个空包名）

```bash
adb install -r your-app.apk
```

**3. 设开机源**

设置 → 开机源 → 选你的应用

**4. 重启验证**

```bash
adb reboot
adb shell dumpsys window | grep mCurrentFocus
```

## 怎么回退

设置 → 开机源 → 改回「上次关机信号源」

或者：

```bash
adb shell settings put global tv_boot_source_key other
```

进不去系统时：`adb reboot recovery`（本机 Recovery 无 adb，只能遥控器操作）。

## 限制

- 只实测 **1 台设备 / 1 个固件版本**
- 其他小米/红米型号**均未测试**，非 mt5873 芯片能否用**未知**
- 依赖系统组件 `AsuTvSettings`，某些型号固件可能没有
- 白名单可能随 OTA 变化
- 借用的包名若将来装了正版应用会冲突

## 进度

- [x] 机制验证
- [x] 原型跑通（开机直达）
- [x] 遥控器按键验证
- [ ] HDMI 输入源切换
- [ ] 应用列表
- [ ] 完整桌面
- [ ] 多机型测试

## 为什么做这个

这台投影仪的系统桌面全是推荐和广告，而我常用的只有两个入口：**HDMI** 和 **应用**。

常规换桌面方法在这台机器上会卡死，所以找了另一条路。记录下来，希望帮到同样受困的人。

## 许可

MIT
