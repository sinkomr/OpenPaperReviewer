# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 13 of 13 records match; the one notice is the correction on C-007 (doi:10.1126/science.adz0178). Quotations were matched mechanically against the opened copies (12 of 12 quoted entries found; C-012 against the OpenAlex abstract, fetched again).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Deilmann and Thygesen (2019) | metadata | could not open | — | left unverified; no Major finding rests on it (only the 30 meV end of F-03's range) |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-010, C-011, C-012, C-013 (12 sources). The copies opened are those of Phase 4; C-001 to C-005, C-007, C-008, C-010 and C-013 are arXiv versions, C-012 an abstract.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, I-1 | 1.647, 1.631, 1.577 eV; +23, −31, −47 meV | same | 1.658 − 5.67×10⁻⁴T²/(T+330), Table 1 of C-001; 1.600 − E | yes |
| A-04 | 33 meV bandwidth; < 1 % at 47 meV | 33.2 meV; 0.4 % | 0.441 h/55 fs; exp(−4 ln2 (47/33.2)²) | yes |
| A-05 | 80 and 450 µJ/cm²; quoted = half | 79.9 and 450 | 2·0.95·(P/100 kHz)·cos27°/(π·0.0200·0.02125 cm²); p. 10 reads "1/e² diameters" (page render) | yes |
| A-05 | substrate factor 0.6-1.2 | 0.62-1.17 (s), 0.69-1.25 (p) | \|1+r\|² (p: its analogue), 25-35 nm hBN n = 1.8-2.1 on Au 0.15+4.8i, 775 nm, 27° | yes |
| A-05 | densities 2-5 times, 10¹³-10¹⁴ | 2.4-4.7 times; 1.1×10¹³-1.3×10¹⁴ | 2 × (0.62 to 1.2)/0.51 | yes |
| C-07, I-2 | ratio 0.42 ± 0.08; bound 0.80; 4.6 σ | 0.419 ± 0.083; 0.80; 4.6 | 52/124, errors 7 and 18; 180/225 | yes |
| C-07 | 1/(γn) ≈ 0.12 ps | 0.117 ps | 1/(0.33 × 2.6×10¹³); extrapolates far above C-010's densities | yes, caveat added |
| C-03 | 225 point about 5 σ from 95 | 4.5 σ; 95 to 180 is 1.2 σ | 108/√(23²+7²); 36/√(23²+18²) | corrected |
| C-04 | mean 90 fs, χ² = 2.9, 3 dof | 89.9 fs, χ² = 2.96 | weighted mean of 97, 104, 85, 77 (errors 15, 12, 11, 12) | rounded to 3.0 |
| B-04, I-1 | 21, 6, 12 meV; 0.005-0.016 | same | ln(r1/r2)/Δ(1/kT); (3 to 10)·exp(−50 meV/kT) at 90 K | yes |
| B-02 | ratios agree within 0.05 | 0.51, 0.23, 0.15 read from Fig. 1(f) at 300 dpi | peak height over baseline | corrected to 0.06 |
| E-02 | occupations 0.86, 0.27, 0.08 | same | 1/(exp(20 meV/kT) − 1) | yes |

## 3. Quotations

All 31 claim texts were matched against the paper's text. F-03 was not verbatim ("TMDs" for "TMDCs") and was corrected. After that, C-09 and F-01 were not matched because of a page break and line wrap; both were checked by eye and are verbatim. A-03 and A-05 match apart from symbols and were checked by hand.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; no verdict, severity or confidence differed from the synthesis before the changes below, which were made in both.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | The K signal at 90 K is strong, so the pump is resonant enough; this flake need not follow the literature exciton | partly | answered with evidence: traces are normalized; a second monolayer value (C-009) added | — |
| A-05 | The paper states that fluences are uncertain; only relative values matter | no | severity lowered, Major to Minor | p. 10 (spot-size uncertainty; excitonic case argued from spectra and dynamics, pp. 10-11) and pp. 3-4 (comparisons on one nominal scale). The arithmetic error stands, so the verdict stays, but every conclusion survives a rescaled fluence |
| B-04 | The wording is "supports", and Q/K is a ratio, so absorbed density cancels | partly | answered: the excess-energy effect does not cancel; wording corrected | — |
| C-07 | "Such as" offers annihilation as an example; times are not assigned to processes | no | severity lowered, Major to Minor | p. 3 ("not assigned uniquely to individual microscopic processes") and p. 4 (a microscopic description is left open); abstract and conclusion name only nonlinear relaxation |
| C-08 | "Consistent with" and "suggests" are already hedged | yes, now stated | none | p. 5 "further reveals" goes beyond the hedge |
| E-01 | Uphill ordering plus suppression on cooling demonstrates activation | yes, I-1 | none | — |
| F-05 | The uphill ordering alone differs from W compounds | yes: that narrower form is what stands | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 rated above the rubric test | Severity Major to Minor; cos θ caveat added; moved to minor points | group_A, 06 | A-05 | no |
| 2 | C-07 rated above the rubric test; extrapolation of C-010 unstated | Severity Major to Minor; caveats added | group_C, 06, ref_39 | C-07 | no |
| 3 | C-04 ignored that τ1 values are intermediate, as p. 3 states | Unsupported to Partially Supported | group_C, 06 | C-04 | yes |
| 4 | C-011 also reports that M-point phonons connect Q and K; the review implied no zone-edge phonon fits | E-02 text, synthesis, P-13 (departs to complies), ref_45, citation note | group_E, 05, 06, ref_45, citations | E-02, E-03 | no |
| 5 | 95 to 180 step in τ1 at 90 K not noted as unresolved | Added | group_C, 06 | C-03, I-2 | no |
| 6 | "Less population" offered as a cause of a lower Q/K ratio, where it cancels | Reworded to excess energy | group_B, 06 | B-04 | no |
| 7 | C-001 quotation did not carry the fit values; a supporting monolayer value in C-009 unused | Quotation replaced; C-009 added to A-04 | citations, group_A, 06, ref_31, ref_38 | A-04 | no |
| 8 | F-03 claim text not verbatim | Corrected | 02, group_F | F-03 | no |
| 9 | χ², σ and read-off figures (section 2) | Corrected | group_B, group_C, 06 | B-02, C-03, C-04 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (Deilmann and Thygesen), cited by the paper for its theory range; only the lower end, 30 meV, in F-03 is unlocated. The Zenodo status (F-06) was not rechecked.
