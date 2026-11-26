[app]
title = Manga Reader
package.name = mangareader
package.domain = org.perso
source.dir = .
source.include_exts = py,png,jpg,jpeg,webp,ico,kv,json
source.include_patterns = assets/*
version = 1.0
requirements = python3,kivy==2.3.0,pillow
orientation = portrait,landscape
fullscreen = 0
icon.filename = %(source.dir)s/assets/icon.png
presplash.filename = %(source.dir)s/assets/splash.png
android.permissions = READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE,READ_MEDIA_IMAGES
android.api = 33
android.minapi = 24
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
