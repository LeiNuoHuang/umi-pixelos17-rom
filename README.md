# PixelOS 17.0 for Xiaomi Mi 10 (umi) / 小米 10 PixelOS 17.0

[English](#english) · [繁體中文（台灣）](#繁體中文台灣)

## English

**Authors** · LeiNuoHuang × GPT-6.2 Sol

Unofficial `userdebug` ROM for the Xiaomi Mi 10 (`umi`). One `umi` booted this build with SELinux enforcing. Compatibility with other variants, all hardware features and data-preserving upgrades remains unverified.

| Item | Value |
| --- | --- |
| Build | `PixelOS_umi-17.0-20261211-2207` · `custom_umi-cp2a-userdebug` |
| Build time | 2026-12-11 22:07 UTC / 2026-12-12 06:07 Taiwan time |
| Android | 17 · API 37 · build ID `CP2A.260605.016` · incremental `1797026855` |
| Security patch | 2026-12-01 |
| Kernel | `4.19.325-cip136-st20-perf-g6b34d2476532` |
| OTA | Full non-A/B block OTA, signed with the Android public development `testkey` |
| Features | Google apps included. The device uses its upstream camera cutout and status bar layout. MIUI Camera and Circle to Search add-on modules are distributed separately. |

### Download and verify

Download both `.part01` and `.part02` assets and the original ZIP’s `.sha256` file into the same directory. Each part is 1,456,944,200 bytes. Join them in order before using recovery. The reconstructed ZIP is 2,913,888,400 bytes.

```sh
cat PixelOS_umi-17.0-20261211-2207.zip.part01 PixelOS_umi-17.0-20261211-2207.zip.part02 > PixelOS_umi-17.0-20261211-2207.zip
sha256sum -c PixelOS_umi-17.0-20261211-2207.zip.sha256
```

On Windows, run the following in **Command Prompt** and compare the reported hash.

```bat
copy /b PixelOS_umi-17.0-20261211-2207.zip.part01+PixelOS_umi-17.0-20261211-2207.zip.part02 PixelOS_umi-17.0-20261211-2207.zip
certutil -hashfile PixelOS_umi-17.0-20261211-2207.zip SHA256
```

Original ZIP SHA-256

`f0c2d74613af7f9f612efae75101c294ff459145e1c2864773ae8e5a8cfdf021`

Assets also include the `boot.img`, `recovery.img`, and `dtbo.img` extracted from this signed OTA ZIP, OTA metadata, and `SHA256SUMS` for the parts and accompanying files.

Use an unlocked `umi` with compatible Android 13 stock firmware and a recovery that supports this OTA. Back up your data before migration. The published LineageOS guide documents device-specific firmware and recovery requirements. A clean install can erase user data. [Xiaomi Mi 10 installation guide](https://lineageos.github.io/lineage_wiki/devices/umi/install/)

### Source and build notes

Based on PixelOS `seventeen` at manifest commit `f6569165434bab2e0e5b342d043aa873f66515c4`, with the LineageOS 24.0 Xiaomi device trees and SM8250 kernel. The repository includes the pinned source manifest, local device manifest, and the two local build patches. Upstream components retain their respective licenses. [PixelOS manifest](https://github.com/PixelOS-AOSP/android_manifest/tree/seventeen) · [umi device tree](https://github.com/LineageOS/android_device_xiaomi_umi/tree/8e115b1ed63caa3ee5c3d52df0a7bce7c27512cd) · [SM8250 kernel source](https://github.com/LineageOS/android_kernel_xiaomi_sm8250/tree/6b34d24765327d746074c8e53b5ad0d24a51acc7) · [Pinned sources and patches](https://github.com/LeiNuoHuang/umi-pixelos17-rom/tree/main/source)

Vendor blobs were extracted from the official LineageOS `lineage-24.0-20261206-nightly-umi-signed.zip` (SHA-256 `6ef0e62dc81192b23a1ffd5f7a2aa29d62db162913d2e751aa9b4d9df364a102`). The extraction tool reported a SHA-1 mismatch for `WfdService.apk`. This build uses the copy from that verified OTA. Wireless display behavior remains unverified. The OTA fingerprint uses the Xiaomi Android 13 vendor fingerprint. The installed OS reports Android 17.

## 繁體中文（台灣）

**作者** · LeiNuoHuang × GPT-6.2 Sol

小米 10（`umi`）的非官方 `userdebug` ROM。已在一台 `umi` 實機確認開機及 SELinux Enforcing。其他子型號、完整硬體功能與保留資料的升級方式仍待驗證。

| 項目 | 資訊 |
| --- | --- |
| 建置版本 | `PixelOS_umi-17.0-20261211-2207` · `custom_umi-cp2a-userdebug` |
| 建置時間 | 2026-12-12 06:07 台灣時間 / 2026-12-11 22:07 UTC |
| Android | 17 · API 37 · 建置 ID `CP2A.260605.016` · 增量版本 `1797026855` |
| 安全性更新 | 2026-12-01 |
| 核心 | `4.19.325-cip136-st20-perf-g6b34d2476532` |
| OTA | 完整非 A/B 區塊式 OTA，以 Android 公開開發金鑰 `testkey` 簽署 |
| 功能 | 內建 Google 應用程式。相機開孔和狀態列沿用上游裝置設定。MIUI 相機和畫圈搜尋模組另行發布。 |

### 下載與校驗

把 `.part01`、`.part02` 及原始 ZIP 的 `.sha256` 檔案下載到同一資料夾。每段為 1,456,944,200 bytes。依順序合併後再交由 Recovery 安裝，合併後的 ZIP 為 2,913,888,400 bytes。

```sh
cat PixelOS_umi-17.0-20261211-2207.zip.part01 PixelOS_umi-17.0-20261211-2207.zip.part02 > PixelOS_umi-17.0-20261211-2207.zip
sha256sum -c PixelOS_umi-17.0-20261211-2207.zip.sha256
```

Windows 請在 **命令提示字元** 執行下列指令，再核對雜湊值。

```bat
copy /b PixelOS_umi-17.0-20261211-2207.zip.part01+PixelOS_umi-17.0-20261211-2207.zip.part02 PixelOS_umi-17.0-20261211-2207.zip
certutil -hashfile PixelOS_umi-17.0-20261211-2207.zip SHA256
```

原始 ZIP 的 SHA-256

`f0c2d74613af7f9f612efae75101c294ff459145e1c2864773ae8e5a8cfdf021`

發布附件也提供從本版已簽署 OTA ZIP 提取的 `boot.img`、`recovery.img`、`dtbo.img`、OTA 中繼資料，以及可校驗分段與附件的 `SHA256SUMS`。

請使用已解鎖 Bootloader、具備相容 Android 13 原廠底層韌體和支援此 OTA 的 Recovery 的 `umi`。從其他 ROM 遷移前請先備份資料。LineageOS 的裝置指南列出韌體及 Recovery 需求。乾淨安裝可能清除使用者資料。 [小米 10 安裝指南](https://lineageos.github.io/lineage_wiki/devices/umi/install/)

### 原始碼與建置紀錄

以 PixelOS `seventeen` 的 manifest 提交 `f6569165434bab2e0e5b342d043aa873f66515c4` 為基底，搭配 LineageOS 24.0 的 Xiaomi 裝置樹和 SM8250 核心。儲存庫提供固定版本的原始碼 manifest、裝置 local manifest 與兩個本機建置補丁。各上游元件沿用各自的授權。 [PixelOS manifest](https://github.com/PixelOS-AOSP/android_manifest/tree/seventeen) · [umi 裝置樹](https://github.com/LineageOS/android_device_xiaomi_umi/tree/8e115b1ed63caa3ee5c3d52df0a7bce7c27512cd) · [SM8250 核心原始碼](https://github.com/LineageOS/android_kernel_xiaomi_sm8250/tree/6b34d24765327d746074c8e53b5ad0d24a51acc7) · [原始碼版本與補丁](https://github.com/LeiNuoHuang/umi-pixelos17-rom/tree/main/source)

Vendor 檔案取自官方 LineageOS `lineage-24.0-20261206-nightly-umi-signed.zip`，SHA-256 為 `6ef0e62dc81192b23a1ffd5f7a2aa29d62db162913d2e751aa9b4d9df364a102`。提取工具回報 `WfdService.apk` 的 SHA-1 與裝置樹記錄不同，本版採用已校驗 OTA 內的檔案。無線顯示功能仍待驗證。OTA fingerprint 沿用 Xiaomi Android 13 的供應商識別字串，實機系統回報 Android 17。
