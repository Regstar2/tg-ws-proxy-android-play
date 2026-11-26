from pathlib import Path
import xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
src=root/"app/src/main"
ns="{http://schemas.android.com/apk/res/android}"
manifest=ET.parse(src/"AndroidManifest.xml").getroot()
perms={n.get(ns+"name") for n in manifest.findall("uses-permission")}
for forbidden in ("REQUEST_INSTALL_PACKAGES","QUERY_ALL_PACKAGES","REQUEST_IGNORE_BATTERY_OPTIMIZATIONS"):
    assert "android.permission."+forbidden not in perms, forbidden
assert manifest.find("application").get(ns+"allowBackup")=="false"
assert not list(src.rglob("AppUpdate*.kt"))
assert not list(src.rglob("UpdateActivity.kt"))
code=(src/"java/com/amurcanov/tgwsproxy/MainActivity.kt").read_text(encoding="utf-8")
assert "MainScreenBanner()" in code and "!hasOpenModal" in code
gradle=(root/"app/build.gradle.kts").read_text(encoding="utf-8")
assert 'targetSdk = 36' in gradle
assert 'splits {' not in gradle, 'Use bundletool ABI splits, not legacy APK splits'
assert 'demo-banner-yandex' in gradle.split("debug {",1)[1].split("release {",1)[0]
assert 'R-M-20513677-1' in gradle.split("release {",1)[1]
for file in src.rglob("*.kt"):
    content=file.read_text(encoding="utf-8")
    assert "TrustAllManager" not in content and "ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS" not in content, str(file)
print("Play source policy checks passed")