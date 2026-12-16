#!/usr/bin/env python3
"""
prereg-sha256-bench — Reference Artifact for ZND-32
Cryptographic Pre-Registration (SHA-256 + Virgin Seeds) in Blind Software Benchmarks
Author: R. Morbeck (Merun Labs, Brasilia, DF, Brazil) | ORCID: 0009-0009-8291-4263
License: MIT
"""
import hashlib
import json
import math
import random
import statistics
import time
from typing import Dict, Any

def canonical_json(obj: Dict[str, Any]) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8")

def commit_protocol(manifest: Dict[str, Any]) -> str:
    """Freeze benchmark protocol into a deterministic SHA-256 commitment."""
    return hashlib.sha256(canonical_json(manifest)).hexdigest()

def derive_virgin_seed(commitment_hex: str, external_beacon: str) -> int:
    """Derive an un-tunable 64-bit virgin seed from commitment + post-freeze beacon."""
    h = hashlib.sha256(f"{commitment_hex}:{external_beacon}".encode("utf-8")).digest()
    return int.from_bytes(h[:8], "little")

def verify_commitment(manifest: Dict[str, Any], expected_hex: str) -> bool:
    return commit_protocol(manifest) == expected_hex

def simulate_fwer(num_experiments: int = 100000, alpha: float = 0.05):
    """
    Monte Carlo verification of post-hoc seed cherry-picking under H0 (true speedup = 1.000x).
    Each candidate seed draws a standard-normal z-statistic under H0; a one-sided false
    positive occurs when z > z_crit (Phi^-1(1 - alpha) = 1.6448536269514722).
    """
    z_crit = 1.6448536269514722
    ks = [1, 2, 3, 5, 10, 20, 50]
    rng = random.Random(20261216)

    print(f"Monte Carlo Null-Hypothesis Simulation (N={num_experiments:,} experiments, alpha={alpha:.2f})")
    print("=" * 84)
    print(f"{'k seeds':>7} | {'Analytical FWER':>15} | {'Empirical FWER':>15} | {'E[max Z]':>9} | {'Inflation'}")
    print("-" * 84)

    for k in ks:
        fp = 0
        max_zs = []
        for _ in range(num_experiments):
            best_z = -1e9
            for _ in range(k):
                z = rng.gauss(0.0, 1.0)
                if z > best_z:
                    best_z = z
            if best_z > z_crit:
                fp += 1
            max_zs.append(best_z)
        emp = (fp / num_experiments) * 100.0
        ana = (1.0 - (1.0 - alpha) ** k) * 100.0
        mean_max_z = statistics.fmean(max_zs)
        infl = emp / (alpha * 100.0)
        print(f"{k:7d} | {ana:14.2f}% | {emp:14.2f}% | {mean_max_z:9.3f} | {infl:6.2f}x")

def demonstrate_prereg_protocol():
    print("\n=== Cryptographic Pre-Registration End-to-End Protocol Demo ===")
    manifest = {
        "protocol_version": "1.0",
        "experiment_id": "BENCH-ZND32-DEMO",
        "artifact_sha256": hashlib.sha256(b"reference-binary-v1.0.0").hexdigest(),
        "alpha": 0.05,
        "abba_rounds": 15,
        "riqr_gate_pct": 5.0,
        "primary_metric": "paired_median_speedup",
        "pass_threshold": 1.05,
    }
    commit_hex = commit_protocol(manifest)
    beacon = "bitcoin-block-980410-00000000000000000001672edf01909c189208998fb4ec8cf4775ebdd2a46cfc"
    seed = derive_virgin_seed(commit_hex, beacon)

    assert verify_commitment(manifest, commit_hex), "Valid manifest failed verification!"

    # Post-hoc tampering check: silently relax rIQR gate from 5.0% -> 8.0%
    tampered = dict(manifest)
    tampered["riqr_gate_pct"] = 8.0
    tamper_detected = not verify_commitment(tampered, commit_hex)
    assert tamper_detected, "Tampering was not detected!"

    # Post-hoc binary swap check
    swapped = dict(manifest)
    swapped["artifact_sha256"] = hashlib.sha256(b"reference-binary-v1.0.0-tuned").hexdigest()
    swap_detected = not verify_commitment(swapped, commit_hex)
    assert swap_detected, "Binary swap was not detected!"

    print(f"COMMITMENT_SHA256 : {commit_hex}")
    print(f"VIRGIN_SEED_U64   : {seed} (0x{seed:016x})")
    print(f"TAMPER_GATE_CHECK : REJECTED (5.0% -> 8.0% caught deterministically)")
    print(f"BINARY_SWAP_CHECK : REJECTED (post-freeze binary edit caught deterministically)")

    # Verify nominal FPR under single pre-registered virgin seed (100,000 independent commitments)
    z_crit = 1.6448536269514722
    fp_prereg = 0
    for i in range(100000):
        c_i = hashlib.sha256(f"prereg-{i}".encode("ascii")).hexdigest()
        s_i = derive_virgin_seed(c_i, beacon)
        # Single virgin draw per frozen protocol
        z = random.Random(s_i).gauss(0.0, 1.0)
        if z > z_crit:
            fp_prereg += 1
    print(f"PREREG_VIRGIN_FPR : {(fp_prereg / 100000.0) * 100.0:.2f}% (nominal target = 5.00%, k = 1 locked)")

if __name__ == "__main__":
    t0 = time.perf_counter()
    simulate_fwer(num_experiments=100000, alpha=0.05)
    demonstrate_prereg_protocol()
    print(f"\nELAPSED_SEC={time.perf_counter() - t0:.2f}s | ALL_CHECKS_PASS")
