# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Mitutoyo dial thickness gauge series | none | could not open (in Phase 4; not retried) | none | dropped: no finding rests on it |

Valid: C-001 to C-009 (9 sources). The record lookup gave 9 matches. C-001, C-002 and C-004 were reopened at PubMed Central; the OpenAlex abstracts of C-005 to C-009 were reread; C-003 was not reopened, and its recorded quotation and note were judged against its use.

- C-008: the recorded quotation did not show the chain-length effect that B-03 cites it for. The abstract states it; the quotation was replaced.
- C-004: the recorded quotation concerns PVP removal; a second sentence on residual organics hindering sintering (used by E-09) was added to the note.
- Reference list: the first record run reported two identifiers not found (references 39 and 52) because the text of the next entry had run into the DOI. References 39, 40, 52 and 53 were looked up again at Crossref and all resolve.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, Ag volume fraction (A2) | 0.19 | 0.192 | (73.5/10.49)/(73.5/10.49 + 26.5/0.90) | yes |
| E-02, dense Ag in 50 µm (A2; B2) | 9.6; 10.1 µm | 9.61; 10.15 | 50 × 0.192; 50 × 0.203 | yes |
| E-02, recipe Ag fraction | 75–78 % | 75.0–77.8 % | 2.4/3.2; 2.8/3.6 | yes |
| E-01/E-02, dense Ag needed | 8.8, 14.2, 19.7, 15.9, 13.1 µm | 8.84, 14.2, 19.7, 15.9, 13.1 | t × 1.59/ρ | yes |
| I-1, shortfalls | 1.5, 2.0, 1.65, 1.3 | 1.48, 2.05, 1.66, 1.29 | needed/available | yes |
| E-02, Ag wt% needed | ≥ 85; ≥ 88 | 84.5; 88.3 | invert the volume-fraction formula at 15.9/50 and 19.7/50 | yes |
| E-02, wet film needed | 83; 103 µm | 82.7; 102.5 | needed/0.192 | yes |
| E-01, bound at 140 °C | 6.6 µΩ·cm; 92 % | 6.57; 92 % | 1.59/(9.6/39.7); 8.84/9.6 | yes |
| E-06, log10 steps | as listed | A2 −0.89, −0.27, −0.18, +0.07; B2 −1.88, −1.39, −0.35, +0.15; C2 −1.08, −1.44, −0.94, −1.05 | from Fig. 18b readings | yes |
| D-03, TG loss 150–300 °C | 0.8, 1.6, 2.5 % | same | Fig. 15, rechecked on the image | yes |
| B-02, A2 mean | ≈ 61 nm | ≈ 61 nm (A1 56.7, A3 49) | Fig. 8, page rendered again | yes |
| E-07, multiples of bulk | 170; 900 | 167; 880 | 265/1.59; 1400/1.59 | yes |
| D-11 | 38.6, 49.6, 55.0 % | same | (t60 − t200)/t60 | yes |
| E-03 | 1.8, 2.8, 6.7 | 1.84, 2.79, 6.71 | ρ/1.59 | yes |
| E-04 | +17 %, +41 % | same | 2.93/2.5; 4.44/3.15 | yes |

The arithmetic agreed. The inference drawn from it did not (section 6, correction 1). Densities are standard values, not taken from a source opened in this run. Fig. 19 was checked for E-05.

## 3. Quotations

All 44 claim texts were matched mechanically against the paper's text: 44 exact, 0 not found. The p. 5 statements on the paste and applicator and the p. 18 attribution to Fig. 18(b) were checked by eye.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was edited to match the changes below (C-03, D-03, E-02).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Only the range's upper bound is mistyped; no ordering changes. | partly | none: the headline range itself does not stand as written | — |
| B-03 | All three amine series fall monotonically, and Table S3 holds the spread. | partly; wording said the paper has no SDs | wording corrected; Major kept, as a headline claim shown clearly for only two series | — |
| C-03 | XRD shows no oxide, the claim says the amount is very small, and the Conclusion does not use it. | no | severity lowered Major → Minor | Fig. 9a and p. 11 (only FCC Ag reflections listed); Conclusion, pp. 21–22 (coating and bidentate binding, no oxide). No conclusion changes if the assignment is wrong |
| D-03 | The ordering of residues, which is what the argument uses, is right. | no | severity lowered Major → Minor | Conclusion, reason 1, p. 21, and Fig. 15: 0.8 < 1.6 < 2.5 % keeps A2 lowest; only the quoted percentages need correcting |
| D-04 | Early sintering in A2 is also seen in SEM and resistance. | no | Major kept (the calorimetric support is lost); synthesis no longer says reason 2 has no support | — |
| E-01 | The 140 °C point does not break the silver bound, and the 50 µm is only the applicator setting. | partly | answered with evidence: 140 °C needs 92 % of bulk conductivity per unit silver, and the same series breaks the bound at higher temperature; reply now stated | — |
| E-02 | The wet gap over the spacer tapes may be well above 50 µm, in which case ρ is right. | no | verdict lowered Contradicted → Unsupported; Major kept | p. 5: tape-spaced gaps and "the 50 μm side of the film applicator"; no wet thickness is measured, so the conflict may lie in that setting |
| E-05 | The claim is limited to the plotted literature at 140–200 °C. | yes, largely | none; noted that ref 34 ties A2 at 160 °C and is lower only at 200 °C | — |
| E-06 | "Nearly linear" is only a rough description, and ρ does fall with temperature. | yes | none | — |
| E-09 | Residue order and earlier necking are observed. | partly | answered with evidence; block now credits the SEM support | — |
| E-10 | The correlation is meant qualitatively. | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review offered a thickness-reading or gauge error as a cause of the silver shortfall, and said true ρ could be higher or lower because of it. The required silver is 1.59 × l/(R·w) and does not depend on thickness. | Cause removed; title, plain-language summary, "what would settle it" and dependent wording rewritten. | group_E, group_D, 05, 06 | E-01, E-02, E-03, E-05, D-09, D-11 | E-02 (see 2) |
| 2 | The 50 µm applicator side was treated as a known wet thickness. | The unmeasured gap is stated as the likeliest reply. | group_E, 05, 06 | E-02 | Contradicted → Unsupported |
| 3 | C-03 rated Major with no conclusion depending on it. | Minor; moved from the main problems to the minor list. | group_C, 06 | C-03 | severity Major → Minor |
| 4 | D-03 rated Major although the order the conclusion uses holds. | Minor; moved to the minor list. | group_D, 06 | D-03 | severity Major → Minor |
| 5 | Synthesis said reason 2 of the conclusion had no support, though D-07 (Supported) is part of it. | Restricted to the calorimetric support. | group_E, 06 | D-04, E-09 | no |
| 6 | "No standard deviations are in the paper"; Table S3, not supplied, is said to hold them. | Reworded. | group_B, 06 | B-03 | no |
| 7 | Ω·m unit mismatch with Fig. 19 attributed to lower temperatures or 10 nm inks only. | Names both (50 nm at 100 °C, 10 nm at 150 °C). | group_E, 06 | E-05 | no |
| 8 | Ref 34 described as reporting lower values without saying it ties at 160 °C. | Added. | group_E, 06 | E-05 | no |
| 9 | Resistance measurement called "two-clip"; the terminal arrangement is not stated. | Reworded. | 05 | E-01 | no |
| 10 | C-010, unopened and no longer relevant. | Status removed; mentions taken out of the findings. | citations.json, 05, 06 | none | no |
| 11 | C-008 quotation did not support the B-03 use. | Replaced. | citations.json | B-03 | no |
| 12 | p. 11 says A1 is smaller than A3, against Fig. 8 (noted in B-02's block, not in the synthesis). | Added to the wording points. | 06 | none | no |

Final sweep: no source was marked as an error. A search of the phase files found C-010 only as a removed entry and in the limits note that says it was dropped.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-005 to C-009 were read as abstracts only. Whether refs 24 and 25 support the amine explanation remains "Could not access", as stated in their deep-dives.
