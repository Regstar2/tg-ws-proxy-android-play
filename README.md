# TgWsProxy Android — Google Play

Отдельная редакция [TgWsProxy Android](https://github.com/Regstar2/tg-ws-proxy-android) для подготовки к Google Play. Локальный прокси для Telegram, не системный VPN.

[English](README_EN.md)

Кандидат 1.11.11 (67), Android 8.0+, target SDK 36. Публикация не подтверждена. Обновления только через Google Play. На главном экране предусмотрен адаптивный баннер РСЯ; debug использует тестовое объявление.

## Сборка

JDK 17, Android SDK 36, NDK (рекомендуется r28+), Go согласно native/tgwsproxy/go.mod, Python и scripts/requirements-ci.txt. Windows:

```powershell
.\gradlew.bat :app:assembleDebug :app:testDebugUnitTest :app:bundleRelease
```

Для полного CI задайте BUNDLETOOL_JAR и запустите scripts/ci.ps1. Подписание требует согласованного ключа загрузки; scripts/release.ps1 создаёт локальный AAB, без публикации.

[Приёмка и блокеры](docs/play/acceptance.md) · [Данные и декларации](docs/play/data-and-policy.md) · [Лицензия](LICENSE)

Developed with the use of Yandex Mobile Ads SDK.
