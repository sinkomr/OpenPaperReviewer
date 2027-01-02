# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review's output, not its reasoning)
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 12 of 12 DOIs in the draft table matched; ref. 69, added here, also matched.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Singha et al., Sci. Adv. 9, eadh0145 (ref. 61) | full_text (published) | error in the review's description: the draft said no CDW gap is reported; the source reports a partial gap opening | unsupported | corrected; E-07 re-judged; ref_61.md, synthesis and citation entry rewritten |

Valid: C-001 to C-007, C-009 to C-012, C-013 (ref. 69, arXiv:2009.00620, opened in this phase) (12 sources). C-001 and C-012 are abstracts only; their quotations were matched against the abstracts fetched again from OpenAlex. The other quotations were matched against the text files by script.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2, E-10: x = 0.05 estimate at 0.3/0.5/1/1.5 T | 1.2/1.4/0.6/0.25 Ω cm | 1.1/1.2/0.4/0.2 | 5·B·ρ/ρ0, ρ/ρ0 = 0.75/0.49/0.08/0.026 digitized from Fig. 4a | roughly; replaced by recomputed values |
| I-2: x = 0.05 observed | 1.45/0.9/0.1/0.0 | 1.3/1.0/0.15/0.0 (peak 1.45) | pixel reading of Fig. 5 | within reading error; replaced |
| I-2, E-10: x = 0.34 estimate and observed | 0.37/0.26/0.18 vs 0.37/0.25/0.12 at 1.5/3/5 T | 0.25/0.36/0.27/0.18/0.16 vs 0.13/0.37/0.29/0.15/0.06 at 0.5/1.5/3/5/8 T | 0.45·B·ρ/ρ0, ρ/ρ0 = 1.12/0.53/0.20/0.09/0.045 from Fig. 4c | at the three fields given, yes; the draft left out fields where the estimate is off by a factor of 2 to 3; added |
| I-2, E-05: mobility-only Hall value | about 40 Ω cm at 8 T | 40 | 5 Ω cm/T × 8 T (one carrier type, fixed n) | yes |
| Synthesis plain language | up to about two thousand times | about 1,700 | 1/(1 − 0.9994) | no; corrected |
| C-10 | 1.7×10^5 % | 1.67×10^5 % | 0.9994/0.0006 | yes |
| C-12 | about 99.3 % | 99.29 % | 140/141 | yes |
| D-03, I-4 | ratios 1.9/1.9/1.9 from Fig. 4 | 1.84/1.86/1.87 | 0.79/0.43; 0.065/0.035; 0.43/0.23 | yes |
| D-02, I-4: Fig. 2b–2e | 1.9/1.6/1.6–1.9/1.15 | 1.87/1.62/1.82/1.14 | pixel radii of Fig. 2 | yes |
| C-03 | 2 K → 5 K peak heights | agree | Fig. 1b enlarged | yes |
| C-04 | turnover fields 3/1.5/0.45/2.5/1.7/3.5 T | agree | Fig. 1b enlarged | yes |
| E-01, D-08 | TN 2.01 and 2.04 K (x = 0.10, 0) | agree | ref. 60 preprint text | yes |
| E-07 (ref. 61) | 2.4 and 0.85 meV | agree | published text | yes |

## 3. Quotations

All 44 claim texts were matched against the paper text by `build_claims.py`: 43 exact. E-09 was not matched by script and was checked by hand on p. 15; it differs only by a hyphen lost at a line break.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks; the synthesis table was updated for C-04, D-03, E-07, E-10 and E-13. Group summaries C and E were recounted.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | "More isotropic" is meant in MR percent, where x = 0.34 and 0.44 spread less with angle than x = 0.12 | partly | severity lowered, Major to Minor | Fig. 4b to 4d and p. 13; isotropy at high x and the large anisotropy at x = 0.05 survive; the effect on the magnetic correlation stays under D-07 |
| D-07 | "In line with" is a qualitative statement; x = 0.05 and high x behave as ref. 60 suggests | yes | none | — |
| E-01 | Large MR persists at 5 K, above TN | yes | none; persistence above TN does not exclude short-range spin scattering | — |
| E-05 | Worded "very likely", and Fig. 5 shows a large change in carriers | yes | none | — |
| E-07 | Ref. 61 does report CDW gap opening over part of the Fermi surface, and the paper says "gap or partially gap" | no: the draft misread ref. 61 | verdict raised to Supported; no severity | p. 14; refs. 61 and 69 opened |
| E-09 | CDW gaps are reported in related compounds and p. 14 calls the gap "possible" | partly | answered with evidence (refs. 61, 69 added); verdict and severity kept, since p. 15 asserts the window and no gap is measured here | — |
| E-10 | The non-linear features do appear where MR sets in; "anomalous" describes their shape | partly | verdict changed, Unsupported to Partially Supported; Major kept | Fig. 5 and Fig. 1b; the narrower statement is the one E-11 supports |
| E-12 | A pure mobility change cannot give the collapse of the Hall signal | yes | none | — |
| E-13 | The sentence is only corroboration | no | severity lowered, Major to Minor | p. 16: the argument rests on the paper's own Fig. 5 (preceding sentences); dropping the attribution leaves E-12 as judged |

Contradicted verdicts:

- C-03 kept. The reply that the dip "broadens" does not give strong suppression: depths at 5 K are unchanged for x = 0.50, 0.34, 0.24 and 0.19.
- C-04 changed to Partially Supported (Medium). The trend holds from x = 0.34 upward, with one exception, and the peak field is only a proxy for the onset of the negative component. Severity stays Minor.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 61 said to report no CDW gap | partial gap recorded; ref. 69 opened and added | group_E, group_F, ref_61, ref_69, 01, synthesis, citations.json | E-07, E-09 | E-07 yes (Partially Supported/Major to Supported) |
| 2 | "Anomalous Hall" claim Unsupported although its observational part holds | narrower statement credited | group_E, synthesis | E-10 | yes |
| 3 | Hall estimate shown only where it fits; some values off | recomputed, more fields, limits stated; I-2 title softened | group_E, synthesis | E-10, E-12 | see 2 |
| 4 | C-04 Contradicted although a narrower form holds | Partially Supported | group_C, synthesis | C-04 | yes |
| 5 | D-03 and E-13 rated Major | Minor | group_D, group_E, synthesis | D-03, E-13 | severity only |
| 6 | "two thousand times" | "1,700 times" | synthesis | — | no |
| 7 | Empty "Would settle it" line; ref. 61 described in F-02 as proposing another origin | filled; reworded | group_D, group_F | D-04, F-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the wrong description of ref. 61.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those cited. Refs. 50 and 78 were read as abstracts only (A-02; the alternative named in E-01 and E-05). Most others were read as preprints. The supplement and the published version of the paper were not seen. Background references not on the reading list, and ref. 70 (named in B-04), were not opened; no finding rests on them. Values read from figures and the one-carrier Hall estimate remain approximate.
