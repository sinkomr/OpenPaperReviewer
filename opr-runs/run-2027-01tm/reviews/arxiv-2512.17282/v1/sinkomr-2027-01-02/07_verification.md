# Verification log

Done in a fresh context: yes (an agent with the skill's phase files, the paper, the downloaded sources and the review files, without the reasoning that produced them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Wang et al. 2014, ref. [29] | abstract | error | unsupported | reworded: the review called this "spectroscopic support", and the abstract mentions no spectroscopy. C-001, read in full, says the single valence was "experimentally demonstrated". B-04 verdict unchanged |
| C-008 | Tütüncü and Srivastava 2015, ref. [47] | metadata | could not open | | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-005, C-006, C-007 (6 sources). Their quotations were matched mechanically against the downloaded arXiv texts. The record lookup matched all 8 DOIs; for C-005 to C-007 the titles were compared by eye because the registry record carries MathML.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-06, Rutgers, fit | 3.0×10² J m⁻³ K⁻¹ | 299 | (3.74/µ0)(2×18.75 mT/3.74 K)² | yes |
| A-06, Rutgers, calorimetry | 5.1×10² J m⁻³ K⁻¹ | 508 | 1.48 × 2.59×10⁻³ × 3.74 / 2.821×10⁻⁵ m³ (molar volume from Vcell/4; γn per formula unit, consistent with DC(EF) = 1.10) | yes |
| A-06, HC(0) for a parabola | 244 Oe | 244 | 187.5 × √(508/299) | yes |
| A-06, BCS condensation energy | 276 Oe | 276 | √(2µ0 × 0.236 γ Tc²), γ = 91.8 J m⁻³ K⁻² | yes |
| A-06, jump of 1.25 | 225 Oe | 224 | 244 × √(1.25/1.48) | yes |
| A-06, slope at Tc | added | 13.1 mT/K against 10.0 | √(µ0 × 508 / 3.74) | new |
| Synthesis summary, range | 250–280 Oe | 244–281 | parabola; BCS slope 1.74 HC(0)/Tc | corrected to about 245–280 |
| A-09 | m* 1.43 me, TF 4.75×10⁴ K | 1.426, 4.751×10⁴ | paper's n, kF, γn | yes |
| B-02 | 0.012 Oe; ±0.0066 Oe | 0.0116; 0.0066 | √2 δΔ/γµ | yes |
| B-02, Fig. 2 inset | δΔ near 0.0010 µs⁻¹ | 0.0010 (0.12166 − 0.12062) | 600 dpi render | yes |
| A-07 | λ = 0.66 | 0.659 | ln(ΘD/1.45 Tc) = 3.63 | yes |
| C-01, Fig. 3 | (a) 1.31 µs, 56–59 Oe; (c), (e) 0.98 µs | (a) 1.31 µs, 56 Oe; (c) 0.98 µs, 75 Oe; (e) 0.97 µs, 76 Oe | successive maxima at 600 dpi | yes |
| C-05, Fig. 4 | 31, 55, 81, 106, 129, 151, 176 Oe; zero peak near 7 Oe | 31, 55, 81, 107, 129, 151, 176; zero 5–8 | each trace's own 0–500 baseline on the floor grid, 600 dpi | yes |
| C-08, Fig. 4 300 Oe trace | 201 ± 5 Oe | 201 | same | yes |
| C-03, Fig. 5 shoulders | 100 Oe: 169, 145, 131; 75 Oe: 103, 91 Oe | 167, 146, 130; 102, 91 | embedded Fig. 5 image | yes |
| C-03, Fig. 3(d) | maximum 78, shoulder 90 Oe; HC(2.1 K) 128 and 102 Oe | 77, 88.5; 128, 102 | axis scale; parabolas | yes |
| D-01, Fig. 6 | upper curve ends 3.4 K, lower 2.7 K; HC(3.2 K) = 50 Oe | 3.4, 2.7; 50.3 | figure; 187.5(1 − (3.2/3.74)²) | yes |

The three readings the task singled out (Fig. 4 positions including the 300 Oe trace, the Fig. 3(a) period) and the thermodynamic argument hold. None was found wrong. The one overstatement was the lower end of the critical-field range (250 for 245 Oe).

## 3. Quotations

All 33 claim texts were compared mechanically: 28 exact, 1 as words only, 4 not found. The five were checked by hand. A-09 differs only in symbols. A-01 is split by a page break, and B-04 ("time-reversal"), C-07 ("zero-field") and F-04 ("non-trivial") are split by line-break hyphens in the extraction. All are verbatim.

## 4. Consistency

claims.json was rebuilt from the registry and blocks with build_claims.py (0 problems). The one changed rating, C-05 confidence, was set in the block, the synthesis appendix and claims.json.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 | The magnetization signal gives HC directly; the calorimetric jump may be overestimated | yes (A-06 alternatives: even a jump of 1.25 needs about 225 Oe) | none; slope comparison added | — |
| B-04 | The text only says valence fluctuations "could" give an unconventional state, and Sec. III says "may not be present" | yes: preserved symmetry does not discriminate, as ref. [41] shows. The single valence rests on others, so the inference is removed, not narrowed. It answers a question Sec. I poses, so Major stands | wording on C-004 corrected | — |
| C-03 | Fig. 5 shows separate maxima above the applied field that move with temperature, as Bc should | partly | answered with evidence: they fall two to three times faster than a parabolic HC(T) | — |
| C-04 | Meissner volume plus weight above the applied field, and no flux-lattice feature below it, is the intermediate state | yes (established in part) | none | — |
| C-05 | The peak at HC is the high-field maximum of Fig. 5 or the broad weight at 100–150 Oe in Fig. 4, not the applied-field line | partly | answered with evidence; confidence lowered from High to Medium, because reading the weak high-field weight as the normal-domain signal is a judgement an expert could weigh differently | — |
| C-09 | No spectrum shows a flux-lattice peak below the applied field | yes (no detection limit; "any possibility" too strong) | low plateau in the 100 Oe trace noted in the block | — |
| D-01 | Sec. II.f and the Fig. 6 caption call the classification qualitative and the regions approximate | yes; Sec. III goes on to call the regions "quantitatively separated by the G-L equation", so the caveat is not carried through and Major stands | none | — |
| D-02 | A local probe is more direct than bulk magnetization | yes (±1 Oe cannot follow from 25 Oe spacing) | none | — |
| E-05 | Sec. II.c shows SOC splitting and a possible band inversion, and topology is established in refs. [21–23] | yes: the claim is that these calculations substantiate it, and no invariant is computed | none | — |
| F-02 | Local-probe evidence adds the missing piece to the type-I side | yes (adds support, does not settle it) | none | — |

Severities re-rated on the rubric's tests: no change. No verdict changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Wang et al. described as spectroscopic support from an abstract that names none | reworded; C-001 added as basis; citation status corrected | 03_scrutiny/group_B.md, 06_synthesis.md, citations.json, claims.json | B-04 | no |
| 2 | "250–280 Oe by a thermodynamic identity": the identity fixes the slope at Tc, and HC(0) depends on the curve shape (244–281 Oe) | reworded; slope comparison added | group_A.md, 06_synthesis.md, claims.json | A-06, D-02 | no |
| 3 | Moving Fig. 5 shoulders offered as normal-domain-like behaviour without saying they move too fast | added the comparison with HC(T) | group_C.md, 06_synthesis.md | C-03, C-05 | no |
| 4 | Fig. 4 high-field weight given as tails "to about 200 Oe" | now "weak, broad weight and small bumps between about 160 and 220 Oe" | group_C.md | C-05 | no |
| 5 | C-05 confidence High | Medium | group_C.md, 06_synthesis.md, claims.json | C-05 | no (confidence only) |
| 6 | Published Tc range given as 3.6–3.8 K, with 3.58 K among the sources; points above Tc described loosely | corrected | group_A.md, claims.json | A-03, A-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (ref. [47]); only the statement in E-04 that it could not be read. E-04 rests on the paper's own figures and equations.
