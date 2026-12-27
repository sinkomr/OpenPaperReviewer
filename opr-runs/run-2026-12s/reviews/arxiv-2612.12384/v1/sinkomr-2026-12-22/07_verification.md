# Verification log

Done in a fresh context: yes
Web access: yes (static-content.springer.com, media.springernature.com and link.aps.org refused)

## 1. Sources

No source had an error or could not be opened; `citations.json` holds them all. Valid: C-001 to C-013 (13 sources), at the access levels recorded there. Every recorded quotation of C-001 to C-012 was matched mechanically against the text or page it cites; the C-013 quotation was taken from the abstract opened in this phase.

Record lookup: nine matched. C-011 differs in year only (arXiv 2023, journal 2024, confirmed by Crossref), C-009 hit a rate limit and was confirmed by Crossref, C-007 has no DOI or arXiv id. C-002 is valid for the preprint as cited, but the published article has another title and a fuller supplement (see section 6).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05 | 3.6 and 9 standard errors | 3.6, 9.2 | 0.021/sqrt(0.005²+0.003²); (0.3486−0.321)/0.003 | yes |
| C-03 | T2 ratio 1.53; entropy ratio 2.6; peak 5 J/mol/K | 1.53; 2.6; 4.99 | 17.8/11.6; 1.248/0.48; 0.6×8.314 | yes |
| C-04 | alpha = −0.01 | −0.01 | 2−3×0.67 | yes |
| A-02, A-03 | 0.501, 0.231 | 0.501, 0.231 | ln(9/2)/3; ln2/3 | yes |
| E-05 | 180 and 260 per ohm per cm | 179, 252 | 3.3e-7/(8.0e-5×2.3e-5); 3.3e-7/(6.4e-5×2.05e-5) | yes |
| E-09 (added here) | 0, −0.18, −0.06, −0.33 μΩ cm | read from Fig. 9b | M about 0, 1.7, 3.5, 5 μB/Ho | n/a |

Figures 5e, 6a, 8 and 9 were looked at again for the values behind Critical and Major findings.

## 3. Quotations

Claim texts were matched against the paper text by `build_claims.py --paper`: 45 exact, D-02 matches only when symbols are ignored, and B-09 and F-09 were not found by the match Checked by hand: both are verbatim (Sec. 2.2 and Sec. 3.3); the match failed on words hyphenated across lines. Sec. 2.3, 2.4, 3.1 to 3.3 and 4 were read in full and the quoted phrases used by Major findings agree. The arXiv listing abstract was checked: it lacks the two sentences the synthesis mentions.

## 4. Consistency

Blocks, synthesis table and `claims.json` agreed before this phase. After the changes below, `claims.json` was rebuilt from the blocks and the table edited to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-09 | The hump is observed; source [38] reports out-of-plane components below 2.5 K; only the label is at issue and nothing builds on it | partly | answered with evidence (Fig. 9b; out-of-plane order not established, hump persists to 11 K); stays Unsupported, Critical | — (no passage supplies evidence that the term is topological; hump and AHC are separate claims E-08 and E-05) |
| C-01 | A side statement; conclusions use the 3D model | no | severity lowered to Minor | Secs. 2.3 and 4: 3D XY rests on the quasi-2D simulation of Fig. 5 |
| C-03 | Order of the two features and size dependence are reproduced | yes, in strongest reading | none (C-04 leans on the model) | — |
| C-04 | A Z6 anisotropy is irrelevant at a 3D XY point; the source shows a collapse | yes | none: collapse fixed-exponent, not shown here | — |
| C-05 | The window is stated as very close to T2, where the asymptotic exponent applies | yes | none: the conclusion of direct experimental support ignores the 0.321(3) value | — |
| D-02 | The longitudinal response along a does vanish; conclusions use H//b | partly | severity lowered to Minor | Sec. 2.4, Fig. 6c-g: all data and selection are longitudinal H//b |
| E-06 | Sec. 4 says only comparable | yes | severity lowered to Minor | Sec. 4, transport paragraph |
| E-07 | DFT is offered as qualitative support | yes | none: Sec. 3.2 states it as the origin and no passage limits it | — |
| E-11 | The paper asks for experiments on whether a signal emerges below T2 | no | severity lowered to Minor | Sec. 3.2, last sentence |
| F-01 | Sec. 3.3 restricts it to the plateaus | partly | none: the abstract drops the restriction | — |
| F-03 | The paper says both states give identical refinement factors | no | severity lowered to Minor | Sec. 3.3: the limitation is stated; only "resolves" needs correcting |
| F-06 | The cited article has field-sweep protocol data; states are called nearly degenerate | no | verdict to Cannot Evaluate, severity Minor | Sec. 3.3 ("nearly degenerate states"); Sec. 4 and abstract do not use the account. The published Fig. 6 of [38] was not inspected |
| F-07 | Hysteresis at both plateaus is itself the evidence | yes | none; confidence Medium | — |
| F-10 | Distortion splits J2 and J4 in the simulated model | yes | none: no run isolates it | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-09 did not address the preprint's report of out-of-plane order; its non-proportionality argument was indirect | Fig. 9b values and the out-of-plane statement added | group_E, synthesis | E-09 | no |
| 2 | Severities did not follow the rubric's tests | Minor | group_C, D, E, F, synthesis | C-01, D-02, E-06, E-11, F-03 | no |
| 3 | F-06 judged on the preprint's lack of history data while the published article has a sweep-protocol figure | Cannot Evaluate, Minor | group_F, ref_38, synthesis | F-06 | yes |
| 4 | C-002 reference did not say the preprint is the initial submission or give the published title | reference, note, ref card and limits updated; confidence Medium | citations.json, ref_38, group_F, synthesis | F-03, F-06, F-07 | no |
| 5 | J1-J2 attribution needed support in the defence of C-01 | added C-013 | citations.json, group_C, synthesis | C-01 | no |
| 6 | Citation verification said partial although every source was opened | all; limits list abstract and preprint reading | run.json, synthesis | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none unverified. Not inspected: the published figures and supplement of [38] (F-03, F-06, F-07), and the published versions of [37] and [39].
