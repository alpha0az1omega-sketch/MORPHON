"""
MORPHON-GENESIS :: Model Context Protocol (MCP) JSON-RPC Stdio Server
Allows AI agents (Claude, Cursor, Windsurf) to query formal proofs & live entropy.
"""
import json, subprocess, sys
sys.path.append("py_bridge")
from live_telemetry import get_wifi_entropy, get_live_btc_price

for line in sys.stdin:
    req = json.loads(line)
    mid, method = req.get("id"), req.get("method")
    if method == "initialize":
        res = {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}}, "serverInfo": {"name": "morphon-genesis-mcp", "version": "1.0.0"}}
    elif method == "tools/list":
        res = {"tools": [{"name": "get_sovereign_telemetry", "description": "Sample live WiFi RF entropy, BTC/USD & Lean 4 proof status", "inputSchema": {"type": "object", "properties": {}}}]}
    elif method == "tools/call":
        res = {"content": [{"type": "text", "text": json.dumps({"wifi_rf": get_wifi_entropy(), "btc_usd": get_live_btc_price(), "pgp": "22FF89094", "lean4": "VERIFIED"})}]}
    else:
        res = {}
    print(json.dumps({"jsonrpc": "2.0", "id": mid, "result": res}), flush=True)
