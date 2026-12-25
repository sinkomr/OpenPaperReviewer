# Verification log

Done in a fresh context: yes (a separate agent with the phase files, review folder, paper, downloaded sources and calculation code, not the reasoning that produced them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Schmidt et al. 1998 | full_text | error | unsupported | D-01 cited it for modes with B ∥ c; it treats B ⊥ c only. Sentence narrowed; verdict rests on the paper and the calculation |
| C-008 | Palme et al. 1990 | metadata | could not open | — | stays unverified; D-04, D-05, D-07 mark it |
| C-010 | Publisher Correction to Kim et al. 2020 | metadata | could not open | — | stays unverified; background reference only |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-009 (7 sources). C-002, the outside source behind the Major finding F-02, was re-read in the downloaded arXiv text. Quotations of C-001, C-003 and C-004 were matched in the downloaded files, and those of C-005, C-006, C-007 and C-009 against OpenAlex abstracts. The record lookup matched nine of ten entries; C-010 returned HTTP 429 and was confirmed through OpenAlex. No other outside source was found in phases 1-6 without a table entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-1 | at least 6, 17 times | 5.9, 16.7 | 1/0.17, 1/0.06 | yes |
| C-04, I-1 | about 11 with 5-7 T average | 11.1 as magnitude, but only the negative side | 1/0.09; positive side 1/0.01 = 100 | statement replaced |
| C-04 | 4% of active peak | 4.2% | 0.2/4.79; bump and dip re-read on a 300 dpi render of Fig. 2b | yes |
| D-01 | ratio 2 to 4; 1.8 at 5 T | 2.0-4.0; 1.8 | 160/81, 204/50; 13.996×2.085×5 = 146, /81 | yes |
| D-01, D-02 | dark/active ≤ 0.005; powder ≤ 0.003 | 0.0046; 0.0023 | code re-run (run.py) | yes |
| D-01 | field at 0-90° to c | 11.4-90° | angles listed by the run | corrected |
| D-03 | 65.2 GHz | 65.2 | 56(sec 5.1° − 1) = 0.2226 K; 1.5√(9.8×0.4443) = 3.130 K | yes |
| D-04 | d ≈ 0.62 K | 0.62 | (101/20.84/1.5)²/9.8 − 0.444 | yes |
| D-09 | about 80 GHz | 80 | √(221.5² − 207²) | yes |
| B-02 | 22% dip | 22% | 1 − exp(−1.92×0.13) | yes |
| A-03 | 37.5 GHz, 11%, 21 ps | same | 2.355/(2π·10 ps); exp(−21²/200); 2×2.43×1.3 mm/c | yes |

Check of the calculation behind D-01 and D-02: the code was read and re-run. A control run shows that it can give a dark channel: other/active at the line is about 0.9 at 0.05 T (gap 160 GHz) and 0.25 at 1 T for c ⊥ B. At 2 T and 101 GHz it gives 0.02 or less, of the order of the paper's S2 value (0.012). It remains a classical calculation with two starting states and one linewidth, at 5.5 and 7 T only.

## 3. Quotations

All 31 claim texts were matched against the paper text: 28 exactly, F-03 as words only, C-03 and F-04 not found (line breaks and hyphenation in the extracted text). These three were compared by hand. C-03 and F-03 are verbatim; F-04 lacked a comma after "[62]" (corrected). The C-04 quotation from pp. 3 and 16 was checked by hand. Other quotations in minor blocks were spot-checked only.

## 4. Consistency

No verdict, severity or confidence differed between scrutiny blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (I-1) | Line-center ratios are all within 0.04; negative dark absorption is unphysical, and the 5-7 T average has an upper side of +0.01 | partly | answered with evidence: the positive side still reaches +0.13 at single fields and +0.06 over 5.5-7 T. Verdict and severity kept (Major: the headline number must be weakened; the systematic of pp. 3 and 16 is dropped by the abstract and §7). Confidence High to Medium | — |
| F-02 (I-2) | Abstract and §7 name the Zeeman-gap condition just before "thus"; §6 states it and excludes lattice-tied handedness | partly (§6 was noted) | answered with evidence: the final sentence says "in antiferromagnets" without restriction. Verdict and severity kept (Major: a narrower form stands; the §6 caveat is dropped by the conclusion). Confidence High to Medium | — |

No Critical finding and no Contradicted verdict. No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-004 cited for B ∥ c modes | narrowed; source status corrected | group_D, citations.json, synthesis | D-01 | no |
| 2 | "About 11 with the 5-7 T average" omitted that only the negative excursion gives it | replaced by the two-sided statement; authors' reply added | synthesis, group_C | C-04 | no (confidence High to Medium) |
| 3 | No reply to the authors' conditioning sentences | added | group_F, synthesis table | F-02 | no (confidence High to Medium) |
| 4 | Calculation angles given as 0-90° | 11-90°; control and integrated ratio noted | group_D | D-01, D-02 | no |
| 5 | Claim text F-04 missing a comma | restored | registry, group_F | F-04 | no |
| 6 | C-010 described as "Correction"; limits did not say the code is absent | updated | citations.json, synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (the 98.5 GHz single-crystal gap, used in D-04, D-05 and D-07; the paper's own S1 gives a consistent value from another source's fit) and C-010 (existence of a correction to background reference [16]). No Critical or Major finding rests on either.
