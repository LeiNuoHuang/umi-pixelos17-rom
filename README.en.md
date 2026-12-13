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
| Features | Google apps included. The device uses its upstream camera cutout and status bar layout. MIUI Camera and Circle to Search add-on modules are distributed separately. |

## 📥 Download and verify

**Full ROM ZIP on SourceForge** · Download link pending. The file is `PixelOS_umi-17.0-20261211-2207.zip` (2,913,888,400 bytes).

**Split ROM download on GitHub** · The release currently provides both ROM parts, checksums, and installation images. [GitHub Release 17.0-20261211-2207](https://github.com/LeiNuoHuang/umi-pixelos17-rom/releases/tag/17.0-20261211-2207)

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

🔐 Original ZIP SHA-256

`f0c2d74613af7f9f612efae75101c294ff459145e1c2864773ae8e5a8cfdf021`

Assets also include the `boot.img`, `recovery.img`, and `dtbo.img` extracted from this signed OTA ZIP, OTA metadata, and `SHA256SUMS` for the parts and accompanying files.

Use an unlocked `umi` with compatible Android 13 stock firmware and a recovery that supports this OTA. Back up your data before migration. The published LineageOS guide documents device-specific firmware and recovery requirements. A clean install can erase user data. [Xiaomi Mi 10 installation guide](https://lineageos.github.io/lineage_wiki/devices/umi/install/)

## 🛠️ Source and build notes

This build uses kernel commit `6b34d24765327d746074c8e53b5ad0d24a51acc7`. [Corresponding SM8250 kernel source](https://github.com/LineageOS/android_kernel_xiaomi_sm8250/tree/6b34d24765327d746074c8e53b5ad0d24a51acc7)

Based on PixelOS `seventeen` at manifest commit `f6569165434bab2e0e5b342d043aa873f66515c4`, with the LineageOS 24.0 Xiaomi device trees and SM8250 kernel. The repository includes the pinned source manifest, local device manifest, and the two local build patches. Upstream components retain their respective licenses. [PixelOS manifest](https://github.com/PixelOS-AOSP/android_manifest/tree/seventeen) · [umi device tree](https://github.com/LineageOS/android_device_xiaomi_umi/tree/8e115b1ed63caa3ee5c3d52df0a7bce7c27512cd) · [Pinned sources and patches](https://github.com/LeiNuoHuang/umi-pixelos17-rom/tree/main/source)

Vendor blobs were extracted from the official LineageOS `lineage-24.0-20261206-nightly-umi-signed.zip` (SHA-256 `6ef0e62dc81192b23a1ffd5f7a2aa29d62db162913d2e751aa9b4d9df364a102`). The extraction tool reported a SHA-1 mismatch for `WfdService.apk`. This build uses the copy from that verified OTA. Wireless display behavior remains unverified. The OTA fingerprint uses the Xiaomi Android 13 vendor fingerprint. The installed OS reports Android 17.
