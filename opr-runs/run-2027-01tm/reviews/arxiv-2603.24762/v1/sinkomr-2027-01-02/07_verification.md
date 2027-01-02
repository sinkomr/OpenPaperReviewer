# Verification log

Done in a fresh context: yes
Web access: yes (record lookup run in this phase; source texts were the copies saved in Phase 4, not fetched again)

## 1. Sources

No source was found in error. No source was marked "could not open" by a new attempt; six were not opened in Phase 4 and stay unverified (section 7).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | — | — | — | — | — |

Valid: C-001 to C-011 (11 sources). Each recorded quotation was matched mechanically in the saved copy of the preprint. C-001, on which the Critical finding rests, was reread for: shape anisotropy of Gd3+; three crystals at 31.2, 74.3 and 208.2 mΩ cm (2 K, 0 T); about 6 mΩ cm at 300 K (Fig. 4a); DFT gap about 0.5 eV; assumed 0.245 eV shift from P vacancies; TN 7-7.5 K; polarization fields about 15.5 and 14.7 T (Fig. 3c); anisotropy energy 30 and 2 μeV per Gd; quantum oscillations above about 17 T. All agree.

Record lookup (`verify_citations.py`) on C-001 to C-017: all 17 match. C-017 carries an addendum notice (doi:10.1038/s41597-019-0009-6), which does not affect its use.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, I-2 | 25 and 20 meV | 24.7, 19.9 meV | ln(14.4/0.12)/(1/50-1/300)=287 K; ln(0.52/0.011)/0.01667=231 K | yes |
| B-02 | x = 0.25 over x = 0.35 by 1.3-28 | 1.28-27.7 | 6400/5000; 14.4/0.52 | yes |
| B-04 | 93, 830, 7×10^4, 5×10^5 | 93, 833, 6.7×10^4, 4.5×10^5 | 0.28/0.003; 1.0/0.0012; 8000/0.12; 5000/0.011 | yes, to reading accuracy |
| C-03, I-3 | about 4×10^5; 400-fold | 4.2×10^5; 400 | 7500/0.018; 1/0.0025 | yes |
| C-04 | about 7 times | 7.2 | 0.018/0.0025 | yes |
| E-02, I-4, methods | 4πχv 0.085, 0.12, 0.13 | 0.093, 0.121, 0.140 | 4π×M(7 T)/70000×density (6.10, 6.22, 6.25 g/cm^3 from Table 1, Z = 8) | corrected |
| E-01, E-02 | 1.08, 1.16, 1.13 | 1.075, 1.16, 1.125 | radii at 90° over 0° on enlarged Fig. 3d | yes |
| E-10 | 4πMs about 13 kG | 13.2 kG | 4π×168.5 emu/g×6.22 | yes |
| E-03, E-05 | "several times" near 3 T; 1.5-2 near 10 T | about 2.5; about 1.4 | pixel offsets on the log axis of enlarged Fig. 5a | corrected |
| D-05 (random) | 3.4, 5.3, 4.5, 5.3 μB | 3.4, 5.3, 4.5, 5.3 | M×molar mass/5585 | yes |
| A-05 (random) | 2.28, 2.34, 3.04; 2.28, 2.70; 2.27, 2.72 Å | same | Table 1 positions with Pnma and Imma operations | yes |
| E-07 (random) | 0.22 | 0.215 | (0.67-0.54)/0.605 | yes |
| C-06 (random) | about 99% or more | 99.6, 99.0, 99.6% | 1-ρ(9 T)/ρ(0) from Fig. 2a-c | yes |

## 3. Quotations

All 45 claim texts were compared with the paper by `build_claims.py`: 38 exact, 5 as words only (A-03, C-08, D-03, D-04, F-05) and 2 not found (C-01, D-02). The misses come from line-break hyphens, a page number inside the passage and symbols. A-03, the only one of these rated Major, was checked by hand and agrees, as do C-01 and D-02. Quoted phrases in the synthesis agree with the paper.

## 4. Consistency

No claim differed between its block and the synthesis table before the corrections. `claims.json` was then built from the registry and the corrected blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | Worded "likely"; further characterization is called for (p. 17) | yes: no narrower form of the explanation is favoured over carrier density or disorder, and the Abstract and Conclusion still advance it | none (Critical) | — |
| A-03 | Repeat measurements are stated (pp. 5-6) | yes: none is shown | none | — |
| A-04 | A Pnma-type refinement failed with a very high R (p. 6) | yes: no number or statistics | none | — |
| B-02 | The ratio ρ(2 K)/ρ(300 K) rises steadily with x | yes: noted; absolute ρ is not ordered | none | — |
| B-03 | The sentence names only GdPS and x = 0.35, and both values are right | no | verdict lowered to Partially Supported; severity Major to Minor | p. 8 (the sentence itself) and Fig. 2d: both endpoints hold. The insulating trend rests on the low-temperature data in the following sentences, judged under B-02 |
| B-05 | The text says "implies" and "likely" | yes | none | — |
| C-03 | Suppression can mean a shift to higher field; 9 T comparison shows it | no | answered with evidence; confidence High to Medium | — (p. 16 claims that exchange splitting cannot close the gap enough, which Fig. 5c does not show) |
| C-07 | x = 0.35 has the smallest MR and largest ratio | yes | none | — |
| D-05 | The point is that magnetization does not fall with Se | partly, under D-06 | severity Major to Minor | p. 16 and Fig. 3b: Se-richer crystals are magnetized no less than x = 0.1, so the conclusion on magnetism (D-06) stands with the wording corrected |
| E-02 | x = 0.25 exceeds the ideal-plate bound | partly | answered with evidence: bound recomputed and the excess stated | — |
| E-03 | The curves do overlap in Fig. 4a,b | yes: Fig. 5 | factor corrected | — |
| E-05 | The order 0.25 > 0.35 > 0.1 matches in M and MR | yes | none | — |
| E-10 | The x = 0.25 difference exceeds what shape gives; the wording is "likely" | yes: one crystal, no criterion | severity Major to Minor | Abstract and Conclusion (p. 17): the anisotropy statement rests on magnetization and MR, not on an easy axis, so no conclusion changes with this finding |
| E-11 | Se is heavier, so more SOC is expected | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-03 judged the sentence on a value it does not claim | Partially Supported, Minor | group_B, synthesis, claims | B-03 | Contradicted to Partially Supported |
| 2 | D-05 severity too high: no conclusion changes | Minor | group_D, synthesis, claims | D-05 | severity only |
| 3 | E-10 severity too high | Minor; arrow readings also exceed the bound at x = 0.2, now stated | group_E, synthesis, claims | E-10 | severity only |
| 4 | Demagnetization bounds slightly low; the x = 0.25 excess not stated clearly | 1.09-1.14; x = 0.25 above its bound | group_E, methods, synthesis | E-02, E-11 | no |
| 5 | Orientation factor in Fig. 5a overstated as "several" | about 2.5 and 1.4 | extraction, group_E, synthesis | E-03, E-05 | no |
| 6 | C-03 did not answer the reply that a shift is still suppression | reply answered; confidence Medium | group_C, synthesis, claims | C-03 | no |
| 7 | Unopened sources cited in methods and checklist without saying so | marked "not opened" | methods, checklist | — | no |
| 8 | Reference files [52], [58], [59] gave a placeholder use and location | filled in | ref_52, ref_58, ref_59 | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (Osborn, demagnetizing factors: E-02, checklist P-26, methods Topic 4; the bounds used are the elementary thin-plate limit and no verdict rests on the source alone), C-013 (Bergmann: paper ref. [58], C-08), C-014 (paper ref. [52], F-05), C-015 (paper ref. [59]), C-016 and C-017 (methods benchmarks for uncertainties and data availability). No Critical severity or Contradicted verdict rests on any of them.
