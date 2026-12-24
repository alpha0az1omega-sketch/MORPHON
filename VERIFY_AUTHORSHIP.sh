#!/usr/bin/env bash
set -e
echo "================================================================="
echo " MORPHON-GENESIS :: CRYPTOGRAPHIC & FORMAL VERIFICATION PROTOCOL"
echo " Sole Owner: Zacharie SYLLA (PGP Fingerprint: 22FF89094)"
echo "================================================================="
echo "[1/3] Checking Lean 4 Mathematical Proofs..."
lean proofs_lean4/MorphonInvariant.lean
echo "[2/3] Running Self-Defending Rust Binary..."
./core_rust/target/release/morphon_genesis
echo "[3/3] Verifying PGP Detached Signature..."
gpg --verify outputs/GENESIS_CERTIFICATE.json.asc outputs/GENESIS_CERTIFICATE.json
echo "=== [ALL CHECKS PASSED: AUTHENTIC SOVEREIGN ARTIFACT] ==="
