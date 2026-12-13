# 📱 Unofficial PixelOS 17.0 for Xiaomi Mi 10 (umi)

[繁體中文（台灣）](README.md) · English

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
| Features | Google apps included. The device uses its upstream camera cutout and status bar layout. |

## 📥 Download and verify

Download the complete ROM `PixelOS_umi-17.0-20261211-2207.zip` (2,913,888,400 bytes) from SourceForge. [Download ZIP](https://sourceforge.net/projects/umi-pixelos17-rom/files/umi/PixelOS-17-20261211/PixelOS_umi-17.0-20261211-2207.zip/download) · [Browse umi files on SourceForge](https://sourceforge.net/projects/umi-pixelos17-rom/files/umi/)

🔐 Original ZIP SHA-256

`f0c2d74613af7f9f612efae75101c294ff459145e1c2864773ae8e5a8cfdf021`

Download the ZIP and its `.sha256` file, then run the following command in the same directory.

```sh
sha256sum -c PixelOS_umi-17.0-20261211-2207.zip.sha256
```

On Windows, run the following command in Command Prompt and compare the result with the SHA-256 above.

```bat
certutil -hashfile PixelOS_umi-17.0-20261211-2207.zip SHA256
```

GitHub Releases provides `boot.img`, `recovery.img`, `dtbo.img`, OTA metadata, and checksum files. [GitHub Release 17.0-20261211-2207](https://github.com/LeiNuoHuang/umi-pixelos17-rom/releases/tag/17.0-20261211-2207)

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
