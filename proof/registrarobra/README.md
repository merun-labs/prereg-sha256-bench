# Bitcoin Blockchain Provenance (RegistrarObra)

This directory contains independent prior-art proofs anchored in the **Bitcoin mainnet** via [RegistrarObra](https://registrarobra.com.br) (OpenTimestamps / Merkle root anchoring) for **`prereg-sha256-bench` (`ZND-32`)**.

## Bitcoin Mainnet Anchor Summary

| Field | Value |
| :--- | :--- |
| **Bitcoin Block** | `#980431` |
| **Block Timestamp** | `2026-12-16 16:11:14 UTC` (`16/12/2026 13:11:14 BRT`) |
| **Block Hash** | `0000000000000000000064c7885363f3b21fab4d062dfe08822c59845a798615` |
| **Bitcoin Transaction (TXID)** | [`649e5a3540511b4a08b392751b2f48c07128f000c3e2c7defbe2efbcd43c861f`](https://mempool.space/tx/649e5a3540511b4a08b392751b2f48c07128f000c3e2c7defbe2efbcd43c861f) |
| **Declared Author / Holder** | `R. Morbeck` (`Merun Labs Ltda · CNPJ 42.879.955/0001-00`) |

## Anchored Artifacts (`v1.0.0` Prior Art)

| Artifact | SHA-256 | Certificates | OpenTimestamps Proof |
| :--- | :--- | :--- | :--- |
| `ZND-32_Cryptographic_Preregistration_Benchmarks_EN.pdf` *(v1.0 EN)* | `9114f27d256b08bc6a28a7459091b543f44e9604b088e4dec8cbbf913365fb59` | [`paper-en/`](paper-en/) (8 languages: `pt-BR`, `en`, `es`, `fr`, `it`, `de`, `zh-CN`, `ja`) | [`ots/prova-blockchain-arquivo-B8267BA3.ots`](ots/prova-blockchain-arquivo-B8267BA3.ots) |
| `ZND-32_Preregistro_Criptografico_Benchmarks_PT-BR.pdf` *(v1.0 PT-BR)* | `ac088fb2a80ed9d0a99e045695b6fdfa39b5ca2d435553eb17381459a37c9033` | [`paper-pt-br/`](paper-pt-br/) (8 languages: `pt-BR`, `en`, `es`, `fr`, `it`, `de`, `zh-CN`, `ja`) | [`ots/prova-blockchain-arquivo-46400454.ots`](ots/prova-blockchain-arquivo-46400454.ots) |
| `ZND-32_prereg-sha256-bench_v1.0.0.zip` *(v1.0.0 source archive)* | `3f664f22bbbdf8964ef3018f2dca05c24758451fa5c251980c462283ac82c4ae` | [`source-v1.0.0/`](source-v1.0.0/) (`en`) | [`ots/prova-blockchain-arquivo-1E6C2658.ots`](ots/prova-blockchain-arquivo-1E6C2658.ots) |

## Independent Verification (Zero Third-Party Trust Required)

### 1. Verify Online
- **Bitcoin Explorer (TX):** https://mempool.space/tx/649e5a3540511b4a08b392751b2f48c07128f000c3e2c7defbe2efbcd43c861f
- **Bitcoin Explorer (Block):** https://mempool.space/block/0000000000000000000064c7885363f3b21fab4d062dfe08822c59845a798615
- **RegistrarObra Public Portal:**
  - Paper EN: https://registrarobra.com.br/verificar?hash=9114f27d256b08bc6a28a7459091b543f44e9604b088e4dec8cbbf913365fb59
  - Paper PT-BR: https://registrarobra.com.br/verificar?hash=ac088fb2a80ed9d0a99e045695b6fdfa39b5ca2d435553eb17381459a37c9033
  - Source `v1.0.0`: https://registrarobra.com.br/verificar?hash=3f664f22bbbdf8964ef3018f2dca05c24758451fa5c251980c462283ac82c4ae

### 2. Verify Independently via OpenTimestamps (`ots`)
```bash
# Requires opentimestamps-client (`pip install opentimestamps-client`)
ots verify proof/registrarobra/ots/prova-blockchain-arquivo-B8267BA3.ots -f /tmp/v10_anchored.pdf  # extract v1.0 via: git show 13e1194:paper/ZND-32_Cryptographic_Preregistration_Benchmarks_EN.pdf
ots verify proof/registrarobra/ots/prova-blockchain-arquivo-46400454.ots -f /tmp/v10_anchored.pdf  # extract v1.0 via: git show 13e1194:paper/ZND-32_Preregistro_Criptografico_Benchmarks_PT-BR.pdf
```

> **Version Provenance Note (`v1.0` Anchor vs. `v1.2` PDFs):** The SHA-256 digests and OpenTimestamps (`.ots`) proofs in this directory anchor the **initial `v1.0` release** prior to subsequent `v1.1`/`v1.2` academic revisions. To verify the `.ots` proofs against the exact anchored `v1.0` bytes, extract the `v1.0` file via `git show 13e1194:paper/<file>.pdf > /tmp/v10.pdf` (when present in repository history) or use the original `v1.0` Zenodo archival zip rather than passing the revised `v1.2` PDF in `paper/`.
