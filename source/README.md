# umi · PixelOS 17.0 · 20261220-0805

LeiNuoHuang × GPT-6.2 Sol

[patches.list](patches.list) maps each Android project to its base commit and patch. Each patch was applied to a temporary Git index at that commit and the resulting tree compared with the local changes. This checks source coverage only. A fresh build may have different timestamps and hashes.

Use a clean Android checkout matching [manifest.xml](manifest.xml). It already includes the projects in [umi.xml](umi.xml). If you use the upstream manifest instead, use umi.xml as a local manifest and check the revisions. Keep this release repository outside the Android tree.

From the root of this repository, set ANDROID to the absolute path of the checkout. Check all patches before applying any.

```bash
set -e
patches="$PWD/source"
while read -r path rev patch; do
    test "$(git -C "$ANDROID/$path" rev-parse HEAD)" = "$rev"
    git -C "$ANDROID/$path" apply --check "$patches/$patch"
done < "$patches/patches.list"
while read -r path rev patch; do
    git -C "$ANDROID/$path" apply "$patches/$patch"
done < "$patches/patches.list"
```

Extract the required vendor files using the device tree tools and the OTA documented in the main README. Install Android build dependencies and run `bash build-umi-user.sh "$ANDROID" 4`. This builds a standard user OTA. The script stops if the variant differs or if the product explicitly includes su or adb_root.

## Optional selector packaging

The [packager](../build-recovery-selector-ota.py) uses Android host tools, Python 3.11+, protobuf and protoc. Supply these separate inputs beside the script before running it.

- `output-rom/PixelOS_UNOFFICIAL_umi-17.0-20261218-1654-standard.zip` is the original standard reference OTA. The public selector ZIP is a different file.
- `output-boot-img/public-no-susfs/` holds the three original 1654 images named and hashed in the script. The 0805 images are outputs and cannot replace them.
- Use the newly built standard OTA with its own extracted target-files directory containing IMAGES and META.

```bash
python3 build-recovery-selector-ota.py "$ANDROID" \
  --baseline "$STANDARD_OTA" --target-files "$TARGET_FILES_DIR" \
  --output "$PWD/output-rom/umi-selector.zip"
```

The script checks the stock kernels and device trees, repacks each kernel with the new ramdisk and writes the matching vbmeta for each choice. It uses the public Android testkey. These patches do not include proprietary blobs, the reference binaries or the source trees for optional root kernels. The source link in the main README covers the standard kernel.
