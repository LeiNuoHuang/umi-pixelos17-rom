#!/usr/bin/env python3
"""Package the umi Recovery boot selector against a verified full OTA."""

import argparse
import hashlib
import os
import shlex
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
VBMETA_WRITE = 'package_extract_file("vbmeta.img", "/dev/block/bootdevice/by-name/vbmeta");'
CHOICE = 'file_getprop("/tmp/umi-boot-choice", "image")'
IMAGES = {
    "kernelsu": ("KernelSU-v3.3.2", "e71a73bbe93d4b20b451cbe13b431f27ce0c7ecdaabfcbc31ae836a09512c7a0"),
    "kernelsu-next": ("KernelSU-Next-v3.4.2", "38a6012e6a8b7724aa450a1314d7df91a0f3b8941d206b58c73fd05602aac923"),
    "bakasu": ("BakaSU-v4.2.0-rc3", "1d0c87e9234b37d311accab8fb22477941151ef60252013c455422d8e741129c"),
}


def digest(stream):
    return hashlib.file_digest(stream, "sha256").hexdigest()


def patch_updater(script, matched_vbmeta=False):
    if script.count(BOOT_WRITE) != 1:
        raise ValueError("Unexpected baseline boot writer")
    allowed = ["boot.img", *(f"umi-boots/{name}.img" for name in IMAGES)]
    guard = " || ".join(f'{CHOICE} == "{image}"' for image in allowed)
    guard += ' || abort("Use the umi Recovery with the boot selector.");\n'
    writer = (
        f'package_extract_file({CHOICE}, "/dev/block/bootdevice/by-name/boot") ||\n'
        '  abort("Failed to write the selected boot image.");'
    )
    script = script.replace(BOOT_WRITE, writer)
    if matched_vbmeta:
        if script.count(VBMETA_WRITE) != 1:
            raise ValueError("Unexpected baseline vbmeta writer")
        variant_writer = VBMETA_WRITE.removesuffix(";")
        for name in reversed(IMAGES):
            variant_writer = (
                f'ifelse({CHOICE} == "umi-boots/{name}.img",\n'
                f'  package_extract_file("umi-boots/{name}-vbmeta.img", '
                '"/dev/block/bootdevice/by-name/vbmeta"),\n'
                f'  {variant_writer})'
            )
        script = script.replace(
            VBMETA_WRITE,
            variant_writer + ' || abort("Failed to write the matching vbmeta image.");',
        )
    return guard + script


def rebase_variants(android, host, work, base, old_base, originals, target_files, common):
    """Reuse tested kernels only when the old and new stock kernel/DTB match."""
    image_dir = target_files / "IMAGES"
    info = common.LoadDictionaryFromFile(str(target_files / "META/misc_info.txt"))
    avb = host / "bin/avbtool"
    stock = work / "stock"
    stock.mkdir()

    def unpack(image, directory):
        return shlex.split(subprocess.check_output(
            [host / "bin/unpack_bootimg", "--boot_img", image, "--out", directory,
             "--format", "mkbootimg"], text=True,
        ))

    with ZipFile(base) as ota:
        if ota.read("boot.img") != (image_dir / "boot.img").read_bytes():
            raise ValueError("New OTA and target-files use different boot images")
        if ota.read("vbmeta.img") != (image_dir / "vbmeta.img").read_bytes():
            raise ValueError("New OTA and target-files use different vbmeta images")
        for name in ("dtbo", "vbmeta_system"):
            if ota.read(f"{name}.img") != (image_dir / f"{name}.img").read_bytes():
                raise ValueError(f"New OTA and target-files use different {name} images")
    old_boot = work / "old-boot.img"
    with ZipFile(old_base) as ota:
        old_boot.write_bytes(ota.read("boot.img"))
    with old_boot.open("rb") as stream:
        if digest(stream) != STOCK_BOOT_SHA256:
            raise ValueError("The old standard boot is not the reference for the tested kernels")

    new_args = unpack(image_dir / "boot.img", stock)
    old_stock = work / "old-stock"
    unpack(old_boot, old_stock)
    for name in ("kernel", "dtb"):
        if (stock / name).read_bytes() != (old_stock / name).read_bytes():
            raise ValueError(f"Stock {name} changed; rebuild and verify the Root kernels")

    common.OPTIONS.info_dict = info
    info["avb_avbtool"] = str(avb)
    for partition in ("vbmeta", "vbmeta_system"):
        key = f"avb_{partition}_key_path"
        info[key] = str(android / info[key])
    partitions = {name: str(image_dir / f"{name}.img")
                  for name in ("boot", "dtbo", "odm", "vendor", "vbmeta_system")}
    reference = work / "reference-vbmeta.img"
    common.BuildVBMeta(str(reference), partitions, "vbmeta", set(partitions))
    if reference.read_bytes() != (image_dir / "vbmeta.img").read_bytes():
        raise ValueError("Could not reproduce the stock AVB metadata")

    assets = {}
    for name, (prefix, expected) in IMAGES.items():
        previous = originals / f"{prefix}-umi-PixelOS17-20261218-1654-no-susfs-boot.img"
        with previous.open("rb") as stream:
            if digest(stream) != expected:
                raise ValueError(f"Reference boot digest mismatch: {previous}")
        directory = work / name
        unpack(previous, directory / "old")
        boot = directory / "boot.img"
        args = new_args.copy()
        args[args.index("--kernel") + 1] = str(directory / "old/kernel")
        subprocess.run([host / "bin/mkbootimg", *args, "--output", boot], check=True)
        subprocess.run(
            [avb, "add_hash_footer", "--image", boot, "--partition_name", "boot",
             "--partition_size", str((image_dir / "boot.img").stat().st_size),
             *shlex.split(info["avb_boot_add_hash_footer_args"])], check=True,
        )
        unpack(boot, directory / "verify")
        for component in stock.iterdir():
            source = directory / "old/kernel" if component.name == "kernel" else component
            if source.read_bytes() != (directory / "verify" / component.name).read_bytes():
                raise ValueError(f"{name}: boot component mismatch: {component.name}")

        vbmeta = directory / "vbmeta.img"
        common.BuildVBMeta(str(vbmeta), {**partitions, "boot": str(boot)},
                           "vbmeta", set(partitions))
        for partition in ("dtbo", "odm", "vendor", "vbmeta_system", "product", "system", "system_ext"):
            (directory / f"{partition}.img").symlink_to(image_dir / f"{partition}.img")
        subprocess.run([avb, "verify_image", "--image", vbmeta, "--follow_chain_partitions",
                        "--key", info["avb_vbmeta_key_path"]], check=True)
        assets[f"umi-boots/{name}.img"] = boot
        assets[f"umi-boots/{name}-vbmeta.img"] = vbmeta
    return assets


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("android", type=Path, help="PixelOS Android source tree")
    parser.add_argument("--baseline", type=Path, help="Full OTA to package")
    parser.add_argument("--output", type=Path, help="Output ZIP")
    parser.add_argument("--target-files", type=Path, help="Rebase on this OTA's target-files directory")
    args = parser.parse_args()
    android = args.android.resolve()
    project = Path(__file__).resolve().parent
    roms = project / "output-rom"
    host = android / "out/host/linux-x86"
    tools = android / "build/make/tools/releasetools"
    key = android / "build/make/target/product/security/testkey"
    originals = project / "output-boot-img/public-no-susfs"
    old_baseline = roms / f"{BASE_NAME}-standard.zip"
    baseline = args.baseline.resolve() if args.baseline else old_baseline
    output = args.output.resolve() if args.output else roms / f"{BASE_NAME}-boot-selector-test.zip"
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
            updater = patch_updater(source.read(SCRIPT).decode(), bool(args.target_files))
            if source.getinfo("boot.img").file_size != 128 * 1024 * 1024:
                raise ValueError("Unexpected standard boot size")
            with source.open("boot.img") as stock:
                if not args.target_files and digest(stock) != STOCK_BOOT_SHA256:
                    raise ValueError("Unexpected standard boot digest")

        if args.target_files:
            assets = rebase_variants(android, host, work, baseline, old_baseline, originals,
                                     args.target_files.resolve(), common)
        else:
            assets = {}
            for name, (prefix, expected) in IMAGES.items():
                path = originals / f"{prefix}-umi-PixelOS17-20261218-1654-no-susfs-boot.img"
                with path.open("rb") as image:
                    if digest(image) != expected:
                        raise ValueError(f"Boot digest mismatch: {path}")
                assets[f"umi-boots/{name}.img"] = path

        subprocess.run(
            [host / "bin/zip2zip", "-i", baseline, "-o", staging,
             "-x", METADATA_NAME, "-x", METADATA_PROTO_NAME, "-x", SCRIPT],
            check=True,
        )
        with ZipFile(staging, "a", compression=ZIP_DEFLATED, compresslevel=3) as package:
            package.writestr(SELECTOR, "umi boot selector v1\n")
            package.writestr(SCRIPT, updater)
            for name, path in assets.items():
                package.write(path, name)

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
            for name, path in assets.items():
                with package.open(name) as image, path.open("rb") as expected:
                    if digest(image) != digest(expected):
                        raise ValueError(f"Packaged image digest mismatch: {name}")

        signed.rename(output)
    print(output)


if __name__ == "__main__":
    main()
