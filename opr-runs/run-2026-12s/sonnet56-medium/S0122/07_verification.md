# Verification log

Done in a fresh context: yes
Web access: yes (general reference sites were blocked by the network policy)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | the paper's [41], XPS handbook | none | could not open | — | kept, marked unverified; D-05 Supported also rests on recollection |

Valid: C-001 to C-014 (14 sources). C-015 was added in this phase. Records of the 13 with a DOI or arXiv id were looked up again with `verify_citations.py`: 12 match. C-009 is flagged on the first author only (record "Sky Zhou"; the arXiv full text prints "Jianqiang Sky Zhou", so "J. S. Zhou" is the same person). C-010 is a software package; its values were printed again in this phase. The quotations of C-002 to C-004, C-006, C-008 and C-012 to C-014 were found again in the OpenAlex abstracts; those of C-001, C-005, C-007, C-009 and C-011 in the downloaded full texts. Full titles were restored for C-003, C-004 and C-008, and the C-011 quotation now contains the 3.5 kT value it is cited for.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-06, I-4 | spot spacing 0.090 1/A | 0.0899 | own spot detection on Fig. 3a: lattice fitted to 130 of 165 maxima, spacing 47.0-47.4 px; bar 105 px = 0.2 1/A | yes |
| A-06, I-4 | 0.306 1/A; 3.4 times finer | 0.3058; 3.40 | 2/(sqrt(3) x 3.777); 0.3058/0.0899 | yes |
| A-06 | bright spots sit near 0.31-0.32 1/A | also near 0.155 1/A | with the centre midway between an opposite bright pair: radii sqrt(3), sqrt(12), sqrt(13) lattice steps | no: wording corrected |
| D-01 | Auger offset 234 eV; source difference 233 eV | 234, 234, 236; 232.7 | 1005-771, 995-761, 981-745 (re-read from Fig. 6); 1486.5-1253.8 | yes |
| E-04, E-06 | zero-bias conductance 0.92 (8.22 meV) | 0.920 | 1 - tanh(8.22/(4 x 25.68)) | yes |
| E-04, I-1 | 0.84 (16 meV) | 0.845 | 1 - tanh(16/102.7) | no: now 0.85 |
| E-04 | 3.5 kT = 90 meV | 89.9 | 3.5 x 25.68 | yes |
| A-01 | 0.027 atm | 0.027 | 5 Torr x 1223/295 = 20.7 Torr | yes |
| A-02 | Te:Ti = 1.47 | 1.471 | (0.2071/127.60)/(0.0528/47.867) | yes |
| A-05 | c = 6.28, 6.39, 6.42, 6.45; extrapolated 6.49 A | 6.281, 6.396, 6.424, 6.452; 6.49 | n x 1.5418/(2 sin theta); linear fit against cos^2/sin | yes |
| B-03 | d = 0.650, 0.325, 0.327, 0.292 nm | same | hexagonal d-spacing, a = 3.777, c = 6.495 A | yes |

## 3. Quotations

All 52 claim texts were matched with the paper text by `build_claims.py`: 50 exact. E-04 and E-07 were checked by hand; both differ only by a hyphen lost at a line break ("metalto-semiconductor", "airexposed") and are verbatim.

## 4. Consistency

After the corrections, `claims.json` was rebuilt from the registry and blocks, and all 52 rows of Appendix A were compared with it: no differences. Before the corrections no difference was found by inspection of the rows that changed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | The text hedges: "monoclinic-like"; [34] and [35] show TiTe2 can turn monoclinic | yes | none: no monoclinic content survives without indexing, and the abstract states a monoclinic phase | — |
| E-04 | The exposed I-V plainly shows a suppressed region, whatever its size | yes | none: it cannot be a density-of-states gap at 298 K | — |
| F-01 | The Te-poor charge and the fine spot spacing suggest a non-stoichiometric phase | partly | none: neither locates a phase at the surface or gives its composition | — |
| A-01 | Te vapour can raise the pressure above 1 atm at 1000 C | yes, in the A-01 block | none: no estimate is given and no transport agent named | — |
| A-05, A-07 | The lattice values are quoted from the literature and XRD agrees | yes | none | — |
| A-06 | The fine spacing is a superstructure of TiTe2 | yes | wording corrected; no TiTe2 subcell is identified | — |
| B-03 | Fringes could be another plane family of TiTe2 | yes | severity lowered to Minor | Sec. IV.ii, p. 4: the polycrystalline result rests on SAED (Fig. 3c), not on naming the fringes; correcting "inter-layer" leaves every conclusion standing |
| B-07 | The sentence is an attribution, and ethanol was used | yes | none | — |
| B-09 | Satellites are visible beside several spots | partly | block now says so; verdict kept, as splitting is not a superlattice | — |
| C-02 | Oxygen does appear and Ti and Te do fall | yes | severity lowered to Minor | Sec. IV.iii, p. 4: the oxide inference is a separate sentence (C-04); naming the carbon and Si peaks leaves the observation standing |
| D-01 | The before/after conclusions rest on core levels, whose positions do not depend on the source | no | severity lowered to Minor; effect on D-06 stated | Sec. IV.iv, p. 6; Fig. 8a,c: the Ti 2p change from minor to dominant oxide is much larger than a source-dependent change in probing depth |
| E-01 | Sec. III says the process was repeated several times | yes | none: no images or statistics | — |
| E-02 | XPS independently shows an oxide layer | partly | verdict now Partially Supported, severity lowered from Critical to Major, confidence Medium | Sec. IV.iv, p. 6; Fig. 8c: the oxidised layer is shown, so the adlayer conclusion survives in that form, though not from STM |
| E-05 | A linear I-V does not exclude n-type, nor a gap p-type | — | verdict changed from Contradicted to Unsupported: the data give no carrier type either way | Fig. 9 |
| E-06 | 8.22 meV is the onset on one side | yes, in part | none: an 8 or 16 meV gap would barely change an I-V at 298 K | — |
| E-07, E-08 | Repetition is stated in Sec. III | yes | none: the third-state spectra are not shown | — |
| E-09, E-11 | These are offered as explanations | yes | none | — |
| F-06 | The Introduction cites [22-24] for air inertness | no | answered with evidence in the block: none tests bulk TiTe2 | — |
| F-07 | Fig. 8 shows oxidation | yes | none: already Partially Supported | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Critical rating for the adlayer, although XPS supports an oxide layer | Narrower form stated; Major | group_E, synthesis, claims.json | E-02 | yes |
| 2 | "Contradicted" for a doping type the data merely do not show | Unsupported | group_E, synthesis, claims.json | E-05 | yes |
| 3 | Severity too high on the rubric's tests | Minor | groups B, C, D, synthesis, claims.json | B-03, C-02, D-01 | no |
| 4 | Confidence High on an abstract-only source; Medium on recollection | B-11 Medium; D-09 Low | groups B, D, synthesis, claims.json | B-11, D-09 | no |
| 5 | SAED wording implied a TiTe2 subcell | Removed; other radii reported | group_A, synthesis | A-06 | no |
| 6 | 0.84 for 16 meV | 0.85 | group_E, synthesis | E-04 | no |
| 7 | Omitted satellites in Fig. 3b and the [22-24] citation for air inertness | Added | groups B, F, synthesis | B-09, F-06 | no |
| 8 | D-06 did not note that the two states may use different sources | Caveat added | group_D | D-06 | no |
| 9 | [41] was relied on in D-05 but missing from the citations table | Added as C-015, unverified | citations, synthesis, group_D, claims.json | D-05 | no |
| 10 | Synthesis main problems reordered for the new severities | Two Critical, five Major topics | synthesis | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015 (the paper's [41]), on which the TiO2 assignment in D-05 leans; C-001 to C-014 are confirmed. Some statements also rest on recollection with no source opened: the TiO2 and TeO2 formation energies (D-09, rated Supported with Low confidence), the typical TiO2 2p binding energy (D-05 block) and the Te boiling point (A-01 block). General reference sites were blocked. The abstracts of [31] and [32] give no lattice values; no verdict rests on them.
