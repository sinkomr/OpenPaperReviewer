# Verification log

Done in a fresh context: yes
Web access: yes (the arXiv copies downloaded for this run were read from disk; records were looked up online)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Hao et al. 2026 | full_text | error | other (qualification omitted) | patched E-01: two photons is conservative, about 1.1 corrected |
| C-002 | Wang et al. 2026 | full_text | error | other (qualification omitted) | patched E-01: 0.7 quanta at nominal loss, 1.4 is the bound |

Valid: C-003 to C-010 (8 sources). All 10 records matched in `verify_citations.py`; all 10 recorded quotations were found in the text read. Versions read are the arXiv ones noted in `citations.json`. C-004 also reports a noise figure that bears on E-01 and is now cited there.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, Fig. 4(c) 20–22 GHz | 26 points, 0.73, s.d. 0.14 | 26, 0.732, 0.144 | markers re-read from the 300 dpi render | yes |
| E-01, window effect | all 7–3 0.88; both branches 1.27; max 4.2 | 0.885; 1.264; 4.20 | 38 + 20 markers | yes |
| E-01/I-1, calibration error | 0.5 dB: ±0.14; 1 dB: +0.32/−0.25 | +0.15/−0.13; +0.32/−0.25 | (0.73+0.5)×10^(±x/10) − 0.5 − 0.73 | yes |
| E-05 | better points below about 1.3 at 1 dB | 0.76–1.26 for 0.5–0.9 | (N+0.5)×10^0.1 − 0.5 | yes |
| E-02 | 17 points, 1.83 ± 0.91 | 1.830, 0.907 (sample) | 8–2 markers at 22 GHz and above | yes |
| E-04 | a ≤ 1 − b = 0.971 | 1 − 0.0288 = 0.971 | a = 1 − b/H_off with H_off ≤ 1, re-derived from p. 4; end points of Fig. 4(a) give slope about 0.98 | yes |
| F-01 | 6.0 GHz | 6.0 | 25.6 − 19.6 | yes |
| F-02 | about 16 dB | 15.9 | −85 − (−100.9) | yes |
| C-02 | about 32.5 GHz | 32.4–32.5 | 22.8 + 9.6 to 9.7 (model mode 3 read from Fig. 1(d)) | yes, within about 0.3 GHz |

The Fig. 3 residual statistics in D-03 and the bandwidth factor re-derivation in C-04 were not recomputed (neither supports a Critical or Major finding).

## 3. Quotations

All 23 claim texts were compared with the paper's text by `build_claims.py`: 18 exact, 3 matching as words only (E-02, E-03, E-04; numbers and symbols checked by hand, verbatim), 2 not found (B-02, C-06; checked by hand: subscripts and a page break defeat the match; both verbatim). The supplement quotations in E-03 were checked against page 9 and are verbatim.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks, the synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Major) | p. 5 states the systematic limitation and reads the results conservatively; Fig. 4(c) error bars include the N_rest uncertainty | in part | answered with evidence: severity kept, because the abstract gives 0.73 without the caveat and no calibration value or uncertainty is printed | — |
| E-03 (Major) | measured and estimated losses refer to different parts (components versus cables), so nothing is inconsistent | no | "inconsistent" withdrawn and replaced by "incomplete"; confidence High to Medium; verdict and severity kept, since no value, split or plane identity is given | — |
| C-05 (Major) | the claim is "describes", not "predicts"; κ_s is independent and the source of κ_i is disclosed on p. 2 | in part | answered in I-2; severity kept, because with one fitted linewidth per trace and one gain value the gain–bandwidth behaviour is not tested; confidence High to Medium (experts may weigh "describes" differently) | — |
| F-03 (Major) | p. 5 claims only that key requirements for first-stage amplification are addressed | yes, narrower form stated | none: the abstract's wording goes further than p. 5 | — |

No severity or verdict was lowered. There is no Critical finding and no Contradicted verdict.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 said cited devices make 0.73 "a clear improvement"; C-001 and C-002 were quoted without their lower nominal or corrected values, and C-004's lower figure was left out | comparison rewritten: 0.73 is not anomalous; calibration point stands | group_E.md, ref_10/11/13.md, citations.json, 06_synthesis.md (source table) | E-01 | no |
| 2 | Calibration description called inconsistent; error bars' inclusion of N_rest uncertainty not mentioned | now "incomplete"; the paper's statement about the error bars added | group_E.md, 05_methods.md, 06_synthesis.md | E-03, E-01 | no |
| 3 | Confidence too high for judgements open to dispute | E-03 and C-05 High to Medium | group_C.md, group_E.md, 06_synthesis.md | E-03, C-05 | no (confidence only) |
| 4 | C-02 pump estimate given in the synthesis without its reading error | added | 06_synthesis.md | C-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the withdrawn statements. No source was removed.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. Not repeated in this phase and resting on the earlier record only: the web search behind "none broader" in F-01, and the record check of the paper's other references (01, part B). Published versions of the sources were not opened.
