# Verification log

Done in a fresh context: yes
Web access: yes (some publisher hosts refused or unreachable, as logged in Phase 4; not retried)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Shvyd'ko et al. 2023 (paper's [47]) | metadata | could not open | — | unverified; A-02 describes it by title only |
| C-018 | Warrier and Krishnan 1964 (paper's [66]) | metadata | could not open | — | unverified; C-02 describes it by title only |

Valid: C-001 to C-007, C-009 to C-015, C-019 (15 sources). The record lookup matched all 17 entries that have identifiers. For abstract-level sources C-002, C-003, C-011, C-014, C-015 and C-019, the OpenAlex abstract was fetched again and carries the recorded statement. For C-001, C-004, C-005 to C-007, C-009, C-010, C-012 and C-013, the quotation or passage was located in the saved preprint text. No source was found in error.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06 | 3.16e20 (Th), 2.38e20 (ThF4), cm^-3 | 3.163e20, 2.382e20 | 4.910×0.02482×6.022e23/232.04 and /308.03 | yes |
| B-06 | density about 4.72 g/cm3 | 4.721 | 4.910×2.290/2.382 | yes |
| B-08 | C_s/C0 = 1.38, 1.06, 0.58 | 1.38, 1.060, 0.575 | 1.38×(1−g)^0.38 at g = 0, 0.5, 0.9 | yes |
| B-08 | 1.38 | 1.381 | 2.482/1.797 | yes |
| F-04 | 15.4 cm^-1 | 15.37 | ln(67.15/14.44)/0.1 | yes |
| D-04 | 0.72 eV | 0.718 | 9.074 − 1239.84/148.38 | yes |
| D-02 | 0.79 eV | 0.79 | −9.92 − (−10.71) | yes |
| B-09 | 229.1 Å3 | 229.11 | 6.119^3 | yes |
| G-02 | 28, 70 | 27.8, 69.8 | 2.29e20/8.23e18, /3.28e18 | yes |
| D-01 | both fixed-Th formation energies independent of μF | same | μTh = μThF4 − 4μF in Eqs. (1), (2) | yes |
| B-05 | 1.43 mol% | 1.43 | (2.482/308.0)/(2.482/308.0 + 97.52/175.3) | yes |

Figure values read again: Fig. 6 (64.43%, 67.15%; no doped BaF2 curve; pure CaF2 about 69%, pure SrF2 about 77% at 150 nm), Fig. 5 (binding energies and distances), Fig. 3b (−10.71, −9.92 eV), Fig. 1b (scale bar and plate size).

## 3. Quotations

All 35 claim texts were matched mechanically: 23 exact, 11 as words only, 1 not found. The 11 (A-02, A-04, B-05, B-06, B-07, B-08, C-01, C-02, F-02, F-06, F-07) differ from the extraction in superscripts and spacing; their numbers agree with the paper text. C-03 is the annotation inside Fig. 2b and was read from the image. The §3.2.1, §3.2.2, §3.3 and §2.3 phrases quoted in the blocks of D-04 and E-01 are verbatim.

## 4. Consistency

After the changes below, scrutiny blocks, synthesis tables and `claims.json` agree (validator). `claims.json` was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | The value follows from a ThF4 fraction and the Table 2 model density, so it is consistent | yes, in the block: neither choice is stated | none | — |
| B-08 | It is labelled a maximum; loss of PbF2 or host could enrich the top | yes: a top-over-charge ratio is still not k | none | — |
| D-02 | Lower distortion is offered as the kinetic proxy, and §4 words it that way | yes: distortion is not a barrier | none | — |
| F-03 | The number was measured and reported | yes: the spectrum is not shown | none | — |
| F-04 | 14% against 67% is plainly the main practical problem | yes: narrowed to this sample | none | — |
| D-04 | The claim asks only for further evaluation; the paper says real absorption may differ | no | verdict changed to Supported (was Partially Supported, Major) | §3.2.1: the requirement "may be met in theory", followed by the list of defect states, impurities, surfaces and scattering; §3.3 pure-crystal 64.43%. The claim asserts no transmission of the doped crystal, so it survives as written |
| E-01 | The text defines the reference as two neutral monomers, and §2.3 calls the value a relative indicator | partly | severity lowered from Major to Minor; confidence High to Medium | §3.2.2 (monomer reference), §2.3 after Eq. (9), and §4, which uses only the ranking. No abstract or closing conclusion rests on the sign; a confirmed reference and corrected equation would settle it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 judged a stronger claim than the paper wrote | Verdict Supported; main issue I-5 removed | group_D.md, 06_synthesis.md | D-04 | yes |
| 2 | E-01 rated above what rests on it | Minor, Medium; moved from main problems to minor points; I-4 renumbered I-3 | group_E.md, 06_synthesis.md | E-01 | no (severity only) |
| 3 | §6 said all 75 references resolved, while one DOI was not found | Restated as 73 matched, one form flag, one not found | 06_synthesis.md | none | no |
| 4 | Appendix B entries were cut off mid-name | Rewritten as short citations | 06_synthesis.md | none | no |

Final sweep: no source is marked as an error, so none remains in use. A search of the synthesis and methods files found no remaining reference to the removed issue number.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (the title of [47], in A-02) and C-018 (the title of [66], in C-02). No Contradicted verdict or Critical or Major finding rests on either.
