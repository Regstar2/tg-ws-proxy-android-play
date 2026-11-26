# TgWsProxy Android — Google Play

Separate Google Play candidate of [TgWsProxy Android](https://github.com/Regstar2/tg-ws-proxy-android), a local Telegram proxy, not a system VPN.

[Русский](README.md)

Candidate 1.11.11 (67), Android 8.0+, target SDK 36. Store approval is not confirmed. Updates use Google Play only. Main-screen adaptive Yandex banner uses the official test unit in debug.

Build on Windows with JDK 17, SDK 36, NDK (r28+ recommended), Go as specified in native/tgwsproxy/go.mod, Python and scripts/requirements-ci.txt dependencies:

```powershell
.\gradlew.bat :app:assembleDebug :app:testDebugUnitTest :app:bundleRelease
```

Set BUNDLETOOL_JAR for scripts/ci.ps1. scripts/release.ps1 requires an authorized upload key and creates local artifacts only.

[Acceptance](docs/play/acceptance.md) · [Data and policy](docs/play/data-and-policy.md) · [License](LICENSE)

Developed with the use of Yandex Mobile Ads SDK.
