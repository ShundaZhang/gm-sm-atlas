# GM / SM Cryptography Atlas

**Live:** https://shundazhang.github.io/gm-sm-atlas/

Independent bilingual learning atlas, English by default, with a top-right EN / 中文 switch preserving the chapter. Shared language preference with the personal homepage.

## Coverage

- Principal named GM families: SM1/2/3/4/7/9 and ZUC, with clear public-disclosure limits and no invented algorithms for numbering gaps
- SM2: ZA, exact signature equations, nonce reuse, encryption/KDF/C1C2C3 versus C1C3C2/DER, static-plus-ephemeral exchange and confirmation
- Exact curveSM2 / NIST P-256 domain tables; ECDSA/ECDH versus SM2; P-384/521 and representation/security-level distinctions
- SM3: padding, expansion, P0/P1, all round updates and XOR feed-forward; detailed SHA-256, SHA-512, SHA3-256 and SHAKE comparisons
- SM4: S-box, L/L-prime, round keys, reverse decryption; AES-128/192/256 state, GF arithmetic, round structure and key expansion comparison
- Modes, MACs, SM9 pairings/KGC, ZUC profiles, TLCP/TLS 1.3, implementation and side-channel considerations
- 44 pages, 27 original bilingual diagrams, 3 local labs and a downloadable standard-library reference project

The browser computes exact teaching digests, block traces and public curve examples. No network request or upload is made by the labs; exercise inputs are not stored. Language selection alone is saved locally. No private-key entry, signing wallet or user-account operation is provided.

## Build and verification

```sh
python3 -B build.py
python3 -B audit.py
node check-labs.cjs
cd examples
python3 -B test_reference.py
python3 -B demo.py
```

`build.py` generates both languages and a deterministic `examples.zip`. GitHub Pages serves the committed documents from `main` at `/`. The Python project requires 3.9+ and no packages; optional independent checks use the installed OpenSSL CLI. See [examples/README.md](examples/README.md) for scope, test evidence and synthetic-key warnings.

Reviewed **1 October 2026**. Sources distinguish normative standards, current/forthcoming dates, expired explanatory Internet-Drafts, protocol profiles and implementation documents. NIST comparison does not imply GM algorithms are FIPS-approved. Public reference code is not constant-time, production-ready or a certified module. Original content, diagrams and teaching code; no closed algorithm internals or mirrored third-party standard PDFs.


## December 2026 PQC and comparison update

- [GM PQC progress](pqc.html) / [中文](pqc.zh.html): ICCS first-round evidence,
  LMS-SM3 and HSS-SM3 draft vs. publication status, IANA typecodes, gmsm and
  hybrid TLS, and what changing lattice parameters entails.
- Three comparison chapters add a toy ECC point trace, a Feistel/SPN
  data-path comparison and shared S-box diagram, and paired message
  expansion and feed-forward diagrams. Selected layouts were redrawn
  from learning discussions, without copying private messages or links.
- The progress snapshot is current to 10 December 2026 for the listed public
  sources. It neither certifies libraries nor treats candidates as standards.
- Run `python3 -B check_update.py` in addition to the existing site audit and
  browser-lab model tests.

## Original discussion figures

The 9 SVGs in `assets/discussion/` reproduce original ChatGPT discussion figures. Both language editions use the same artwork, with localized captions and alt text. Click a figure to open the full SVG. Other site-authored diagrams remain in place where there is no matching original.
