# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records of C-001 to C-012 (there is no C-010) were looked up with `verify_citations.py`: one lookup failed transiently on the first pass and all 11 matched on the second (C-009 carries a publisher correction, not read). Supporting quotations were compared with the saved source texts or, for C-004 to C-006, with abstracts fetched again from OpenAlex. No source was in error.

C-009: the recorded quotation was only the paper's title; replaced by a sentence from the text that supports the statement (status unchanged).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 to C-017 | Paper refs. 30, 32, 33, 39, 40 | metadata | could not open (not attempted beyond the record) | — | listed as unverified; no verdict rests on them |

The review's wording about refs. 39 and 40 ("oxygen at grain boundaries ... an established observation cited by the paper") did not match what the paper cites them for and was rewritten. The range of background references named as "checked as records only" in the synthesis is triage, not use, and has no separate entries.

Valid: C-001 to C-009, C-011, C-012 (11 sources).

Unsourced recall: a bulk diffusivity used under A-07 was removed and replaced by evidence from Fig. 2; the 16O2 and 32S masses (A-09) and the bulk Nb Tc (C-02) are now marked as recalled and unchecked.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, I-2: 18O, as-received at 200/220/240 s | 320/120/40 a.u. | 324/123/about 50 | colour digitization of Fig. 2a at 600 dpi | yes |
| A-01, I-2: 18O, milled | 380/350/250 a.u. | 382/353/about 240 | same, Fig. 2b | yes |
| A-07, I-1: passivated against as-received 18O | about 100 times | about 80 to 300 times (100–200 s) | 324/4, 606/2 | wording corrected |
| D-07, I-5: 1/Qi, resonator A | 7.8, 10.8, 11.9e-6 | same | 1/1.29e5, 1/9.3e4, 1/8.4e4 | yes |
| D-07: excess loss, low and high power | 4.1e-6, 1.4e-6 | 4.15e-6, 1.44e-6 | 11.9−7.75; 6.99−5.56 | yes |
| D-08: saturable share | 15–41 % | 15–41 % | 1 − Qlow/Qhigh for 5.6/6.6 and 8.4/14.3 | yes |
| D-05: spread at low power | about three times | 3.05 | 122/40 | yes |
| E-04: interface S peak ratio | 2–3 | about 2.4 | 1350/570 | yes |
| A-04: quadrature sum | 31 nm | 31.4 nm | sqrt(25² + 19²) | yes |
| B-02: roughness reduction | 71 % | 71 % | 1 − 0.6/2.1 | yes |
| B-09: thickness, Fig. 4a and 5a, as-received | 152 and 112 nm | about 153 and 115 nm | film height over scale bar | yes |

## 3. Quotations

All 41 claim texts were matched against `paper_raw.txt`: 31 exact, 5 as words only (A-05, A-06, C-02, D-02, E-06), 5 not found (C-01, D-03, D-04, E-02, E-05). The ten were compared by hand with the text; they differ only in superscripts, symbols and line-break hyphenation. The quotations in the D-01 and E-04 blocks and their locations are correct.

## 4. Consistency

Before correction, blocks, synthesis table and `claims.json` agreed. `claims.json` was rebuilt from the blocks after the changes below. All ten Major findings appear in synthesis issues I-1 to I-6, and all eleven headline claims appear in Section 9.

## 5. Defence pass

Figures checked by eye: Figs. 2, 4, 5, 6 and S8.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The EDS O line of Fig. 4c is gone in Fig. 4g, and Table III gives 0.8. | yes, in A-01 and I-2 | none; stays Major | — |
| A-07 | (NH4)2S is known to suppress InP oxide [C-003], and Table III gives 0.2 at the interface. | yes, the low interfacial O is granted; the film-wide O and C difference remains | answered with evidence from Fig. 2 instead of recall | — |
| B-04 | The claim is about where O goes, and Table IV and Fig. 4g show it in the defects. | yes, localization is granted; increased incorporation is not shown | none; stays Major | — |
| C-02 | The difference in Tc and in damage is large. | yes, granted for these films; one film each, deposition not matched | none; stays Major | — |
| D-01 | App. E.3 means that lithography geometry, dose and developer were held nominally constant. | yes, granted in D-01; this does not show that the surface under the Nb is the characterized one, and passivated chips had an extra bake | extra bake added; stays Unsupported, Major | — |
| D-05 | "Comparable" means that neither treatment improved Qi. | yes, that narrower form is stated | none; stays Major | — |
| D-07 | The abstract says "suggest", and Sec. III says only that loss is not limited solely by amorphous oxide. | yes; the abstract is stronger than that narrower form | wording that assigned the loss differences to preparation corrected; stays Major | — |
| D-09 | The abstract says "likely" and names candidates only. | yes; no measurement tests any of them | none; stays Major | — |
| D-10 | "Can" needs only one instance, and the milled chip is below the control at all three positions. | partly | added the three-position comparison; stays Major, since one chip does not isolate milling | — |
| E-04 | Sulfur is present in the controls too, so passivation does not introduce a new species. | yes; presence does not give equal interfacial amounts (Fig. 2) | none; stays Major | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-09 judged Contradicted although the two STEM figures disagree with each other and bracket 130 nm | Cannot Evaluate; severity stays Minor | group_B, synthesis, claims.json | B-09 | yes |
| 2 | A-07 leaned on a recalled diffusivity; "about 100 times" understated and loose | replaced by the trend and ratios read from Fig. 2 | group_A, synthesis, 05_methods | A-07 | no |
| 3 | D-07 and I-5 said preparation moves the loss, against I-4 (chip scatter unmeasured) | stated as differences between single chips | group_D, synthesis | D-07 | no |
| 4 | Refs. 39 and 40 misdescribed | rewritten; added to citations | group_B, citations.json | B-04 | no |
| 5 | Unopened paper refs. and recalled values not listed or marked | C-013 to C-017 added; recalled values marked | citations.json, group_A, group_C, synthesis | A-07, A-09, B-03, B-04, C-02 | no |
| 6 | Omissions favourable to each side in D-01 and D-10 | extra dehydration bake; three-position comparison | group_D, synthesis | D-01, D-10 | no |
| 7 | C-009 quotation was the title | replaced | citations.json | D-11 | no |

Final sweep: no source is marked as an error; a search of the phase files found no remaining use of the removed diffusivity or of the old B-09 verdict.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 to C-017 (paper refs. 30, 32, 33, 39, 40), named only as references the paper cites; no verdict rests on them. The correction notice to C-009 was not read; it bears on D-11 (Supported) only if it changes the formulae used. Recalled values: isotopic masses (A-09), bulk Nb Tc (C-02).
