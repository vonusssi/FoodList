[app]
title = Food List
package.name = foodlist
package.domain = org.simon
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json
version = 0.1
requirements = python3,kivy
orientation = portrait
fullscreen = 0
# icon.filename = %(source.dir)s/icon.png

android.api = 34
android.minapi = 24
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True
# No permissions needed: data is stored in the app's private folder.

[buildozer]
log_level = 2
warn_on_root = 1
