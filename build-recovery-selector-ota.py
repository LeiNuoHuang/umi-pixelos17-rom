#!/usr/bin/env python3
"""Package the umi Recovery selector against the verified 20261218-1654 OTA."""

import argparse
import hashlib
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


BASE_NAME = "PixelOS_UNOFFICIAL_umi-17.0-20261218-1654"
SCRIPT = "META-INF/com/google/android/updater-script"
SELECTOR = "META-INF/com/android/umi-boot-selector-v1"
STOCK_BOOT_SHA256 = "dedcfbc94ac925c1a846d9487f924f5d67ebf576a7461be679b824299f6b89ae"
BOOT_WRITE = 'package_extract_file("boot.img", "/dev/block/bootdevice/by-name/boot");'
CHOICE = 'file_getprop("/tmp/umi-boot-choice", "image")'
IMAGES = {
    "kernelsu": ("KernelSU-v3.3.2", "e71a73bbe93d4b20b451cbe13b431f27ce0c7ecdaabfcbc31ae836a09512c7a0"),
    "kernelsu-next": ("KernelSU-Next-v3.4.2", "38a6012e6a8b7724aa450a1314d7df91a0f3b8941d206b58c73fd05602aac923"),
    "bakasu": ("BakaSU-v4.2.0-rc3", "1d0c87e9234b37d311accab8fb22477941151ef60252013c455422d8e741129c"),
}


def digest(stream):
    return hashlib.file_digest(stream, "sha256").hexdigest()


def patch_updater(script):
    if script.count(BOOT_WRITE) != 1:
        raise ValueError("Unexpected baseline boot writer")
    allowed = ["boot.img", *(f"umi-boots/{name}.img" for name in IMAGES)]
    guard = " || ".join(f'{CHOICE} == "{image}"' for image in allowed)
    guard += ' || abort("Use the umi Recovery with the boot selector.");\n'
    writer = (
        f'package_extract_file({CHOICE}, "/dev/block/bootdevice/by-name/boot") ||\n'
        '  abort("Failed to write the selected boot image.");'
    )
    return guard + script.replace(BOOT_WRITE, writer)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("android", type=Path, help="PixelOS Android source tree")
    args = parser.parse_args()
    android = args.android.resolve()
    project = Path(__file__).resolve().parent
    roms = project / "output-rom"
    host = android / "out/host/linux-x86"
    tools = android / "build/make/tools/releasetools"
    key = android / "build/make/target/product/security/testkey"
    originals = project / "output-boot-img/public-no-susfs"
    baseline = roms / f"{BASE_NAME}-standard.zip"
    output = roms / f"{BASE_NAME}-boot-selector-test.zip"
    if output.exists():
        parser.error(f"Output already exists: {output}")

    with tempfile.TemporaryDirectory(prefix="umi-recovery-ota-", dir=roms) as temp:
        work = Path(temp)
        subprocess.run(
            ["protoc", "-I", str(tools), f"--python_out={work}", str(tools / "ota_metadata.proto")],
            check=True,
        )
        sys.path[:0] = [str(work), str(tools)]
        import common
        from ota_metadata_pb2 import OtaMetadata
        from ota_utils import FinalizeMetadata, METADATA_NAME, METADATA_PROTO_NAME, PropertyFiles

        common.OPTIONS.search_path = str(host)
        os.environ["PATH"] = str(host / "bin") + os.pathsep + os.environ["PATH"]
        cert = str(key) + ".x509.pem"
        verifier = host / "bin/check_ota_package_signature"
        subprocess.run([verifier, cert, baseline], check=True)

        staging = work / "unsigned.zip"
        with ZipFile(baseline) as source:
            metadata = OtaMetadata.FromString(source.read(METADATA_PROTO_NAME))
            updater = patch_updater(source.read(SCRIPT).decode())
            if source.getinfo("boot.img").file_size != 128 * 1024 * 1024:
                raise ValueError("Unexpected standard boot size")
            with source.open("boot.img") as stock:
                if digest(stock) != STOCK_BOOT_SHA256:
                    raise ValueError("Unexpected standard boot digest")

        common.ZipExclude(str(baseline), str(staging), [METADATA_NAME, METADATA_PROTO_NAME, SCRIPT])
        with ZipFile(staging, "a", compression=ZIP_DEFLATED, compresslevel=3) as package:
            package.writestr(SELECTOR, "umi boot selector v1\n")
            package.writestr(SCRIPT, updater)
            for name, (prefix, expected) in IMAGES.items():
                path = originals / f"{prefix}-umi-PixelOS17-20261218-1654-no-susfs-boot.img"
                with path.open("rb") as image:
                    if digest(image) != expected:
                        raise ValueError(f"Boot digest mismatch: {path}")
                package.write(path, f"umi-boots/{name}.img")

        signed = work / output.name
        property_files = PropertyFiles()
        property_files.name = "ota-property-files"
        FinalizeMetadata(metadata, str(staging), str(signed), (property_files,),
                         package_key=str(key))
        subprocess.run([verifier, cert, signed], check=True)
        with ZipFile(signed) as package, ZipFile(baseline) as source:
            if package.testzip() is not None:
                raise ValueError("Signed archive failed CRC verification")
            for entry in source.infolist():
                name = entry.filename
                if name in (SCRIPT, METADATA_NAME, METADATA_PROTO_NAME) or name.startswith(
                    "META-INF/com/android/otacert"
                ) or name in ("META-INF/MANIFEST.MF", "META-INF/CERT.SF", "META-INF/CERT.RSA"):
                    continue
                if package.getinfo(name).CRC != entry.CRC:
                    raise ValueError(f"Original OTA entry changed: {name}")
            for name, (_, expected) in IMAGES.items():
                with package.open(f"umi-boots/{name}.img") as image:
                    if digest(image) != expected:
                        raise ValueError(f"Packaged boot digest mismatch: {name}")

        signed.rename(output)
    print(output)


if __name__ == "__main__":
    main()
