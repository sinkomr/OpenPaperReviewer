# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had a result of error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). All six records match (verify_citations.py). C-001 to C-003 quotations were matched against the preprint texts read in Phase 4 (C-001 by hand across a two-column break); C-004 to C-006 against abstracts re-fetched from OpenAlex. The C-002 values used for C-04 (NNN 18.8 meV, NN 75 meV, site spacing 1.33 nm) are in the preprint.

The synthesis also names paper reference [24] (not read), and group B names [29] (not opened). No statement rests on either, so they have no entry, and the verification line is `all` rather than the earlier `partial`. The Cu(111) onset of -0.44 eV in the C-02 block is a recalled value, marked there as not opened; the verdict does not rest on it.

## 2. Numbers

Recomputed with separate code (flat-band projector from diagonalization; recipe with one common constant and with each combination normalized; real-space Gaussian maps; flakes of 7, 19, 37 and 91 hexagons).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | exact weights 1.29 inner, 0.82 outer | 1.29/1.26, 0.82 | diagonal of the projector, mean 1 | yes |
| B-01 | recipe 1.06, 0.97 | 1.06, 0.97 normalized; 1.00 everywhere with one constant | 127 combinations | yes; second reading added |
| D-01 | 6 states survive | 6 | diagonalization without the site | yes |
| D-02, I-1 | NN sites -24 to -27 % | -24 to -27 % | change = -P(i,v)²/P(v,v) | yes |
| D-02, I-1 | "sites" at 1.73 and 2 NN lose 18-32 % | six of the ten sites | same | wording corrected |
| D-02, Methods | recipe under 3 % on every remaining site | normalized: up to +6 % on far sites; one constant: none | same | no; corrected |
| D-02 (added) | - | 19 to 91 hexagons: -25 % at NN, -13 to -15 % at 1.73 NN; over half the lost weight beyond NN | same | - |
| D-02 (added) | - | exact LDOS rises nowhere; recipe rises at vacancy-neighbour bonds, as Fig. 4c | real-space maps | - |
| Fig. 4c against recipe | recipe reproduces it | yes, clearest with one constant (no far-site change) | maps compared by eye | yes |
| D-04 | face-value difference +0.19 | +0.20 (both pairs) | registered lower halves, r = 0.99 and 0.98; colour bars are the same colormap | yes |
| D-04 (added) | - | on one common scale: -0.004 (4.4 nm), 0.000 (3.1 nm) | same | - |
| B-06 | line 2.9 nm, axis 5.2 nm | 63-66 px against a 66 px bar for 3 nm; axis -2.6 to 2.6 | embedded image | yes |
| C-07 | about 3 % at 10 mV, maximum 4.5 % | 3.1 %, 4.7 % at about +55 mV; minimum about -2 % | pixel calibration of Fig. 3j | yes |
| C-03 | Dirac energies, 1/a² scaling 50, 32 meV | -0.17, -0.23, -0.30 V; 50.2, 31.8 | E - 3t; 64 (3.1/a)² | yes |
| C-06 | 1.4 and 2.2 | 1.41, 2.21 | 100/71, 64/29 | yes |
| B-04 | Csite from profiles 32 %, 12 % | 32 %, 12 % | (site - bond)/(site + bond) | yes |

## 3. Quotations

build_claims.py matched all 31 claim texts against the paper text: 30 exact; E-02 matched with numbers and symbols ignored and was checked by hand (the bracketed reference numbers agree).

## 4. Consistency

claims.json was rebuilt from the registry and blocks. No difference between blocks, synthesis table and claims.json after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | The recipe illustrates the pattern, and Figs. 2a and 4c follow from it | partly | answered: neither normalization gives the projector result, and the paper calls it the LDOS | - |
| D-02 | Finite flake effect; Fig. 4c shows confinement | partly | answered with larger flakes | - |
| B-07 | Maps, contrast resonance and vacancy data together point to flat-band states | yes | none; the review says what stands | - |
| C-07, C-09 | Fig. 3j resonance rises about as much as at the other spacings, from a negative baseline | no | answered in the block and synthesis; text narrowed. Verdict kept: Fig. 3g shows no site-localized pattern. C-07 confidence High to Medium | - |
| D-05 | Figs. 4f,i repeat Fig. 4c, including gains that the exact flat band cannot give | no | answered: other states and CO scattering are present and no control separates them | - |
| D-04 | A colour-bar label is wrong; the subtraction is as described | partly | severity lowered, Major to Minor | Figs. 4f,i (p. 9) are near zero away from the defect and the parent maps have equal grey levels; a label or stated offset corrects it and the pattern in 4f,i stands |
| D-06 | The trace is clearer at 4.4 nm, where NNN is nonzero | no | answered; severity lowered, Major to Minor | p. 10, "We note that there exists small but finite trace": a side remark not used in the abstract or the closing paragraph; D-05 and the other conclusions do not depend on it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Recipe vacancy change "under 3 % on every remaining site" | Stated for both normalizations | 05_methods, group_D, 06_synthesis | D-02 | no |
| 2 | Loss of 18-32 % attributed to all sites beyond NN | Six of ten sites at 1.73 and 2 NN | 05_methods, group_D, 06_synthesis | D-02 | no |
| 3 | Only the normalized reading of Eq. 3 considered in the text | Both given | 05_methods, group_B, group_D, 06_synthesis | B-01, D-02 | no |
| 4 | D-04 rated Major | Minor; moved to Section 4 with its figure | group_D, 06_synthesis, claims.json | D-04 | severity only |
| 5 | D-06 rated Major | Minor | group_D, 06_synthesis, claims.json | D-06 | severity only |
| 6 | Fig. 3j resonance rise not acknowledged | Added | group_C, 06_synthesis | C-07, C-09 | confidence of C-07 |
| 7 | Resemblance of 4f,i to 4c not answered | Added | group_D, 06_synthesis | D-05 | no |
| 8 | Verification line `partial` with every listed source confirmed | `all` | 06_synthesis, run.json | - | no |
| 9 | C-004 note did not list the open copies | Added | citations.json | E-02, E-03 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
