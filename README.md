# 📱 小米 10（umi）PixelOS 17.0 非官方版

繁體中文（台灣） · [English](README.en.md)

**作者** · LeiNuoHuang × GPT-6.2 Sol

小米 10（`umi`）的非官方 `userdebug` ROM。已在一台 `umi` 實機確認開機及 SELinux Enforcing。其他子型號、完整硬體功能與保留資料的升級方式仍待驗證。

| 項目 | 資訊 |
| --- | --- |
| 建置版本 | `PixelOS_UNOFFICIAL_umi-17.0-20261218-1654` · `custom_umi-cp2a-userdebug` |
| 建置時間 | 2026-12-19 00:54 台灣時間 / 2026-12-18 16:54 UTC |
| Android | 17 · API 37 · 建置 ID `CP2A.260605.016` · 增量版本 `1797612856` |
| 安全性更新 | 2026-12-01 |
| 核心 | `4.19.325-cip136-st20-perf-g6b34d2476532` |
| OTA | 完整非 A/B 區塊式 OTA，以 Android 公開開發金鑰 `testkey` 簽署，含 Recovery boot 選單 |
| 功能 | 內建 Google 應用程式。相機開孔和狀態列沿用上游裝置設定。 |

## 📥 下載與校驗

完整 ROM 檔名為 `PixelOS_UNOFFICIAL_umi-17.0-20261218-1654.zip`（2,991,517,861 bytes）。[SourceForge 下載目錄](https://sourceforge.net/projects/umi-pixelos17-rom/files/umi/)

🔐 原始 ZIP 的 SHA-256

`b7e1e9b4b0c8a0d19a4256e53ff98944dc3948053fbb392734478fe022ffd65d`

下載 ZIP 和對應的 `.sha256` 檔案後，在同一資料夾執行下列指令。

```sh
sha256sum -c PixelOS_UNOFFICIAL_umi-17.0-20261218-1654.zip.sha256
```

Windows 可在命令提示字元執行下列指令，再比對上面的 SHA-256。

```bat
certutil -hashfile PixelOS_UNOFFICIAL_umi-17.0-20261218-1654.zip SHA256
```

本版搭配專用 Recovery 安裝。 [GitHub Release 17.0-20261218-1654](https://github.com/LeiNuoHuang/umi-pixelos17-rom/releases/tag/17.0-20261218-1654)

Recovery boot 選單提供標準 boot、KernelSU v3.3.2、KernelSU Next v3.4.2、BakaSU v4.2.0-rc3 及取消安裝。三個 Root boot 均為無 SUSFS 版本。

安裝時先使用發行頁提供的 Recovery，再透過 ADB sideload 安裝全量包。選擇 Root 後請自行安裝相對應的官方管理器。全量包內的 vendor Recovery 還原內容仍為原版，後續安裝如需選單，請再次使用專用 Recovery。

Recovery 選單的[原始碼補丁](source/umi-recovery-selector.patch)與[OTA 封裝腳本](build-recovery-selector-ota.py)已提供。封裝腳本以同版標準 OTA 及三個已校驗的 Root boot 為輸入。

請使用已解鎖 Bootloader、具備相容 Android 13 原廠底層韌體和支援此 OTA 的 Recovery 的 `umi`。從其他 ROM 遷移前請先備份資料。LineageOS 的裝置指南列出韌體及 Recovery 需求。乾淨安裝可能清除使用者資料。 [小米 10 安裝指南](https://lineageos.github.io/lineage_wiki/devices/umi/install/)

## 🧩 推薦模組

本版 ROM 可透過以下選用模組加入 MIUI 相機和畫圈搜尋。兩個模組皆適用於小米 10（`umi`）的 `PixelOS_umi-17.0-20261211-2207`（建置編號 `1797026855`），目前的實機測試使用 Magisk。KernelSU、KernelSU Next、APatch 的相容性仍待驗證。

- **小米 10 MIUI 相機，LeiNuoHuang × GPT-6.2 Sol**。提供 108MP 拍照與前後鏡頭錄影等功能。Root 管理器須支援掛載模組的 `system` 和 `vendor` 檔案。各拍攝模式的支援範圍請見原專案。 [原專案與安裝說明](https://github.com/LeiNuoHuang/umi-pixelos17-miui-camera) · [v1.0 下載](https://github.com/LeiNuoHuang/umi-pixelos17-miui-camera/releases/tag/v1.0)
- **小米 10 畫圈搜尋，LeiNuoHuang × GPT-6.2 Sol**。安裝後重新啟動並解鎖手機，再長按導覽列或主畫面按鈕。螢幕翻譯依賴 Google 應用程式及其版本，專案測試使用 `17.82.15.sa.arm64`。 [原專案與安裝說明](https://github.com/LeiNuoHuang/umi-pixelos17-circle-to-search) · [v1.0 下載](https://github.com/LeiNuoHuang/umi-pixelos17-circle-to-search/releases/tag/v1.0)

請從 Root 管理器的「模組」頁面安裝 ZIP，完成後重新啟動。分享或再散布原版或修改版時，請標明原專案出處。第三方元件依各自授權使用。 [MIUI 相機授權](https://github.com/LeiNuoHuang/umi-pixelos17-miui-camera/blob/main/LICENSE.md) · [畫圈搜尋授權](https://github.com/LeiNuoHuang/umi-pixelos17-circle-to-search/blob/main/LICENSE.md)

## 🛠️ 原始碼與建置紀錄

本版核心使用提交 `6b34d24765327d746074c8e53b5ad0d24a51acc7`。 [對應的 SM8250 核心原始碼](https://github.com/LineageOS/android_kernel_xiaomi_sm8250/tree/6b34d24765327d746074c8e53b5ad0d24a51acc7)

以 PixelOS `seventeen` 的 manifest 提交 `f6569165434bab2e0e5b342d043aa873f66515c4` 為基底，搭配 LineageOS 24.0 的 Xiaomi 裝置樹和 SM8250 核心。儲存庫提供固定版本的原始碼 manifest、裝置 local manifest 與兩個本機建置補丁。各上游元件沿用各自的授權。 [PixelOS manifest](https://github.com/PixelOS-AOSP/android_manifest/tree/seventeen) · [umi 裝置樹](https://github.com/LineageOS/android_device_xiaomi_umi/tree/8e115b1ed63caa3ee5c3d52df0a7bce7c27512cd) · [原始碼版本與補丁](https://github.com/LeiNuoHuang/umi-pixelos17-rom/tree/main/source)

Vendor 檔案取自官方 LineageOS `lineage-24.0-20261206-nightly-umi-signed.zip`，SHA-256 為 `6ef0e62dc81192b23a1ffd5f7a2aa29d62db162913d2e751aa9b4d9df364a102`。提取工具回報 `WfdService.apk` 的 SHA-1 與裝置樹記錄不同，本版採用已校驗 OTA 內的檔案。無線顯示功能仍待驗證。OTA fingerprint 沿用 Xiaomi Android 13 的供應商識別字串，實機系統回報 Android 17。
