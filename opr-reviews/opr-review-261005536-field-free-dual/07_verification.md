# Verification log

Done in a fresh context: no (no sub-agent tool was available in this session, so the whole method, including this phase, ran in a single agent; the checks below were done by re-opening sources and recomputing rather than from memory)
Web access: yes

Run notes: not a resumed run (the output folder did not exist at start). No sub-agents were used.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Tien & Gordon, Phys. Rev. 129, 647 (1963) | metadata | could not open | — | kept as unverified; no verdict rests on it (E-01 rests on the algebra recomputed in the review) |

Valid: C-001, C-002, C-003, C-004, C-006, C-007 (6 sources). Each was re-opened in this phase (arXiv PDFs or nature.com full text), its record re-checked with `scripts/verify_citations.py` (7 of 7 match), and its quotation searched for verbatim in the source text. C-002's quotation matches the article except for a rendering space ("μ V" in the HTML), which is not a wording difference.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 | βC ≈ 199 | 199.1 | (2π/Φ0)·1.6 µA·(160 Ω)²·1.6 pF | yes |
| A-04 | Ir ≈ 144 nA | 144.4 nA | 4·Isw/(π√βC) | yes |
| A-05 | ωp/2π ≈ 8.8 GHz | 8.77 GHz | √(2e·1.6 µA/(ħ·1.6 pF))/2π | yes |
| A-05 | printed formula gives 2.2×10¹⁰ | 2.20×10¹⁰ | √(e·Isw/(πħC)) | yes |
| A-06, Sec. 4 | P* ≈ 0.05 W from √P* ≈ 0.23 √W | 0.053 W | 0.23² | yes |
| A-07 | A(0.5) = −1/3; dA/dk = 0 at 0.5 | −1/3; (32k−16)/(4k+1)³ | algebra | yes |
| B-04 | nkBT ≈ 21 µeV | 21.4 µeV | 3.1 × 6.894 µeV | yes |
| B-06 | ηpn = 0.95 at ≈78 µV (n = 3.1), ≈25 µV (n = 1) | 78.3, 25.3 µV | 2nkBT·artanh(0.95) | yes |
| B-09 | peak 3.15 Δ/e; V1 = 1.33 Δ/e for peak 2Δ/e | 3.15; 1.333 | 1.5 × 2.10; 2/1.5 | yes |
| B-09, A-08 | fit V1 ≈ 1.54 Δ/e, V2/V1 = 0.20 | 1.54; 0.199 | 291/189; 58/291 | yes |
| B-05, E-05 | VBD ≈ 80 µV with Vac = 2.10 | 80.3 µV | (2 − 0.75×2.10)×189 µV | yes |
| E-05 | |VBD| = Δ/e ≈ 189 µV | 189 µV | 2Δ/e − 0.75·(4Δ/3e) | yes |
| C-01 | α1 ≈ 4.2 at 0.13 Δ/e | 4.23 | 0.13×189/5.81 | yes |
| E-03 | hf/e = 5.8 µV; α1 ≈ 50 | 5.81 µV; 50.1 | h·1.405 GHz/e; 291/5.81 | yes |
| C-06 | ≈27 Ω ≈ 0.17 RN | 26.7 Ω; 0.167 | 12 µV/0.45 µA; /160 Ω | yes (read from plot) |
| D-05 | ≈840 Ω ≈ 5 RN; ≈0.17 nW | 844 Ω; 0.171 nW | 380 µV/0.45 µA; 0.45 µA×380 µV | yes (read from plot) |
| E-02 | ±0.15 eV/Δ ≈ ±28 µV; 300 Δ/eRN ≈ 0.37 mA | 28.4 µV; 0.366 mA | 0.15×189 µV; 300×189 µV/155 Ω | yes |
| C-02 | sin(0.4π) ≈ 0.95, sin(0.2π) ≈ 0.59 | 0.951, 0.588 | | yes |
| D-04 | Ir/Isw ≈ 0.11 | 0.111 | 50/450 | yes |
| A-01 | RN·A = 2560 Ω·µm², ×~4 from 10 kΩ·µm² | 2560; 3.9 | 160×16 | yes |
| Supp. Fig. 10d | hf/e at 2.81 GHz = 11.62 µV | 11.62 µV | h·2.81 GHz/e | yes (paper correct) |

## 3. Quotations

All 42 claim texts in the registry and `claims.json` were compared with the paper's extracted text by a whitespace-normalised search of each segment between ellipses. 33 matched directly; the remaining 9 differ only where pdftotext breaks sub/superscripts (Isw±), page numbers or curly quotation marks, and were checked by eye against the rendered pages (pp. 1, 4, 6–8, 15, 26). Two were corrected in Phase 2 ("|V |" spacing in A-03; curly quotes in D-05). No claim text was paraphrased or mislocated. Source quotations in `citations.json` and the synthesis were searched in the source texts (Section 1).

## 4. Consistency

Verdict, severity and confidence for every claim were generated into `claims.json` and the synthesis Appendix A directly from the Phase 3 blocks by one script, so they agree by construction; the headline table in synthesis Section 9 was checked by hand against them (established = Supported; established in part = Partially Supported). No differences found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-05 | "Proof-of-concept" means the device alternates between a zero-resistance state and the high-resistance subgap state within one cycle; the reverse current at 2Δ/e is ~5× below V/RN, so conduction is suppressed relative to a normal junction. | yes, in D-05 | none. The reverse current is set by the current source, not by the device; the paper's own definition requires RREV → ∞ and no off-state dissipation, while ≈0.17 nW is dissipated at peak. Verdict kept. |
| F-04 | The abstract's "contemporary superconducting diodes" refers to quasiparticle superconducting diodes such as [4], and the Schottky comparison uses the ideal-diode law at the same temperature, which is the fairest limit. | yes, in F-04 (strongest reading credits both) | none. As written the claim covers superconducting diodes generally and "conventional Schottky diodes", which are not measured and, per [C-007], do not work at sub-kelvin temperatures. Verdict and severity kept. |
| E-03 | Tien-Gordon is a quantum theory (photon energy hf enters explicitly), and it fits the data; interference between Bessel pathways is how the asymmetry arises in that theory. | yes, in E-03 | none. In the regime of the experiment (α1 ≈ 50, smoothing σ ≈ 3 µV > hf/2e) the theory coincides with the classical adiabatic average the SI itself uses (Sec. 6); no measurement discriminates. Confidence already Medium. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 bundled an observation (ideal QP diode) with an amplitude condition that the paper's own settings contradict | Split into B-02 (Supported) and B-09 (Contradicted, Minor) during Phase 3 | 02_claims_registry.md, 03_scrutiny/group_B.md | B-02, B-09 | yes, by split (on the merits, not for the validator) |
| 2 | Registry header claim count | Corrected to 42 claims | 02_claims_registry.md | none | no |

Final sweep: no source was marked as an error; the only unverified source (C-005) is not used as the basis of any verdict.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (Tien & Gordon 1963), cited only as the origin of the Tien-Gordon formula in A-06 and E-01; both rest on the paper's equations and the review's own algebra.
