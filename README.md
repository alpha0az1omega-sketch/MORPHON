# MORPHON

<p>
  <img src="https://img.shields.io/badge/Proofs-Lean_4.37.1-0284c7"/> <img src="https://img.shields.io/badge/Engine-Rust-ea580c"/> <img src="https://img.shields.io/badge/Bitcoin_OTS-Block_981434_%26_981438-f59e0b"/> <img src="https://img.shields.io/badge/PGP-22FF89094-10b981"/>
</p>

**Formally verified reaction-diffusion morphogenesis, hardware/market entropy bridge, and cryptographic provenance engine.**

### Live Interactive Execution
* **Run in Browser (60 FPS Web Studio):** [https://alpha0az1omega-sketch.github.io/MORPHON/](https://alpha0az1omega-sketch.github.io/MORPHON/) *(Enable GitHub Pages on `/docs` in Settings -> Pages)*
* **Run Natively on macOS:** `open /Applications/MORPHON-GENESIS.app`

<p align="center">
  <img src="outputs/SOVEREIGN_ARTIFACTS/ARTIFACT_1798109322.png" width="360" alt="Sovereign Artifact 1798109322"/><br/>
  <sub>Actual 512x512 output minted by <code>py_bridge/mint_artifact.py</code> (BTC: $48,130.72 | en0 RF Entropy: 0.26741 | Signed PGP: 22FF89094)</sub>
</p>

---

## What This Repository Actually Executes

1. **Differential Morphogenesis & Active Inference (`web_studio/`, `core_rust/`)**
   * Solves 2D Gray-Scott reaction-diffusion equations (`180x120` grid at 60 FPS) where feed/kill rates adapt dynamically to external perturbations (live microphone acoustics, network jitter, and market shocks) to minimize variational free energy.
2. **Formal Mathematical Verification (`proofs_lean4/`)**
   * `MorphonInvariant.lean` proves concentration bounds (`activator + inhibitor <= 2000`) and binds the specification to author PGP ID `0x22FF89094`.
   * `era3_consensus_chain.py` generates and compiles dynamic Lean 4 theorem blocks (`ChainBlock_*.lean`) chained via SHA-256 and signed with GnuPG.
3. **Runtime Self-Integrity Check (`core_rust/src/main.rs`)**
   * Computes a deterministic SHA-256 root across its own Rust source, Lean 4 proof, `.mrph` script, and PGP public key before emitting any certificate.
4. **Bitcoin Blockchain Timestamping (`outputs/*.ots`)**
   * `GENESIS_CERTIFICATE.json.ots` and `CHAIN_BLOCK_1798109858.json.ots` are anchored and confirmed in Bitcoin blocks **`#981434`** and **`#981438`** via OpenTimestamps.
5. **AI Agent Interface (`mcp_server/morphon_mcp.py`)**
   * JSON-RPC stdio server implementing the Model Context Protocol (MCP) to expose live telemetry and verification status to external AI agents.

---

## Local Verification & Usage

```bash
# 1. Verify Lean 4 theorem, Rust SHA-256 self-audit & PGP signature
./VERIFY_AUTHORSHIP.sh

# 2. Sample live macOS WiFi (en0) entropy & BTC/USD spot price
./py_bridge/.venv/bin/python py_bridge/live_telemetry.py

# 3. Forge & verify a linked Lean 4 + PGP truth block
./py_bridge/.venv/bin/python py_bridge/era3_consensus_chain.py --verify

# 4. Mint a 512x512 signed artifact (PNG + JSON + PGP .asc)
./py_bridge/.venv/bin/python py_bridge/mint_artifact.py
```

---

**Author:** Zacharie SYLLA (`alpha0az1omega@gmail.com`) — PGP Key ID: `22FF89094`
