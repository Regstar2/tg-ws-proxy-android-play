# Issue #1 — release gate

Candidate branch only; NO-GO for store upload until all gates pass.

- Source: Play-only updates, narrow package queries, removed APK installer and battery exemption request, target SDK 36, opt-in notification permission, TLS diagnostics, adaptive main-screen banner and local privacy notice.
- Native alignment: Go linker page-size flags; upgrade JNA; verify every packaged 64-bit ELF PT_LOAD and AAB PAGE_ALIGNMENT_16K using scripts/audit-play-bundle.py. Verify generated APKs with zipalign -c -P 16 -v 4.
- CI: GitHub-hosted read-only workflow; inherited APK release and project-sync automation removed in this branch. Actions remain disabled until reviewed. No real publishing pipeline activated.
- Test Android 8/14/15/16, including 16 KB environment, proxy start/stop, Telegram link, reconnection, notification denied/granted, ads unavailable, rotation, lifecycle, RU/EN. Verify no real advertising impression during tests. Existing signing compatibility not established.
- Signing: confirm original app signing certificate and Play upload key, owner authorization and secure storage; do not create or replace production keys. Check version code against upstream and Play Console before upload.
- Policy/legal gates: see data-and-policy.md. Public HTTPS privacy URL, store assets (real screenshots, 512 icon, 1024x500 feature graphic), FGS video, rating and Data safety declarations remain mandatory. Verify GPL compatibility of SDK. No automatic publication.

Local 2026-11-26: source policy check PASS. Go native builds for all four ABIs produced libtgwsproxy.so; every PT_LOAD alignment is 0x4000. bundletool 1.18.3 download SHA256 matched GitHub release asset digest. Full AAB and device checks not yet confirmed.

Local evidence (2026-11-26, commit 6655d1be97bb5cd02c60a3ca54e37a75cea74c4a): assembleDebug generated all four ABI APKs plus universal. testDebugUnitTest: 411 tests, 0 failures, 0 errors, 0 skipped. Universal debug APK SHA-256 0097dce29febae8716aaf4e6291628056308560f8a2ac7bc7ca51af978d1d212; zipalign -c -P 16 4 exit 0. Merged release manifest: application ID io.github.regstar2.tgwsproxy, version 1.11.11 (67), no restricted installer/package/battery/location/ad ID permissions or VpnService. All merged native .so inspected have 0x4000 PT_LOAD alignments, including JNA. No device connected; ad display/core device smoke not run. Release bundle/R8 and lint not yet confirmed.

PC 2026-11-26: installed original certificate verified; see console-checklist.md. Previous laptop release unit tests 411/411 passed, AAB failed buildReleasePreBundle (Sequence contains more than one matching element). Legacy APK splits removed in 5ff52d0; corrected AAB build not yet verified. Windows Defender blocked mtproxyfrontend.test.exe; Windows Go test incomplete (root and tgwsroute pass). Do not bypass Defender. Local PC build path C:\Android\work\tgws-play after AGP rejected non-ASCII project path.
