# MORPHON (.mrph) Language & Architecture Manual (v0.2)
1. **Syntax**: `@manifest`, `stream sensor_field`, `agent active_observer`, `emit sovereign_artifact`.
2. **Self-Defense**: Modifying any source file alters the `sovereign_root_sha256` embedded in every artifact.
3. **Verification**: Run `lean proofs_lean4/MorphonInvariant.lean` then `./core_rust/target/release/morphon_genesis`.
