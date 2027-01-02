# Verification log

Done in a fresh context: yes (separate agent with the phase files, not the reasoning)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Andersson et al. 1968 (ref. [12]) | metadata | could not open | none | kept as unverified; E-05 and E-06 take the LEED result as the paper reports it |
| C-010 | Feenstra, Dong et al. 2006 | abstract | error | misattributed | author order fixed (the review had Dong first) |
| C-014 | El Azab et al. 1975 (record of ref. [15]) | metadata | could not open | none | entry added; used only for the author name; unverified |

Valid: C-001, C-002, C-004 to C-009, C-011 to C-013 (11 sources). C-013 (ref. [5]) was cited in the G-01 block without an entry and was added. The record lookup (`verify_citations.py`) matched all 14 entries. Abstracts were re-read through OpenAlex or the arXiv API; the arXiv copies of C-004, C-005, C-009 and C-013 were searched.

## 2. Numbers

| Where | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-3 | 3.50 / 3.19 Å; regular 3.50 Å | 3.496 / 3.187; 3.498 | atoms at radius 1.17 Å, azimuth φ0±120°n, height z0+nc/3; neighbour at 4.20 Å in each of six directions; rotated column φ0 = 60°, z0 = ±c/6 by chirality | yes |
| D-02 | max over z of the shorter contact 3.19 Å | 3.19 | z scanned over 0 to c, both chiralities | yes |
| D-02, I-3 | "a twist or row shift might relieve it" | partly | column rotations within ±5°, ±10°, ±20°: at most 3.20, 3.22, 3.30 Å; unrestricted rotation of both: 3.44 Å (one pair only, coarse grid) | narrowed |
| C-04, I-1 | 5×2 is 7.8% below 20.8 | 7.8% (20.8/19.3 − 1) | | yes |
| C-04, I-1 | 19.9, 19.0 Å | 19.95, 19.02 | 20.8×8.92/9.3; 20.9×8.92/9.8 | yes |
| C-04 | within 3% and 1.5% | 3.4%, 1.5% | 19.95/19.3; 19.3/19.02 | first corrected |
| C-04 | 6×2 14–18% off | 14%, 18% | 1 − 19.95/23.2; 1 − 19.02/23.2 | yes |
| A-03, I-1 | 4.9 Å as a further 10% reading | same measurement as 9.8 Å | Fig. 7c: 4.9 is the second-order line of 9.8 | corrected (double count) |
| D-04 | 13.2°, 15.2°, 15.5° | 13.22, 15.18, 15.49 | arctan(0.987/4.20, /3.637, /3.56) | yes; row spacing 3.64, not 3.63 |
| D-05 | 7.8% | 7.8% | 1 − 3.56/3.86 | yes |
| B-03 | 13.38 Å; 0.6%, 2.2% | same | 3×4.46; 15.5/15.4; 13.1/13.4 | yes |
| E-02 | 12.3–14.6 a; 14.2–16.8 rows | same | 55, 65 Å over 4.46, 3.86 | yes |

## 3. Quotations

All 35 claim texts were matched mechanically against the paper text: 34 exact. E-02 was not found because a page break falls inside the sentence; checked by hand on pp. 8–9. D-03's quotation was replaced (below) and matches.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated for A-03, C-04, C-05 and D-03.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered before? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | Other images read lattice periods within about 2%, so the scanner is calibrated | no | answered in part; confidence High to Medium; severity stays Major because distortion of the stripe images themselves (4–10%) is not excluded | Figs. 3c, 9 (§4.2, §4.4) |
| C-03 | Several identical 1 Å steps, same stripes and corrugation, 2 Å step in the same scan, bias far from the gap | no | answered in the block and I-2; wording weakened ("not yet shown"); Major kept: one bias and no orientation or composition check after sublimation, for a tier-3 claim | Figs. 5c, F.23 (partial answer only) |
| C-04 | Long period reproduces (20.8, 20.9 Å); calibration elsewhere about 2% | no | verdict Unsupported to Partially Supported (the 6×2 half of the claim holds); confidence High to Medium; Major kept | §4.3 with Fig. 4: 6×2 on the bulk lattice (23.2 Å) is excluded by 20.8 Å; for 5×2 no lateral uncertainty is given |
| C-05 | The compressed period (21.4 Å) is within 2.8% of 20.8 Å | partly | confidence High to Medium; an unfair comparison with 5×a60 (not a row distance) removed; Major kept | — |
| D-01 | The paper presents a proposal and says DFT might test it | yes | none; Major kept since the abstract offers the structure as the accommodation of the steps | — |
| D-02 | App. E says a refined model should rotate the columns slightly | partly | answered with the calculation above; Contradicted and Major kept for the model as stated | — |
| D-03 | The six-row period is true of continuous rotation | no | the registry quoted a sentence that is correct for the inclined stack; replaced by the §4.3 sentence that carries the period to the flat surface | — |
| F-03 | The peak is inside the gap of the surrounding surface | no | answered with evidence; narrower statement recorded; Major kept, since the abstract's "in-gap" is read against Te's gap, which the paper compares with | Fig. 12 (partial answer only) |

No severity was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 judged Unsupported although part of it holds; evidence in the paper's favour omitted | Partially Supported; counter-evidence added | group_C, synthesis | C-04, C-05 | yes (C-04) |
| 2 | 4.9 Å counted as separate evidence | removed | group_A, 05_methods, synthesis | A-03 | no |
| 3 | D-03 judged a correct conditional sentence | quotation and title changed to the unsupported sentence | registry, group_D, synthesis | D-03 | no (now applies to the new quotation) |
| 4 | Column reorientation not tested | calculation added | group_D, synthesis | D-02 | no |
| 5 | C-010 first author wrong | fixed | checklist, synthesis, citations | F-02, F-03 | no |
| 6 | [2] described as bulk under pressure only; [5] had no citation entry | corrected; C-013 added | group_G, synthesis, citations | G-01 | no |
| 7 | "Within 3%" (3.4%), 3.63 Å (3.64 Å), 5×a60 comparison | corrected or removed | group_C, synthesis | C-04, C-05 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the wrong author order.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (the LEED 2×1 result behind E-05 and E-06, taken as the paper reports it); C-014 (the spelling of the first author of ref. [15]).
