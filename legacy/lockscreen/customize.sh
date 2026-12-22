. "$MODPATH/common.sh" || abort '! Could not load the module checks.'
supported_rom || abort '! Requires Xiaomi Mi 10 (umi) with PixelOS Android 17 build 1797026855.'

set_perm "$MODPATH/service.sh" 0 0 0755
set_perm "$MODPATH/guard.jar" 0 0 0444
ui_print '- Toggle “使用裝置控制功能” in Settings > Display > Lock screen.'
ui_print '- Reboot to apply.'
