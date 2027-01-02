# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open. Valid: C-001 to C-012 (12 sources). All 12 records match (`verify_citations.py`). The recorded quotations of C-001 to C-009 were found in the text files of the versions read; the abstracts behind C-010 to C-012 were reopened at OpenAlex and contain the quotations. C-010 to C-012 are abstract only; no Critical finding or Contradicted verdict rests on them alone.

One remark about the paper's ref. [43], which rested on its title alone and was not in the citations table, was dropped from B-02.

## 2. Numbers

Recomputed with separate scripts from the authors' source data (Zenodo 10.5281/zenodo.21881442), and read from the paper's figures where no file was available. Four source files (Figs. 1H, 2B, 3B, 3F) were still rate-limited when retried.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07, I-3 | fit windows not stated | drawn in Figs. 2A-C: 0-14 T, 0-3.8 T, 0-2.5 T | dashed curves at 400 dpi | no; corrected |
| B-07, Topic 3 | C_W of either sign, order 1e4-1e5, for 9-13 T | unconstrained: yes, depending on the Bc range; with C_WAL, gamma >= 0, Bc <= 20 T: -10 to 4700 | Eq. (1) least squares over a Bc grid, sigma = 1/rho | partly; constrained values now quoted |
| B-07 | 664 over 0-14 T | 670 (symmetrized), 685 (positive fields) | same | yes |
| B-07 | -28 % at 9 T from the C_W term alone | -28 % | 1/(1 + 688*81*rho0) - 1 | yes |
| B-07 | C_W ratios 6 to 15 | 2.2 to 15 over the Fig. 2F samples | Fig. 2F values | no; now "up to 15" |
| B-06 | -43 to 103 without WAL terms | -46 to +102 | sigma0 + C_W B^2 | yes, to rounding |
| B-05 | rho0 C_W 4.8e-3, 2.4e-3, 9.1e-3 | same | products | yes |
| B-04 | mu 5 and 2 meV; 0.97 against 0.0006 | same | two-point solution of A/(T^2+T0^2) | yes |
| C-06 | b negative at 80-290 K; ratios of Fig. 3D | same | quadratic fit, 25-43 T | yes |
| C-05 | linear at 30 and 50 K only | also roughly linear at 80 K above 40 T | local slopes; Fig. 3B | no; corrected |
| C-08 | temperatures unmatched | 30 K in both; 50 and 51 K | Fig. 3F | no; corrected |
| D-07 | B2-8 rises sub-linearly over the measured range | at 4.2 and 8 K the slope rises again from 20 to 56 T (3.3 to 6.3 % per T at 4.2 K) | local slopes | no; corrected |
| D-07 | exponential windows | short post-minimum segments for B2-8; whole branch for B3-30 and B1-1, where fits are good | Figs. 4G-I; refits | verdict changed |
| D-05, I-5 | of order 1e10 % at 44 T, 2 K | 1.03e10 % | Fig. 4C file | yes |
| D-05 | Delta about 1 meV at 100 K | 1.0 meV at the highest field | Fig. 4D file | yes; field added |
| A-03 | 35.3, 9.3, 2.4 and 17 meV | same | parabolic band, m* = 0.18 | yes |
| A-04 | neck-belly split about 15 % or less | saddle 1.1 meV; area ratio 1.14 at 9 meV, 1.03 at 35 meV | k.p parameters of C-002 | yes |
| C-02 | 37 meV at 57 T | 36.7 meV | hbar e B/m* | yes |
| D-02 | 34 % rise, 10 to 14 T | 34.4 % | Fig. 4H file | yes |
| A-02 | 2.22e18, 3.20e17 cm^-3 | same | Fig. 1E file | yes |

## 3. Quotations

`build_claims.py` with the paper text: 34 claim texts exact; C-07 matches apart from reference numbers and was checked in the layout text; A-02 was not matched because the extraction drops the multiplication signs, and was checked in the layout text. The physics statements cited to C-001 (two monopoles at each H point, under pressure; same spin texture at H and H'), C-002 (camel-back dispersion) and C-003 (ionic B^2; Gaussian neutral B-linear for relativistic dispersion) were reread in the sources.

## 4. Consistency

After the repairs, verdict, severity and confidence agree between the blocks, the synthesis table and `claims.json`, which was rebuilt from the blocks. Group summaries for D and E were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | tau_v may depend on temperature; the dashed curves follow the data up to 25 K | yes | none | — |
| B-05 | other terms of Eq. (1) also set the raw MR | yes, but the ratio argument stands | none | — |
| B-06 | Fig. S7 may show the order for the windows used | no: the comparison was B1-4 without WAL against B2-14 with it | answered with matched windows; verdict kept | — |
| B-07 | the fit is "prior to the QL" and the window is drawn | no | answered: the review now gives the drawn window, reproduces the value, and states that shorter or unlike windows change it; verdict kept | — |
| B-08, B-09 | larger negative MR in B1-1, field control | yes | none | — |
| B-10 | p. 5 says "likely stems"; angle dependence in Fig. S6 | partly | none: the abstract states it flatly, and angle dependence alone is not decisive | — |
| C-05 | Fig. 3B shows linear stretches, including 80 K from about 37 T | no for 80 K | answered; verdict kept | — |
| C-06 | Fig. 3B shows linearity at 80 K in a higher window | no | answered: the ratios of Fig. 3D come from 25-43 T, where b is negative; verdict kept | — |
| C-07 | [53] gives B^2 for ionic impurities | yes | none; added that p. 8 also misstates [53] | — |
| C-08 | temperatures overlap at 30 and 50 K | no, said unmatched | corrected; verdict kept | — |
| C-09, E-01 | crossover seen at several temperatures | partly | E-01 verdict raised to Partially Supported; C-09 kept | Figs. 3B, 3C: an approximate crossover exists in B1-1; the hallmark reading is judged under C-09 |
| D-04 | offered only as a "reference" for Te | yes | none: later conclusions use it for Te (p. 10) | — |
| D-05 | the claim cites Fig. 4E; Fig. 4C is a simulation "at a Fermi level" | no: Contradicted rested on Fig. 4C | verdict lowered to Unsupported, confidence to Medium | Fig. 4E and the Fig. 4 caption (C): the drawn curves pass near the points; they remain untested because parameters are not given |
| D-07 | exponentials fit the plotted windows | no | verdict lowered to Partially Supported | Figs. 4G-I: the fits follow B1-1, B3-30 and the post-minimum segments of B2-8; they still do not single out an exponential law |
| D-08 | worded as "potential"; origin said to need more work | partly | verdict to Partially Supported, severity Critical to Major | Abstract ("points to a potential"), p. 8 ("remains further investigation"), Conclusion ("potential"): the claim survives as a hypothesis |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fit windows of Eq. (1) called unstated; the refit over 0-14 T not identified as the authors' window | windows given from Figs. 2A-C; unlike windows between batches noted | group_B, 05, 06 | B-07, B-06 | no |
| 2 | Spread of refits quoted from unconstrained fits | constrained values | group_B, 05, 06 | B-07 | no |
| 3 | B-06 compared fits with and without WAL terms across samples | matched-window argument | group_B, 06 | B-06 | no |
| 4 | Linear behaviour said to be at 30 and 50 K only | 80 K above 40 T added | group_C, 05, 06 | C-05, C-06, C-09, E-01 | E-01: Unsupported to Partially Supported |
| 5 | C-08 called temperatures unmatched | corrected | group_C, 06 | C-08 | no |
| 6 | D-05 Contradicted on an illustrative simulation | rejudged | group_D, 06 | D-05 | Contradicted to Unsupported |
| 7 | D-07 said B2-8 is sub-linear over the measured range and ignored the drawn windows | rejudged | group_D, 05, 06 | D-07 | Contradicted to Partially Supported |
| 8 | D-08 rated Critical although a narrower form stands | rejudged | group_D, 06 | D-08 | Unsupported to Partially Supported; Critical to Major |
| 9 | p. 8 statement about [53] not noted | added | group_C, ref_53, 06 | C-07 | no |
| 10 | Title-only remark on ref. [43] | dropped | group_B | B-02 | no |
| 11 | Figure panel (a) did not show the fitted curve | refit curve added; caption updated | figures, 06 | B-07 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources in `citations.json`. Works cited by the paper that the review did not read (Appendix C) carry no statement of the review.
