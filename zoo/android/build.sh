#!/bin/bash
# Packs the page in zoo/ into zoo/android/out/zoo.apk
# Needs (Ubuntu): apt install openjdk-21-jdk-headless aapt zipalign apksigner dalvik-exchange libandroid-23-java
# zoo.keystore is made on the first build and is not in git. Keep it: without the same key,
# an update cannot install over the old app, and uninstalling deletes the saved zoo.
# The repository is public: never commit the key.
# For each update, raise android:versionCode in AndroidManifest.xml.
set -euo pipefail
cd "$(dirname "$0")"
SDK=/usr/lib/android-sdk/platforms/android-23/android.jar
KEY=(-storepass zoo-game -keypass zoo-game)
rm -rf out && mkdir -p out/classes out/assets
cp -r ../index.html ../{animals,game,scene,small,sound,page}.js ../fonts out/assets/
javac -nowarn -source 8 -target 8 -bootclasspath "$SDK" -d out/classes src/com/zoogame/app/*.java
dalvik-exchange --dex --min-sdk-version=24 --output=out/classes.dex out/classes
# Android 11+ needs resources.arsc stored uncompressed
aapt package -f -M AndroidManifest.xml -S res -A out/assets -I "$SDK" -0 arsc -F out/raw.apk
(cd out && aapt add raw.apk classes.dex >/dev/null)
zipalign -f 4 out/raw.apk out/zoo.apk
[ -f zoo.keystore ] || keytool -genkeypair -keystore zoo.keystore -alias zoo "${KEY[@]}" -keyalg RSA -keysize 2048 -validity 20000 -dname "CN=Zoo"
apksigner sign --ks zoo.keystore --ks-pass pass:zoo-game out/zoo.apk
apksigner verify --verbose out/zoo.apk | head -5
