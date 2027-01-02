# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Reference [15] of the paper | abstract | error | misattributed | Author list (copied from the paper) replaced by the Crossref record, J. J. Deng first; recorded as corrected; noted in synthesis Sec. 4; no claim depends on it |

Valid: C-001 to C-010, C-012, C-013 (12 sources).

Record lookup (`verify_citations.py`), last run: 12 match, 1 mismatch. The mismatch is C-012, whose record date is the 2002 arXiv posting of a 1999 article (checked by hand). For C-001, C-004, C-005 and C-010 the script did not find the title in the reference text; compared by hand, they agree (C-001 lacked the word "the", now added).

Sources opened or re-read in this phase: C-001 (arXiv text, appendix and Table I), C-002 (abstract), C-003 and C-004 (arXiv text, searched passages), C-005, C-007, C-008, C-010 and C-011 (abstracts via OpenAlex), C-006 (arXiv text, Table 1), C-012 and C-013 (searched passages).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-1: λAF1 differences | 0.7 and 1.2 standard errors | 0.67, 1.19 | 25.1/√(35.8²+10.5²); 46.4/√(35.8²+15²) | yes |
| C-02, C-06, I-1: λtail at 50, 20, 5 K | 0.49, 0.37, 0.28 μs⁻¹ | 0.50, 0.38, 0.28 | marker centres against right-axis ticks, 600 dpi render | corrected |
| E-06, extraction table: λtail | e.g. 0.86, 0.87, 1.01 at 350-400 K | 0.89, 0.89, 1.04 | same measurement; whole column replaced | corrected |
| C-01, I-4: tail fraction | 0.333 ± 0.001 | 0.333 | tail/(AF1+AF2+AF3+F+tail) at 5, 150, 250, 350, 400 K, e.g. 0.0433/0.1300 | yes |
| I-4: resolved sample signal above Tt | 0.16-0.175 of 0.205 | 0.159-0.174 | Atot − 0.033; 0.238 − 0.033 | yes |
| E-02: missing fraction | 15-22% | 16, 15, 20, 20, 20, 22% | 1 − (Atot − 0.033)/0.205 | yes |
| Methods, Topic 1 | resolved 58-83% of expected | 58-85% | 0.118/0.205; 0.174/0.205 | corrected |
| D-03 | 37-42% missing at 5 and 175 K | 37%, 42% | 1 − 0.130/0.205; 1 − 0.118/0.205 | yes |
| I-3: Mydosh bound | about 0.05 | 0.048 | 1.3 K/(21 K × 1.30) | yes |
| A-08: χ′ peak positions | 20-21.5 K | about 22-23.5 K | colour-matched pixel positions in a 700 dpi render of Fig. 2c | corrected |
| D-01, E-01: F statistics | 14.59, 2.14 | 14.59, 2.14 | (Δχ²/3)/(χ²₂/ndf₂) | yes |
| A-09: impurity fraction | 0.55% | 0.55% | 7 mμB/f.u. × 19.7 emu/g = 0.138 emu/g; /25 | yes |
| I-5: time offset for 20.3° | 0.2-0.3 ns | 0.20-0.33 ns | 20.3/360/f, f = 280 to 169 MHz | yes |

The Fig. 5(a) AF3 values at 300-375 K and the Table S1 amplitudes were re-checked on the page images and agree.

## 3. Quotations

All 46 claim texts were matched against the non-layout text of the paper: 43 exact, 2 as words only (A-01, F-02), 1 not found (C-01). The three were checked by hand against the layout text and are verbatim; the differences come from subscripts and two-column interleaving. Quotations from the paper in the synthesis were checked for the Critical and Major findings and agree. Quotations from C-001, C-002, C-003, C-006, C-012 and C-013 were matched against the source text.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` after the corrections (`validate_review.py`). The synthesis listed [32] as "Supports in part" for the fit form while the reference record says "Supports"; the synthesis now follows the record.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 | λF also falls below 50 K, and λAF1 peaks at Tf | yes, C-02 and C-06 | none | — |
| C-07 | The paper says "may" and asks for further study | partly; the Conclusion still states FM appears independently of glassiness | none | — |
| E-08 | Fig. 5(a) is the adopted model, Table S1 a test with a free amplitude; Fig. S1 shows one dominant band at high T | no | answered with evidence; confidence High → Medium; overstatement about AF1 removed | — |
| C-02 | The peak coincides with Tf | yes | none | — |
| A-08, C-04 | Only absence of evidence is claimed | yes; the paper's conclusions treat it as absence of a glass | none | — |
| C-05 | A static cluster component would be distinctive | yes | none | — |
| D-02 | DFT in [32] did find three site types; the paper says frequencies need not be distinct sites | partly | severity Major → Minor; "no line near 1.25 T" argument removed, since 1.40 T is as close as [32] itself accepts | Sec. IV B, p.5: "these do not need not correspond to crystallographically distinct muon stopping sites". No abstract or conclusion statement rests on the three-site count; D-01 rests on Table S1 |
| D-03, E-03 | Broad fields could remove the whole signal of some muons | yes (powder one-third) | none | — |
| D-04, D-05 | φ is declared empirical | yes; the abstract and Sec. V still claim consistency | none | — |
| D-09 | Sec. V allows coexisting environments | yes; the abstract says "homogeneous" | none | — |
| D-10 | The next sentence says the earlier reports place the shift inside the IC phase | yes; the direction assignment is still reversed | none | — |
| D-11 | A reinterpretation, worded "suggesting" | partly | kept; confidence High → Medium (rests partly on the abstract of [41]) | — |
| F-01, F-02 | Dynamics are said to need further study | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 severity above the rubric's test; dipolar-field argument overstated | Major → Minor; finding I-8 moved to the minor points | group_D, synthesis | D-02 | no (severity) |
| 2 | A-10 judged Unsupported from an abstract only; the x = 0 member of [36] is Mn-deficient Mn2−xSn | Unsupported → Cannot Evaluate; confidence Medium → Low | group_A, ref_36, synthesis, citations | A-10 | yes |
| 3 | E-08 inferred that AF1 would not rise under Table S1 values, which the table does not give | Rewritten; authors' reply added; confidence High → Medium | group_E, synthesis | E-08 | no |
| 4 | D-11 confidence High with a premise resting partly on an abstract | High → Medium | group_D, synthesis | D-11 | no |
| 5 | AC peak positions read about 1.5 K low | 22-23.5 K | group_A | A-08 | no |
| 6 | λtail values slightly low | Replaced | group_C, group_E, extraction, synthesis | C-02, C-06, E-06 | no |
| 7 | Range 58-83% | 58-85% | methods | — | no |
| 8 | Author list of [15] not that of the record | Corrected | citations, ref_15, checklist file, synthesis | — | no |
| 9 | Doubled "et al." in the sources table; verdict for [32] fit form | Fixed | synthesis | — | no |
| 10 | Citation-verification line said partial | all, as the rubric defines it | synthesis, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. The reference-triage row and the record for [15] were updated.

## 7. Outcome

Citation verification: all (raised from partial: every source in the citations table was opened and is confirmed or corrected).
Sources still unverified and the statements that rest on them: none in the citations table is unverified. Reference [27] of the paper was checked as a record only (A-12, Cannot Evaluate), and the full texts of [16] and [36] were not reached (A-12, D-12, A-10, all Cannot Evaluate). Published versions of [17], [23], [32], [35] and [42] were not opened; their arXiv versions were read.
