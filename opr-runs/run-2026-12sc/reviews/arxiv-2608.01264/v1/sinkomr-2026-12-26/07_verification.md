# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records of all seven entries match (verify_citations.py, 7 of 7). C-004 and C-005 quotations or statements were re-read in the sources.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Liu et al., PRB 112, 094514 (arXiv:2410.13319v2) | full_text | error | unsupported | patched: the FeSe T* near 75 K is from the [100] strain channel; the source assigns the nematic B2g response to [110] and fits no FeSe T* there. C-03 and ref_45 rewritten |

Valid: C-001, C-002, C-003, C-004, C-006, C-007 (6 sources). C-007 (Ref. [38], abstract) added: the synthesis relied on its title without an entry. C-004 quotation replaced by the sentence giving the 30–40 K shift.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, refit x = 0.034 | 100 K (93–102) | 99 K (96–100) | A/(T−T*)+B without the legend marker at 197.9 K | changed |
| B-04, refit x = 0.0658 | −8 K (−37 to +6) | −22 K (−26 to −19) | legend marker (111 K, 17.4) had been fitted as data | **no** |
| B-04, refit x = 0.0673 | −28 K (−96 to −3) | −34 K (−41 to −28) | legend marker (104 K, 11.1) had been fitted as data | **no** |
| B-04, quadrature background | 96, 52, 10, −29, −54 K | 94, 52, 10, −45, −55 K | same points | **no** (three values) |
| D-02, shift between background forms | 5–26 K | 5–23 K | linear minus quadrature pole | **no** |
| B-03, amplitude at printed T* | 9, 15, 88, 249, 372 | 13, 15, 88, 281, 414 (×10⁻⁴ K) | least squares for A, B at fixed T*, legends removed | **no** (trend unchanged) |
| B-03, width(105 K) − width(150 K) | 0.6, 0.4, 2.6, 2.5 | 0.6, 0.4, 0.6, 0.4 | mean within ±8 K of 108 and 150 K, legends removed | **no** |
| B-03, rise 150 K to lowest point | 1.3, 3.6, 6.2, 5.6, 4.1 | same | 5.44−4.10, 11.77−8.13, 14.31−8.16, 16.53−10.94, 10.74−6.60 | yes |
| B-03, x = 0.034 with open point | about 4 (93 K) | 3.3 (95 K) | 7.37−4.10; there is no 93 K point | **no** |
| B-05, diamonds and elastoresistance | stars only, ±5 K | diamonds 83, 57, 21, −9, −40; curve 80, 61, 28, 5, −1; stars 64, 53, 37, 29, 27 | pixel reading of Fig. 3(f) at 500 dpi; error bars on both omitted before | incomplete |
| C-01, tetragonal-only refit | 45–84 K, "above 103 K" | 28 K (−121 to 68) | points above 103 K; the earlier 71 K (45–84) used points from 98.5 K | **no** |
| C-02 | 73 K; 79 K weighted; χ² 0.50 and 1.09 | same | rerun of the fit | yes |
| C-05 | −0.1 ± r.m.s. 0.4; fit 8 K (−54 to 33) | same | rerun over 66–101 K | yes |
| C-07 | 1.6, 2.4, about 1.5; rises 1.8 and 0.9 | 1.63, 2.46, 1.3–1.9; 1.80, 0.97 | differences of plotted points | yes |
| B-06 | 12.3–12.8, 5–48 K, 16 points | same | legend point excluded | yes |

## 3. Quotations

All 24 claim texts were matched against the paper text: 17 exact, 3 as words only (B-03, C-05, D-01), 4 not found (B-02, C-02, C-06, D-04). The four were found by hand in the layout text, split by column or page breaks, and are verbatim. The quotations from the Fig. 3 caption and Sec. IV added in verification were checked the same way.

## 4. Consistency

No difference between blocks and synthesis table before the changes below. claims.json was built from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (Major) | Within one instrument the rise does fall (x = 0.058 to 0.0673) | partly | kept; confidence High to Medium, since "magnitude" is undefined | — |
| B-05 (Major) | Only the doping trend is compared; the plotted error bars overlap | no; error bars were missed | verdict raised to Supported, no severity | Fig. 3(f) error bars and curve; Fig. 3 caption, "compared here primarily through their doping evolution"; abstract, "different response functions". Both scales fall and agree within errors at most points |
| B-06 (Major) | The doping-dependent peak already excludes instrumental effects; high dopings overlap 25–48 K | yes (B-01, I-3) | none: the sample is unnamed and the directional contrast is untested above 48 K | — |
| C-01 (Major) | The crystal's Ts may be near 90 K (95 K scan is monotonic) | yes | kept; tetragonal-only refit corrected, which strengthens it if Ts = 103 K | — |
| C-05 (Major) | The unloaded rise is far too small to be a Curie–Weiss regime | yes | none: the contrast with loaded (0,2,0) over shared temperatures remains | — |
| C-06 (Major, Contradicted) | Loaded widths reach 14–15, far above any unloaded value | partly | verdict to Partially Supported; severity to Minor; confidence Medium | Fig. 4(f), loaded points at 52–57 K (14.8, 14.0) against an unloaded maximum of 9.9. Pressure-enhanced, temperature-dependent broadening (C-08) stands; only the range needs stating |
| C-07 (Major) | Sec. IV: strain components add along the load and compensate across it | no | reply added; kept, since the constant offset has no unloaded (0,2,0) reference | — |
| D-02 (Major) | The paper says the absolute T* depends on background and fit range, and claims the form only | no | verdict to Supported, no severity; confidence Medium | Sec. IV, pp. 7–8, "the absolute value of T ∗ can depend on the background contribution and fitting range". The qualitative account follows from Eqs. (3)–(4) |
| D-03 (Major) | Two of three supports hold | partly | B-05 removed from blocked-by; severity kept (directional control) | — |
| D-04 (Major) | The trends agree within errors, so the width is consistent with the same response | no | verdict Unsupported to Partially Supported; Major kept; confidence Medium; blocked-by removed | Fig. 3(f): parallel trends within errors support consistency, not "strong evidence" |
| D-06 (Major, Contradicted) | The anisotropy is explained in the text, and Eq. (7) is phenomenological | partly | verdict to Partially Supported; severity to Minor; confidence Medium | Sec. IV, p. 8, "The larger width along the pressure-applied direction follows naturally"; the conclusion on load-induced anisotropy rests on Fig. 4(f), not on Eq. (7) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Refits of x = 0.034, 0.0658, 0.0673 included figure-legend markers | refitted; wide-interval statements removed | group_B, 05_methods, synthesis | B-03, B-04, D-02 | no |
| 2 | Error bars on T* in Fig. 3(f) and on the elastoresistance stars were missed | stated; comparison re-judged | group_B, group_D, 05_methods, ref_25, synthesis | B-04, B-05, D-03, D-04 | yes: B-05, D-04 |
| 3 | Ref. [45] FeSe value taken from the non-nematic strain channel | C-03 and reference verdict rewritten | group_C, ref_45, 05_methods, synthesis, citations.json | C-03, C-04 | no |
| 4 | "Data above 103 K" refit had used points from 98.5 K | recomputed | group_C, synthesis | C-01 | no |
| 5 | C-06 over-rated; Ref. [31] wording on SrFe1.97Ni0.03As2 loosened to match the source | re-rated and reworded | group_C, synthesis | C-06 | yes |
| 6 | D-02 and D-06 rated without the paper's own replies | re-rated | group_D, synthesis | D-02, D-06 | yes |
| 7 | Issues renumbered; Summary and "What the paper establishes" updated | rewritten | synthesis | all above | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. The T* near 75 K appears only in ref_45, labelled as the [100] channel.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions of the six full-text sources were not opened.
