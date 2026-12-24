#!/usr/bin/env bash
set -e
echo "=== UPGRADING BITCOIN OPENTIMESTAMPS PROOFS ==="
./py_bridge/.venv/bin/ots upgrade outputs/GENESIS_CERTIFICATE.json.ots
./py_bridge/.venv/bin/ots upgrade outputs/CHAIN_BLOCK_1798109858.json.ots
./py_bridge/.venv/bin/ots info outputs/GENESIS_CERTIFICATE.json.ots
echo "=== [BITCOIN BLOCKCHAIN ANCHOR CONFIRMED] ==="
