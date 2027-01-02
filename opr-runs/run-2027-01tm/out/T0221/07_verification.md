# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open. Two entries were added or completed: C-016 and C-017 (methods benchmarks) were opened; C-018 (paper ref. 39, previously "not opened" in F-01) was opened as arXiv:2207.09491v2. The record check reported a year mismatch for C-005, C-008, C-014 and C-018 only (preprint year against journal year). The ref. 51 volume and page were confirmed at Crossref (ACS Nano 19, 31539, doi:10.1021/acsnano.5c08406).

Valid: C-001 to C-018 (18 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-02, I-1 level shift | 46 μeV | 46.3 μeV | 57.88 μeV/T × 0.8 T | yes |
| C-09 | 93 μeV | 92.6 μeV | 2 × 57.88 × 0.8 | yes |
| F-02 thermal width | 90 μeV | 90.5 μeV | 3.5 × 86.17 μeV/K × 0.3 K | yes |
| F-02 with modulation | 115-135 μeV | about 113-132 μeV | quadrature of 90 with 1.7 × 40 or 1.7 × 57 | changed to 110-135 |
| F-02, I-1 Doppler energy | 0.13 meV | 0.132 meV | 6.58e-16 eV s × 1e4 m/s / (2 × 25 nm); vF and r assumed | yes |
| C-03 | 2.3 | 2.27 | 0.315 / 0.139 (Fig. 2c) | yes |
| C-07, I-4 | +43% | +43% | 0.381 / 0.267 (Fig. 3b) | yes |
| C-07 | a third of the Te rise | 0.33 | 0.114 / 0.34 | yes |
| E-04, E-05 | U peaks 1.18, 1.04, gone; Te zero 0.10, 0.02, 0.05 | same | Fig. 5d-f read again | yes |
| E-06 | Te zero 0.04, 0.03, 0.03 | same | Supp. Fig. 9d-f read again | yes |
| E-07 | measured zero-bias 0.7-0.8 of background | 0.7-1.0 | Fig. 3a (Te at 0 T is 1.00) | corrected |
| B-01 | U zero bias about 0.7 of value at ±1 mV | about 0.6 | 0.73 / 1.2 | corrected |
| B-03 | dip depth 0.13 and 0.055 | 0.135 and 0.065 | Supp. Fig. 2 | second value changed to 0.06 |

## 3. Quotations

All 37 claim texts were matched against the paper's text: 33 exactly. A-01, C-05, D-01 and E-07 were checked by hand: they differ only by line-break hyphenation, and D-01 marks an omission with "...". All 18 source quotations were matched against the text of the version read.

## 4. Consistency

claims.json was built from the registry and the blocks; the synthesis table was updated for C-07, E-04 and E-06.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 | Reversible, site-dependent deepening matching the model's site contrast | yes | none: nothing separates surface states from other field effects; the identification itself does not survive in a weaker form | — |
| F-02 | p.7 calls it a hypothesis, then tests it with site-resolved spectra | yes | none: p.8 and the conclusion state it as identified | — |
| F-03 | Same as F-01 | yes | none | — |
| C-06 | The second sample and tip show the same Te response, reversibly | yes | none: the site contrast is not shown on it | — |
| C-07 | U zero-bias conductance and gap size hardly change | no | verdict lowered to Partially Supported; severity stays Major | Fig. 3a and Fig. 2b: holds for those two measures, not for gap depth (Fig. 3b) |
| C-08 | U zero bias is flat while Te drops | no | answered with evidence | — |
| D-04 | Te gaps deepen beside the vortex at both polarities | yes | none | — |
| D-06 | The field can still reshape states off the kx = 0 line; defects break the mirror | partly | answered with evidence (wording made explicit) | — |
| D-08 | p.10 leaves the asymmetry beyond scope; refs. 49 and 51 do report one-sided gaps | yes | none: they do not attribute them to a Zeeman response | — |
| E-04 | "U-derived band" means the momentum-resolved bands, which do not change | partly | verdict lowered to Partially Supported; severity stays Major | p.10, Fig. 5a-c: the bands are unchanged; the integrated U spectrum is not |
| E-05 | The model gaps Te branches under B along a | yes | none | — |
| E-06 | Supp. Fig. 9c gaps Γ, Y and X much as Fig. 5c does, and low-energy Te weight falls | no | verdict lowered to Partially Supported; severity stays Major | Supp. Fig. 9c,f: a partial effect is shown; robustness of full gapping is not |
| E-07 | Site contrast agrees | yes | none | — |
| F-05 | Direction data could constrain pairing | yes | none: no constraint is stated | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-06 Contradicted although Supp. Fig. 9 shows openings at Γ, Y and X and some loss of low-energy Te weight | Rewritten | group_E, synthesis | E-06 | Contradicted to Partially Supported |
| 2 | E-04 Contradicted although the momentum-resolved U bands are unchanged | Rewritten | group_E, synthesis | E-04 | Contradicted to Partially Supported (High to Medium) |
| 3 | C-07 did not mention the flat U zero-bias conductance | Rewritten; note added to C-08 | group_C, synthesis | C-07, C-08 | Contradicted to Partially Supported (High to Medium) |
| 4 | Symmetry derivation redone: conclusions hold; "cannot gap B3u states" under a field along a holds at Γ, not along the whole line; operator symbol clashed with the Γ point | Derivation and wording made precise | group_D, group_E, synthesis, 05_methods | D-04, D-06, E-06 | no |
| 5 | Ref. 39 relied on but not opened | Opened, added as C-018, ref_39.md added | group_F, synthesis | F-01 | no |
| 6 | "Finer resolution" attributed to C-015 | Marked as the reviewer's judgement | 05_methods | — | no |
| 7 | Small numbers (section 2) | Corrected | groups B, E, F; 05_methods; synthesis | B-01, B-03, E-07, F-02 | no |
| 8 | Ref. 50 and 51 files listed D-02, for which the paper does not cite them | Claim id removed; ref. 51 record updated | 04_references | — | no |
| 9 | C-016, C-017 not filled; citation verification "partial" | Filled; now "all" | citations.json, synthesis, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Research papers were read as arXiv versions. Checklist items P-24, P-25 and P-28 also use the reviewer's own judgement, not an opened source. The symmetry argument was re-derived independently in this phase but not computed numerically or checked by a person.
