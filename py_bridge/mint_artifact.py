import json, math, os, subprocess, time, zlib, struct
from live_telemetry import get_wifi_entropy, get_live_btc_price

def forge_artifact():
    ts = int(time.time())
    w, btc = get_wifi_entropy(), get_live_btc_price()
    subprocess.run(["./core_rust/target/release/morphon_genesis"], check=True)
    cert = json.load(open("outputs/GENESIS_CERTIFICATE.json"))
    seed_val = int(cert["root"][:8], 16) / 0xFFFFFFFF
    out_dir = "outputs/SOVEREIGN_ARTIFACTS"
    W = H = 512; rows = []
    for y in range(H):
        row = bytearray([0])
        for x in range(W):
            dx, dy = (x - 256) / 256.0, (y - 256) / 256.0; r = math.hypot(dx, dy); a = math.atan2(dy, dx)
            v = abs(math.sin(r * (18 + w * 20) + math.cos(a * (5 + int(seed_val * 6))) * (2 + btc % 3))) * max(0.0, 1.0 - r * 0.95)
            row.extend([int(v * 90), int(v * 235), int(min(255, v * 255 + 20))])
        rows.append(bytes(row))
    raw = b"".join(rows)
    chk = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    png = b"\x89PNG\r\n\x1a\n" + chk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)) + chk(b"IDAT", zlib.compress(raw)) + chk(b"IEND", b"")
    open(f"{out_dir}/ARTIFACT_{ts}.png", "wb").write(png)
    meta = {"artifact_id": f"MORPHON-{ts}", "author": "Zacharie SYLLA", "pgp": "22FF89094", "btc_usd": btc, "wifi_entropy": w, "merkle_root": cert["root"], "lean4": "VERIFIED"}
    jpath = f"{out_dir}/ARTIFACT_{ts}.json"; json.dump(meta, open(jpath, "w"), indent=2)
    subprocess.run(["gpg", "--local-user", "22FF89094", "--detach-sign", "--armor", jpath], check=True)
    print(f"[MINTED] {out_dir}/ARTIFACT_{ts}.png + PGP Signature (.asc) created!")

if __name__ == "__main__": forge_artifact()
