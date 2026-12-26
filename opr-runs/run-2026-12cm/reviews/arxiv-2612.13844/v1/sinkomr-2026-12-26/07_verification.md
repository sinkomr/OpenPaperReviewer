# Verification log

Done in a fresh context: yes
Web access: yes (some publisher and repository hosts unavailable; see Section 7)

## 1. Sources

No source was found misattributed, nonexistent or cited for something it does not say. Could not open:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Yang, T. H. et al., Nat. Electron. 2024 | metadata | could not open | none | kept unverified; MoS2 retention stays marked as unverified |
| C-011 | Laturia et al., npj 2D Mater. Appl. 2018 | abstract | could not open (full text) | none | status changed from confirmed to unverified: the value used (ε = 6.4) was not seen |
| C-012 | Liao et al., Nat. Mater. 2022 | metadata | could not open | none | no verdict rests on it |
| C-015 | Zenodo data record | metadata | could not open (restricted) | none | cited only for its existence and access status |
| C-016 | Sung et al. 2019 | metadata | not opened | none | checklist benchmark, marked unverified judgement |
| C-017 | Alden et al. 2013 | metadata | not opened | none | added in this phase (named in A-03, not relied on) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (abstract; cited only for what the abstract does and does not report), C-010, C-013, C-014 (11 sources). Quotations of C-001 to C-007 and C-013 matched the downloaded texts mechanically; C-010 was matched by hand (hyphenation); C-014 was rechecked against the OpenAlex abstract; C-008 was not re-fetched.

Record lookup on `citations.json`: C-009 differs in year (online 2023, issue 2024), not treated as an error. The C-015 DOI is not in Crossref or arXiv; its record was read earlier through the Zenodo API.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, C-06: T2 ΔU | 0.19, 0.020 fJ/µm² | 0.19, 0.020 | 2ε0·V_c·ΔV_P / (d_FE/ε_FE + d_hBN/2.5); denominators 4.35 and 4.49 nm (d_FE assumed) | yes |
| C-06: T2 factors | 3.7, 2.6 | 3.73, 2.58 | 56/15; 0.85/0.33 | yes |
| C-05, C-06: T3 ΔU | 0.76, 0.086, 0.042 | 0.76, 0.086, 0.042 | V_c 8.9, 3.8, 1.85 V; denominators 11.59, 11.73 nm | yes |
| C-06: T3 V_c ratios | 2.3, 4.8 | 2.34, 4.81 | 8.9/3.8; 8.9/1.85 | yes |
| Fig. 2e V_c (read again at 300 dpi) | 0.85, 0.33 V | consistent | mid-level crossings, about -1.0/+0.7 V (MM), -0.5/+0.15 V (MBM) | yes |
| Fig. 3b half-widths (read again) | 8.9, 3.8, 1.85 V | consistent within ±0.5 V | MM crossings about -4 and +13.7 V (jump between +13 and +15 V) | yes |
| A-04 | 11.8 ± 1.3 | 11.76 ± 1.3 | (8.23/2.40)² | yes |
| A-04: 30% stiffer wall | ratio 12 → 15 | 12 → 9 | ΔU ∝ K/δ², so 11.8/1.3 | no, corrected |
| B-01 | 0.268, 0.263 | same | 30/112; 32.8/124.5 | yes |
| B-04 | 0.07% | 0.065% | exp(-3.3/0.45) | yes |
| D-03 | 6.8 to 10.6 Å | same | π/k_z at 11° (4.61 nm⁻¹) and 7° (2.96 nm⁻¹) | yes |
| E-01 pulse cycles | about 17 | about 18 | pulses every 50 s over about 900 s (Fig. 4c) | corrected |

## 3. Quotations

All 29 claim texts were matched against the paper text: 25 exact, 2 as words only (B-03, C-03), 2 not found mechanically (C-04, E-03). The four were checked by hand (pp. 6, 8-9, 9, 23-24): the wording is the paper's; the differences are line breaks, hyphenation, symbols and page numbers.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The only change of value is C-06 confidence (High to Medium), applied in the block, the synthesis table and `claims.json`. No other differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 | ΔU = 2P E_c by definition, so smaller P is a real saving; the factor is 9 to 18 in both T2 and T3; p. 7 already says it depends on pinning | partly: the review treated the polarization share mainly as a cost | answered with evidence: the block and I-1 now grant the arithmetic; Major kept because E_c comes from few, pinning-dependent loops (T2 unsaturated; T3 MM set largely by one jump; T1 has none) and the abstract states the factor as a property of the system. Confidence lowered to Medium | — |
| C-07 | The barrier reduction is shown independently by wall widths (A-04), theory predicts a tenfold lower voltage, and both devices agree | yes (C-002: measured voltage falls less; polarization share is not due to low sliding resistance) | none; Major kept: the attribution must be narrowed to a lower V_c consistent with a lower barrier | — |

On re-rating by the rubric tests, both stay Major: the headline survives in a narrower form, and the paper's p. 7 caveat is not carried into the abstract or conclusions.

E-02 logic checked against Methods ("Transport measurements") and Fig. 4d,e: each poling step returns to 0 V, and Fig. 4e shows -P persisting up to the -0.41 V step. A step to -0.41 V adds no voltage already covered, also for a loop offset by a built-in field. The finding holds as Minor, on the assumption that Methods describes the sequence fully.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Effect of a stiffer MBM wall had the wrong direction | 12 → about 9 | group_A.md | A-04 | no |
| 2 | ΔV_P was presented as measured on T2 | stated as from KPFM sample K1 | group_C.md, 06_synthesis.md | C-05, C-06 | no |
| 3 | T2 area asymmetry used as evidence, although its sweep range (-5.5 to +1 V) is itself asymmetric | replaced by T3 MM (±15 V) | group_C.md, 06_synthesis.md | C-03 | no |
| 4 | Wall-motion statement cited bilayer hBN work as TMD; pinning attributed to C-001 introduction | sources corrected (C-004, C-007) | group_C.md, citations.json | C-01, C-07 | no |
| 5 | C-06 did not grant the definitional reply or note the T3 MM single jump | added; confidence Medium | group_C.md, 06_synthesis.md, claims.json | C-06 | no (confidence only) |
| 6 | Pulse count | about 18 | group_E.md | E-01 | no |
| 7 | E-02 did not address an offset loop | added | group_E.md | E-02 | no |
| 8 | "Separating the layers alone" overstated a vacuum-gap law | "Vacuum-gap separation alone" | 06_synthesis.md | B-04 | no |
| 9 | C-011 marked confirmed for a value not seen | unverified | citations.json, 06_synthesis.md | C-05 | no |
| 10 | Missing entry and labels in citations table; truncated names in Appendix B | C-017 added, `used_for` completed, names rewritten; search notes updated | citations.json, 06_synthesis.md, ref_42.md | A-03, B-01, D-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (retention of MoS2 devices, part of E-04, which otherwise rests on C-007 for bilayer BN); C-011 (ε_MoS2 = 6.4, used in C-05 and C-06; it enters the series capacitance at under 10%); C-012 (MoS2/hBN superlubricity as cited by the paper; no verdict); C-015 (data contents); C-016 (checklist P-18 benchmark); C-017 (origin of the wall-width method; A-04 rests on the paper's own equations). No Contradicted verdict or Critical severity rests on any of them.

Hosts not reachable in this run: research.aalto.fi, scholar.lib.ntnu.edu.tw, researchoutput.ncku.edu.tw. Publisher pages for C-009 and C-011 returned HTTP 503.
