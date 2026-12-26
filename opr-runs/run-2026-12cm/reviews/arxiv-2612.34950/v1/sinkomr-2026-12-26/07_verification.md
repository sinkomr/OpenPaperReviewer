# Verification log

Done in a fresh context: yes (a separate agent with the skill, the review folder and the paper's work folder; not the reasoning of Phases 0-6). Model: Claude Sonnet 5.6 (claude-sonnet-5-6), the same as recorded for the other phases.
Web access: yes

## 1. Sources

All six sources cited as evidence (C-001 to C-006) match their records (`verify_citations.py`: 6 matches; the one first mismatch was a year missing from the reference text of C-004). C-001 and C-004 were reopened from the Phase 4 copies; the abstracts of C-002, C-003, C-005 and C-006 were fetched again from OpenAlex.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Mansfield and Kino 1990 | abstract | error | unsupported | A standard of practice (edge direction, spread, fit disclosure) had been attached to it (checklist P-24, Methods topic 1). Relabelled as the review's own reasoning; A-01 reworded to what the abstract says. Kept for the twofold edge response. |
| C-004 | Keatley et al., arXiv:1707.09412 | full_text | error | other | It was called a review article; it is a research paper whose introduction surveys near-field work. Reworded. The ~200 nm statement holds, and its reference 52 is ref 20 of the paper. |

Valid: C-001, C-003, C-005, C-006 (4 sources). Small wording fixes to what they were said to say are in section 6.

Records named in Phase 1 but not used as evidence have no entry in `citations.json`: the paper's references that were only triaged (including 23, 24, 41 and 42). The two notices reported for refs 30 and 32 were confirmed in Crossref (erratum 10.1038/nnano.2017.165 to 10.1038/nnano.2015.315; correction 10.1063/1.3251780 to 10.1063/1.3062855).

## 2. Numbers

Fits were rerun with the work-folder scripts (`fit.py`, `sens.py`, `ac.py`) on the PDF's vector data and embedded images; Figs. 2, 3, 4, S3, S5, S8 and S9 were also looked at.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, I-1 | 408, 205 nm | 408 ± 12, 205 ± 9 nm | erf fit to Fig. 4c markers | yes |
| C-01 | about 530 nm, centre fit | 529 nm | same, within ±0.25 µm | yes |
| C-01, C-02, I-1 | 243 nm centre; 225-286 nm within 37 µm | 243; 254, 286, 266, 225, 243, 246 | Fig. S5b markers | yes |
| C-01 | 390/243 = 1.6 | 1.60 | ratio | yes |
| B-01, B-06 | 188, 177; 314, 339 nm | same | erf fits, Figs. 2c, S4c | yes |
| B-03 | 347-380, 410, 505 nm | 347-380, 410, 505 | fit windows; drawn curve | yes |
| B-04 | 346, 167; 289, 139 nm | 346.3, 167.3; 288.6, 139.4 | 0.57·M²·405/NA, then /2.07 | yes |
| B-05 | 391 nm at +1.5 µm; optimum 358-360 | 391, 358, 360 | Fig. 2d curve and points | yes |
| F-02 | 178, 159 nm at NA 1.3 | 177.6, 158.9 | 0.57 or 0.51 ·405/1.3 | yes |
| D-05, D-06 | 1.9 ± 0.7; 1.5 standard errors | 1.88 ± 0.74; 1.49 | quadrature of 0.70 and 0.37 | yes |
| C-03 | correlations 0.44, 0.45; ring near 0.9 µm | 0.44, 0.45; 0.85, 0.95 µm | `ac.py` | yes |
| C-05 | 243, 221, 206, 108 nm | 243, 222, 206, 108 | scale length / data pixels (13.6/56, 13.3/60, 12.35/60, 13.4/124) | yes |
| E-01 | dip near 3 nm; peak near 11 nm | about 0.1e-5 at 3 nm against 1.45e-5 at 0; 2.5e-4 at 11 nm | read from Fig. S9 | yes |
| E-01 | S8/S9 1.4-1.5 | 1.47, 1.43 | 3.3/2.25, 0.8/0.56 (10, 20 nm) | yes |
| E-02 | 80, 22, 3% | 79-81, 22, 3% | 5.7-5.8, 1.6, 0.2 over 7.2 | yes |
| C-06 | about 18 times | 17.6 | 1.5 / 0.085 mrad | yes |

The pixel counts behind C-05 and C-03 are from embedded, possibly rescaled, images.

## 3. Quotations

All 36 claim texts were matched against `paper.txt`: 31 exact. The five not found were checked by hand and are verbatim and correctly located: B-06 and C-11 lose a hyphen at a line end ("laser-scanning", "real-time"; both match the PDF's page text once punctuation is ignored), and C-07, C-08 and F-03 run across a page or column break with a figure and caption in between. So line breaks and hyphenation explain all five. The C-10 claim text was extended to include "(∼ 10−6 rad)", the number the block judges. Source quotations match the abstracts or the copies read. The phrase "beyond conventional far-field", quoted in the synthesis and ref 4 file as if continuous text, was replaced by the abstract's words.

## 4. Consistency

`claims.json` was built from the registry and blocks by `build_claims.py`. The synthesis table was updated for the two changes below (C-03 severity, F-02 confidence). No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | Fig. 4 shows 200 nm, the text says magnetic walls can broaden the edge, and Note 7 reports 200-300 nm | yes: one line per case; repeated SIL mean 243 nm | none (Major) | — |
| C-02 | Instrument resolution is properly measured on a reflectivity target, which gives 177-188 nm | yes: the claim and title are about a MOKE microscope; the wall-width explanation is untested. A narrower form stands | none (Major); "every magnetic edge is 200 nm or more" softened to the reported values | — |
| C-03 | Fig. S3a shows the SIL gives a clearly better 50× image at the same galvo step; the matched panel is one illustration | partly | severity lowered, Major to Minor | Note 5 and Fig. S3a (pp. S8-S9) with Sect. II C, p. 3: the SIL also gives finer sampling, and the full-sampling image is clearly better. No abstract or Sect. V conclusion rests on Fig. 3a,b; the resolution conclusions rest on Figs. 2, 4 and S4. Attribution to optics rather than sampling stays unshown, so the verdict is unchanged |
| D-05 | A 1.9-fold narrowing is what a SIL should give, and Note 8 states the limits of the widths | yes: one wall each, 1.5 standard errors; the Discussion's "retains" ignores the Note 8 caveat | none (Major): the sentence in Sect. III must be narrowed or given a test | — |
| F-02 | "Conventional" means without the SIL; nominal NA 1.66 exceeds oil objectives, and 150 nm in McCord is a two-point figure, not an edge width | partly | answered in the block and synthesis; "as well or better" softened; confidence High to Medium; Major kept, as the paper compares only with a dry objective and its magnetic widths are not below the oil figure | — |

Contradicted verdicts (B-05, C-05, E-01) were rechecked against the figures and stand.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-004 called a review article | described as a research paper's introduction | 01, 03 group_F, 04 ref_20 and ref_keatley, 06 | F-01, A-05 | no |
| 2 | Practice standards attributed to C-002; "vector focusing" to C-004 | relabelled as the review's reasoning or optics | 01, 05, 03 group_A | A-01 | no |
| 3 | A-04 block implied the abstract reports imaging with both lens types; ref 20 file said it characterized resolution beyond the limit; ref 4 file broadened McCord's exclusion of oil lenses | reworded to the sources | 03 group_A, 04 ref_20, ref_4 | A-04, F-02 | no |
| 4 | "every magnetic edge measurement is 200 nm or more": the S5b spread (mean 225, SD about 50) implies some profiles below it | "no magnetic width the paper reports is below 200 nm" | 03 group_C, 06 | C-02 | no |
| 5 | C-03 rated Major | Minor; defence and the Fig. 4a,b comparison added; synthesis issue moved from Major to Minor and later issues renumbered | 03 group_C, 06 | C-03 | severity only |
| 6 | F-02: the SIL's higher nominal NA was not addressed; oil immersion said to do "about as well or better" | defence added, wording narrowed, confidence Medium | 03 group_F, 06 | F-02 | confidence only |
| 7 | E-01 strongest reading said 10-30 nm | 5-30 nm (Fig. S9) | 03 group_E | E-01 | no |
| 8 | C-10 claim text lacked the judged number | extended verbatim | 02 | C-10 | no |
| 9 | Phase 1 said refs 41 and 42 "are recorded below"; Methods said the with/without areas differ | "not record-checked by DOI"; "not shown to be the same" | 01, 05 | none | no |
| 10 | Citation verification recorded as partial with every relied-on source confirmed | set to all | run.json, 06 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source for a statement marked here as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-002, C-003, C-005 and C-006 were read as abstracts only, so statements resting on them reach no further than the abstracts.
