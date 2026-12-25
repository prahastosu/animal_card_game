#!/bin/bash
# Packs koi/index.html into koi/android/out/koi-pond.apk
# Needs (Ubuntu): apt install openjdk-21-jdk-headless aapt zipalign apksigner dalvik-exchange libandroid-23-java
# koi.keystore is made on the first build and is not in git. Keep it: without the same key,
# an update cannot install over the old app, and uninstalling deletes the saved koi.
# For each update, raise android:versionCode in AndroidManifest.xml.
set -euo pipefail
cd "$(dirname "$0")"
SDK=/usr/lib/android-sdk/platforms/android-23/android.jar
KEY=(-storepass koi-pond -keypass koi-pond)
rm -rf out && mkdir -p out/classes out/assets
cp ../index.html out/assets/
javac -nowarn -source 8 -target 8 -bootclasspath "$SDK" -d out/classes src/com/koipond/app/*.java
dalvik-exchange --dex --min-sdk-version=24 --output=out/classes.dex out/classes
# Android 11+ needs resources.arsc stored uncompressed
aapt package -f -M AndroidManifest.xml -S res -A out/assets -I "$SDK" -0 arsc -F out/raw.apk
(cd out && aapt add raw.apk classes.dex >/dev/null)
zipalign -f 4 out/raw.apk out/koi-pond.apk
[ -f koi.keystore ] || keytool -genkeypair -keystore koi.keystore -alias koi "${KEY[@]}" -keyalg RSA -keysize 2048 -validity 20000 -dname "CN=Koi pond"
apksigner sign --ks koi.keystore --ks-pass pass:koi-pond out/koi-pond.apk
apksigner verify --verbose out/koi-pond.apk | head -5
