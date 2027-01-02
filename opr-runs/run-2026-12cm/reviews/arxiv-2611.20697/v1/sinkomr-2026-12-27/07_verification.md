# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had a result of error or could not open. One record was incomplete: C-003 lacked authors and venue (added; status corrected).

Valid: C-001 to C-008 (8 sources).

Record lookup (`verify_citations.py`): after the repair, 5 match and 3 differ only in year (C-001, C-005, C-007), because the arXiv record carries the preprint year. Published records were confirmed by DOI through Crossref (C-001, C-002, C-003, C-005, C-006) or OpenAlex (C-007). Published full texts were not opened.

Quotations were compared with the copies Phase 4 read: six matched mechanically; C-003 (two-column layout) and C-004 (line-broken abstract) were matched by hand.

Ref. [25] (C-006): the preprint's Fig. 1 was viewed again. E-02's description (dark rims in intensity images divided by the first frame, plain discs in MFM, 625 nm, Zn-doped crystal, no interface Kerr angle stated) agrees with it. The microscope is a near-crossed polarizing one, which is now said.

Core checklist cards: the phase files name card ids only and cite none of the cards' benchmark sources, so none was added. The benchmarks of the ad hoc items (C-001, C-004, C-006) have entries. Record checks of background references in Phase 1 are not sources the review relies on.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-1 | area fraction 0.002, 0.02, 0.21 | 0.0021, 0.0212, 0.212 | 4w/(πD), D = 6 µm; w = 0.01, 0.1, 1 µm | yes |
| E-01, I-1 | about 8 rad, 0.8 rad, 80 mrad | 8.0 rad, 0.80 rad, 80 mrad | 17 mrad / fraction | yes; a Gaussian spot of the same 1/e² diameter lowers these by about 1.25, which changes no conclusion |
| B-01 | slope change about 1 mrad/T, three times 0.33 | 1.06; 3.2 | 17/16; 1.06/0.33 | yes |
| B-03, C-02 | M grows about fourfold | 3.9 | 4.7/1.2 | yes |
| C-05 | up to about twofold | 2.2 | 10/4.5 | yes |
| D-05 | 27 mrad peak to peak | 27 | 17 - (-10) | yes |
| A-05 | 3500 cm⁻¹ = 0.43 eV; 1550 nm = 0.8 eV | 0.434; 0.800 | hc/λ | yes |

Values read from figures. C-05: Figs. 1d, 4 and S7 viewed again; the up-sweep values hold within the stated ±1 T; the down-sweep agreement at 25-35 K was missing from the block and is added. D-08: Fig. S6 viewed again; second shot starts near +1 mrad, first shot ends near -1 mrad; the FRM level is about -1 mrad just above the transition, not everywhere above 40 T (wording fixed).

## 3. Quotations

All 35 claim texts were matched against the paper's text: 34 exactly, B-07 with numbers and symbols ignored (checked by hand: verbatim, p. S3). None missing.

## 4. Consistency

`claims.json` was built from the registry and blocks; verdicts, severities and confidences agree with the synthesis table after the changes below. The synthesis and `run.json` gave citation verification as partial although every entry was confirmed; both now say all.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | The interfaces are offered as a proposal (pp. 2, 4), the microscopic structure is called open, and Fig. 5 draws several interfaces, which relaxes the one-wall estimate. | partly | answered with evidence; Critical kept: the abstract says "We infer", and dropping the interfaces leaves no narrower form of this claim | — |
| F-01 (Critical) | A large response that does not follow M appears at the transition and is absent without it. | the block's own strongest reading granted this | verdict lowered to Partially Supported; severity Critical to Major | Fig. 2c,d, p. 3 and Fig. S5: the narrower statement stands, so the headline rule gives Major |
| E-02 (Major) | The text says only that the images "suggest"; the rims differ from both domains. | partly | answered with evidence; kept: the contrast is not a measured nonreciprocal rotation and is the only outside support for E-01 | — |
| C-03 (Major) | p. 3 defines the unconventional response as non-scaling, which C-02 establishes. | no | answered with evidence; kept: the comparison is with bulk M from other pulses and volume | — |
| C-05 (Major) | The paper itself says the two sets of fields "do not coincide exactly" and claims only the overall temperature dependence. | no | severity Major to Minor | p. 4, sentence following the claim, with reasons offered; Figs. 1d, 4: both fall on warming, and no conclusion uses more than that |
| C-07 (Major) | Spikes outside the bulk range and the 22-T control show something beyond bulk phases; the structure is called open. | yes | none | — |
| D-03 (Major) | The abstract says only "suggesting". | yes | none; headline claim with a narrower form standing | — |
| D-08 (Contradicted, Minor) | FRM regions may have either orientation, and the paper argues boundary regions respond non-additively (p. 4), so the sign does not exclude coexisting AFM and FRM regions. | no | verdict lowered to Unsupported | p. 4 and Fig. 5: non-bulk response at boundaries; the data rule out only a linear mix with the first shot's FRM state |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-08 judged Contradicted on an assumption of linear, same-orientation mixing | Unsupported; reasoning and summary rewritten | group_D, synthesis | D-08 | yes |
| 2 | F-01 rated Critical although a narrower form stands | Partially Supported, Major; I-2 moved to Major | group_F, synthesis | F-01 | yes |
| 3 | C-05 rated Major for a limitation the paper states | Minor; former I-4 moved to section 4, I-5 renumbered I-4; down-sweep agreement added | group_C, synthesis | C-05 | no (severity) |
| 4 | E-01, E-02, C-03 did not answer the paper's own framing | replies added; "single" wall stated in the summary | group_C, group_E, synthesis | E-01, E-02, C-03 | no |
| 5 | Creep law described as holding over its measured range; the preprint extrapolates it to low temperature | reworded | group_D, synthesis | D-03 | no |
| 6 | C-003 record incomplete | authors and venue added | citations.json, synthesis | A-05 | no |
| 7 | Fig. S6 level and zero-level wording imprecise | reworded | group_D, 05_methods | D-08 | no |
| 8 | Citation verification stated as partial | all | synthesis, run.json | none | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All were read as arXiv versions, not published versions.
