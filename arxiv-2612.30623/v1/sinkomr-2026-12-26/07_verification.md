# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning behind them)
Web access: yes

## 1. Sources

`verify_citations.py`: 15 of 15 records match. No source was found to be in error. Could not open (beyond abstract or record, for the point cited):

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Holzapfel et al. 2021 | metadata | could not open | none | G-04, E-04 stay Cannot Evaluate |
| C-007 | Paier et al. 2006 | abstract | could not open | none | stays unverified; no verdict rests on it |
| C-008 | Nayak et al. 2021 | metadata | could not open | none | D-08 stays Cannot Evaluate |
| C-009 | Greczynski et al. 2017 | abstract | could not open | none | stays unverified; F-01 rests on the DFT agreement |
| C-015 | Oliver and Pharr 2004 | metadata | could not open | none | checklist benchmark only, marked unverified |

Valid: C-001, C-003, C-004, C-005, C-006, C-010, C-011, C-012, C-013, C-014 (10 sources). Re-opened in this phase: C-001 (abstract, OpenAlex; quotation verbatim), C-003 (preprint text; quotation and the high-O-vacancy-energy statement found), C-004 (preprint text).

## 2. Numbers

Values marked "read" were re-read from renderings of Fig. 5 (350 dpi) and Fig. 6, about ± 0.1 eV.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06, D-07 | 5.02 ± 1.38 eV | 5.02 ± 1.38 | mean, sample SD of 3.43, 5.72, 5.90 | yes |
| D-06 | N barrier 1.93 eV is N only | 1.93 | (1.28 + 2.0 + 2.5)/3, read | yes |
| D-06 | N rule at 0.33, 0.50: 2.2, 3.2 eV | 2.2, 3.1 | 0.15 + 2.05; 0.37 + 2.73, read | yes (within ± 0.2) |
| D-06 | O-only about 6.8, 7.5 eV | 6.8, 7.5 | 3.93 + 2.9; 5.81 + 1.73, read | yes |
| D-07 (added) | O-only mean about 5.4 eV | 5.41 | (3.93+4.7+5.3+5.4+5.72+5.9+6.1+6.2)/8 | yes |
| E-01 | ratio 1.54; 154 % | 1.54 | 6.95/4.52 | yes |
| E-01 | 1130, 1880 °C | 1128, 1882 | Ea/(k ln(1.8e16)) | yes |
| F-07 | 0.8 to 1.1 and 1.6 to 1.7 combined bars; 12 %, 16 % | 0.8, 1.1, 1.6, 1.7; 11.6, 15.8 | difference / quadrature sum of errors | yes |
| F-08 | 0.7, 1.0 combined bars | 0.70, 1.05 | 1.8/2.58; 34/32.5 | yes |
| Methods, Topic 5 | contact depth 0.36 µm | 0.36 | sqrt((0.1 N / 31 GPa)/24.5) | yes |

## 3. Quotations

All 56 claim texts were matched against the paper text: 53 exactly, D-01 on words only, B-08 and C-02 not found. The three were compared by hand with the layout text and are verbatim (a doubled full stop, a line-end hyphen and symbols defeated the match). The quoted paper passages in B-07 and the synthesis were checked. The synthesis put "no decomposition" and "oxygen is immobile up to 1300 °C" in quotation marks, which the paper does not say; corrected (row 4).

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | The sentence reports XRD; the walls are reported openly and the conclusions claim only no hexagonal B4 | partly | severity lowered Major to Minor; confidence Medium | p. 23, p. 26 (walls stated); Conclusions p. 37. Headline claims B-09 and B-12 are defined by hexagonal-phase detection and are untouched |
| B-07 | The paper itself says the oxynitride decomposes at 1300 °C | no | severity lowered Major to Minor | p. 23, p. 34 ("pronounced decomposition"); p. 37 speaks of kinetically limited decomposition, so no conclusion needs the sentence |
| D-06 | Both non-metals must move, so O sets the minimum, and an O-only value (about 6.8 eV) is close to 6.95 | partly | answered with evidence; Major kept, since the O barrier at 0.50 is not readable and the stated rule does not give 6.95 as a minimum | — |
| D-07 | The number is mislabelled, but every O formation energy exceeds every N one | partly | severity lowered Major to Minor; blocked-by removed | Fig. 5d, p. 33: O 3.9-6.2 eV, N 1.8-3.6 eV; the conclusion that O vacancy formation is the costly step (p. 37) stands with a higher number |
| E-01 | The ordering of the two Ea values matches the ordering of stability | yes, E-01 strongest reading | none | — |
| E-02 | The abstract's mechanism follows from O being costly to move | yes, E-02 | none | — |
| E-03 | "Limited" means slow, not absent; grains stay near 10 at.% O | partly | answered in the block; confidence High to Medium; Major kept, as the premise of homogeneity fails at 1300 °C | — |
| E-05 | Offered as an outlook ("emerge as") | yes, E-05 | none | — |
| F-07 | Hardness falls from 33.5 to 28.2 GPa by 950 °C | yes, F-07 | none | — |
| F-09 | The nitride films also delaminate above 950 °C (p. 26) | yes, F-09 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-06, B-07 rated Major although the paper states the walls and decomposition and no conclusion changes | Minor; former Major item on them moved to Section 4; remaining items renumbered | group_B.md, 06_synthesis.md, claims.json | B-06, B-07 | no |
| 2 | D-07 rated Major although correcting the number leaves its conclusion standing | Minor; blocked-by removed | group_D.md, 06_synthesis.md, claims.json | D-07 | no |
| 3 | E-01, E-05 listed as blocked by D-06 although each also fails on its own | blocked-by removed | group_E.md, claims.json | E-01, E-05 | no |
| 4 | Synthesis quoted wording the paper does not use; called the DFT numbers "headline" although D-06 and D-07 are not headline claims | reworded | 06_synthesis.md | none | no |
| 5 | Figure caption said the nitride bars at 800, 900, 950 °C overlap; 800 and 950 °C do not | caption restates which pairs overlap; "equals" made "equals within errors" | 06_synthesis.md | F-09 | no |
| 6 | D-06 and E-03 did not answer the authors' strongest reply | replies added; E-03 confidence Medium | group_D.md, group_E.md, 06_synthesis.md | D-06, E-03 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (G-04, E-04; the paper's account of the (Ti,Al)(O,N) mechanism, partly also described in C-003), C-007 (the deviation cited in B-08), C-008 (D-08), C-009 (the Greczynski modulus quoted in F-01), C-015 (checklist item P-17). The comparison hardness and modulus values the paper takes from [19] and [25] were also not confirmed, as their abstracts do not give them.
