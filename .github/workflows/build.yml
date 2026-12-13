name: Build APK

on:
  push:
    branches: [main, master]
  workflow_dispatch:

jobs:
  build:
    runs-on: ubuntu-22.04
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-python@v5
        with:
          python-version: "3.10"

      - uses: actions/setup-java@v4
        with:
          distribution: temurin
          java-version: "17"

      - name: Install system dependencies
        run: |
          sudo apt-get update
          sudo apt-get install -y git zip unzip autoconf libtool pkg-config \
            zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake \
            libffi-dev libssl-dev build-essential ccache

      - name: Install Buildozer
        run: |
          pip install --upgrade pip
          pip install buildozer "cython==0.29.36" virtualenv

      - name: Cache Buildozer
        uses: actions/cache@v4
        with:
          path: |
            ~/.buildozer
            .buildozer
          key: buildozer-${{ hashFiles('buildozer.spec') }}

      - name: Build APK (first pass, downloads SDK, may fail)
        continue-on-error: true
        run: buildozer android debug

      - name: Install stable build-tools
        run: |
          SDK=$HOME/.buildozer/android/platform/android-sdk
          yes | $SDK/tools/bin/sdkmanager --sdk_root=$SDK --licenses || true
          $SDK/tools/bin/sdkmanager --sdk_root=$SDK "build-tools;34.0.0"
          ls $SDK/build-tools

      - name: Build APK (second pass)
        run: |
          set -o pipefail
          buildozer -v android debug 2>&1 | tee build.log

      - name: Show errors
        if: failure()
        run: |
          grep -v -E "install -c|^\[DEBUG\]: +/" build.log > clean.log || true
          N=$(grep -n "Command failed" clean.log | head -1 | cut -d: -f1)
          echo "===== COMPILER ERRORS ====="
          grep -n -E "error:|fatal error|undefined reference|No such file" clean.log | head -30
          echo "===== CONTEXT ====="
          echo "Failure at line $N of clean.log"
          START=$((N-100)); [ $START -lt 1 ] && START=1
          sed -n "${START},${N}p" clean.log

      - name: Upload full log
        if: failure()
        uses: actions/upload-artifact@v4
        with:
          name: build-log
          path: build.log

      - name: Upload APK
        uses: actions/upload-artifact@v4
        with:
          name: pcremote-apk
          path: bin/*.apk
