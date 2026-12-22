#!/usr/bin/env bash
set -eo pipefail

android_tree=${1:?Usage: bash build-umi-user.sh ANDROID_SOURCE [JOBS]}
jobs=${2:-4}
if [[ ! "$jobs" =~ ^[1-9][0-9]*$ ]]; then
  printf 'JOBS must be a positive integer.\n' >&2
  exit 2
fi

cd -- "$android_tree"
unset WITH_ADB_INSECURE WITH_SU
export SOONG_INCREMENTAL_ANALYSIS=${SOONG_INCREMENTAL_ANALYSIS:-false}
export GOGC=${GOGC:-35}
export GOMEMLIMIT=${GOMEMLIMIT:-40GiB}
export NINJA_HIGHMEM_NUM_JOBS=${NINJA_HIGHMEM_NUM_JOBS:-1}

source build/envsetup.sh
lunch custom_umi-cp2a-user
if [[ "$TARGET_PRODUCT" != custom_umi || "$TARGET_BUILD_VARIANT" != user ]]; then
  printf 'Expected the custom_umi user build variant.\n' >&2
  exit 1
fi

packages=$(get_build_var PRODUCT_PACKAGES)
if printf '%s\n' "$packages" | tr '[:space:]' '\n' | grep -xE 'adb_root|su'; then
  printf 'The user product package list contains a debug root tool.\n' >&2
  exit 1
fi

m -j"$jobs" pixelos
