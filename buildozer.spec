[app]
title = Katada
package.name = katadacalculator
package.domain = org.katada
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,html
version = 1.0
requirements = python3,kivy,pyjnius
orientation = portrait
fullscreen = 0

[buildozer]
log_level = 2
warn_on_root = 1

[app:android]
android.permissions = INTERNET
android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a