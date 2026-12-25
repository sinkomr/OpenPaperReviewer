# Verification log

Done in a fresh context: yes
Web access: yes

Verifier: Claude Sonnet 5.6 (claude-sonnet-5-6), session effort medium, the same entry as in `run.json`.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Damascelli et al. 2003 | full_text | error | unsupported | B-06 gave "about 2 eV" from it; now "of the order of the charge-transfer energy". Argument unchanged. |
| C-012 | Nagai et al. 2023 | abstract | error | unsupported | Methods Topic 2 cited it for a dose and pumped-optics standard the abstract does not state; citation removed there, marked as reviewer judgement. Other uses stand. |

Valid: C-001, C-003 to C-011, C-013 to C-015, C-017 to C-019 (16 sources). Records of all 18 match after adding the year to C-007 and C-017 and the authors to C-018. C-015 (Novelli et al., cited in Phase 4 without an entry) was added. Quotations of sources read as abstracts were compared with the OpenAlex or arXiv records; those of C-001, C-002, C-005, C-007, C-013 and C-017 also with the downloaded text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-03, summary | about 4.6 times F* doping | 4.6 | 16.5 x 0.35 eV / 3.1 eV / 12 = 0.155 per site; / 0.0335 | yes |
| E-03 | about 52 percent of linear line at 4.16 | 0.51-0.52 | 0.92 / 1.79, pixel reading of Fig. S14B | yes |
| E-03 (added) | mid-IR roughly doubles from F* to 4.16 | 1.97 | 0.92 / 0.47, pixel reading | yes |
| D-03 | slopes 0.034 and 0.014 per mJ/cm2 | 0.032-0.037 and 0.014 | (0.160-0.152)/0.25 to 0.22; (0.152-0.138)/1.01 | yes, within reading error |
| A-03, D-05 | 0.027 per Cu; 0.12 is 3.6 times F* | 0.0267; 3.6 | 8.56e-4 / (4.97e-19 x 6.15e-6) / 1.05e22; 0.12/0.0335 | yes |
| D-08 | at least 1.4 times | 1.46 | 0.0335 / 0.023 | yes |
| A-02 | 1.28 TW/cm2 | 1.28 | 0.5 x 3e8 x 8.854e-12 x (3.1e9)^2 | yes |
| C-06 | 10.5; 9 to 13 | 10.5; 8.9, 13.2 | 4 x 162/61.5; f = 0.38 | yes |
| B-07 | roughly 3 eV | 2.9 | 2.2 + 0.35 + 0.35 (rough, assumption stated) | yes |

## 3. Quotations

All 43 claim texts were matched against the paper text: 39 exact, 1 as words only (F-06), 3 not found (C-04, C-07, E-06). The four were checked by hand; the differences come from line-break hyphenation, symbols and an interleaved figure caption. In-block quotations from the paper used by Critical and Major findings were spot-checked (D-02, E-04, F-07) and agree.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis table was updated for the four changed verdicts; no other difference was found. Every Critical or Major claim sits in exactly one issue heading. The headline list in `00_extraction.md` omitted B-06 and mislabelled B-05.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| G-01 | Reflectivity, a common F* in HHG and the cluster spectra together point to reconstruction | partly | answered with evidence (Fig. 3B maxima differ); Critical kept | — |
| G-02 | HHG clearly responds to photodoping | yes: that is not evidence of reconstruction | none; Critical kept | — |
| B-06 | Model and semiclassics reproduce saturation at the band edge | yes | none; Major kept | — |
| B-07 | [25-27] establish the scale | yes, two read in full; [25] abstract only | none; Major kept, Medium confidence | — |
| D-02 | A second component is needed above F* | yes | none; Major kept | — |
| D-03 | R(E0) does leave the linear line above F* | no | verdict lowered to Partially Supported | Fig. S13C: the deviation is real; abruptness and screening still unshown, so Major stays |
| D-07 | Heating and screening cannot create a resonance | yes (D-04) | none; Major kept | — |
| E-03 | Mid-IR keeps rising while HHG is flat | no | verdict lowered to Partially Supported | Figs. 3B, S14B: mid-IR doubles from F* to 4.16, so saturation is not the whole cause; "minor" still unshown, so Major stays |
| E-04 | Fitted tau trends are unphysical; model turnover moves with drive energy, experiment's does not | partly | answered with evidence (Fig. 3B maxima); Major kept | — |
| E-05 | Two independent probes share F* | yes | none; Major kept | — |
| F-03 | App. E states L = 14, 16 convergence | yes: Fig. S19 is unpumped only | none; Major kept | — |
| F-06 | Only a qualitative trend is claimed | yes: magnitudes and dose mapping | none; Major kept | — |
| F-07 | Counting argument, with a broader 2D crossover as observed | yes | none; Major kept | — |
| G-03 | A Mott gap exists only through interactions | yes: tunability is not isolated from ordinary carrier effects | none; Major kept | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 strongest reading held a narrower claim but verdict was Unsupported | Partially Supported; confidence High to Medium | group_D, synthesis | D-03 | yes |
| 2 | E-03 the same, and the mid-IR rise above F* was not weighed | Partially Supported; confidence High to Medium | group_E, group_G, synthesis | E-03, G-01 | yes |
| 3 | D-06 judged Unsupported from abstracts that do not settle it | Cannot Evaluate | group_D, synthesis | D-06 | yes |
| 4 | C-06 strongest reading held a narrower claim but verdict was Unsupported | Partially Supported | group_C, synthesis | C-06 | yes |
| 5 | C-002 and C-012 attributions (section 1) | patched | group_B, methods, citations | B-06 | no |
| 6 | Paper's common-F* argument not addressed | Fig. 3B maxima added | group_E, group_G | E-04, G-01 | no |
| 7 | F-07 referred to "cited theory on 2D"; the passage cites none | reworded | group_F | F-07 | no |
| 8 | [39] listed as unread with no citation entry | read in part, C-015 added | ref_39, citations, group_D, synthesis | D-08 | no |
| 9 | Reference files lacked template fields | completed | 04_references | none | no |
| 10 | Methods benchmarks without source not marked | marked as judgement | 05_methods | none | no |
| 11 | Source records, truncated quotations, `used_for`, headline list, small wording | fixed | citations, 00_extraction, groups B and E, synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none marked unverified. Limits: sources with access `abstract` in `citations.json` were read as abstracts only; the full texts of [12], [25], [38] and [44] were not read, so D-06 is Cannot Evaluate and B-07 is Medium confidence. The paper's reference [36] was not opened and no statement of the review rests on it, so the "highest amplification" comparison (C-05) is not exhaustive.
