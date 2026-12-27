# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

All seven outside sources cited in phases 1 to 6 have an entry in `citations.json`. The record lookup matched all seven. The recorded quotation of each was found in the downloaded text by a match that ignores spaces and hyphens. No source gave an error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources).

Further checks: C-003 Table 3 (4.92 µB at −3%, 4.96 at −1%, 5.0 at 0, 5.01 at +1 to +4%); C-002 Fig. 3(b) (about 30 and 15 ppm for Co2FeAl); C-001 (λ = 13.8 × 10^-6, E = 243 GPa, a lower coefficient preferred for flexible systems); C-006 (2.42 µB per atom); C-007 (site occupations of L2_1 and XA); C-005 (a search of the full text finds no "Heusler"). C-004 was read as an abstract, which is enough for what it is used for: Co/Pt multilayers and no Ms trend in the abstract.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | 2.7 µB per Co/Fe atom; 3.1 at −0.25% | 2.69; 3.07 | 1.02e6 × 11.51e-30 / 9.274e-24 / 0.471; same with 1.165e6 | yes |
| A-03 | more than 10% over 2.42 µB | 11% | 2.69 / 2.42 | yes |
| A-03, I-4 | Co2FeAl 1.00 × 10^6 A/m | 1.007 × 10^6 | 5 × 9.274e-24 / 46.06e-30 | no; corrected to 1.01 |
| A-03 | 52.9, 18.3, 28.8 at.% | 52.9, 18.3, 28.9 | from 34.4, 24.6, 41.0 wt% | yes |
| C-01 | −22%, +14% | −21.6%, +14.2% | 8.0/10.2; 11.65/10.2 (Fig. 4a re-read) | yes |
| C-04 | 0.66, 0.40, 0.85; ratios 1.34, 1.27, 1.13 | 0.654, 0.402, 0.853; 1.35, 1.26, 1.13 | µ0Ms²/2 against Fig. 4(b) | yes |
| C-04 | 1.4 × 10^4 J/m³; factor 46 | 1.43 × 10^4; 46 | ½ × 9.5e5 × 0.030; 6.55e5 / 1.43e4 (Fig. S6d re-read) | yes |
| C-04 | Hs 1.3 to 1.7 T | 1.27 to 1.73 T | 2Ku/Ms | yes |
| C-06 | −3.0 × 10^-3; −2.5 × 10^-4 | −3.05 × 10^-3; −2.48 × 10^-4 | (2/3)(−0.215e6)/47e6; the same over 578e6 | yes |
| C-06 | 79, 315, 656 MPa; factor 12 | 78.8, 315, 656; 12.3 | Eε/(1−ν²); 656/53.5 | yes |
| C-06 | 4.8 mT | 4.78 mT | 2 × 1.5 × 4.8e-6 × 315e6 / 9.5e5 | yes |
| B-09 | 3 × 10^-5; 2.5 × 10^-5 | 3.0; 2.5 | K/(1.5σ) at 30 and 25 mT | yes |
| D-07 | 3.99 × 10^5; 6.3 × 10^5 A/m; 2.6 times; 59% | 3.99; 6.32; 2.56; 58.6% | µ/(5.69³/4 Å^3) | yes |
| D-05 | sums 3.60, 3.64, 1.18, 1.59, 1.89, 1.41 | same | Table I; the sum exceeds the total at all ten other strains | yes |
| D-09 | peak −0.1 eV, 9.5; −0.5 eV, 5.5; +0.4 eV, 4.5 | same within the stated error | Fig. S9(d–f) re-read | yes |
| B-02 | squareness does not increase | 0.84 at 0%, 0.97 at +0.25% | Fig. 2(a) re-read: mean of both branches at 0 mT over the mean at ±30 mT | no; see section 6 |
| E-05 | ∂M/∂aCo = J mFe/aCo² | same | from mCo ≈ −(J/aCo) mFe | yes |
| C-07 | 2.9 times | 2.88 | 13.8/4.8 | yes |

## 3. Quotations

All 43 claim texts match the paper's text exactly (`build_claims.py`). Quotations in the other files were matched against the paper, its source, the supplement and the outside sources. No quotation from the paper was found to be altered.

## 4. Consistency

No differences between the blocks, the synthesis table and `claims.json`, before or after the corrections. Group counts were recounted for B and F.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | EDXS over several regions gives 52 at.% (supplement S4) | yes: repeat regions share the same overlap and background, and Ms conflicts | none | — |
| A-04 | "inverse-Heusler-like" describes model motifs; p. 4 says the models are not the exact structure | yes: the title assigns the order to the films, dropping that caveat | none | — |
| B-07 | MOKE was recorded flat and bent, at the same sample location for all strains (supplement S2, S6) | no | verdict raised from Unsupported to Partially Supported; severity stays Major, since reversible Ms is not shown | Supplement S2 (Method 1) and S6: tuning of one sample in both senses is shown, so that part of the conclusion survives |
| C-01 | The trend is ordered and has opposite signs for the two curvatures; pre-bent growth is disclosed (p. 2) | yes: convex and concave molds differ systematically | none | — |
| C-02 | Films of similar kind behave conventionally in earlier work | yes, C-03: no measured Ms against strain is cited | none | — |
| C-03 | Ref. [24] shows the opposite trend | yes: one calculation, under 1% | none | — |
| C-04 | The out-of-plane direction is a hard axis, so Hs there is a valid Ku | yes: Ku is then used for the in-plane magnetoelastic term, which the MOKE loops give as 46 times smaller | none | — |
| C-06 | The stress axis may only lack its unit | yes: a unit cannot change the sign of the slope | none | — |
| D-01 | The text says only "derived from" inverse Heusler, which is accurate (supplement S3) | not explicitly | answered with evidence: block now grants the derivation; Table I and Fig. 5 still label the result inverse-Heusler-like | — |
| D-05 | The inversion does not depend on the 0% entry | partly (D-06) | severity lowered from Major to Minor | Table I, rows −1% and +1%, and Fig. 5(b): 3.14 against 1.48 µB with opposite Co signs, so the calculated inversion stands whatever the 0% value |
| D-07 | The comparison is of trend only | yes: the sign is granted | none | — |
| D-09 | Fig. S9 shows strong strain sensitivity, as its caption says | yes: sensitivity is granted; the stated direction in tension is not what the panels show | none | — |
| D-11 | The limitation is stated on p. 4 | yes: abstract and summary go on without it | none | — |
| E-01 | The calculation offers a reasoned origin with the right sign | yes: no link to the film's structure, magnetization or strain range | none | — |
| E-02 | The claim says only "consistent with" | yes: granted for the model | none | — |
| F-01 | The claim does not say "films"; two compositions were calculated and respond differently | no: the block limited the claim to films | verdict raised from Unsupported to Partially Supported, severity lowered from Critical to Major | Fig. 5(a, b) and Table I, p. 4: Co2FeAl stays near 5 µB while Al2CoFe changes from 3.14 to 1.4–1.5 µB, so the claim stands for calculated crystals |
| F-02 | A calculation can suggest a route | yes: "establishing" a route in flexible systems needs the effect in a film | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Squareness was judged on Fig. 3(a) alone; the cited Fig. 2(a) shows an increase | Both figures reported | 00, group_B, 06 | B-02, B-05 (wording) | B-02: Contradicted to Partially Supported (Minor kept) |
| 2 | Supplement statements on flat and bent states of one sample were missed | Added; narrower claim granted | group_B, group_F, 06 | B-07, F-02 (wording) | B-07: Unsupported to Partially Supported (Major kept) |
| 3 | F-01 was limited to films, though its own strongest reading stands for calculations | Narrower form stated; I-2 moved from Critical to Major | group_F, 06 | F-01 | F-01: Unsupported/Critical to Partially Supported/Major |
| 4 | D-05 overrated; "cannot both be right" too strong, since a remainder on other sites is not excluded | Softened; note that a sign slip in the Co entry would remove the mismatch; moved to minor points; I-6 now covers D-09 only | group_D, 06 | D-05, D-08 (note) | D-05: severity Major to Minor |
| 5 | Co2FeAl magnetization 1.00 × 10^6 | 1.01 × 10^6 A/m, per formula unit | group_A, 06 | A-03 | no |
| 6 | "small differences in thickness" could give the Ms effect | "differences of 15 to 20% in thickness or area" | 06 | C-01 | no |
| 7 | "even chance of arising by accident" had no basis | "Agreement in sign alone is weak evidence" | group_D | D-07 | no |
| 8 | D-01 did not grant that the derivation is as stated | Granted, with the point at issue named | group_D | D-01 | no |
| 9 | Wording about what the authors chose or report | Rephrased about the paper | group_A, group_D | A-04, D-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (there are none).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
