# Verification log

Done in a fresh context: no. This run had no tool for starting sub-agents, so the whole method, including Phase 7, was run by one agent in one context. To limit the effect, the checks below were done mechanically where possible: claim quotations were matched by script against a text extraction of the PDF, verdict fields were compared by script across the scrutiny files, `claims.json` and the synthesis table, and every number was recomputed.
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Fetters et al., Macromolecules 27, 4639 (1994) | metadata | could not open | none | keep as unverified; C-06 stays Cannot Evaluate; no other verdict rests on it |

Valid: C-001, C-002, C-004, C-005, C-006 (5 sources). Each was opened in this run (C-001 and C-002 full text; C-004, C-005, C-006 abstracts), its record matches (`verify_citations.py citations.json`: 6 matches, no notices), and its quotation in `citations.json` was compared with the text read. For each, the statement the review attaches to it was re-checked:

- C-001: E-process Ea 2.84(15) and 2.55(15) kcal/mol, prefactors 3.1(9) and 2.8(9) × 10^12 s^-1 (Table I of [6]); background 0.013(2); no explicit 35/65 % yield in the main text; single-Arrhenius fits (no distribution). All as stated in the review.
- C-002: validation with Gaussian KT, single Q, Q = 0.8 (and 0.5). As stated.
- C-004: abstract covers 10^-9 to 10^-5 s and an α-to-JG transition in PB. As stated.
- C-005: 1/Mn dependence. As stated; the review says the abstract gives no θ value, which is correct.
- C-006: K1 = 0.113. As stated.

The paper's own reference list was checked separately in Phase 1 (27 identifiers; 26 matches, 1 flagged only for a missing year in reference [9]).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 | 34 % (33.9 %) | 0.339 | (0.09 − 0.013)/(0.24 − 0.013) = 0.077/0.227 | yes |
| A-09 | geminal proton gives about 0.21 μs^-1 | 0.21 | B = (μ0/4π)μp/r³ = 10^-7 × 1.41 × 10^-26/(1.78 × 10^-10)³ T = 2.5 G; γμB = 2π × 13.553 kHz/G × 2.5 G = 0.21 × 10^6 s^-1 | yes (review says about 2.4 G; 2.5 G recomputed; conclusion unchanged) |
| A-10 | Λ²/Λintra² = 5.3 and 16.7 | 5.27, 16.66 | 0.45²/0.196², 0.80²/0.196² | yes |
| A-10 | weight of a proton at 0.30 nm vs 0.178 nm: 0.044 | 0.0436 | (1.78/3.0)^6 | yes |
| A-10 | proton density 0.060 Å^-3 | 0.0601 | 0.90 g/cm³ × 6/54.09 mol/g × 6.022 × 10^23 / 10^24 Å³ | yes |
| A-10 | continuum Σ r^-6 beyond r0: 0.0093 (3 Å), 0.016 (2.5 Å) Å^-6 | 0.00933, 0.0161 | 4πn/(3r0³) | yes |
| A-10 | 0.3–0.5 of the geminal term (0.032 Å^-6) | 0.30, 0.51 | 0.00933 × 1.78^6; 0.0161 × 1.78^6 (1.78^6 = 31.7) | yes |
| C-03, C-04 | 0.825 distance factor; 1.78-fold density | 0.8255; 1.778 | (0.45/0.80)^(1/3); 0.8255^-3 | yes |
| C-04 | Λinter 0.405 and 0.776 MHz; factor 0.805; density 1.91 | 0.4051, 0.7756, 0.8053, 1.915 | (Λ² − 0.196²)^½; ratio^(1/3); ratio^-1 | yes |
| C-05 | 32.5k ≈ 16 Me | 16.3 | 32.5/2.0 | yes |
| C-07 | Mn^β over four decades changes by a factor 2 | 1.91 | 10^(4 × 0.07) | yes |
| D-03 | Eq. (15): 162.4, 174.3, 177.8, 178.0 K | same | 178 − 7000/Mn for 450, 1900, 32500, 3.3 × 10^6 | yes |
| D-04 | Eq. (17): 157.1, 118.1, 106.7, 106.0 K | same | 106 + 23000/Mn | yes |
| D-06 | θ = 3.7 Å³ (3.9 with 0.113/178) | 3.67, 3.88 | KΔα/(2ρNA) = 7000 × 6 × 10^-4/(2 × 0.95 × 6.022 × 10^23) cm³ | yes |
| D-06 | θ range 2.6–4.7 Å³ for K = 5–9 × 10^3 | 2.62, 4.72 | scale 3.67 by 5/7, 9/7 | yes |
| B-06 | mean Em (m ≥ 1): 0.290, 0.223, 0.226, 0.236 eV | 0.2895, 0.223, 0.226, 0.2355 | Table III | yes |
| B-06 | 3.3M at 200 K: 1.1 × 10^10 vs 2.5 × 10^5 and 1.0 × 10^4 s^-1 | 1.11 × 10^10, 2.50 × 10^5, 1.03 × 10^4 | ν0 exp(−E/kBT), kBT = 0.01723 eV | yes |
| B-06 | 2k at 200 K: 1.9 × 10^8 vs 2.0 × 10^6 s^-1 | 1.90 × 10^8, 2.02 × 10^6 | 4.1 × 10^12 e^(−0.172/kBT); 10^12 e^(−0.226/kBT) | yes |
| B-07 | apparent energy 0.009 eV (100 K), 0.028 eV (150 K) for 3.3M | 0.0088, 0.0276 | E0 − Ed²/kBT with E0 = 0.065, Ed = 0.022 | yes |
| B-07 | 0.5k apparent energy negative below 131 K | 131 K | kBT = Ed²/E0 = 0.000576/0.051 eV | yes |
| E-01 | m = 0 rate (Eq. 10), 3.3M: 1.4 × 10^10 (100 K), 1.8 × 10^10 s^-1 (120 K) | 1.38 × 10^10, 1.79 × 10^10 | 10^12 exp(−E0/kBT + Ed²/2(kBT)²) | yes |
| E-01 | at E0 + Ed: 4 × 10^7 (100 K) to 2 × 10^8 s^-1 (120 K) | 4.1 × 10^7, 2.2 × 10^8 | 10^12 exp(−0.087/kBT) | yes |
| E-01 | Γ ≈ 30 s^-1 and ≤ 10^4 s^-1 | 34, 1.2 × 10^4 | 2Λp0²/ν with Λp0 = 0.487 × 10^6 s^-1 and ν = 1.4 × 10^10, 4.1 × 10^7 s^-1 | yes |
| E-01 | νeff peak at √2 Λp ≈ 7 × 10^5 s^-1 | 6.9 × 10^5 | √2 × 0.487 × 10^6 | yes |
| E-09 | Em ≈ 0.21 eV for a 175 K peak at 10^6 s^-1 | 0.208 | kBT ln(10^12/10^6) at 175 K | yes |
| ref_6 | 2.695 kcal/mol = 0.117 eV | 0.1169 | (2.84 + 2.55)/2 × 0.04336 eV per kcal/mol | yes |
| ref_29 | 0.113/178 K = 6.3 × 10^-4 K^-1 | 6.35 × 10^-4 | division | yes |

The A-09 block said "about 2.4 G"; the recomputed field is 2.5 G with μp = 1.41 × 10^-26 J/T and r = 0.178 nm. The derived 0.21 μs^-1 is unchanged; the block was corrected to 2.5 G.

## 3. Quotations

All 48 claim texts were compared by script with a plain-text extraction of the PDF (letters only, ligatures and dashes normalized). 44 matched in full; the other 4 (A-02, B-02, B-08, C-05) match up to a page break, a displayed formula or an inserted figure caption, and were checked by eye against the page images: they are verbatim. Locations were checked against the page images. Quotations from sources were compared with the text read (Section 1).

## 4. Consistency

Verdict, severity, confidence and blocked-by were compared by script between the scrutiny blocks and `claims.json` (generated from the same table as the synthesis Appendix A); no differences. Four blocked-by entries that named claims judged Supported (A-05 → A-04, C-07 → C-02, D-06 → D-03, D-07 → D-01) and one partly so (F-04 → D-02) were removed during Phase 3, since a claim cannot fail because of a claim that stands. Verdict counts agree everywhere: 11 Supported, 18 Partially Supported, 12 Unsupported, 2 Contradicted, 5 Cannot Evaluate.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-03 (Critical) | Λ is dominated by the nearest inter-chain protons (r^-6), so it measures the first coordination shell around the chain, not bulk density; a tighter first shell need not change bulk density much. | yes, in C-03 and A-10: the muon can sit on any monomer, so a tighter first shell everywhere is a structural change that S(Q) would show; also, the trend rests on one sample and alternatives are untested | none |
| D-05 (Critical) | The relevant barrier is the Φ-weighted mix of E and JG; short chains have more weight in the higher-barrier JG modes, so the effective barrier does rise. | partly; answered here with evidence: the Φ-weighted Λeff barriers are 0.152 (3.3M), 0.123 (33k), 0.170 (2k), 0.196 eV (0.5k), which rise for 2k and 0.5k but put 33k below 3.3M while T* has 3.3M lowest. That reading also makes the mechanism a change in mode weights, which is not what "elevated potential energy barrier ... induced by the denser local packing" says, and the packing cause still depends on C-03 | verdict kept; reply and numbers added to D-05 |
| C-01 | Eq. (18) reproduces all four points within error. | yes, C-01 and C-07: within errors the three short samples are indistinguishable, so the fit adds no evidence of a continuous trend | none |
| A-09, A-10 | Λintra comes from the same DFT geometry as Table II. | yes: no geometry, proton set or normalization is reported, and the same footing as the Lorentzian Λ is not shown | none |
| B-02, B-03 | [9] also tested Q = 0.5, and Eq. (3) with [24] makes the Lorentzian width equivalent to a Gaussian Δ. | partly: [24] was not read; but no multi-mode benchmark exists in [9] or the paper | none (B-03 confidence Medium reflects [24] unread) |
| B-06 (Contradicted) | E_JG from Λeff is a lumped average with a free prefactor, so it need not equal Em; parameters are correlated. | yes: the paper itself states the equivalence, and the implied rates differ by two to six orders | none |
| B-07 | "Correspond" refers to the slow tail of the distribution entering the μSR window. | yes: noted as a possible meaning; not what Eq. (10) says, and not explained | none |
| E-05 (Contradicted) | "Dominate" was meant qualitatively (E is the larger single mode). | no; answered here: in 3.3M the JG weight 0.576 is split between two modes in νeff, but Table III gives one ΦJG = 0.576 against ΦE = 0.424 in the Λeff analysis the text cites | none |
| E-01, E-04, E-09, F-01 | Fits in Fig. 3(c) follow the data. | yes: the fits are acknowledged; the gaps are in assignment, uncertainties and reproducibility of the m = 0 term | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Blocked-by entries named Supported claims | removed (A-05, C-07, D-06, D-07; F-04 kept C-03 only) | 03_scrutiny/group_A, C, D, F; claims.json | A-05, C-07, D-06, D-07, F-04 | no |
| 2 | B-06 said the rates were "six orders of magnitude apart" | "four to six orders" (m = 1 vs m = 2) | 03_scrutiny/group_B.md | B-06 | no |
| 3 | E-01 said Γ was "a few hundred s^-1" | recomputed: about 30 s^-1 at the Eq. (10) rate, at most about 10^4 s^-1 at E0 + Ed | 03_scrutiny/group_E.md | E-01 | no |
| 4 | A-09 field of the geminal proton "about 2.4 G" | 2.5 G | 03_scrutiny/group_A.md | A-09 | no |
| 5 | D-05 did not address the Φ-weighted barrier reply | added the weighted barriers and why the verdict stands | 03_scrutiny/group_D.md | D-05 | no |

No tier, verdict or severity was changed to satisfy the validator.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (Fetters et al. 1994), on which only C-06 (Me ≈ 2k Da, Cannot Evaluate) rests. Paper references not opened ([8], [24], [10]–[16], [26]) are not used as support for any verdict; the claims that depend on them (F-03, and in part B-01, B-03) say so.
