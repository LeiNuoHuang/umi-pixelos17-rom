supported_rom() {
    [ "$(getprop ro.product.device)" = umi ] &&
        [ "$(getprop ro.build.version.sdk)" = 37 ] &&
        [ "$(getprop ro.build.version.incremental)" = 1797026855 ]
}
