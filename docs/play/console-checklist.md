# Play Console — draft checklist, not submitted

Candidate package: io.github.regstar2.tgwsproxy. Version 1.11.11 (67), Android 8.0+, target 36. Category Tools; free; contains ads.

## Signing and artifact
The original installed 1.11.10 (66) on Android 14 was pulled read-only and apksigner verified its SHA-256 certificate fingerprint:
ae55265059933a7b495bd57bc571d294a1850609f56e89117eddf682faae2c6d.
Do not replace it or reuse it as the upload key without verification. Confirm Play App Signing registration and transfer/import the original app signing key using Google's supported procedure if appropriate; verify separate authorized upload key before signing. Never submit passwords, keystore files or private keys in an issue or repository.

## App access draft
No app account required for basic UI. Open the app, dismiss onboarding, configure a local proxy and start/stop it. A Telegram client is needed to exercise integration. Do not use any credentials provided by the developer. Use the test network/approved endpoint; do not make real ad clicks. No system VPN is registered. Record actual service notification and stop action for the specialUse FGS declaration.

## Data safety draft (owner review required)
Official SDK data disclosure: https://ads.yandex.com/helpcenter/en/dev/android/app-privacy-android .
- SDK documentation indicates off-device collection/sharing and ads/measurement purpose; device identifiers can be processed when permission allows. AD_ID and location permissions are removed in this candidate; no precise/coarse location is supplied. Do not infer no data collection solely from permission absence.
- SDK default disclosure lists no crash logs, diagnostics, contacts, messages, personal details, files or installed-app data collection. Verify actual resolved SDK version, manifest and SDK config before using default answers. User data is transmitted via SDK HTTPS/TLS per vendor; that does not prove all proxy routes encrypt data.
- The proxy performs user-selected connection routing; encrypted payload, network address, endpoint configuration and metadata may transit Telegram or chosen intermediaries. Do not characterize all as locally stored; classify under Google's definitions after route audit. Local configurations, keys and optional logs are retained on device; no cloud backup/device transfer. User-controlled log export and issue links are explicit actions. User can clear local app data.
- No positive GDPR consent is asserted. For distribution where consent is required, provide actual choice before processing; verify region handling, withdrawal and SDK settings. See https://ads.yandex.com/helpcenter/en/dev/android/gdpr .
- Developer contact, retention and deletion mechanism, audience, IARC, export and data safety answers remain owner-reviewed. Do not invent identity or declare false results.

## Store material
Local graphics at artifacts/play-store: 512x512 icon, RU/EN feature graphics 1024x500. Local HTML privacy drafts are not public URLs; publish only after factual/legal review and authorization. Screenshots must be actual candidate screens, not upstream screenshots. No submission of forms or messages.

## Track sequence
1. Confirm package identity, developer account, original app signing certificate and upload certificate.
2. Clear GPL/SDK compatibility and all privacy/export/route gates.
3. Validate signed AAB, 16 KB runtime, real core and ads tests, and upload to internal testing.
4. Review App Bundle Explorer, pre-launch reports and required forms.
5. Where required for new personal accounts, 12 real testers continuously opted in for at least 14 days; submit production access only after actual testing.
No automatic production release; no moderation or legal acceptance on the owner's behalf.

Official references:
https://support.google.com/googleplay/android-developer/answer/14151465
https://developer.android.com/studio/publish/app-signing
https://support.google.com/googleplay/android-developer/answer/13392821
https://support.google.com/googleplay/android-developer/answer/11926878