# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has result error or could not open among those a finding rests on. One source could not be opened:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Langhammer et al. 1998 | metadata | could not open | — | stays unverified; no verdict or severity rests on it (E-02 rests on C-002) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources).

The record lookup matched all 10 records. The recorded quotations of C-001 to C-005 were found in the downloaded full texts, and the relevant passages were reread. The abstracts of C-006 to C-009 were fetched again from OpenAlex. C-009 supports only the description of the study, not the number the paper takes from it (F-03 stays Cannot Evaluate). Reference-record counts in Phase 1 (30 of 109 links unregistered or pointing elsewhere) agree with the saved lookup output (23 not found, 8 mismatches, one of which is a year difference only).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | 26 %, 35 %, 28 % | 26.1 %, 35.4 %, 28.1 % | 0.23/0.88; 0.23/0.65; (0.89−0.64)/0.89 | yes |
| I-1 | 16 % | 16.1 % | (0.87−0.73)/0.87 | yes |
| A-03 | 0.006 %, 0.04 % | 0.0058 %, 0.038 % | 0.0006/10.256; (10.2594−10.2555)/10.2555 | yes |
| B-04 | 4.3 K, 52 K, 0.19 %, 0.08 K | 4.32, 51.8, 0.193 %, 0.078 K | 0.004×1080; 3×1080×0.016; 0.1/51.8; 0.0015×51.8 | yes |
| D-02 | correlation about −0.5 | −0.53 | Pearson, eight (µeff, bulk Tc) pairs from Figs. S2c and 3d | yes |
| D-02 | largest moment's Tc "higher than three others" | higher than five | 0.82 K against 0.65, 0.73, 0.72, 0.78, 0.77 | no, corrected |
| C-03 | about 4 % | 4.2 % | 1/24 | yes |
| E-01 | 1.7 T | 1.66 T | 1.84×0.9 | yes |

Figures rechecked: Fig. 1 (13 red points, the 0.94 K inset), Fig. 3e, f, Fig. 3d, Fig. 4 and Fig. S2.

## 3. Quotations

All 29 claim texts were matched against the plain-text extraction: 17 exactly, 10 as words only, 2 not found (B-01, F-04). B-01 and F-04 were compared by eye and differ only through line breaks and hyphenation. The quoted numbers of the Critical and Major claims (C-01, C-03, C-04, E-03, E-04) agree with the paper.

## 4. Consistency

No differences between scrutiny blocks, synthesis table and `claims.json` after it was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | Fig. 3e marks defect sites; vacancies were identified with simulation in Ref. [8] | yes (no simulation or processing statement for these images) | arrows and boxed rows now mentioned | — |
| C-03 | The figure is an estimate, and quantification is said to be non-trivial (pp. 2–3) | yes: the paper still states "below 0.1%" and builds its conclusion on it | none | — |
| C-04 | Tc varies at nearly fixed a, and TEM shows differences | yes, I-1 | none | — |
| C-02 | The paper says perfection is inherently difficult to prove (p. 6) | yes: Fig. 1, Fig. 3 caption and p. 4 still say perfect or fully occupied, so the caveat is ignored | none | — |
| C-05 | "it seems" is a hedge; vacancies may lie below TEM detection | partly: the paper elsewhere presents that sample as fully occupied | none | — |
| A-04 | Al, Ga, Th were not used; stock was pure; substitution would change a | no | severity lowered Major → Minor; block rewritten | SI p. 10 (purity); p. 3 and Fig. 1 (lattice parameter). Al, Ga and Th allowed by these are too little to move Tc by 0.2 K; only a caveat on other elements remains |
| D-02 | Secondary phases were subtracted; the moments vary with preparation | yes, I-4 | none | — |
| E-02 | It is a cited literature statement; the counterexample is one irradiated piece | partly | irradiation now stated; verdict kept, as Tc and width were unchanged by it | — |
| E-03 | Fig. 4 holds a second Al-free sample (literature) with an upturn | no | answered with evidence: both are high-Tc; wording corrected | — |
| E-04 | Imperfections are small and Tc and Hc2 change strongly | yes (narrower form stated) | Al content wording made precise | — |
| E-06 | Offered as a picture, not a fit | yes | none | — |
| F-01 | Closing remark, no other conclusion needs it | yes; it is the summary's priority claim | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-04 ignored the stated stock purity and lattice-parameter argument | severity Minor; main problem removed, moved to minor points, later problems renumbered | group_A.md, 05_methods.md, 06_synthesis.md | A-04 | no (severity Major → Minor) |
| 2 | "Only one Al-free device" overlooked the literature Al-free curve in Fig. 4 | wording corrected | group_E.md, 05_methods.md, 06_synthesis.md | E-03, E-04 | no |
| 3 | "higher than three others" | "higher than five others" | group_D.md | D-02 | no |
| 4 | Al content given as "of one Be site" | "1–2 at.%", as Ref. [8] states it | group_E.md | E-04 | no |
| 5 | "fitted to pressure data on one sample" is not in the abstract read | "fitted to Hc2 data under pressure" | group_E.md | E-06 | no |
| 6 | "it shows that such vacancies do not by themselves give a low Tc" rests on the pairing made in Fig. 1 | said as the paper's own presentation | 06_synthesis.md | C-04 | no |

Final sweep: no source was marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (Langhammer et al.), cited by the paper for E-02; the review's description of its content is taken from C-001 and C-002, and no verdict or severity rests on it.
