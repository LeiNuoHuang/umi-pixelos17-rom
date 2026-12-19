# 📱 Unofficial PixelOS 17.0 for Xiaomi Mi 10 (umi)

[繁體中文（台灣）](README.md) · English

**Authors** · LeiNuoHuang × GPT-6.2 Sol

Unofficial `userdebug` ROM for the Xiaomi Mi 10 (`umi`). One `umi` booted this build with SELinux enforcing. Compatibility with other variants, all hardware features and data-preserving upgrades remains unverified.

| Item | Value |
| --- | --- |
| Build | `PixelOS_UNOFFICIAL_umi-17.0-20261218-1654` · `custom_umi-cp2a-userdebug` |
| Build time | 2026-12-18 16:54 UTC / 2026-12-19 00:54 Taiwan time |
| Android | 17 · API 37 · build ID `CP2A.260605.016` · incremental `1797612856` |
| Security patch | 2026-12-01 |
| Kernel | `4.19.325-cip136-st20-perf-g6b34d2476532` |
| OTA | Full non-A/B block OTA with a Recovery boot selector, signed with the Android public development `testkey` |
| Features | Google apps included. The device uses its upstream camera cutout and status bar layout. |

## 📥 Download and verify

The complete ROM filename is `PixelOS_UNOFFICIAL_umi-17.0-20261218-1654.zip` (2,991,517,861 bytes). [SourceForge download directory](https://sourceforge.net/projects/umi-pixelos17-rom/files/umi/)

🔐 Original ZIP SHA-256

`b7e1e9b4b0c8a0d19a4256e53ff98944dc3948053fbb392734478fe022ffd65d`

Download the ZIP and its `.sha256` file, then run the following command in the same directory.

```sh
sha256sum -c PixelOS_UNOFFICIAL_umi-17.0-20261218-1654.zip.sha256
```

On Windows, run the following command in Command Prompt and compare the result with the SHA-256 above.

```bat
certutil -hashfile PixelOS_UNOFFICIAL_umi-17.0-20261218-1654.zip SHA256
```

This build requires the matching Recovery for installation. [GitHub Release 17.0-20261218-1654](https://github.com/LeiNuoHuang/umi-pixelos17-rom/releases/tag/17.0-20261218-1654)

The Recovery boot selector offers standard boot, KernelSU v3.3.2, KernelSU Next v3.4.2, BakaSU v4.2.0-rc3, and cancel. All three Root boots are built without SUSFS.

Use the matching Recovery from the release page, then install the full OTA via ADB sideload. After choosing a Root option, manually install the matching official manager. The vendor recovery restoration contents in this OTA are still from the original build, so use the matching Recovery again for subsequent installations that require the selector.

The [Recovery source patch](source/umi-recovery-selector.patch) and [OTA packaging script](build-recovery-selector-ota.py) are available. The script takes the standard OTA of the same version and three verified Root boot images as inputs.

Use an unlocked `umi` with compatible Android 13 stock firmware and a recovery that supports this OTA. Back up your data before migration. The published LineageOS guide documents device-specific firmware and recovery requirements. A clean install can erase user data. [Xiaomi Mi 10 installation guide](https://lineageos.github.io/lineage_wiki/devices/umi/install/)

## 🧩 Recommended add-ons

These optional modules add MIUI Camera and Circle to Search to `PixelOS_umi-17.0-20261211-2207` (build `1797026855`) on the Xiaomi Mi 10 (`umi`). Both were tested on-device with Magisk. Compatibility with KernelSU, KernelSU Next, and APatch remains unverified.

- **MIUI Camera for Xiaomi Mi 10 by LeiNuoHuang × GPT-6.2 Sol.** Adds features including 108 MP photos and front and rear video recording. The root manager must support mounting the module's `system` and `vendor` files. See the project for the supported camera modes. [Project and installation instructions](https://github.com/LeiNuoHuang/umi-pixelos17-miui-camera/blob/main/README.en.md) · [v1.0 download](https://github.com/LeiNuoHuang/umi-pixelos17-miui-camera/releases/tag/v1.0)
- **Circle to Search for Xiaomi Mi 10 by LeiNuoHuang × GPT-6.2 Sol.** After installation, reboot and unlock the phone, then long-press the navigation handle or Home button. Screen translation depends on the Google app and its version. The project tested with `17.82.15.sa.arm64`. [Project and installation instructions](https://github.com/LeiNuoHuang/umi-pixelos17-circle-to-search/blob/main/README.en.md) · [v1.0 download](https://github.com/LeiNuoHuang/umi-pixelos17-circle-to-search/releases/tag/v1.0)

Install the ZIP from the Modules page in your root manager, then reboot. Credit the original project when sharing or redistributing the original or a modified version. Third-party components follow their respective licenses. [MIUI Camera license](https://github.com/LeiNuoHuang/umi-pixelos17-miui-camera/blob/main/LICENSE.md) · [Circle to Search license](https://github.com/LeiNuoHuang/umi-pixelos17-circle-to-search/blob/main/LICENSE.md)

## 🛠️ Source and build notes

This build uses kernel commit `6b34d24765327d746074c8e53b5ad0d24a51acc7`. [Corresponding SM8250 kernel source](https://github.com/LineageOS/android_kernel_xiaomi_sm8250/tree/6b34d24765327d746074c8e53b5ad0d24a51acc7)

Based on PixelOS `seventeen` at manifest commit `f6569165434bab2e0e5b342d043aa873f66515c4`, with the LineageOS 24.0 Xiaomi device trees and SM8250 kernel. The repository includes the pinned source manifest, local device manifest, and the two local build patches. Upstream components retain their respective licenses. [PixelOS manifest](https://github.com/PixelOS-AOSP/android_manifest/tree/seventeen) · [umi device tree](https://github.com/LineageOS/android_device_xiaomi_umi/tree/8e115b1ed63caa3ee5c3d52df0a7bce7c27512cd) · [Pinned sources and patches](https://github.com/LeiNuoHuang/umi-pixelos17-rom/tree/main/source)

Vendor blobs were extracted from the official LineageOS `lineage-24.0-20261206-nightly-umi-signed.zip` (SHA-256 `6ef0e62dc81192b23a1ffd5f7a2aa29d62db162913d2e751aa9b4d9df364a102`). The extraction tool reported a SHA-1 mismatch for `WfdService.apk`. This build uses the copy from that verified OTA. Wireless display behavior remains unverified. The OTA fingerprint uses the Xiaomi Android 13 vendor fingerprint. The installed OS reports Android 17.
