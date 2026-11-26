# Google Play — draft declarations (not submitted)

- Developer: Regstar2; application ID io.github.regstar2.tgwsproxy. Independent local proxy for Telegram. No Android VpnService or device-wide traffic routing is intended. Verify merged AAB manifest and actual runtime before declaring this.
- Foreground service specialUse justification: maintain the user-requested local listener and active connections while Telegram is in the foreground. Real demonstration video and API 36 background behavior must be checked before submitting the FGS declaration.
- Proxy configuration, credentials, routes and logs are sensitive local data. Backups and device transfers are excluded. Export is initiated by the user. Connection metadata is necessarily processed by chosen endpoints. Diagnostic TLS uses platform trust and hostname verification. Do not claim no data collection without auditing all routes, logging and SDKs.
- Advertising: Yes. Yandex Mobile Ads SDK 8.6.0; production R-M-20513677-1, official demo ID in debug. No advertising ID/location permissions in source; no positive consent is asserted. SDK may process network, device/app identifiers, interactions and diagnostics. Verify actual data collection/sharing, purposes, retention and region-specific consent before the Data safety form.
- Public privacy URL: not published/verified; in-app RU/EN candidate notice is available. Final contact, retention and deletion instructions need owner confirmation.
- Content rating, age audience, ads declaration, Data safety, FGS and export declarations: pending. Verify applicable local proxy restrictions, U.S. encryption export classification, Play account type and closed-testing requirements.
- GPL-3.0 upstream: confirm compatibility of the proprietary advertising SDK and all combined dependencies before distribution; retain upstream license and corresponding source.

Official references: https://support.google.com/googleplay/android-developer/answer/10144311 ; https://support.google.com/googleplay/android-developer/answer/13392821 ; https://support.google.com/googleplay/android-developer/answer/12564964 ; https://ads.yandex.com/helpcenter/en/dev/android/quick-start ; https://developer.android.com/guide/practices/page-sizes .

## Draft store listing

RU title: TgWsProxy Android. Short description: Локальный прокси для Telegram с настройкой маршрутов и диагностикой.

RU description: Приложение запускает локальный прокси для Telegram на Android. Позволяет настроить маршруты подключения, просмотреть состояние прокси и диагностику, управлять запуском и остановкой. Не является официальным приложением Telegram или системным VPN. Содержит рекламу. Доступность соединений зависит от сети и выбранных серверов.

EN title: TgWsProxy Android. Short description: Local Telegram proxy with configurable routes and diagnostics.

EN description: Run a local proxy for Telegram on Android, configure connection routes, view proxy status and diagnostics, and control startup and shutdown. Not an official Telegram app or a system VPN. Contains advertising. Connectivity depends on the network and selected endpoints.

## Additional distribution gates (2026-11-26)
Yandex SDK EULA requires attribution in About and the download description. Added About attribution; include "Developed with the use of Yandex Mobile Ads SDK" in listing and package description.
https://yandex.com/legal/mobileads_sdk_agreement/en
https://ads.yandex.com/helpcenter/en/dev/android/gdpr
https://ads.yandex.com/helpcenter/en/dev/android/app-privacy-android
GDPR requires real choice for applicable users; the present candidate sets false, not an asserted opt-in. A release to GDPR jurisdictions is not approved pending a compliant consent flow and region/distribution decision. Do not equate false with absence of SDK data processing.
GPL-3.0 combined distribution with a proprietary SDK is not cleared by the SDK EULA alone. Upstream copyright-holder linking permission (or compatible licensing) must be verified before distributing the combined app. See https://www.gnu.org/licenses/gpl-faq.html . No outbound rights request has been sent.