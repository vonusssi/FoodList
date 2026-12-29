[app]
title = Food List
package.name = foodlist
package.domain = org.simon
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,webp,json,ttf
source.exclude_dirs = venv, .venv
source.exclude_patterns = storage_screens.png
version = 0.1
requirements = python3==3.11.9,hostpython3==3.11.9,kivy,certifi
orientation = portrait
fullscreen = 0
# icon.filename = %(source.dir)s/icon.png

android.permissions = android.permission.INTERNET, (name=android.permission.WRITE_EXTERNAL_STORAGE;maxSdkVersion=18), android.permission.ACCESS_NETWORK_STATE
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True

# The workflow installs the Android SDK itself (see build.yml), so buildozer must
# not update it. If you change android.api, change platforms;android-34 there too.
android.api = 34
android.skip_update = True

p4a.branch = develop

[buildozer]
log_level = 2
warn_on_root = 1
