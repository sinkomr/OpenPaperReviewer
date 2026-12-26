# Verification log

Done in a fresh context: yes
Web access: yes (research.chalmers.se and ntrs.nasa.gov are not allowed by the network settings and were not tried again)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Jung-Kubiak et al. (2016) | abstract | could not open (full text) | | stays unverified; E-11 says only what the abstract shows |
| C-016 | Hammerstad and Jensen (1980) | metadata | could not open | | entry added; marked as recalled in C-02, 05_methods and the synthesis |

Valid: C-004, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-015 (10 sources). Records of all 12 DOI or arXiv entries of the table matched (`verify_citations.py`). Re-read in this phase: C-004, C-006, C-010, C-012 (the text copies of the arXiv versions), C-009 (PubMed Central page), C-007, C-011, C-013, C-014 (OpenAlex abstracts). Added in this phase: C-011 (the review says refs [11] and [12] are one work) and C-016 (the review used a recalled statement). A second recalled statement, about another roughness model, was dropped from C-02. Paper references that the review only lists as not read have no entry, since no statement rests on them.

C-010 is cited for a 50 % limit. The source gives it as the maximum efficiency of the filter-bank in its Eq. 1, and also expects about 74 % across a band for an oversampled bank. The review had applied 50 % as a ceiling on the whole filterbank stage; see correction 1.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-07 | mean of four labels 204 nm | 203.5 nm | (205+142+235+232)/4 | yes |
| E-07 | Rs ratio 1.19 at t/δ = 0.89; 1.09 at 1 | 1.187; 1.086 | Re[(1+j)coth((1+j)t/δ)] | yes |
| E-04, E-07 | δ = 160, 226 nm | 160.0, 226.2 nm | sqrt(2/(ωµ0σ)), σ = 4.5e7 S/m | yes |
| E-07, D-05, D-03 (figure values) | 142–235 nm; dips 0.18, 1.17, 2.55 dB; up to 3 and beyond 4 dB | same | read again from Fig. 5a and Fig. 6b | yes |
| A-01 | Fig. 4 Q about 1.8e2 at 149.9 GHz | about 180 | width at half peak about 0.83 GHz | yes |
| A-05 (before repair) | gain of order 2 to the 50 % limit | not valid | 50 % is not the ceiling for a whole bank; whole-instrument efficiencies are 8–16 % (C-004) | no, corrected |
| A-05 (after repair) | at most about 1.7 at the filterbank stage | 1.67 | 1/0.6 (C-006) | yes |
| B-05 | 131.6 GHz; 128.4 GHz | 131.62; 128.40 | (c/2)sqrt(1/a²+1/d²); c/(√2 a) | yes |
| C-02 | half of smooth Q = 3215 | 3215 | 6430/2 | yes |
| D-07 | λ/2 at 165 GHz about 0.9 mm | 0.91 mm | c/(2f) | yes |
| E-11 | shift about 0.08 GHz | 0.077 GHz | 0.88 µm Si per wall, both walls | yes |
| E-02 | selectivity at least 133:1 | 133 | 400/3 | yes |

## 3. Quotations

All 34 claim texts were matched against the paper text with `build_claims.py` (raw extraction): 33 exact, 1 (E-01) as words only, 0 not found. E-01 was checked by hand against §4: verbatim, with an ellipsis and a citation number in the original. The claim texts of the Major findings (A-01, A-05, B-03, E-08) are exact. The layout extraction also failed to match A-01, which the raw extraction matches.

## 4. Consistency

As received, E-07 was a headline claim judged Contradicted with severity Major, which the rubric's headline rule does not allow. Resolved in the defence pass. `claims.json` is built from the registry and the blocks; the synthesis table was compared with it after repair.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The abstract says "promises": a design aim; Fig. 3b simulates Q up to about 6400, far above the planar instruments | partly (in the block, not in the synthesis) | answered with evidence; Fig. 3b added to the synthesis; stays Major, confidence High to Medium | — |
| A-05 | A factor of ten could come from efficiency over the whole instrument and from denser packing | no; the "factor of order 2" argument was wrong as written | argument corrected; stays Unsupported, Major | §1 and §2 argue for denser packing but give no count, so the finding stands |
| B-03 | The sentence states design intent; the gap-waveguide principle needs no contact; the 160 GHz dip is disclosed | partly | stays Partially Supported, Major, now resting on misalignment; confidence High to Medium | §3 and Fig. 5 caption disclose the dip only; no passage shows misalignment |
| D-03 | The next sentence and the Fig. 5 caption state the dip; "across the band" describes the whole | no | severity Major to Minor; headline yes to no | §3 ("With the flange, there is a dip in transmission of 0.1–2.5 dB around 160 GHz") and Fig. 5 caption. A stated limitation is at most Minor; §5 makes no band-wide claim, and the abstract and §5 report only that the transition was measured. The verdict stays because the paper does not say the open joint does better there |
| D-07 | A prototype; the dip was reproduced in simulation, so the pins can be retuned | partly | severity Major to Minor | §3 and Fig. 5 caption disclose the dip and call the flange a prototype; §5 draws no conclusion that needs the remedy, so a caveat suffices |
| E-07 | Au is for room-temperature prototypes; about 200 nm at the trench bottom; only one of four labels is short, by 18 nm | no | severity Major to Minor; headline yes to no; verdict stays Contradicted | §2.2 and §4 (final devices use Nb), §4.1 (about 200 nm at the bottom), Fig. 6b caption (range stated). The sentence is in §4.1 only, not in the abstract or §5, and the conclusion that useful metal reaches the walls stands after a correction |
| E-08 | "Feasibility of the fabrication approach" concerns fabrication, not RF performance; a later paper will add characterization | no | reply added to block and synthesis; stays Major | §4.1 (forthcoming paper) does not show the bonding step that §4 includes in the approach |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 50 % single-ended limit used as the ceiling for a filterbank, giving "a factor of order 2, not 10" | Limit stated as per channel; filterbank stage compared with SPT-SLIM's expected 60 %; whole-instrument efficiencies and packing density stated | group_A, synthesis | A-01, A-05 | no |
| 2 | "Simulated Fig. 4 resolutions are not above those of current designs", and the synthesis omitted Fig. 3b | Fig. 3b's higher simulated Q stated | group_A, synthesis | A-01 | no |
| 3 | D-03 rated Major although the paper states the dip | Minor, not headline | group_D, registry, synthesis | D-03 | severity only |
| 4 | D-07 rated Major | Minor | group_D, synthesis | D-07 | severity only |
| 5 | E-07 rated Major, headline, Contradicted | Minor, not headline | group_E, registry, synthesis | E-07 | severity only |
| 6 | Recalled roughness-factor cap stated as fact in the synthesis and summary | Marked as recalled, entry C-016 added; second recalled statement removed | group_C, 05_methods, synthesis | C-02 | no |
| 7 | Confidence High where experts might weigh the wording differently | A-01, B-03 to Medium | group_A, group_B, synthesis | A-01, B-03 | no |
| 8 | Phase 7 effort not recorded separately | One model entry for all phases: the checker saw effort "1.5", the same numeric setting the main session saw and that get_session reports as medium | run.json | | no |

The synthesis was rearranged to match: three Major items (B-03; E-08; A-01 with A-05), with D-03, D-07 and E-07 in Section 4 and removed from the headline table. `00_extraction.md` is left as the Phase 0 record; its list of headline candidates is wider than the final one.

Final sweep: no source is marked as an error. A search of the phase files found no remaining use of the 50 % figure as a ceiling on a whole filterbank, or of the dropped roughness-model statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (whether ref [16] describes the oxidation and HF smoothing; no verdict rests on it) and C-016 (that the Hammerstad–Jensen roughness factor is capped at 2; C-02's Cannot Evaluate rests on the model being unstated, not on the cap).
