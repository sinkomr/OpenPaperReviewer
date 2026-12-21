# Verification log

Done in a fresh context: no (this tool exposed no sub-agent facility, so the whole method, including Phase 7, was run by the single agent that wrote the review; checks 3 and 4 below were done by script to reduce the effect of remembering the reasoning).
Web access: yes

## 1. Sources

No source was found to be misattributed, unsupported or nonexistent. One could not be opened beyond its record.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Feigel'man and Larkin, Chem. Phys. 235, 107 (1998) [ref. 71] | metadata | could not open | none | status unverified; the formula E_C* = E_C exp(-π G_A/4) attributed to it by the paper stays marked unverified in F-01 and the synthesis. No Contradicted or Critical verdict rests on it |

Valid (confirmed at abstract level): C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-010, C-011, C-012 (11 sources). No full text was opened for any source. During Phase 1 the reviewer's own first DOI guess for [71] returned a different paper; this was a lookup error, caught by `verify_citations.py`, and the correct DOI was then used. Records for 22 other references in the paper's list were checked for matching (all matched; Palstra and Kim-Lee titles contained markup and were compared by hand).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, C-03 | RQ = h/4e² = 6453 Ω | 6453.2 Ω | 6.62607e-34 / (4 × (1.602177e-19)²) = 6.62607e-34 / 1.02679e-37 | yes |
| C-03 | 3980 Ω = 0.617 RQ | 0.6168 | 3980 / 6453.2 | yes |
| B-04 | 6.8 kΩ = 1.054 RQ (5% excess) | 1.0537 | 6800 / 6453.2 | yes |
| D-01 | 1.75 × 3980 = 6965 Ω = 1.08 RQ | 6965 Ω; 1.079 RQ | 1.75 × 3980; 6965 / 6453.2 | yes (the 1.75 value is read from Fig. 3e) |
| A-03 | Tc/TBKT = 14% | 1.2/1.05 = 1.143 | | yes |
| C-05 | window factor 3.7 in T, 0.57 decades | 1.1/0.3 = 3.67; log10 = 0.564 | | yes |
| D-06, Topic 6 | 200 nA × 4 kΩ dissipates 1.6e-10 W | (2e-7)² × 4000 = 1.6e-10 | | yes |
| C-06 | zν = 2.3 within quantum-percolation 2.4 ± 0.2 | 2.3 is 0.5σ from 2.4 | | yes |
| C-06 | dirty boson: z = d = 2, ν ≥ 2/d = 1, so zν ≥ 2 | 2.3 allowed (ν = 1.15) | | yes |
| C-02 | Fig. 2b crossing near 0.37-0.38 T vs 0.345 T | ~8-10% above | (0.375 - 0.345)/0.345 = 8.7% | yes (read from a 220 dpi render of Fig. 2b) |

## 3. Quotations

All 43 claim texts were compared by script against `paper.txt` after normalizing whitespace, hyphenation and Unicode math characters; 42 matched as continuous strings. F-01 (a quotation that skips garbled equation fragments in the extracted text, marked [...]) was checked piece by piece against the text and the rendered page 8; every piece matches. Locations were checked against the page and section headings. The quotes in `citations.json` are taken from the abstract text read for each source. Superscript and subscript formatting is rendered as plain text, noted in the registry.

## 4. Consistency

A script compared the verdict, severity and confidence of all 43 claims between `claims.json`, the scrutiny files and the synthesis table: no differences. Headline severities follow the rule (Unsupported headline: Critical; Partially Supported headline: Major; Cannot Evaluate headline: Major).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-02 / G-01 (Critical) | The paper says phase fluctuations are 'consistent with' the data and cites the pseudogap analogy; the T*-Tc separation is a standard sign of low stiffness, and the authors explicitly say T* marks the onset of a "fluctuating correlated regime" | Yes, in B-02: the claim says 'establishes'; the 'consistent with' reading is credited as the strongest reading | none; verdicts stand because the abstract and title say 'establish' |
| C-03 / C-04 (Rc = normal-state resistance) | The authors already say Rc need not be universal and Rc ≈ RN would not matter if the transition is bosonic | Partly: the review says equality with RN removes the diagnostic value, not that the transition is not bosonic | answered with evidence (C-008); verdict Partially Supported kept |
| C-12 / D-03 ([67]) | Ref. [67] is about phase fluctuations in granular materials; a superconducting version applies | Yes: the source is a normal metal [C-001]; abstract only was opened, so the opposite (a pairing version) was not tested | confidence kept at Medium |
| D-06 / D-07 (heating) | The large-bias plateau stays at exactly Rc over a wide current range, which a simple heating effect would not produce | Partly: Fig. 3e shows the value is flat to ~6 K, equal to the normal state, so heating to a few K gives the same number; the paper gives no electron-temperature estimate | none; recorded as the question that settles it |
| C-05 (zν) | The collapse is clean over the window and the number agrees with quantum percolation | Yes: the review credits the collapse and criticizes only the missing uncertainty and non-uniqueness | none |
| E-03 | The authors state that Zeeman and orbital couplings differ and still give the same exponent | Yes, in E-02/E-03 | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Early draft text in B-01 contained a garbled cross-reference and a self-contradicting phrase ("not unavailable") | Reworded | claims data (regenerated 03_scrutiny) | B-01 | no |
| 2 | A draft sentence in C-05 claimed that an exponent within ±0.5 can usually collapse such a window, which had no source | Replaced by the narrower statement that a half-decade window gives limited leverage and sensitivity is not shown | 03_scrutiny/group_C.md | C-05 | no |
| 3 | Methods draft cited JCGM and FAIR sources that were not opened | Removed the source mentions; left as matters of logic / standard practice | 05_methods.md | none | no |
| 4 | F-01 quotation contained garbled equation characters | Replaced by a quotation with [...] | 02, 03, claims.json | F-01 | no |
| 5 | Phase 1 background-reference paragraph first overstated which records had been examined | Corrected to state which were checked and which were not | 01_checklist_and_references.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked), and ref. [71] appears only as unverified.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (ref. [71]); F-01 and the formula E_C* = E_C exp(-π G_A/4) attributed to it. Also, all other sources were read at abstract level only, so literature-based statements carry Medium confidence at best.
