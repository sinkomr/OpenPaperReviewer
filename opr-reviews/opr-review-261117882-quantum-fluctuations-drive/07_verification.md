# Verification log

Done in a fresh context: no (this session had no tool for spawning sub-agents, so the whole method, Phase 7 included, ran in one agent; the checks below were made by re-reading sources and recomputing, not by an independent checker)
Web access: yes

Resumed run: the run was interrupted by a usage limit after Phases 0-2 and the Phase 4 reference files had been written, and resumed on 2026-12-13. On resumption every existing file was checked and found complete (the last file written, `04_references/ref_uncited_AAL1980.md`, ends with its citation id line); work continued at Phase 3, the first missing phase. Phase 4 files had been written before Phase 3 because Phase 3 verdicts relied on them, as Phase 3 allows.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Hebard, Fiory, PRL 50, 1603 (1983) | metadata | could not open | none | kept as unverified; used only as benchmark for ad hoc checklist item P-52; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). Records re-checked with `scripts/verify_citations.py citations.json`: 8 match; C-009's lookup failed in Phase 7 (Crossref throttling) but its record matched in Phase 1 (paper reference [53]). Each quotation in `citations.json` was re-compared with the text fetched in this run (arXiv full text for C-003, C-005, C-007; OpenAlex abstracts for C-001, C-002, C-004, C-006, C-008). C-001 is marked confirmed for the dirty-boson framework only; the deep-dive records that the paper's use of it for "RQ expected" could not be checked from the abstract.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02 | Rc/RQ = 0.617 | 0.6167 | 3980 Ω / (h/4e² = 6453.2 Ω) | yes |
| B-06, D-11 | 6.8 kΩ = 1.05 RQ | 1.054 | 6800 / 6453.2 | yes |
| D-02 | moiré cell area 101.8 nm² | 101.8 nm² | L = 0.246 nm / (2 sin 0.65°) = 10.84 nm; A = (√3/2)L² | yes |
| D-02 | n(ν = 2.5) ≈ 2.46×10¹² cm⁻² | 2.456×10¹² | (2.5/4)·4/A | yes |
| D-02 | Rxy ≈ 0.25 kΩ at 1 T | 254 Ω | B/(ne) = 1/(2.456×10¹⁶ m⁻² · 1.602×10⁻¹⁹ C) | yes |
| D-02 | ≈1.3 kΩ if n = 0.5 per cell | 1271 Ω | 1/((0.5/A)·e) | yes |
| F-05 | kF·l ≈ 3.2 | 3.23 | σ = (g e²/h)(kF l/2), g = 4, ρ = 4 kΩ: kF l = 2(h/e²)/(4ρ) = 2·25813/16000 | yes |
| E-05 | P ≈ 160 pW at 200 nA | 160 pW | (2×10⁻⁷ A)² × 4000 Ω | yes |
| E-05 | Te of order 2-3 K | 2.56 K | (√3/2π)·eV/kB with V = 0.8 mV (probe voltage; order-of-magnitude, Wiedemann-Franz cooling to leads) | yes (estimate) |
| D-05 | Δσ ≈ 1.0×10⁻⁴ S; ≈2.1 e²/(2π²ħ) per e-fold | 1.03×10⁻⁴ S; 2.1 | 1/4000 − 1/6800 S over ln(5/0.1) = 3.9; e²/(2π²ħ) = 1.23×10⁻⁵ S | yes |
| D-04 | ℓB ≈ 26 nm at 1 T | 25.7 nm | √(ħ/eB) | yes |
| E-01 | Pauli estimate ≈ 2.2 T | 2.23 T | 1.86 T/K × 1.2 K | yes |
| C-03 | axis unit T/K^0.43 | 1/2.3 = 0.435 | | yes |
| A-04 | Tc about 15% above TBKT | 14% | 1.2/1.05 | yes |

## 3. Quotations

All 42 claim texts were compared programmatically with the PDF text layer (whitespace-normalized, ellipsis-separated parts). 38 matched exactly. Four (A-04, C-06, E-03, F-03) differed only by text-layer artefacts: a word hyphenated across a line break ("doping- driven", "phase- fluctuation", "two- process") or a page number inside the sentence (A-04, pp. 3-4); the PDF wording is identical. All claim texts are within 60 words. Quotations from the paper inside the synthesis and scrutiny blocks were spot-checked against the PDF (Rc = 3980 Ω, Bc = 0.345 T, "not expected to be strictly universal", "T = 60 mk").

## 4. Consistency

Appendix A of the synthesis was compared programmatically with `claims.json` (tier, verdict, severity, confidence) for all 42 claims; no differences. `claims.json` was built from the scrutiny blocks and the registry by script, so they agree by construction. Group summary counts were re-counted: A 5/1/0/0/0, B 3/0/3/0/1, C 2/2/1/0/2, D 5/3/3/0/1, E 2/0/2/0/1, F 0/2/2/0/1 (S/PS/U/Con/CE), total 17/8/11/0/6.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-02 | The abstract's "universal" refers to the same Rc in field-, doping- and in-plane-driven transitions and in a second device (SM Notes 3, 4, 7). | yes: those notes were not supplied; and equal Rc across tuning routes in one device is expected if Rc = ρN (C-02, E-03) | none |
| B-04 | The lnT upturn and the high-bias plateau both end at ~6 K, giving three coincident signatures. | yes: all three are features of one field-independent ρ(T) curve (B-04, D-06) | none |
| C-03 | The collapse in Fig. 2(c) is visibly good, which is the standard evidence. | yes: verdict is Partially Supported, crediting the collapse; the gap is uncertainty and the T < 0.3 K exclusion | none |
| C-04 | 2.3 matches 7/3 and [68] reports 2.3 ± 0.2 for a Bose-insulating SIT. | yes: [68] (full text) ties that value to Rc ≈ RQ and strong insulators, not to Rc ≈ ρN (C-04) | none |
| D-12 | Several independent signatures together point to bosons; no single one needs to be decisive. | yes: the signatures are not independent (Rc, high-bias value, T* share ρN) and each has an untested alternative; verdict already credits the field-tuned SIT | none |
| D-11 | 6.8 kΩ at 1-4 T is within 5% of RQ and field-independent above 1 T (Fig. 1f). | partly: the review accepts saturation near 1.05 RQ at ≥ 1 T (D-10 Supported); "quantized" needs geometric-factor uncertainty and multiple devices | none |
| E-05 | Fig. 3(e) shows the high-bias value is T-independent from 60 mK to 6 K, so heating cannot matter. | yes: a T-independent value is exactly what heating into the 2-6 K plateau, or the normal state, gives (E-05) | none |
| F-05 | ATTG has no chemical disorder, unlike films. | partly: no disorder metric is given; kF·l ≈ 3 and twist-angle disorder in TTG ([64]) are noted; verdict kept, confidence Medium | none |
| E-02, C-05 | The data exist in SM Notes 3 and 7. | yes: Cannot Evaluate, not a negative verdict | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Phase 1 referred to citation ids before they were assigned (C-008, C-009 mismatched) | ids renumbered to the final table (C-007 for [64], C-008 for Altshuler-Aronov-Lee, C-009 for [53]) | 01_checklist_and_references.md | none | no |
| 2 | Group B summary first listed a wrong count | corrected to 3 Supported, 3 Unsupported, 1 Cannot Evaluate | 03_scrutiny/group_B.md | none | no |

| 3 | Four headline claims judged Unsupported (B-04, C-04, E-05, F-05) had been given severity Major on the reasoning that the abstract sentence has a narrower form that stands. But those narrower forms were registered as separate claims (B-03, C-03, E-04, C-01), so each of these claims, as registered, is an interpretation that does not stand; the rubric defines that as Critical. The validator flagged it; the change is made because the rubric rule applies on the merits, and each has a checkable basis in the paper's figures (Fig. 1b, 2a, 2c, 3c-e) and, for C-04, the full-text source C-003. No verdict, tier or confidence changed. | severity Major → Critical | 03_scrutiny/group_B.md, group_C.md, group_E.md, group_F.md, 06_synthesis.md, claims.json | B-04, C-04, E-05, F-05 | no (severity only) |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Hebard-Fiory, BKT benchmark) supports only ad hoc checklist item P-52; no verdict rests on it. Abstract-level sources (C-001, C-002, C-004, C-006, C-008) are confirmed for the statements quoted; no Contradicted verdict exists, and the four Critical severities (B-04, C-04, E-05, F-05) rest on locations in the paper and, for C-04, on C-003 (full text, confirmed); none rests on an unverified source.
