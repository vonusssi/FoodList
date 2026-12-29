[app]
title = Food List
package.name = foodlist
package.domain = org.simon
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,webp,json,ttf
source.exclude_dirs = venv, .venv, bin, .buildozer, .github
source.exclude_patterns = storage_screens.png
version = 0.1
requirements = python3,kivy
orientation = portrait
fullscreen = 0
# icon.filename = %(source.dir)s/icon.png

android.api = 34
android.minapi = 24
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True
android.accept_sdk_license = True
# No permissions needed: data is stored in the app's private folder.

# python-for-android: same branch as the Scoreboard app, but fixed to one commit
# (2026-12-29) so a change on their side can't break the build.
p4a.branch = develop
p4a.commit = 94e0dafa

[buildozer]
log_level = 2
warn_on_root = 1
