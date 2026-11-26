"""Validate AAB identity, permissions, native ABI and ELF page alignment."""
import argparse
import struct
import subprocess
import xml.etree.ElementTree as ET
import zipfile

NS = "{http://schemas.android.com/apk/res/android}"
ABIS = {"arm64-v8a", "armeabi-v7a", "x86", "x86_64"}
FORBIDDEN = {
    "android.permission.REQUEST_INSTALL_PACKAGES",
    "android.permission.QUERY_ALL_PACKAGES",
    "android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS",
    "android.permission.ACCESS_COARSE_LOCATION",
    "android.permission.ACCESS_FINE_LOCATION",
    "com.google.android.gms.permission.AD_ID",
}
def check(condition, message):
    if not condition:
        raise ValueError(message)

def load_alignment(data):
    check(data[:4] == b"\x7fELF", "Invalid ELF header")
    check(data[5] == 1, "Expected little-endian ELF")
    if data[4] == 2:
        off = struct.unpack_from("<Q", data, 32)[0]
        size, count = struct.unpack_from("<HH", data, 54)
        alignment_offset, fmt = 48, "<Q"
    elif data[4] == 1:
        off = struct.unpack_from("<I", data, 28)[0]
        size, count = struct.unpack_from("<HH", data, 42)
        alignment_offset, fmt = 28, "<I"
    else:
        raise ValueError("Invalid ELF class")
    return [struct.unpack_from(fmt, data, off + i * size + alignment_offset)[0]
            for i in range(count) if struct.unpack_from("<I", data, off+i*size)[0] == 1]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("aab")
    parser.add_argument("--bundletool", required=True)
    args = parser.parse_args()
    base = ["java", "-jar", args.bundletool]
    subprocess.run(base + ["validate", "--bundle="+args.aab], check=True)
    config = subprocess.check_output(base+["dump","config","--bundle="+args.aab], text=True, encoding="utf-8")
    check("PAGE_ALIGNMENT_16K" in config, "Bundle lacks PAGE_ALIGNMENT_16K")
    root = ET.fromstring(subprocess.check_output(base+["dump","manifest","--bundle="+args.aab,"--module=base"]))
    check(root.get("package") == "io.github.regstar2.tgwsproxy", "Wrong application ID")
    sdk = root.find("uses-sdk")
    check(sdk is not None and int(sdk.get(NS+"targetSdkVersion", "0")) >= 36, "target SDK < 36")
    check(int(sdk.get(NS+"minSdkVersion", "0")) == 26, "Unexpected min SDK")
    permissions = {n.get(NS+"name") for n in root if n.tag.startswith("uses-permission")}
    check(not (permissions & FORBIDDEN), "Forbidden permissions: "+str(permissions & FORBIDDEN))
    application = root.find("application")
    check(application is not None and application.get(NS+"debuggable") != "true", "Debuggable release")
    for n in root.iter():
        check(n.get(NS+"permission") != "android.permission.BIND_VPN_SERVICE", "Unexpected VpnService")
        name = n.get(NS+"name", "")
        check(not any(x in name for x in ("UpdateActivity","AppUpdateQuickCancelReceiver","android.net.VpnService")), "Forbidden component: "+name)
    with zipfile.ZipFile(args.aab) as z:
        native = [n for n in z.namelist() if n.startswith("base/lib/") and n.endswith(".so")]
        check({n.split("/")[2] for n in native} == ABIS, "ABI set mismatch")
        for abi in ABIS:
            for lib in ("libtgwsproxy.so","libjnidispatch.so"):
                check(f"base/lib/{abi}/{lib}" in native, f"Missing {abi}/{lib}")
        for n in native:
            align = load_alignment(z.read(n))
            check(bool(align), "No LOAD segments: "+n)
            if n.split("/")[2] in {"arm64-v8a","x86_64"}:
                check(min(align)>=16384, f"16 KB alignment failure: {n} {align}")
            print(n, [hex(x) for x in align])
    print("AAB identity, permission, native and page-alignment checks passed")
if __name__ == "__main__":
    main()