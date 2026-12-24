#!/usr/bin/env bash
set -e
echo "=== [1/3] VERIFYING LEAN 4 MATHEMATICAL PROOFS ==="
lean proofs_lean4/MorphonInvariant.lean
echo "=== [2/3] VERIFYING DETACHED PGP SIGNATURE (22FF89094) ==="
gpg --verify outputs/GENESIS_CERTIFICATE.json.asc outputs/GENESIS_CERTIFICATE.json
echo "=== [3/3] AUDITING SOURCE CODE MERKLE ROOT ==="
./core_rust/target/release/morphon_genesis
echo "=== [SUCCESS] 100% VERIFIED SOVEREIGN PROJECT ==="
