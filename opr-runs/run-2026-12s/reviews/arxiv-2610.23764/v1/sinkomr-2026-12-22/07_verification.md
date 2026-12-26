# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found to be nonexistent, misattributed or unreachable. The record check (`verify_citations.py`) matched all 16 identifiers. It could not match some titles carrying markup (C-003, C-008, C-010 to C-013), which were compared by hand.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Kozioł-Rachwał et al. | full_text | error (in one statement of C-05 only; table status now corrected) | unsupported | the source was attached to a remark about conducting Fe3O4 in reactively sputtered films, which it does not report (its films are not sputtered, and the spinel residue may be maghemite). Statement rewritten; C-05 verdict unchanged |

Valid: C-001, C-002, C-004 to C-016 (15 sources); C-003 for its other uses. Quotations from C-001, C-003, C-004, C-005, C-006, C-012, C-013 and C-014 were matched mechanically against the downloaded full texts; those from C-002, C-007 to C-009 and C-015 against abstracts fetched from OpenAlex. The recorded quotations for C-010, C-011 and C-016 were verbatim but said little about the point they were cited for (the C-011 one was a sentence fragment); each was replaced with a sentence from the same abstract.

Paper references [38], [44] and [45] appear only in Appendix C as record-checked references on which nothing rests; they are not sources of the review and have no table entry.

## 2. Numbers

Ks values were digitized again from the Fig. 5 raster embedded in the PDF, independently of the earlier digitization.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, 100 nm slopes | -8.4e-10 / -2.7e-10 V/K | -8.5e-10 / -2.7e-10 | least squares, 1.6–80 K and 100–280 K | yes |
| D-02, D-03, D-06 slopes (1e-9 V/K) | -1.77/-0.27, -1.27/-0.33, -0.84/-0.27 | -1.76/-0.27, -1.24/-0.33, -0.85/-0.27 | same method | yes |
| D-02, step at 40–60 K | "about 25% below" the measured points | 19–21% below | (0.283-0.225)/0.283; (0.272-0.221)/0.272 | no, corrected to about 20% |
| D-02, I-4, drop from 40 to 60 K | about a quarter | 25%, 23% | 0.283→0.212; 0.272→0.210 µV | yes |
| D-02, 100 nm break range | residual 3.4–4.1e-4, 1.8e-3 for one line | 3.6–4.2e-4 (50–130 K), 1.8e-3 | two-line and one-line fits | yes |
| C-07, ratios to reference | 0.75, 0.67 at 260 K; 50–77% | 0.74, 0.67; 50–77% | Ks ratios point by point | yes |
| C-07, 280 K amplitudes | 0.153, 0.145, 0.154 µV | 0.153, 0.145, 0.155 | digitized | yes |
| C-07, "measured ratio 0.70" | 0.70 | 0.70 | 0.244/0.351 (100 nm over 30 nm, 1.6 K) | yes; now stated as this ratio |
| C-07, evanescent length | ≈30 nm, tenfold cut | 28 nm, factor 12 | 3e4/(2π·170e9); exp(-70/28)=0.08; inputs recalled | yes, as an order of magnitude |
| A-04, peak positions | 39.3°, 39.8° | 39.3°, 39.8° | Bragg, Cu Kα, recalled c = 13.75 Å, a = 3.92 Å | yes |
| A-04, Scherrer length | ≈6 nm | 6.0 nm | 0.9·0.154/(0.0244·0.94) | yes |
| D-01 slope with and without 280 K | -7.67, -7.18e-10 V/K | -7.62, -7.10 | least squares | yes, within digitization |
| E-03 g↑↓ | 6.15, 5.98e18 m^-2 | 6.15, 5.98 | 4πMs·t·Δα/(2.0 μB) | yes |
| E-02, E-04 | 6%; 3% | 6.1%; 2.8% | 0.38/6.21; 0.17/6.15 | yes |
| D-07 | about 15% | 0.21 against 0.244 µV | Fig. 4b inset, Fig. 5d | yes |
| E-05 | 11.9 GHz at 151 mT | 11.9 GHz | 28.4·√(0.151·1.171) | yes |

## 3. Quotations

All 36 claim texts were matched with `build_claims.py` against the column-ordered text: 31 exact, 5 as words only (D-04, D-07, E-04, F-01, F-08), 0 not found. The five were compared by hand and differ only in lost symbols and superscripts. Locations of the claims behind Critical and Major findings were checked against PDF page numbers. In I-2 the phrase "change in TM" was quoted without the paper's "the"; it is now unquoted.

## 4. Consistency

No claim differed between scrutiny block, synthesis and `claims.json` before the changes in section 5. After them `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-07 (Critical) | the insulator blocks charge; the inverse spin Hall signal is the symmetric part, separated by fitting; p. 6 already allows other contributions | partly | answered in the block: rectification is not confined to the antisymmetric part [C-015]; the p. 8 summary ignores the p. 6 caveat | — |
| F-06 (Critical) | wording is only "suggest"; T* for 100 nm matches the loss of moment in Fig. 2a | yes | none. A narrower statement (a coincidence with a fall in moment) does not amount to a correlation with a Morin transition, which is not located; a close call, held at Medium confidence | — |
| F-07 (Critical) | the curves differ with thickness and temperature, and the oxide is the thing changed | yes | none; blocked by C-07 and F-06 | — |
| A-04 (Major) | the paper itself says the peak cannot be assigned to Fe2O3 alone | yes | none; the title, abstract and p. 8 summary still call the films epitaxial α-Fe2O3 | — |
| A-05 (Major) | sputtered hematite on Pt is reported by others [19]; M(T) is hematite-like | yes | none | — |
| B-02 (Major) | only a "possible indication" is claimed | partly | answered in the block: the value of about 80 K is used later | — |
| C-05 (Major) | a 30–100 nm oxide is insulating | yes | none; no resistance is reported | — |
| D-02 (Major) | T* is given as approximate; two slopes are visible in Fig. 5 | yes | none | — |
| D-04 (Major) | conclusions use the plotted lines and the statement that the slope is larger below T*, both true with corrected values | no | severity lowered to Minor | p. 7, "For all three α-Fe2O3 thicknesses, Ks decreases more rapidly below T*", and Fig. 5d: correcting the row leaves every conclusion as written; the limits of the thickness trend are carried by D-06 |
| D-05 (Major) | spacer and reference curves differ plainly | yes | none; presence accepted, thickness not isolated | — |
| D-06 (Major) | low-temperature slopes are ordered in thickness | yes | none | — |
| E-01 (Major) | standard linewidth analysis with typical permalloy values | yes | none; the later g↑↓ results rest on differences with no data shown | — |
| E-02 (Major) | damping rises with the spacer | yes | none | — |
| E-03 (Major) | Eq. 4 is the standard formula | yes | none | — |
| E-04 (Major) | the sentence says only "consistent with" | partly | severity lowered to Minor | p. 8 summary ("In summary, we investigated…") and the abstract do not use g↑↓; removing the sentence leaves them as written |
| F-05 (Major) | worded as "appears to be an indication" | yes | none; it is the step that reads the thickness dependence of T* as magnetic | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 rated Major although correcting the row leaves conclusions standing | severity Minor; I-3 moved to section 4; issues renumbered | group_D, synthesis, claims | D-04 | no (severity Major → Minor) |
| 2 | E-04 rated Major | severity Minor; listed in section 4 | group_E, synthesis, claims | E-04 | no (severity Major → Minor) |
| 3 | C-003 attached to a remark it does not support | rewritten; recollection marked | group_C | C-05 | no |
| 4 | "about 25% below" | about 20% below | group_D | D-02 | no |
| 5 | Fig. 3 peak positions called resonance fields | peak positions and Fig. 4 resonance fields distinguished | group_D | D-05 | no |
| 6 | Fig. 3 line shapes described without noting they are weak near 300 K | noted | group_C | C-01 | no |
| 7 | Cr2O3 result [C-014] stated without its geometry | polarization condition added | group_C | C-07 | no |
| 8 | Park et al. trend stated without its strain and buffer conditions | added | synthesis | B-02, F-05 | no |
| 9 | Authors' likely replies not answered; "0.70" unlabelled | sentences added | group_B, group_C, group_D, group_E | B-02, C-07, D-04, E-04 | no |
| 10 | C-04 text attributed "not by contact placement" to C-015 | rephrased as the review's own inference | group_C | C-04 | no |
| 11 | Recalled lattice constants not flagged | marked in I-5 and Appendix C | synthesis | A-04 | no |
| 12 | Three weak recorded quotations | replaced | citations.json | F-02, C-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Fifteen sources are confirmed and one (C-003) corrected; none is unverified. Separately from sources, some values the review uses come from recollection, with no source opened: the magnon velocity and gap in the I-1 estimate, the lattice constants behind the peak positions in I-5 and A-04, and the remark in C-05 that sputtering could leave Fe3O4. No Contradicted verdict or Critical severity rests on them.
