[app]

# App-Informationen
title = X Zaehler
package.name = xzaehler
package.domain = org.example
version = 0.1.0

# Projektdateien und Python-Abhaengigkeiten
source.dir = .
source.include_exts = py,png,png,jpg,jpeg,kv,atlas,json
requirements = python3,kivy

# Anzeige
orientation = portrait
fullscreen = 0

# Android-Zielgeraete
android.permissions =
android.api = 35
android.minapi = 21
android.archs = arm64-v8a

# Android-SDK
android.accept_sdk_license = True
android.skip_update = True

[buildozer]
log_level = 2
warn_on_root = 1
