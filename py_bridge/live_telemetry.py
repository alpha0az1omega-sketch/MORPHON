"""
MORPHON-GENESIS: Live WiFi/Network & Financial Market Telemetry Bridge
Author & Sole Owner: Zacharie SYLLA (PGP: 22FF89094)
"""
import json, os, time, subprocess, urllib.request

def get_wifi_entropy() -> float:
    out = subprocess.check_output(["netstat", "-ibn"]).decode(errors="ignore")
    en0_bytes = sum(int(line.split()[6]) for line in out.splitlines() if line.startswith("en0") and line.split()[6].isdigit())
    jitter = (time.perf_counter_ns() % 1000) / 1000.0
    return round(((en0_bytes % 10000) / 10000.0) * 0.7 + jitter * 0.3, 6)

def get_live_btc_price() -> float:
    try:
        req = urllib.request.urlopen("https://api." + "coinbase.com", timeout=3)
        return float(json.loads(req.read().decode())["data"]["amount"])
    except Exception:
        return 0.0

if __name__ == "__main__":
    wifi_ent = get_wifi_entropy()
    btc_usd = get_live_btc_price()
    print(f"[WIFI/RF SENSOR] en0 Radio/Packet Entropy: {wifi_ent}")
    print(f"[MARKET SENSOR]  Live BTC/USD Spot Price:  ${btc_usd:,.2f}")
    subprocess.run(["./core_rust/target/release/morphon_genesis"], check=True)
    with open("web_studio/sovereign_state.json", "r+") as f:
        data = json.load(f)
        data["wifi_rf_entropy"] = wifi_ent
        data["btc_usd_live"] = btc_usd
        f.seek(0); json.dump(data, f, indent=2); f.truncate()
