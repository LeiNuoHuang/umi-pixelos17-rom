#!/system/bin/sh

moddir=${0%/*}
. "$moddir/common.sh" || exit 1
supported_rom || exit 0

export CLASSPATH="$moddir/guard.jar"
while [ ! -e "$moddir/disable" ] && [ ! -e "$moddir/remove" ] && [ -r "$CLASSPATH" ]; do
    /system/bin/app_process /system/bin --nice-name=umi-shade-guard umi.lockscreen.ShadeGuard
    /system/bin/log -p w -t UmiLockscreenShade 'Shade service exited; retrying in 10 seconds'
    sleep 10
done
