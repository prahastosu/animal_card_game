#!/usr/bin/env bash
# Builds and signs android/out/tap-safari.apk.
# Needs Java 17+, ANDROID_HOME with platforms;android-35 and build-tools;35.0.0, and the signing key:
#   KEYSTORE = path of the key file, KEYSTORE_PASS = its password. Updates only install when signed with the same key.
set -euo pipefail
cd "$(dirname "$0")"
: "${ANDROID_HOME:?}" "${KEYSTORE:?}" "${KEYSTORE_PASS:?}"
export KEYSTORE_PASS
tools=$ANDROID_HOME/build-tools/35.0.0 jar=$ANDROID_HOME/platforms/android-35/android.jar
rm -rf out && mkdir -p out/classes
"$tools/aapt2" compile --dir res -o out/res.zip
"$tools/aapt2" link -I "$jar" --manifest AndroidManifest.xml -A ../www -o out/raw.apk out/res.zip
javac -nowarn --release 11 -cp "$jar" -d out/classes src/com/tapsafari/*.java
"$tools/d8" --release --min-api 26 --lib "$jar" --output out out/classes/com/tapsafari/*.class
(cd out && zip -q raw.apk classes.dex)
"$tools/zipalign" -f 4 out/raw.apk out/tap-safari.apk
"$tools/apksigner" sign --ks "$KEYSTORE" --ks-pass env:KEYSTORE_PASS out/tap-safari.apk
"$tools/apksigner" verify out/tap-safari.apk
ls -l out/tap-safari.apk
