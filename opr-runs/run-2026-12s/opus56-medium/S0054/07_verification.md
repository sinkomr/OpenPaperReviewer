# Verification log

Done in a fresh context: yes. A separate agent did it, with the phase files, the paper and the sources, and without the reasoning behind the review.
Web access: yes (Crossref, OpenAlex and saved copies of the open-access sources; jstage and zendy blocked by the network policy and not needed)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Katzenmeier et al., Adv. Mater. (2021) | full text | error | unsupported | Patched. D-03 said this source supports thick layers but "not this amount of charge". Its fitted 8 vol% over 190 nm gives about 7 × 10^16 Li/cm2, as much as Fig. 3. The statement was rewritten in D-03 and added to the synthesis, and the D-03 verdict was judged again |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008, C-009 (8 sources).

All nine records match Crossref in first author, year and title. The abstracts of C-001, C-002, C-004, C-006, C-007, C-008 and C-009 were read again in Crossref or OpenAlex; C-002 and C-003 were read in the saved full text, and the C-005 quotation was found on the saved article page. Every recorded quotation was found.

C-002 carries the Contradicted verdict on E-01. Its full text confirms operando nuclear reaction analysis of Li at the LPO/LCO interface, about 50 nm resolution, a reversible Kelvin probe signal unchanged after 80 cycles, and the authors' attribution to mobile carriers.

## 2. Numbers

The Li integrals come from a separate digitisation of the embedded images, written for this check (colour matching, gaps interpolated, axes from the frame pixels). It has the same limits as the review's own reading: the first 0 V curve is visible in about 60% of the columns.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, Fig. 3 totals | 512, 522, 506, 496 | 512, 522, 506, 497 (10^15 at/cm2) | sum of at.% × depth step, 900 to 6440 | yes |
| Li deeper than 3300 | 158, 210, 142, 129 | 158, 209, 142, 129 | same | yes |
| C-01, plateau | 21.1, 18.1, 21.4, 21.2 at.% | 21.0, 18.2, 21.4, 21.2 | mean over 2000 to 3000 | yes |
| B-04, loss and gain at +1 V | 9.2%, 11.3% | 9.3%, 11.3% | summed negative and positive differences over the 0 V total | yes |
| B-04, floor | 5.1/4.1%; 7.4/4.4% | 5.3/4.1%; 7.6/4.5% | same, second 0 V and −1 V | yes |
| B-04, second 0 V as reference | gain 14% | loss 10.8%, gain 13.9% | same | yes |
| C-02, split of the gain | 5, 36, 54% | 5, 36, 55% | 3300-3700, 3700-4500, above 4500 | yes |
| C-02, distance of loss and gain | about 200 nm | about 210 nm | (4563 − 2655) × 10^15 / 0.9 × 10^23 cm−3 | yes |
| B-01, Fig. 2 Li integral | 3.5 × 10^17 (±10%) | 3.3 × 10^17 | sum over 700 to 5000 | yes, within the stated error |
| B-01, ratios to NDP | 16 and 23 | 15 to 16, and 23 | 3.3 to 3.5 and 5.12 × 10^17 / 2.21 × 10^16 | yes |
| B-01, LiCoO2 equivalent | about 7 nm | 7.1 nm | 2.21 × 10^16 / 3.1 × 10^22 cm−3 | yes |
| B-01, isotope hypothesis | 2.9 × 10^17 | 2.9 × 10^17 | 2.21 × 10^16 / 0.076 (abundance recalled) | yes |
| B-02 | 2.06 × 10^15; 4.7 × 10^16; factor 23 | same; 22.8 | 0.093 × 2.21 × 10^16; 0.092 × 5.12 × 10^17 | yes |
| B-03 | 1.03 × 10^14; 1.65 × 10^-5 C; 3.8 × 10^-4 C | same | × 0.05 cm2 × 1.602 × 10^-19 C | yes |
| D-03 | 3.3 C/m2; 190 V; 19 V | 3.30; 186; 18.6 | σd/(ε0εr), d = 50 nm, εr = 100 and 1000 | yes |
| D-03, added here | 19 V at d = 5 nm, εr = 100 | 18.6 | same | new |
| D-03, C-003 amount, added here | about 7 × 10^16 Li/cm2 | 7.0 × 10^16 | 0.08 × 1.9 × 10^-5 cm × (0.534/6.94) mol/cm3 × 6.022 × 10^23 | new |
| A-03, top Cu edge | 900 to 1000 | 960 | 90% at 899, 10% at 1858 | yes |
| A-03, P content of LAGP | 16.2 at.% | 16.2 | 3/18.5 | yes |
| C-05, remaining difference | about 6% | 5.7% | (158 − 129)/512 | yes |
| A-02, thickness | 440 to 540 nm | 438 to 541 nm | 4600 × 10^15 / (1.05 and 0.85 × 10^23) | yes |

## 3. Quotations

All 29 claim texts and the quotations from the paper in phases 0 to 6 were matched mechanically with the paper's text. The claim check found 23 claims exactly and 5 as words only (A-06, B-01, B-02, B-03, D-01); these five were compared by hand and are verbatim apart from inline sub- and superscripts. D-06 was not found because "solid-electrolyte" is broken across a line; it is verbatim. The locations of claims behind Critical and Major findings are right. No quotation from the paper was wrong.

## 4. Consistency

No claim differed in verdict, severity or confidence between its scrutiny block, the synthesis table and `claims.json`, which was rebuilt after the repairs.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 (Critical) | "Ionic polarization" is meant loosely, as a field-driven shift of Li (p. 6), and p. 7 leaves the origin open. Layers of hundreds of nm at 1 V are published [C-003]. An LCO/Fe2O3 cell may not charge at 1 V | in part | answered with evidence: read loosely it is the D-01 observation; the abstract and p. 8 drop the qualification of p. 7; C-003 is now stated fairly; the charging voltage is named as unknown. The mechanism itself has no narrower form that the data support, so Critical stays, with Medium confidence | — |
| D-01 | A reversible change in Li is seen directly | yes, I-1 | none | — |
| D-06 | "Can behave" needs only one example | yes: the change is not confined to the interface | none | — |
| E-02 | The text admits that the origin is unresolved (p. 7) | yes: the abstract does not carry this | wording of the size argument softened | — |
| B-01 | Different samples or an unstated isotope correction | yes, as hypotheses | the depth-unit alternative was corrected: the paper's own 450 nm supports the ERDA depth scale | — |
| B-02, B-03 | The fraction, not the amount, carries the conclusions | yes: p. 5 calls the amount physically significant, and the abstract claims absolute quantification | none | — |
| B-06 | NDP is offered only as a reference for the pristine state | yes: p. 8 uses it to link the change to the inventory | none | — |
| A-03 | The sentence describes the technique, not these data | yes: the abstract applies it to this work | none | — |
| B-04 | "Approximately" 9.3%, and Fig. 3 returns 9.2% | yes | Minor was considered, as a missing uncertainty. It stays Major: the claim is a headline claim, holds only with a wider range (8 to 14%), and the rubric rates that Major. I-4 now says that the precision, not the size, is at issue | — |
| C-02 | The text says "toward the interface", on the electrolyte side | yes: over half the gain lies far beyond it | none | — |
| C-03, C-05 | p. 6 describes the sequence correctly, with recovery at 0 V | yes: the abstract and p. 8 do not | none | — |
| E-01 | Zhu et al. show reversibility by Kelvin probe, not by Li profiles, and in another electrolyte | yes, in the block; confidence is Medium | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 said C-003 does not support this amount of charge; its fitted values do | Rewritten as evidence on the authors' side, with its limits | group_D, 06, citations.json | D-03 | no |
| 2 | The sign argument was counted against polarization only; as labelled it is equally at odds with charging | Stated in the block and in I-1 | group_D, 06 | D-03 | no |
| 3 | "Electrons must" compensate, and "fits just as well", were too strong | "Another charge, most simply electrons"; charging "was not tested", and whether 1 V suffices is not known | group_D, group_E, 06 | D-03, E-02 | no |
| 4 | B-01 listed a wrong depth unit as open, against A-02 | Called unlikely, with the reason | group_B | B-01 | no |
| 5 | B-03 and Topic 3 left out that C-003 found the integrated current ambiguous | Added | group_B, 05, citations.json | B-03 | no |
| 6 | A-03 gave 310 to 1030 as "other methods"; they include transmission ToF-ERDA | Methods named | group_A | A-03 | no |
| 7 | C-006 was called "static", which its abstract does not say | Wording changed | group_E | E-01 | no |
| 8 | Ref. [11] had not been checked | Record found, doi:10.1080/10420150.2019.1701471; it matches | 01, 06 | none | no |
| 9 | Volume and pages of C-002 were missing; note on C-009 | Added | citations.json, 04, 06 | none | no |

Final sweep: after corrections, a search of every phase file for C-003 found no remaining use of the wrong statement, and no other source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The 6Li abundance in the B-01 hypothesis is recalled and is marked so in the review.
