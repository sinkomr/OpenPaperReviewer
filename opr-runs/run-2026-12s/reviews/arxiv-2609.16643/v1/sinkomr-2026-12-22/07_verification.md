# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error, and none could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-010 (10 sources). C-009 ([15]) and C-010 ([33]) were cited in scrutiny blocks without table entries and marked "not opened"; they were added after their abstracts were read. The record lookup matched all ten (some lookups first returned HTTP 429 and were repeated). Recorded quotations of C-001 to C-007 were found in the downloaded texts, that of C-008 on the arXiv abstract page. C-002 (Myers, added by the reviewer): record matches, and Eq. 3 of the text gives rms field squared proportional to d^-4 for a 2D spin layer, as D-12 says.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 coherence at first point, XY8-64 | 0.62 | 0.62 | exp(-(9.5/35.1)^0.57); envelope A = 1.67 gives 1.03 at T1, data set to 1 | yes |
| D-02 removed rate at 20 us | 6e4 Hz | 5.8e4 | pi^2 x 0.47 / (4 x 20e-6) | yes |
| D-02 slope bound | at least -alpha | holds | g(x) decreasing, x = TS' falls as omega rises | yes |
| D-02 forward model | steep fall only with normalisation | same | own 2 keV-like P(d), alpha 0.54, N = 16, 64, 128 | yes (values depend on assumed first-point times) |
| C-02 surviving coherence, N = 64, 128, 256 | 0.68, 0.53, 0.37 | 0.71, 0.55, 0.39 | exp(-4TS'(d)/pi^2) averaged over own P(d), mean 5.05 nm | yes, about |
| C-02 weighted mean depth | 5.8, 6.2, 6.6 nm | 5.6, 5.9, 6.4 nm | same | yes, about |
| C-02 bias of an unweighted fit | 15-30 % | 28 % | synthetic weighted contrasts (depths 0.75, 0.69, 0.60), unweighted depth-scale fit | yes, about |
| B-02 amplitude factor at 98 % | 1.66 | 1.66 | 10^(0.02 x 11); Fig. S1b colours at factor 8 fit 1 - 0.90/11 = 0.92 | yes |
| B-05 amplitude from 10 % depth scale | 0.73 to 1.33 | 0.729 to 1.331 | 0.9^3, 1.1^3; log score 1 - 0.124/11 = 0.989 | yes |
| B-03 medians at 2 %, widths 1-5 nm | 0.82-0.87 | 0.82-0.86 | read from Fig. S2a | yes |
| D-07 exponent difference | 3.9 and 5.3 standard errors | 3.9, 5.3 | 0.11/sqrt(8e-4); 0.19/sqrt(13e-4) | yes |
| D-08 depth error for factor 2.5 | 36 % | 36 % | 2.5^(1/3) = 1.36 | yes |
| D-12 residual ratio | 1.6 | 1.64 | 0.1518/0.0926 | yes |
| D-04 ratios | 1.87, 2.45 | 1.87, 2.45 | 0.3555/0.1901; 0.3718/0.1518 | yes |
| C-01 field | 64 mT | 63.8-64.0 mT | 1/(2 tau) over 42.58 and 40.07 MHz/T | yes |
| A-01 harmonic weight | about 10 % | 11 % | sum of k^-2.5 over odd k >= 3 | yes |

## 3. Quotations

All 30 claim texts were matched against the plain-text extraction: 24 exactly, 6 as words only (A-04, A-05, B-01, B-04, B-05, D-06; symbols and ellipses), none missing. B-05 and D-06 were checked by hand and are as printed.

## 4. Consistency

No differences between blocks, synthesis table and claims.json after the corrections; claims.json is built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Recovery is shown for a known distribution | yes, stated as the narrower reading; amplitude score and lack of known-source test remain | none | — |
| B-03 | The sentence follows the 7 nm example, where 2 % noise is tolerated | no | verdict lowered from Contradicted to Partially Supported; Major kept (narrower widths fail) | p. 3 and Fig. S2: median about 0.95 at 7 nm, higher above, so the claim holds in that range |
| B-04 | The SI says the trend breaks down at 2 %; depths come from NMR | partly | severity lowered to Minor | SI II D, Fig. S4: the limit is stated, and no conclusion selects a distribution by residual |
| B-05 | Shape tolerance is shown in Fig. 3d; scale ambiguity is stated in SI I C | yes | none: the amplitude score remains | — |
| B-06 | The claim is conditional on 10 % width knowledge | yes | none | — |
| C-02 | Data are background-normalised; curves follow the dips | yes; division by a background does not remove depth weighting inside the average | none; recalculation added | — |
| D-02 | Data and model at the same times; fitted curves roll off like the data, so the fit is consistent | no (rated Major) | severity lowered to Minor; verdict Unsupported to Partially Supported | SI II A and Figs. 5d, S11a: same operation evidently applied, so exponents and amplitudes stand; the paper needs to state it |
| D-03 | A power law fits far better than one Lorentzian and uniqueness is not claimed | partly | severity lowered to Minor | Fig. S10, SI III C: 0.190/0.152 against 0.356/0.372; model dependence is carried by D-06 and D-12 |
| D-06 | The 2 keV spectra agree; the 4 keV high-frequency cut-off is discussed | partly | verdict lowered to Partially Supported; Major kept (conclusions omit the model dependence) | Fig. S10a, SI III C |
| D-07 | Both are sublinear power laws; "similar", not equal | yes | none | — |
| D-08 | Spectral character, not amplitude, is claimed consistent | yes | none | — |
| D-10 | Amplitude gap comes from unmodelled bulk noise | partly | verdict Contradicted to Unsupported; Major kept | p. 6, SI III C: a bulk term would explain the gap without disproving the method, but it is untested |
| D-12 | The choice and the d^-4 results are stated openly in SI III D | yes | none: the main-text conclusions do not carry the dependence | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-03 marked Contradicted although a narrower form holds | Partially Supported; 7 nm reading added | group_B, synthesis | B-03 | yes |
| 2 | B-04 rated Major although the paper states the limit | Minor; moved to minor points | group_B, synthesis | B-04 | no |
| 3 | D-02 rated Unsupported, Major, and led the synthesis | Partially Supported, Minor; block, summary, main problems, plain-language text and open questions rewritten | group_D, synthesis, 05_methods | D-02 | yes |
| 4 | D-03 rated Major on the same processing point | Minor; "largely processing" and "structured misfit" wording narrowed | group_D, synthesis | D-03 | no |
| 5 | D-06 marked Contradicted although it holds for 2 keV | Partially Supported; SI III C noted | group_D, synthesis | D-06 | yes |
| 6 | D-10 marked Contradicted although the bulk-noise reply is open | Unsupported | group_D, synthesis | D-10 | yes |
| 7 | [15] and [33] cited without citation entries | C-009, C-010 added, abstracts read; verification line "all" | groups A and E, citations.json, synthesis, run.json | A-03, E-03 | no |
| 8 | B-06 quoted total accuracy 0.92-0.93 | 0.92-0.95 | group_B | B-06 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-008 to C-010 were read as abstracts only; the others as arXiv versions.
