[app]
title = Manga Reader
package.name = mangareader
package.domain = org.perso
source.dir = .
source.include_exts = py,png,jpg,jpeg,webp,ico,kv,json
source.include_patterns = assets/*
version = 1.0
requirements = python3,kivy==2.3.0
orientation = portrait,landscape
fullscreen = 0
icon.filename = %(source.dir)s/assets/icon.png
presplash.filename = %(source.dir)s/assets/presplash.png
android.presplash_color = #FFFFFF
android.permissions = READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE,READ_MEDIA_IMAGES,READ_MEDIA_VIDEO,MANAGE_EXTERNAL_STORAGE
android.api = 33
android.minapi = 24
android.archs = arm64-v8a
android.accept_sdk_license = True
android.ndk = 25b
p4a.branch = v2024.01.21

[buildozer]
log_level = 1
warn_on_root = 1
