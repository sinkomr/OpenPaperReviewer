# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | | | | |

Valid: C-001 to C-010, C-012 to C-020 (19 sources). Record lookup: 19 matches (one lookup failed on the first pass and matched on the rerun). Supporting quotations were found in the downloaded arXiv texts (and, for C-019, the saved page); those of C-012 to C-017 in the OpenAlex abstracts. The statements the Major findings attach to C-001, C-002, C-004, C-009, C-010 and C-003 were re-read in the source texts.

## 2. Numbers

Spectra re-extracted independently from the vector paths of p. 3, calibrated on the axis ticks.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, I-1: zero-bias floor | 4.6% | 4.59% | V(0)/V(−1 mV), Fig. 2(d) | yes |
| B-01: flatness to ±0.05 mV | within 0.5% of normal value | 0.44% | max − min over ±0.05 mV | yes |
| B-01: ±0.1, ±0.15 mV | 7%, 22–24% | 7.1–7.3%, 22.3–23.8% | same | yes |
| B-01: line cut | 4.8–6.3%; 4.2% at vacancies | 4.84–6.25%; 4.16%, 4.21% | Fig. 2(f), 20 nS offsets removed | yes |
| B-02: thermal factor | about 2×10⁻⁹ | 2.5×10⁻⁹ | exp(−290/14.65) | yes |
| B-02: Dynes width | Γ ≈ 13 µeV | 13 µeV | 0.045 × 290 µeV | yes |
| D-01 (Fig. 2e) | 17.2%; peaks ±0.29 mV | 17.16%; −0.290, +0.290 mV | as above | yes |
| D-02 | 0.571, 0.580 mV | 0.571, 0.580 mV | peak separation | yes |
| A-04 | 23 and 250 vacancies | 23, 247 | 45²/(0.866×0.55²) = 7730 cells × 0.3%, 3.2% | yes |
| Methods Topic 1 | 20 µeV ≈ 3.5 kT at 66 mK | 66 mK | 20/(3.5×0.08617) | yes |
| C-02: shoulder | 0.08, 0.57% at vacancies; 1.1–4.4% between | 0.08, 0.58%; 1.1–4.4% with a 30 µeV window | stated procedure; with 15 µeV or 5 µeV windows several points move (some below zero) | yes, depends on smoothing |
| E-03 (former I-3) | q offset scale 0.017 nm⁻¹ | 0.0167 nm⁻¹ | 1/60 nm | yes |

## 3. Quotations

All 31 claim texts were matched against the paper's plain text: 24 exact, 5 as words only (A-04, B-03, E-04, E-05, E-07), 2 not found (A-03, C-03). The last two were checked by eye and differ only by line-break hyphenation. Extraction spacing was removed from A-04, B-03 and E-05. D-03 was located at "p. 2, 5"; the quoted sentence is on p. 5 only (corrected). Citation quotations: see section 1.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | p. 5 already says the origin of the 4.5% cannot be determined | yes: "demonstrating a fully open gap" (p. 2) ignores that limit | none | — |
| B-03 | The wording is "support", and no V-shaped rise is seen; bulk probes agree | partly: the states probed and weakly coupled sheets are not addressed in the abstract or Discussion | none | — |
| B-04 | The title says "Evidence for" and itself names the in-gap weight | yes: "full" and "intrinsic" still rest on a floor the paper says it cannot explain (p. 5) | none | — |
| A-03 | Two and three samples and multiple regions are stated; representative spectra are usual | yes: no counts of regions or spectra and no spectra beyond one per batch; V shape stated for one lower-RRR sample | answered with evidence (p. 5 added to the block and I-2) | — |
| D-03 | "Need not imply" is a modest caution, and the high-RRR data show no V shape | yes: batches are confounded and others' crystals were not examined; the clean sample keeps a floor | none | — |
| E-03 | The target is charge order at fixed wave vectors; the injection test is stated, and limits of the null are listed | no | verdict Partially Supported → Supported; severity Major → none | p. 3 (descendant bidirectional 4×4 order at Qα = Gα/4); End Matter (sinusoids of known amplitude, ratio to the 2×2 amplitude from the same fit); p. 4–5 (weaker contrast and other biases not excluded). The thresholds hold as stated for coherent order, which is the order searched for; short-range order stays as a caveat in Section 4 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-03 rated Major for a gap that leaves the stated thresholds standing | Re-judged; I-3 moved to a minor point; headline table and Appendix A updated; block notes that injections used random wave vectors | group_E, 05, 06, claims.json | E-03 | yes: Supported |
| 2 | Synthesis said injections were fitted at calculated wave vectors (they were injected at 20 random ones) | Removed with I-3 | 06, 05 | E-03 | no |
| 3 | Shoulder numbers said to be reproduced without saying they depend on smoothing | Window stated | group_C, 05, 06 | C-02 | no |
| 4 | "4.5% is the low end" although vacancy spectra give 4.2% | "near the low end", 4.2% added | 06 | B-01 | no |
| 5 | Summary said the paper cites the earlier U-shape work "not on this point"; it cites Xu et al. on low-energy quasiparticles | Narrowed to the two most direct reports | 06 | B-02, B-04 | no |
| 6 | Calibration of electron temperature in C-001 described as from a reference fit; its method is in a supplement not opened | Reworded | group_A, 01 | A-02 | no |
| 7 | D-03 location; spacing in three claim texts; "46 records looked up" wording | Fixed | 02, group_B, group_D, 06 | A-04, B-03, D-03, E-05 | no |
| 8 | Lower-RRR V shape replication not noted | Added from p. 5 | group_A, 06 | A-03 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none of the sources the review relies on. References [28], [42]–[44] and the background references were not relied on for a verdict and were not opened. Fig. 4 amplitudes and the raster Fourier observation in E-02 were not re-derived beyond a visual check of Fig. 4(d).
