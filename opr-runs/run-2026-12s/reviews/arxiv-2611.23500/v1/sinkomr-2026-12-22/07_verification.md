# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the review files and the paper, without the reasoning that produced them)
Web access: yes (some hosts refused by the network settings; not worked around)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Oka et al. 1993, VO2(B) | metadata | could not open | | stays unverified; an unsourced statement about its content was removed from A-04 and the Ref. [60] file |
| C-007 | Ebbinghaus et al. 2004 | metadata | could not open (repository host refused) | | stays unverified; B-07 stays at Low confidence |
| C-008 | Reehuis et al. 2003 | metadata | could not open (repository host refused) | | added to the table; unverified |
| C-012 | Shrivastava and Nagarajan 2020 | abstract | error | unsupported | F-02 had cited it for sol-gel samples lacking the transitions; F-02 reworded; status corrected |
| C-013 | Prabhu et al. 2011 | metadata | could not open | | added; unverified; only the title is relied on |
| C-015 | Singh et al. 2016 | metadata | could not open | | added; unverified; only the title is relied on |
| C-016 | McCusker et al. 1999 | abstract | could not open (recommendations not read) | | stays unverified; used only for the checklist and methods, marked as judgement |

Valid: C-001, C-002, C-003, C-004, C-005, C-009, C-010, C-011, C-014, C-017 (10 sources; C-017 added in this phase). Quotations were matched against the downloaded full texts (C-001 to C-005, C-014), the OpenAlex abstracts (C-009 to C-012) and the arXiv abstract page (C-017). Record lookup with verify_citations.py: 13 of 13 original entries matched; titles for C-001, C-009 and C-012 compared by hand. The entries added in this phase were matched in the reference-list lookup (C-008, C-013, C-015) or read on arXiv (C-017). A final lookup of the finished table matched 17 of 17.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03, B-04, I-5 | 12.5 % of V in VO2; same share of Zn unaccounted | 12.5 % | (0.093/82.94)/(0.907/231.26) = 0.286; 0.286/2.286; 1 - 2/2.286 | yes |
| A-04 | free-spin term about 2e-3 emu/mol at 10 K | 2.3e-3 | 0.375 x 0.0625 / 10 (unpaired share assumed) | yes |
| A-05 | about 1.5 times at 100 K | 1.50 | 1.87/1.24, read from Figs. S2 and 2a | yes |
| C-03 | χ'' ratios 1 : 1.9 : 2.6; 0.03 expected at 105 Hz | 1 : 1.89 : 2.56; 0.029 | 0.17/0.09, 0.23/0.09, 0.09 x 105/330 | yes |
| C-02 | 0.0071 | 0.0071 | 0.45/(10.88 x ln 330) | yes |
| C-04 | 137 meV | 136.9 meV | ln 330 / (1/10.88 - 1/11.33) = 1588 K | yes |
| C-05 | 5 % in µeff, 0.14 µB | 0.14 | 2.76 x 0.05 | yes |
| D-10 | 0.13 ps; 5.1 ps | 0.132 ps; 5.09 ps | ħ/5 meV; ħ/(kB x 1.5 K) | yes |
| D-03 | 3.2 Å | 3.21 Å | 4.49/1.4 | yes |
| D-11 | ratios 1.6 and 2.1 | 1.62, 2.09 | 14.1/8.7, 13.6/6.5 | yes |
| B-01 | a/√2 = 5.940 Å "in Lee et al." | Lee gives a_tet = 5.948 Å | full text of C-001 | no; corrected |

## 3. Quotations

All 47 claim texts were matched with build_claims.py: 42 exact, 3 as words only (A-07, C-06, D-05), 2 not found (E-04, E-05). The five were checked by hand; the differences are line-break hyphenation, symbols and a page break. A-04, D-05, D-08 and E-04 stopped mid-sentence (A-04 lost what it says is ruled out) and were completed within the 60-word limit.

## 4. Consistency

Before corrections, build_claims.py and a comparison of the blocks with the synthesis appendix showed no differing verdict, severity or confidence. After corrections claims.json was rebuilt; 0 problems.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | the claim names diffraction and susceptibility across independent samples; Figs. S1, S2 show both for three | no | severity lowered Major to Minor | Figs. S1, S2 (pp. 35-37); Methods p. 20. The claim is about the synthesis route and stands with a caveat; the low-temperature gap is carried by F-01 |
| A-04 | phase-pure samples keep the cusp and show no transition anomaly | partly | verdict lowered Unsupported to Partially Supported; severity stays Major | p. 6 and Fig. S2 (p. 37): the impurity does not cause these two features |
| A-05 | SI says absolute values should be compared with caution; features persist | yes | none | - |
| A-06 | a non-magnetic phase leaves no visible feature | yes (depends on the unopened Ref. [60]) | none | - |
| B-04 | claim limited to "substantial" disorder within sensitivity; local disorder caveat on p. 5 | partly | answered with evidence; 7 % exchange in Table S3 added | - |
| C-01 | INS plateau and χ'' peak show the same scale | no | answered: same impure sample | - |
| C-03 | Nb calibration; 105 and 330 Hz at the same 1 mT already show the shift | no (amplitude objection overstated) | verdict lowered Unsupported to Partially Supported; severity stays Major | Methods p. 22; Table S4 (p. 46): a frequency-dependent signal is recorded; its intrinsic origin is still not shown |
| D-02 | gapless column without spin waves differs from an ordered magnet | yes; Fig. 3 elastic line added (saturated) | answered with evidence | - |
| F-01 | susceptibility of optimised samples shows no transition anomaly | yes | none | - |
| F-02 | "alone" means without changing nominal composition; microstructure is part of the pathway | partly | answered in the block | - |
| F-03 | one compound shows pathway is a variable; pp. 17-18 offer others only as tests | partly | answered in the block; the Abstract is still general | - |

Re-rating on the rubric's tests also covered F-05 (Minor): Ref. [18], not opened in Phase 4, states that disorder induces entanglement, so the verdict moved to Supported.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. [18] not checked for F-05 | opened (abstract), added as C-017 | group_F, ref_20, synthesis, citations | F-05 | Partially Supported to Supported; severity Minor to none |
| 2 | C-03 treated frequency and amplitude as confounded throughout | equal-drive 105/330 Hz data added; verdict and I-3 rewritten | group_C, synthesis | C-03 | Unsupported to Partially Supported |
| 3 | A-04 block's own narrower statement was established | verdict changed; reply added | group_A, synthesis | A-04 | Unsupported to Partially Supported |
| 4 | A-02 double-counted F-01 | severity lowered; I-1 retitled | group_A, synthesis | A-02 | severity Major to Minor |
| 5 | unsourced "search-result snippet" about VO2(B) | removed; unpaired share labelled as assumed | group_A, ref_60 | A-04 | no |
| 6 | C-012 cited for what its abstract does not say | reworded; status corrected | group_F, citations, synthesis | F-02 | no |
| 7 | Lee et al. lattice constant and "gap below 9 meV" misdescribed | corrected to a_tet = 5.948 Å and a broad feature near 11 meV | group_B, group_D | B-01, D-04 | no |
| 8 | Refs. [25], [61], [62] mentioned without table entries | added as unverified | citations, synthesis | A-01, B-06 | no |
| 9 | truncated claim quotations | completed | registry, group_A, group_D | A-04, D-05, D-08, E-04 | no |
| 10 | Γ2 error bars given as ±0.1 | corrected from Fig. 5b; D-06 wording on number of temperatures | 00_extraction, group_D | D-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was wrong.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (A-04, A-06: whether VO2(B) is non-magnetic), C-007 (B-07; the literature line of F-02), C-008 (17-day duration in A-01), C-013 and C-015 (B-06, titles only), C-016 (checklist P-20 benchmark). No Critical severity or Contradicted verdict rests on any of them.
