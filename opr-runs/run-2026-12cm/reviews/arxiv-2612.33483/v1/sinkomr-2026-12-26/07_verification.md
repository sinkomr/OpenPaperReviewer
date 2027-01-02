# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review folder, without the reasoning that produced them)
Web access: yes

## 1. Sources

All 15 records were looked up with `verify_citations.py`: 15 match on DOI, first author and year. Titles containing mathematical markup were compared by hand. The four full-text quotations (C-005, C-007, C-009, C-013, read as arXiv versions) were matched against the downloaded copies. The abstracts of C-001 to C-004, C-006, C-008, C-010 to C-012, C-014 and C-015 were read again through OpenAlex.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Tsang et al. 1978 | abstract | error | unsupported | B-01 literature sentence narrowed: the abstract does not name the 290 cm-1 mode |
| C-003 | Sugai 1984 | abstract | error | unsupported | same |
| C-015 | Brill et al. 2005 (ref. 40) | abstract | error | unsupported | cited in E-01 without a table entry; entry added and the description (infrared, small) removed |

Valid: C-001, C-004 to C-014 (12 sources). C-014 (ref. 36) was cited in E-09 without a table entry; entry added.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 | dT 0.12 K | 0.116 K | (3.0e-7 + 6.7e-8) / (150e-6 x 1.5e-6) = 1.63e3 K/W; x 0.75 V x 95 uA | yes |
| Topic 3 | NbSe3 16-46 K at 1.5 V | about 17-46 K | P = 2.25 V2 / (6 to 7 kOhm); R_T = 3.67e-7 / (10e-6 x 0.3 to 0.7e-6) | yes |
| Topic 3 | 12-27 K with oxide spreading | 13-27 K | oxide width W + 0.3 um | yes |
| D-01 | 144 cm-1 centres 144.2-145.4; 218 cm-1 218.5-219.0 | 144.2-145.3; 218.4-219.0 | each plotted curve re-traced and fitted | yes, text adjusted |
| D-05 | rms 1.2 px Gaussian, 8.1 px Lorentzian | 0.9 and 7.6 px | own re-trace of the 0 mV curve, constant baseline | yes, same conclusion |
| E-08, I-1 | I273/ISi 0.258, 0.338, 0.249 | +0.080 then -0.089 | read from Fig. 4d | yes; "as large" reworded to "about as large" |
| C-02 | 30 % span | 30 % | (0.338 - 0.249) / 0.294 | yes |
| D-02 | factors 1.7-2.4 | 1.7 and 2.4 | 0.049/0.029; 0.064/0.027 | yes |
| E-06 | 8.7e3 | 8.7e3 | 8.7 THz / 1 GHz | yes |

## 3. Quotations

All 35 claim texts were matched with `build_claims.py --paper`: 31 exactly. A-03, D-03, E-02 and E-06 were checked separately; each is broken in the extraction by a line-end hyphen or a page footer and is verbatim on the page. E-07's location was corrected: "We attribute" appears on p. 5 only, not in the Abstract or on pp. 16 and 18. Quoted phrases in the synthesis and methods files were searched in the paper's text.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis Appendix A and Section 9 were updated for B-05, D-01 and E-08. The citation-verification line was changed from partial to all, since every source in the table was opened at abstract or full-text level and is confirmed or corrected; several remain abstract-only (Appendix C of the synthesis).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Major) | The sentence claims only that no clear, systematic trend exists, and Fig. 5b shows none; the paper says any shift is below resolution or masked | no: the review's narrower statement repeated the claim | verdict raised to Supported, severity Major removed | p. 12 (the claim), pp. 16-17 ("below the experimental resolution or to be masked"), p. 19 ("no clearly resolved systematic phonon-frequency anomalies"). The bound of about 1 cm-1 stays as a note on the Abstract's "negligible" |
| E-01 (Major) | Figs. S9 and S10 show the Si change and the text reports it | partly | none; block now says the severity also rests on the absent focus and position control | — |
| E-02 (Major) | The paper says "suggests" and lists wire-substrate optical differences | yes, after adding that the Abstract drops the alternative | answered with evidence | — |
| E-07 (Major) | Discussion says "may", Conclusions "qualitatively consistent" | partly | none; the p. 5 sentence is firm and the confounds are stated nowhere as a limit | — |
| E-08 (Major) | The largest range and point-to-point steps in Fig. 4c,d are near threshold, and NbSe3 rises sharply there; the Conclusions and Abstract do not rest on "strongest" | no | severity lowered to Minor (verdict unchanged) | Fig. 4d (0.338 to 0.249 to 0.332 across 0.47-1.56 Vth is the largest swing); Fig. 5c,d; Sec. IV, p. 19, which states the depinning-linked conclusions without this sentence. All stand with the caveat that pinned-state changes are comparable in (TaSe4)2I |

B-05 (Contradicted, Minor) was also re-examined because a Contradicted verdict rests on the paper's data: points at 2.1-2.6 Vth agree within error, so the data do not exclude the upper end of "≈ 1.5-2 Vth". Changed to Partially Supported.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 rated Partially Supported, Major, though the claim as quoted holds | Supported; bound noted | group_D, synthesis | D-01 | yes |
| 2 | E-08 rated Major | Minor; moved to Section 4, pinned-state variation kept as evidence under I-1; issues renumbered | group_E, synthesis | E-08 | severity only |
| 3 | B-05 Contradicted although error bars overlap | Partially Supported | group_B, synthesis | B-05 | yes |
| 4 | C-002, C-003 described as reporting the 290 cm-1 mode's sensitivity | sentence narrowed; status corrected | group_B, citations | B-01 | no |
| 5 | Ref. 40 cited with no entry and an unread description; ref. 36 with no entry | entries C-015, C-014 added | group_E, synthesis, citations | E-01, E-09 | no |
| 6 | Torsion result quoted without its condition (one contact free) | qualifier added | groups B, E; files 01, 05; synthesis | B-01, E-01, E-02 | no |
| 7 | E-07 location listed places where the quoted words do not occur | location corrected | registry, group_E | E-07 | no |
| 8 | Reference to "the group's related preprint" | reworded as the work cited as ref. 46 | group_A | A-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source for a statement marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none unverified. Full texts not opened for C-001 to C-004, C-006, C-008, C-010 to C-012, C-014 and C-015; E-11 stays Cannot Evaluate for that reason. Supplementary Figs. S1-S12 were not available.
