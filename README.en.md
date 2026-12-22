# 📱 Unofficial PixelOS 17.0 for Xiaomi Mi 10 (umi)

[繁體中文（台灣）](README.md) · English

**Authors** · LeiNuoHuang × GPT-6.2 Sol

For Xiaomi Mi 10 (umi). This release uses `custom_umi-cp2a-user`. The standard system omits the ADB Root service and restricts its SELinux debug permissions to userdebug and eng builds. Recovery installs the matching vbmeta for each boot choice.

| Item | Details |
| --- | --- |
| ROM | `PixelOS_UNOFFICIAL_umi-17.0-20261220-0805` |
| UTC | 2026-12-20 08:05:44 · Taipei 16:05:44 |
| Android | 17 · API 37 · `CP2A.260605.016` · `1797753944` |
| Security patch | 2026-12-01 |
| Standard kernel | `4.19.325-cip136-st20-perf-g6b34d2476532` |
| OTA | Full BLOCK · non-A/B · 2,983,197,969 bytes |

## Downloads and verification

[Recovery · SHA256SUMS · OTA metadata](https://github.com/LeiNuoHuang/umi-pixelos17-rom/releases/tag/17.0-20261220-0805)

The full OTA is distributed separately through [SourceForge](https://sourceforge.net/projects/umi-pixelos17-rom/files/umi/). If this exact file is missing, wait for the upload. Do not substitute an older ZIP.

`PixelOS_UNOFFICIAL_umi-17.0-20261220-0805.zip`

SHA-256 `ba6c1cbf1ed2f196a4cf5fbab05cb3b18e35178dd4ebdfff74212c151cd93fae`

Host checks passed. On-device installation has not been verified for all four options. The public Android testkey cannot authenticate the publisher. Back up your data and verify SHA-256 first.

Save the ZIP and its [checksum](PixelOS_UNOFFICIAL_umi-17.0-20261220-0805.zip.sha256) in the same directory.

```sh
sha256sum -c PixelOS_UNOFFICIAL_umi-17.0-20261220-0805.zip.sha256
```

Windows

```bat
certutil -hashfile PixelOS_UNOFFICIAL_umi-17.0-20261220-0805.zip SHA256
```

## Installation

1. Confirm umi, an unlocked bootloader and compatible Android 13 stock firmware. A clean install can erase user data. [umi guide](https://lineageos.github.io/lineage_wiki/devices/umi/install/)
2. Use this release’s recovery.img, select Apply from ADB and run `adb sideload PixelOS_UNOFFICIAL_umi-17.0-20261220-0805.zip`
3. Standard boot is the default. Choose an optional root kernel below or cancel. All three omit SUSFS. Install the corresponding manager separately.

- [KernelSU v3.3.2](https://github.com/tiann/KernelSU/releases/tag/v3.3.2)
- [KernelSU Next v3.4.2](https://github.com/KernelSU-Next/KernelSU-Next/releases/tag/v3.4.2)
- [BakaSU v4.2.0-rc3](https://github.com/Baka-SU/BakaSU/releases/tag/v4.2.0-rc3)

Circle to Search defaults to off. Earlier [Circle to Search](https://github.com/LeiNuoHuang/umi-pixelos17-circle-to-search), [camera](https://github.com/LeiNuoHuang/umi-pixelos17-miui-camera) and [lock screen](legacy/lockscreen/) module tests apply only to their listed builds.

[Patches and build instructions](source/README.md) · [user build](build-umi-user.sh) · [OTA packager](build-recovery-selector-ota.py)

## 🛠️ Source and build notes

The standard boot uses kernel commit `6b34d24765327d746074c8e53b5ad0d24a51acc7`. [Corresponding SM8250 kernel source](https://github.com/LineageOS/android_kernel_xiaomi_sm8250/tree/6b34d24765327d746074c8e53b5ad0d24a51acc7)

Based on PixelOS `seventeen` at manifest commit `f6569165434bab2e0e5b342d043aa873f66515c4`, with the LineageOS 24.0 Xiaomi device trees and SM8250 kernel. The repository includes the pinned source manifest, local device manifest, and 20 project patches. Upstream components retain their respective licenses. [PixelOS manifest](https://github.com/PixelOS-AOSP/android_manifest/tree/seventeen) · [umi device tree](https://github.com/LineageOS/android_device_xiaomi_umi/tree/8e115b1ed63caa3ee5c3d52df0a7bce7c27512cd) · [Pinned sources and patches](https://github.com/LeiNuoHuang/umi-pixelos17-rom/tree/main/source)

Vendor blobs were extracted from the official LineageOS `lineage-24.0-20261206-nightly-umi-signed.zip` (SHA-256 `6ef0e62dc81192b23a1ffd5f7a2aa29d62db162913d2e751aa9b4d9df364a102`). The extraction tool reported a SHA-1 mismatch for `WfdService.apk`. This build uses the copy from that verified OTA. Wireless display behavior remains unverified. The OTA fingerprint uses the Xiaomi Android 13 vendor fingerprint. The installed OS reports Android 17.
