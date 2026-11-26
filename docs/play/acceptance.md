# Issue #1 — release gate

Candidate branch only; NO-GO for store upload until all gates pass.

- Source: Play-only updates, narrow package queries, removed APK installer and battery exemption request, target SDK 36, opt-in notification permission, TLS diagnostics, adaptive main-screen banner and local privacy notice.
- Native alignment: Go linker page-size flags; upgrade JNA; verify every packaged 64-bit ELF PT_LOAD and AAB PAGE_ALIGNMENT_16K using scripts/audit-play-bundle.py. Verify generated APKs with zipalign -c -P 16 -v 4.
- CI: GitHub-hosted read-only workflow; inherited APK release and project-sync automation removed in this branch. Actions remain disabled until reviewed. No real publishing pipeline activated.
- Test Android 8/14/15/16, including 16 KB environment, proxy start/stop, Telegram link, reconnection, notification denied/granted, ads unavailable, rotation, lifecycle, RU/EN. Verify no real advertising impression during tests. Existing signing compatibility not established.
- Signing: confirm original app signing certificate and Play upload key, owner authorization and secure storage; do not create or replace production keys. Check version code against upstream and Play Console before upload.
- Policy/legal gates: see data-and-policy.md. Public HTTPS privacy URL, store assets (real screenshots, 512 icon, 1024x500 feature graphic), FGS video, rating and Data safety declarations remain mandatory. Verify GPL compatibility of SDK. No automatic publication.

Local 2026-11-26: source policy check PASS. Go native builds for all four ABIs produced libtgwsproxy.so; every PT_LOAD alignment is 0x4000. bundletool 1.18.3 download SHA256 matched GitHub release asset digest. Full AAB and device checks not yet confirmed.
