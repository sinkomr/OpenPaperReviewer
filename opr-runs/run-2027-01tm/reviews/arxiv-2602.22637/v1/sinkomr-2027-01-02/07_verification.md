# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Mansour et al. 2014 | metadata | could not open | none | stays unverified; only A-01's Sb2Te3 constant is affected |

Valid: C-001 to C-009 and C-011 to C-014 (13 sources). Records: 13 DOI or arXiv records match; C-013 is a DataCite record, confirmed through the Zenodo API. Quotations were matched against the copies read in this run; for C-002 the abstract was fetched again from Europe PMC. The quotations of C-002 and C-008 were replaced (corrections 3 and 4). C-011 is later than the reviewed paper and is no longer a basis for A-05.

## 2. Numbers

Recomputed from the deposit [C-013] with new scripts (FFT cosine amplitudes, first-harmonic fits with a polynomial background, three- or seven-point parabolic peak positions).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06: Q1+Q2 component, Δ1 / Δ2 | 0.021 / 0.040 meV | 0.0211 / 0.0395 | FFT of Fig. 2h,i at pixel (26,26) | yes |
| B-06: moiré components | 0.026-0.031 meV | 0.0257-0.0311 | pixels (11,15), (15,11) | yes |
| B-06: other Bragg pairs | 0.006-0.011 meV | 0.0059-0.0115 | pixels (-10,36), (-36,10) | yes |
| C-03: Δ2 peak oscillation, Nb / PtIr / deconvolved | ≤0.008 / 0.024 / 0.004 meV | 0.0086 / 0.023 / 0.0042 | half peak separation, fit at 0.74-0.76 nm | yes |
| C-03: half-separation drift | 5.00 to 5.24 meV | 4.99 to 5.24 | Fig. 3c | yes |
| C-05, C-06: NJ range and harmonic | 0.81-4.05, ±56% | 0.81-4.05, 57% | Fig. 3i | yes |
| D-05: moiré / Bragg amplitudes | 1.2, 1.0% / 10.9, 3.8, 3.6% | same | FFT of Fig. 4e over mean 2.41 | yes |
| D-07: Bi linecut | about 15% at 0.755 nm | 15.5% at 0.756 nm; 4.2% at 0.38 nm | Fig. 4h, maximum of each spectrum, 3.8 nm length | yes |
| D-07: map "at the vectors that project onto that period" | only 1.2% and 1.0% | also 10.9% and 3.8% | projection of each vector on Q1+Q2 gives 0.49-0.51 | no (correction 1) |
| D-07: Fig. 4i contrast | ±68%, ±18% | ±68%, ±19% | (max − min)/2 | yes |
| B-07: refit phases | 1.08π, 1.29π | 1.11π, 1.31π | common period 0.763 nm | yes, within method |
| B-08: 2D phases | 1.37, 1.23, 1.20, 1.15π | same | circular means of Fig. 2o,p | yes |
| C-02: EJ | 7, 17, 24, 45 µeV | 7.4, 16.4, 23.8, 44 | Ambegaokar-Baratoff, unequal gaps; kBT = 26.7 | yes |
| A-03: long period | 4.95 nm | 4.95 | 14 / 2.83 | yes |
| E-05: fit range | 3.9-4.9 nm for other start radii | 3.5-5.3 for starts up to 2 nm | exponential plus constant | no (correction 2) |

## 3. Quotations

All 37 claim texts were matched against the paper's text by `build_claims.py`: 33 exact; B-05, B-08 and C-06 match as words (symbols and page breaks) and were checked by hand; E-01 is interrupted in the extraction by the displayed equation and matches the text on pp. 9-10. Other quotations in the scrutiny blocks and synthesis were matched the same way; the only misses are E-01, the marked ellipsis in A-05 (which splits off the CPDM half of the sentence) and the title of a cited work.

## 4. Consistency

No disagreement was found before the changes. `claims.json` was rebuilt from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 (Major) | The sentence is introductory; the paper claims a demonstration, not priority | no | severity lowered to Minor | Abstract, last sentence; p. 3 ("nearly all moiré superlattices studied to date"). No result depends on the sentence, so all stand after a correction and citation |
| B-06 (Major) | The moiré modulation is at ±Q1, ±Q2, off the Bragg vectors; a lattice signal should appear at all three Bragg pairs | partly | second point answered with evidence (topograph anisotropy); severity lowered to Minor | Fig. 2k,l and p. 5-6: the gap-modulation conclusions rest on the ±Q1, ±Q2 peaks and do not need the 2q assignment |
| C-03 (Major) | The gap modulation rests on the PtIr maps | no | severity lowered to Minor | Fig. 2h-l, p. 5-6: the maps establish it without the Nb data; the cross-dataset link is rated at C-08 |
| C-06 | Bi map shows moiré peaks in 2D | yes | none; evidence on the linecut degeneracy added | — |
| C-08 | Both height profiles were recorded at 10 mV, so they register the two datasets | no | objection to bias dependence withdrawn; severity kept, since tips and areas differ and the NJ period is also a lattice period | — |
| D-05 | The claim is only about periodicity, and moiré peaks are present | no | answered; confidence lowered to Medium; severity kept | — |
| D-07 | ±68% against ±18% is a large difference | partly | text corrected and strengthened; verdict and severity kept (the narrower observation about the two linecuts stands) | — |
| E-02 (Major) | The derivation is in the Supplementary Information | yes, as not obtained | severity lowered to Minor | p. 10 and Fig. S16a: the paper supplies the model there; the gap is in this review's material, and the mechanism claim is rated at E-03 |
| E-03 | Common periodicity across two compositions plus the theory | yes | none | — |
| E-06 | Gap modulation is directly measured at the moiré vectors | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The Bi linecut was said to modulate far more than the map allows. It omitted two Bragg vectors that project onto the same period | Stated that along the cut moiré and lattice periods coincide and the Bi linecut matches mostly lattice contrast; new Major item I-1 | group_C, group_D, 05_methods, 06_synthesis | C-06, D-07, C-08 | no |
| 2 | E-05 fit range was too narrow and implied a one-way trend | 3.5-5.3 nm | group_E | E-05 | no |
| 3 | C-002 quotation did not show the moiré statement A-05 relies on | Quotation replaced with the abstract's moiré sentence | citations.json, ref_70 | A-05 | no |
| 4 | C-008 quotation was not matched as written | Shortened to the matched words | citations.json, ref_59 | C-09 | no |
| 5 | A-05 listed a later preprint (C-011) as a basis against a novelty statement made before it | Removed from basis and used_for | group_A, citations.json | A-05 | no |
| 6 | Statements of absence did not say which material was read | Limited to main text and Extended Data | group_C, 06_synthesis | C-06, E-06 | no |
| 7 | Severity changes from the defence pass; D-05 confidence | Blocks, synthesis and claims.json updated | group_A, B, C, D, E, 06_synthesis | A-05, B-06, C-03, E-02, D-05 | severity only |

Final sweep: after corrections, no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (ref. 42), the Sb2Te3 lattice constant in A-01.
