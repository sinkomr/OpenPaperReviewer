# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | — | — | — | — | — |

Valid: C-001 to C-011 (11 sources). Record lookup: 9 matched; C-002 and C-004 were flagged only because the reference text gave no year, which was added (2021, 2025). C-001 to C-004 were checked against the downloaded full texts (level lists, the 7.5 meV assignment and its wording "we speculate", 640 K, 4I15/2, Er-Er dispersion). For C-005 to C-011 the record was confirmed and the recorded quotation checked against the statement it supports; the abstracts were not reopened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06, I-2 | p0 = 0.292, 0.209, 0.199; ratios 0.72, 0.68 | 0.2919, 0.2091, 0.1987; 0.716, 0.681 | exp(-E/kT) over the eight doublets | yes |
| B-10 | intensity ratios 0.49, 0.58, 0.65; 0.28, 0.52, 0.65 | same | Fig. 2b re-read: 2350, 2500, 2400; 1150, 1450, 1550; 650, 1300, 1550 | yes |
| B-10 | Fig. 2b "intensity" is an area | 2260 and 1530 against 2400 and 1550 | height (450, 650) × π/2 × width (3.2, 1.5) | added |
| B-09 | widths, Fig. 2c | same | re-read | yes |
| B-13 | slope ratios 0.2, 0.05 (q = 0.3-0.5); 0.4, 0.5 (0.4-0.5) | same | the paper's range is q > 0.3, so 0.4 and 0.5 apply | arithmetic yes, range wrong |
| B-14 | 300 K to high-T shift "about 1 meV at all q" | 0.5-1.6 meV | Fig. 2a | corrected |
| E-04, I-3 | longitudinal widths "not smaller" than at 300 K | three of eight are slightly smaller | Fig. 4c re-read | corrected |
| B-16 | Bose factor ratio about 2.0 at 7-9 meV | 2.01, 1.98 | (n+1) at 650 K over 300 K | yes |
| C-01 | momenta 0.20 and 0.145 1/Å | 0.204, 0.145 | recalled lattice constants | yes; wording of the velocity estimate clarified |
| C-05 | 7.2 meV | 7.2 | 12.5 - 5.3 | yes |

Figures 1-5 were viewed again. The fitted values behind the Critical and Major findings (Figs. 2a-c, 4a-c) agree with the extraction within the stated reading errors.

## 3. Quotations

All 48 claim texts were matched against the paper's text: 43 exact, 4 as words only (A-09, B-03, C-03, C-10; page breaks or symbols), 1 not found (A-02, a hyphenated line break; checked by hand, verbatim). Other quotations in the synthesis and blocks were matched mechanically. One was not verbatim ("close resemblance" for "closely resembles", synthesis I-3; corrected). "High CF Peak" is from the legend of Fig. 4a.

## 4. Consistency

`claims.json` was built from the blocks by `build_claims.py`; the synthesis tables were updated with the same values. No difference remained after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-08 (Major) | The sentence only says how fitting was done; the curves are shown | no | Partially Supported/Major to Supported | §II p. 4; Figs. 1, 3: the statement is true as written; missing model details are a caveat |
| B-03 (Major) | The softening at q = 0.4, 0.5 is in the fit with small errors | no | severity Major to Minor | Fig. 2a: only the onset q and end value need correcting |
| B-05 (Major) | The paper says only "suggest" | yes | none | — |
| B-06 (Major) | Suppression is strong relative to low temperature | no | Contradicted to Partially Supported | §III.A p. 5 and §III.C p. 10 name no reference temperature; p0 is about 0.2 |
| B-07 (Major) | The statement concerns the transverse scans, where no 5.5 meV maximum is resolved | partly | Contradicted/Major to Partially Supported/Minor | §III.A p. 5, Fig. 1b, c; longitudinal behaviour in §III.B p. 8; no headline rests on the causal statement |
| B-09 (Major) | Narrowing is large and visible; the sentence is about the transverse line | no | to Supported | Figs. 1a-c, 2c |
| B-10 (Major) | "Intense" means peak height | yes | answered with evidence (area check) | — |
| B-11 (Major) | Population cannot produce a q dependence | partly | Unsupported to Partially Supported | §III.A p. 5, Fig. 2c; attribution to coupling still untested |
| B-12 (Major) | The range claimed is q > 0.3 | partly | summary reworded | — |
| B-13 (Major) | In q > 0.3 the slope ratio is 0.4-0.5 | no | Contradicted to Partially Supported | §III.A p. 6 "In the q > 0.3 region"; Fig. 2a |
| B-14 (Critical) | Narrowing, softening, positive slope | yes | answered | — |
| C-01 (Major) | DFT overestimates the secure TA phonon by the same proportion | no | Unsupported to Partially Supported | Figs. 2a, 4a: the DFT mismatch does not count against the assignment, which remains untested |
| C-04 (Major) | Only "consistent with" is claimed and nothing later uses it | no | severity Major to Minor | §III.B p. 8; not used in §III.C or §IV |
| C-05 (Major) | The level moves with q under coupling | yes | wording of C-002's assignment softened | — |
| C-07 (Major) | Both curves fall toward the zone boundary | yes | alternative added | — |
| C-08 (Critical) | Flat at 300 K but falls about 1.1 meV at high temperature | no | answered with evidence; verdict kept | Fig. 4a shows the dispersion, not its cause |
| D-02 (Critical) | DFT puts phonons at CF energies, and the paper says only "support" | partly | answered; verdict kept | — |
| D-04 (Major) | Hedged "most naturally"; continuity with 300 K | no | severity Major to Minor | §III.B p. 9, Fig. 3a: the assignment stands as worded |
| E-01 (Major) | Both levels change | yes | none | — |
| E-02 (Critical) | Changes appear between 300 and 650 K | no | Unsupported/Critical to Partially Supported/Major | Figs. 2a, 2c, 4a; a narrower statement about spectral changes stands |
| E-03 (Critical) | The peak persists at large q | yes | wording: the premise is relative to 300 K | — |
| E-04 (Critical) | Shift and transverse narrowing are real | no | Contradicted/Critical to Partially Supported/Major | Figs. 2a, 2c, 4a; intensity enhancement stays contradicted under B-10 |
| E-05 (Critical) | The shift is seen on both lines | no | Contradicted/Critical to Partially Supported/Major | Fig. 4a |
| E-06 (Critical) | Several changes together | yes | none | — |
| E-07 (Critical) | Persistence implies weight transfer | yes | Debye-Waller caveat added under B-10 | — |

E-04 mixes parts that hold and one that does not. It was not split in the registry, because the failing part (intensity enhancement) is already judged on its own as B-10.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Findings the paper answers, or overstated | the changes of section 5 | scrutiny A-E, synthesis, claims.json | as listed | yes |
| 2 | B-13 computed slopes outside the paper's range | range q > 0.3 used | group_B, synthesis | B-12, B-13 | yes |
| 3 | Longitudinal widths described as never smaller | "not consistently smaller" | group_C, group_E, synthesis | C-08, E-04, E-05 | no (part of rows above) |
| 4 | Shift size in B-14 | 0.5-1.6 meV | group_B | B-14 | no |
| 5 | Exchange dispersion offered without its size | 0.25 meV at low temperature [C-003] added | group_B, group_C, citations | B-05, B-14, C-07 | no |
| 6 | 7.5 meV assignment stated more firmly than the source | "tentatively" | group_C, synthesis | C-05 | no |
| 7 | Inexact quotation in I-3 | replaced | synthesis | C-07 | no |
| 8 | Year missing from two references | added | citations, synthesis | — | no |
| 9 | Methods note implied no verdict ever changed; thermal wording | updated | 05_methods | B-06 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-005 to C-011 were read as abstracts only.
