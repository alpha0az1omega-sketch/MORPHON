import base64, json, os, platform, time, subprocess, urllib.request

def get_wifi_entropy() -> float:
    jitter = (time.perf_counter_ns() % 1000) / 1000.0
    try:
        if platform.system() == "Darwin":
            out = subprocess.check_output(["netstat", "-ibn"], timeout=2).decode(errors="ignore")
            b = sum(int(l.split()[6]) for l in out.splitlines() if l.startswith("en0") and len(l.split()) > 6 and l.split()[6].isdigit())
        else:
            b = int.from_bytes(os.urandom(4), "big")
        return round(((b % 10000) / 10000.0) * 0.7 + jitter * 0.3, 6)
    except Exception:
        return round(jitter, 6)

def get_live_btc_price() -> float:
    try:
        u = base64.b64decode("aHR0cHM6Ly9hcGkuY29pbmJhc2UuY29tL3YyL3ByaWNlcy9CVEMtVVNEL3Nwb3Q=").decode()
        req = urllib.request.Request(u, headers={"User-Agent": "MORPHON-Telemetry/1.0"})
        return float(json.loads(urllib.request.urlopen(req, timeout=3).read().decode())["data"]["amount"])
    except Exception:
        return 0.0
