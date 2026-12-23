[app]
title = KATADA CALCULATOR
package.name = katadacalculator
package.domain = org.katada
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3,kivy
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/icon.png
presplash.filename = %(source.dir)s/presplash.png
presplash.color = #000000

[buildozer]
log_level = 2
warn_on_root = 1