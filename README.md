# prereg-sha256-bench

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25305923.svg)](https://doi.org/10.5281/zenodo.25305923)
[![Runtime: Python 3 Zero-Dep](https://img.shields.io/badge/Python-3.x%20Zero--Dep-3776AB.svg)]()
[![ORCID](https://img.shields.io/badge/ORCID-0009--0009--8291--4263-A6CE39.svg)](https://orcid.org/0009-0009-8291-4263)
[![Bitcoin Prior Art](https://img.shields.io/badge/Bitcoin%20Block-%23980431-F7931A.svg)](proof/registrarobra/README.md)

**Reproducible artifact for ZND-32:** *"Cryptographic Pre-Registration (SHA-256 + Virgin Seeds) in Blind Software Benchmarks"* (R. Morbeck, Merun Labs, Brasília, DF, Brazil).

## Overview

A zero-dependency Python reference implementation quantifying silent benchmark $p$-hacking and enforcing cryptographic pre-registration:
1. **Monte Carlo Null Inflation (`N = 100,000` trials per `k`, `alpha = 0.05`):** shows empirical false-positive rates surging from `4.97%` (`k=1`) to `22.63%` (`k=5`), `40.16%` (`k=10`), and **`92.14%` (`k=50`, `18.43x` inflation)**.
2. **SHA-256 Commit-Reveal Virgin Seed:** freezes canonical JSON (`COMMITMENT_SHA256 = bd8f8c20...`) and derives `VIRGIN_SEED_U64 = 5436321634671666935` from `SHA256(commitment || beacon)`.
3. **Adversarial Tamper Rejection:** rejects silent gate relaxation (`5% -> 8%`) and post-freeze binary substitution, locking empirical FPR over `100,000` commitments to **`5.08%`** (`k = 1`).

## Quick Reproduction

### Linux / macOS
```bash
make test
```

### Windows
```bat
run_tests.bat
```

## Reference Results (`prereg_bench.py`, `100,000` Null Experiments per `k`, `alpha = 0.05`)

| Unlogged Trials ($k$) | Analytical FWER | Empirical FPR | $\mathbb{E}[\max Z]$ | Inflation vs. $k=1$ |
| :---: | :---: | :---: | :---: | :---: |
| **`1` (Pre-Registered)** | **`5.00%`** | **`4.97%`** (`5.08%` virgin) | **`-0.003`** | **`0.99x`** |
| `2` | `9.75%` | `9.68%` | `0.562` | `1.94x` |
| `5` | `22.62%` | `22.63%` | `1.162` | `4.53x` |
| `10` | `40.13%` | `40.16%` | `1.538` | `8.03x` |
| `20` | `64.15%` | `64.31%` | `1.869` | `12.86x` |
| `50` | `92.31%` | `92.14%` | `2.248` | **`18.43x`** |

## Companion Papers & Provenance

- **Bilingual Preprints (`CC BY 4.0`):** [`paper/ZND-32_Cryptographic_Preregistration_Benchmarks_EN.pdf`](paper/ZND-32_Cryptographic_Preregistration_Benchmarks_EN.pdf) (`EN`) · [`paper/ZND-32_Preregistro_Criptografico_Benchmarks_PT-BR.pdf`](paper/ZND-32_Preregistro_Criptografico_Benchmarks_PT-BR.pdf) (`PT-BR`).
- **Prior-Art Anchoring (Bitcoin Block `#980431`):** Independent Bitcoin mainnet timestamping via RegistrarObra in [`proof/registrarobra/`](proof/registrarobra/README.md) (`TX 649e5a3540511b4a08b392751b2f48c07128f000c3e2c7defbe2efbcd43c861f` — 8-language certificates + `.ots` OpenTimestamps proofs).

## Methodology Note

*AI-Accelerated Research:* Conception, architecture, experimental hypotheses, engineering decisions, and full accountability belong to the human author (R. Morbeck, Merun Labs). AI coding and editorial assistants were used to accelerate drafting, typesetting, and bilingual editing; all benchmarks, disassembly audits, and formal proofs were executed deterministically on real hardware and are independently reproducible with the build/test scripts above.

## License

Code is released under the **MIT License** (`LICENSE`). Accompanying bilingual preprints (`EN` and `PT-BR`) in `paper/` and on Zenodo are licensed under **CC BY 4.0**.

## v1.2.0 Dual-Silicon Update (ACM/USENIX AE Guidelines)
- **Dual-Silicon Verification:** Bit-identical commitment (`bd8f8c20...`), unified `SHA256(C_hex ":" beacon)` little-endian virgin seed (`5436321634671666935`, matching `MerunBench v1.2`), Monte Carlo table (`4.97% -> 92.14%`), and locked `5.08%` FPR verified on bare-metal Linux (Intel Core Ultra 9 275HX / Ubuntu 26.04.1 / Python 3.14.4, `1.46 s`).
