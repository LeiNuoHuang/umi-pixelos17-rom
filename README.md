# 📱 小米 10（umi）PixelOS 17.0 非官方版

繁體中文（台灣） · [English](README.en.md)

**作者** · LeiNuoHuang × GPT-6.2 Sol

小米 10（umi）專用。此版改用真正的 `custom_umi-cp2a-user` 建置。標準系統移除 ADB Root 服務，並將相關 SELinux 除錯授權限於 userdebug 和 eng。Recovery 安裝時會為所選 boot 寫入配對的 vbmeta。

| 項目 | 版本 |
| --- | --- |
| ROM | `PixelOS_UNOFFICIAL_umi-17.0-20261220-0805` |
| UTC | 2026-12-20 08:05:44 · Taipei 16:05:44 |
| Android | 17 · API 37 · `CP2A.260605.016` · `1797753944` |
| 安全性更新 | 2026-12-01 |
| 標準核心 | `4.19.325-cip136-st20-perf-g6b34d2476532` |
| OTA | Full BLOCK · non-A/B · 2,983,197,969 bytes |

## 下載與校驗

[Recovery · SHA256SUMS · OTA metadata](https://github.com/LeiNuoHuang/umi-pixelos17-rom/releases/tag/17.0-20261220-0805)

全量包另由 [SourceForge](https://sourceforge.net/projects/umi-pixelos17-rom/files/umi/) 提供。若目錄尚未列出下方檔名，請等待上架，勿搭配舊版 ZIP。

`PixelOS_UNOFFICIAL_umi-17.0-20261220-0805.zip`

SHA-256 `ba6c1cbf1ed2f196a4cf5fbab05cb3b18e35178dd4ebdfff74212c151cd93fae`

已完成主機端驗證，四種 boot 的實機安裝結果尚未全部確認。OTA 使用 Android 公開 testkey 簽署，無法單靠簽章確認發布者。請先備份並核對 SHA-256。

將 ZIP 與[校驗檔](PixelOS_UNOFFICIAL_umi-17.0-20261220-0805.zip.sha256)放在同一目錄。

```sh
sha256sum -c PixelOS_UNOFFICIAL_umi-17.0-20261220-0805.zip.sha256
```

Windows

```bat
certutil -hashfile PixelOS_UNOFFICIAL_umi-17.0-20261220-0805.zip SHA256
```

## 安裝

1. 確認裝置為 umi、Bootloader 已解鎖，且已安裝相容的 Android 13 原廠底層韌體。乾淨安裝可能清除資料。 [umi guide](https://lineageos.github.io/lineage_wiki/devices/umi/install/)
2. 使用本版 recovery.img，選擇從 ADB 安裝，並在電腦上執行 `adb sideload PixelOS_UNOFFICIAL_umi-17.0-20261220-0805.zip`
3. 預設為標準 boot。也可選擇以下任一無 SUSFS 的 Root 方案，或取消安裝。管理器需另行安裝。

- [KernelSU v3.3.2](https://github.com/tiann/KernelSU/releases/tag/v3.3.2)
- [KernelSU Next v3.4.2](https://github.com/KernelSU-Next/KernelSU-Next/releases/tag/v3.4.2)
- [BakaSU v4.2.0-rc3](https://github.com/Baka-SU/BakaSU/releases/tag/v4.2.0-rc3)

畫圈搜尋預設關閉。舊版 [畫圈搜尋](https://github.com/LeiNuoHuang/umi-pixelos17-circle-to-search)、[相機](https://github.com/LeiNuoHuang/umi-pixelos17-miui-camera) 與 [鎖屏模組](legacy/lockscreen/) 的測試結果僅適用於各自列出的版本。

[補丁與建置說明](source/README.md) · [user build](build-umi-user.sh) · [OTA packager](build-recovery-selector-ota.py)

## 🛠️ 原始碼與建置紀錄

本版標準核心使用提交 `6b34d24765327d746074c8e53b5ad0d24a51acc7`。 [對應的 SM8250 核心原始碼](https://github.com/LineageOS/android_kernel_xiaomi_sm8250/tree/6b34d24765327d746074c8e53b5ad0d24a51acc7)

以 PixelOS `seventeen` 的 manifest 提交 `f6569165434bab2e0e5b342d043aa873f66515c4` 為基底，搭配 LineageOS 24.0 的 Xiaomi 裝置樹和 SM8250 核心。儲存庫提供固定版本的原始碼 manifest、裝置 local manifest 與 20 份專案補丁。各上游元件沿用各自的授權。 [PixelOS manifest](https://github.com/PixelOS-AOSP/android_manifest/tree/seventeen) · [umi 裝置樹](https://github.com/LineageOS/android_device_xiaomi_umi/tree/8e115b1ed63caa3ee5c3d52df0a7bce7c27512cd) · [原始碼版本與補丁](https://github.com/LeiNuoHuang/umi-pixelos17-rom/tree/main/source)

Vendor 檔案取自官方 LineageOS `lineage-24.0-20261206-nightly-umi-signed.zip`，SHA-256 為 `6ef0e62dc81192b23a1ffd5f7a2aa29d62db162913d2e751aa9b4d9df364a102`。提取工具回報 `WfdService.apk` 的 SHA-1 與裝置樹記錄不同，本版採用已校驗 OTA 內的檔案。無線顯示功能仍待驗證。OTA fingerprint 沿用 Xiaomi Android 13 的供應商識別字串，實機系統回報 Android 17。
