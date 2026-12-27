# Verification log

Done in a fresh context: yes
Web access: yes (sources were checked against the PDF and text copies downloaded in this run; records were looked up with verify_citations.py)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Liu et al., arXiv:1205.2818 | full_text | error | unsupported | dropped; C-07 re-judged without it |
| C-010 | Rogalev et al. 1997 | metadata | could not open | | kept as unverified |
| C-011 | Holroyd et al. 2004 | metadata | could not open | | kept as unverified |
| C-012 | Lee et al. 2010 | metadata | could not open | | kept as unverified |

Valid: C-001 to C-007, C-009 (8 sources). Quotations were located in the source files by text match; C-001 matches except for the µB symbol, garbled in extraction.

Access: C-001 to C-006 had been recorded as full_text. They were searched, not read in full, so they are now recorded as abstract (abstract and searched passages), in citations.json, the reference notes and Appendix B. The D-05 confidence drops from High to Medium as a result.

Record lookup: C-002, C-005, C-006, C-007 and C-008 report a year mismatch. Each compares an arXiv posting year with a journal year (or a reference without a year); authors and titles agree. C-010 and C-011 match by DOI.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, old I-1 | mean of labels 0.135; 0.11 is the σ− value only | 0.135, but 0.11 also follows from averaging the traces | peaks -0.111, -0.043 %; bounds -0.247, -0.175 %; half-widths 0.136, 0.132; mean -0.077, half-width 0.095, bound 0.172 % x 0.64 µB/% = 0.110 | no: finding withdrawn |
| C-04 | helicity-odd bound about 0.08 µB | 0.083 | (0.034 + 0.095) x 0.64 | yes |
| C-02 | about 0.19 µB per percent | 0.19 | 0.03 / 0.157 | yes |
| C-02, C-03 | SwissFEL spectrum near baseline at 3.8 to 4.4 THz | 1 to 3 % of the peak (ED Fig. 2e) | read at 300 dpi | yes |
| B-02 | amplitude ratios 1.5 to 1.8; misfit up to 1.8 | 1.5, 1.75; 0.021/0.012 = 1.75 | ED Fig. 3 extrema | yes; "equal film field" softened |
| B-05 | 3.0e-8 µB | 3.04e-8 | 4 x 0.62e-3 / (47.87 x 1822.9) + 2 x 0.27e-3 / (151.96 x 1822.9) | yes |
| C-07 | 56, 64, 75 mT | 56.4, 63.8, 75 | 42.32 K/T / (3 x 26.5) = 0.532 µB/T; 0.03 / 0.532 | yes |
| D-03 | points about 3 and 10 times below SrTiO3 | about 2.5 and 10 | Fig. 4b positions | yes |
| D-04 | six to seven orders | 6.0 to 6.7 | 0.03/3e-8, 0.16/3e-8 | yes |
| E-01 | Ti radius near 0.002 Å, about twenty times below 0.04 Å | 0.0018 Å; 22 | r² = L/(mω) at 4.1 THz; source gives 4 pm | yes |

## 3. Quotations

All 26 claim texts were matched against paper_raw.txt: 22 exact, 2 as words only (C-02, C-07), 2 not found (A-04, broken by a page boundary; E-01, hyphenation). All four were compared by hand and agree. Other quotations from the paper in the synthesis were checked against the text.

## 4. Consistency

claims.json was rebuilt from the registry and the blocks after the changes; no problem reported. Appendix A of the synthesis was updated to match (C-04, C-07, D-03, D-05).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (was Major) | "Averaging together" means averaging the two traces, not the two labels | no | verdict lowered to Supported | p.8 and Fig. 3d: both traces are plotted and their average gives 0.11 µB; a helicity-odd combination gives a smaller number, so the limit holds either way (reviewer estimate) |
| C-07 (was Major, Unsupported) | It is a static equivalent, defined as the field that would produce the moment; nothing is built on it | partly | verdict to Partially Supported, severity to Minor | p.9 "we can calculate the external field which would produce our maximum possible moments"; the abstract and p.11 do not use it |
| D-03 (was Major) | The waveforms are acknowledged to differ and no precise match is claimed | no | severity to Minor | p.10-11 "a precise match with bulk SrTiO3 results is not expected"; no conclusion rests on the ranking |
| C-02 | The envelope is simulated from the actual internal fields; IFE fits give a similar bound | partly | none | p.8 gives no simulated amplitude; the IFE bound does not test phonon motion |
| C-03 | Same as C-02 | partly | none | |
| E-01 | The L2 null was recorded with the diffraction; drives are stated to differ | yes, now stated | none | |
| E-02 | p.11 says such signals may arise from moments below the XMCD sensitivity | no | answered in the block and synthesis; kept | the conclusion does not carry the drive mismatch |
| E-03 | p.11 exempts systems with a distinctive coupling | partly | none | the statement still generalizes from one film |
| A-04 | The substrate trace is in the Supplemental | yes | none | not available to judge |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | L2 limit said not to match its figure, 0.11 shown only for σ− | Finding withdrawn; kept as a minor clarification | group_C, group_E, 05, 06 | C-04, E-01 | C-04 Partially Supported/Major to Supported |
| 2 | EuO study used for a tens-of-picoseconds 4f response; its 76 ps is heating-driven demagnetization beside a faster enhancement | Source removed | group_C, 01, 02, 05, 06, ref_liu, citations | C-07 | with 3 |
| 3 | C-07 rated Major though no conclusion uses the number | Re-judged | group_C, 05, 06 | C-07 | Unsupported/Major to Partially Supported/Minor |
| 4 | D-03 rated Major despite the paper's caveat | Severity lowered | group_D, 06 | D-03 | severity only |
| 5 | Access overstated for six sources | Set to abstract | citations, 04, 06 | D-05 | confidence only |
| 6 | "Equal film field" and "a linear oscillator cannot do this" too strong | Softened, condition stated | group_B, 05, 06 | B-02 | no |
| 7 | D-06 said the preprint discusses no comparison with theory | Reworded | group_D | D-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error; C-008 appears only where its removal is recorded.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-010 (the L2 calibration, C-04) and C-011 (the M5 calibration, C-02): the µB values of both XMCD limits are taken as the paper states them. C-012 (A-02, B-02): the film's transitions and TO2 frequency near 4.5 THz. No Contradicted verdict or Critical severity rests on any of them.
