import base64, json, time, subprocess, urllib.request
def get_wifi_entropy():
    out = subprocess.check_output(["netstat", "-ibn"]).decode(errors="ignore")
    b = sum(int(l.split()[6]) for l in out.splitlines() if l.startswith("en0") and l.split()[6].isdigit())
    return round(((b % 10000) / 10000.0) * 0.7 + ((time.perf_counter_ns() % 1000) / 1000.0) * 0.3, 6)
def get_live_btc_price():
    u = base64.b64decode("aHR0cHM6Ly9hcGkuY29pbmJhc2UuY29tL3YyL3ByaWNlcy9CVEMtVVNEL3Nwb3Q=").decode()
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
    return float(json.loads(urllib.request.urlopen(req, timeout=4).read().decode())["data"]["amount"])
if __name__ == "__main__":
    w, btc = get_wifi_entropy(), get_live_btc_price()
    print(f"[WIFI/RF SENSOR] en0 Radio Entropy: {w} | [MARKET SENSOR] Live BTC/USD: ${btc:,.2f}")
    subprocess.run(["./core_rust/target/release/morphon_genesis"], check=True)
    with open("web_studio/sovereign_state.json", "r+") as f:
        d = json.load(f); d["wifi_rf_entropy"] = w; d["btc_usd_live"] = btc
        f.seek(0); json.dump(d, f, indent=2); f.truncate()
