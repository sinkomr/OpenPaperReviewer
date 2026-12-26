# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review folder, not the reasoning that produced them; same model as the main run)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Noah et al. 2024 | abstract | valid; access level had been overstated | none | level changed from full_text to abstract (only abstract and sensitivity passages read) |
| C-003 | Coumou et al. 2013 | full_text | error in how the review used it | unsupported | the quotation is right, but times near 100 µs occur only below T/Tc about 0.04 (Fig. 5); D-09, D-10, D-11, I-5 and the ref [43] card redone |
| C-007 | Champain et al. 2024 | abstract | valid; access level had been overstated | none | level changed from full_text to abstract |
| C-008 | McSkimin 1953 | none | could not open (not tried beyond a record search) | none | stays unverified; no finding rests on it |
| C-009 | Kittel 2004 | none | could not open | none | stays unverified; no finding rests on it |

Valid: C-001, C-002, C-004, C-005, C-006, C-007 (6 sources); C-003 valid as a record and quotation.

Record lookup (`verify_citations.py`): 2 match, 5 "year" mismatches, 2 without identifier. The mismatches compare the arXiv year with the publication year. Crossref records confirmed the published venue, volume, article number and year for C-001, C-002, C-003, C-005 and C-007 (DOIs in the citation notes).

Read in this phase: C-002, C-003 and C-004 in full; for C-005 and C-006 the passages the findings rest on (their full_text level is as recorded by Phase 4); for C-001 and C-007 the abstract and named passages.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | 31 mK per spectrum; 0.18 mK/√Hz | 30 mK; 1.75e-4 | 3.0e5 Hz × 1.0e-7 K/Hz = 0.030 K; / √30000; Fig. 2 re-read | yes |
| B-01 | 31 Hz for 1 mK | 31 Hz | (1e-3 / 1.8e-4)^2 | yes |
| B-02 | 0.18 K at 1 MHz | 0.18 K | 1.8e-4 × 1000 | yes |
| C-02 | offset about 220 mK | 212 to 230 mK | Fig. 4b Tmax minus Fig. 3 peaks, figures re-read | yes |
| C-03 | 61%, 34%, 26% decayed | 61, 34, 26% | 1 − 210/545, 1 − 210/318, 1 − 205/278 | yes |
| E-03 | 4.14 ± 0.21 mm/µs, 284 ± 21 ns, 33 ns residual | same | least squares on the three markers (script re-run) | yes |
| E-03 | 2.9, 2.0, 1.7 mm/µs | 2.88, 1.95, 1.69 | threshold crossings (script re-run); fractions are of the plotted 2.1 µs window | yes |
| E-07 | 79 ns | 79 ns | 274 − (180 + 15) | yes |
| A-02 | 130 nH from 692 MHz; Fig. 1d 123 nH | 130; 123.2 | 1/((2π × 692e6)^2 × 407e-15); plotted path | yes |
| A-05 | about 1.0 K | 0.96 to 1.03 K | fit script re-run; a sqrt(1 − T/Tc) gap gives 1.2 to 1.3 K (added to the block) | yes, gap-dependent |
| C-01 | over 60 | 68 | 10 ms / 148 µs | yes |
| D-01 | series form still needs c1 > 0 | same | algebra | yes |
| D-02 | derivative not negative at c1 = 0 | same | numerator c3 g2 T^2 | yes |

## 3. Quotations

All 38 claim texts were matched by `build_claims.py`: 34 exact, 2 as words only (A-02, E-05), 2 not found (D-06, D-10). The four were compared by eye; the misses come from hyphenation and column breaks. E-03 had dropped the exponent of "µs−1" in its quotation; restored. Quotations in the scrutiny blocks and synthesis were matched mechanically: one misquotation in D-04 ("substrate conductance" for "substrate thermal conductance") was corrected, and "Sub-millikelvin sensitivity" in the summary was replaced by the paper's words. The other misses are spans between two separate quotations or line breaks.

## 4. Consistency

No mismatch found between blocks and Appendix A before the changes below. `claims.json` rebuilt from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | "Qualitative behaviour" is visible: all three give similar transients and trends | no | verdict lowered to Partially Supported; severity stays Major, since distance comparisons need per-device calibration | Figs. 3b-d, 4a, 5a answer the qualitative part; not the calibration |
| B-01 | δT is defined as bandwidth-normalised sensitivity and is below 1 mK/√Hz at 100 mK | partly, in the strongest reading | none: sub-mK was not measured at any bandwidth, and Sec. I turns it into a resolution | — |
| B-02 | Repeated pulses are averaged | yes, in B-02 | none | — |
| C-02 | Tbase is anchored to the pre-pulse baseline, so the chip may simply sit warm | yes, as an alternative | none: the temperature is not stated | — |
| C-03 | The window is stated and is the same for every distance; Sec. V says the model misses initial dynamics | partly | none: Sec. V speaks of the onset of heating, and Sec. IV calls τ an average rate | — |
| D-02 | Route (i) already requires the linear term; G rises relative to C either way | no | severity lowered to Minor | Sec. IV.a route (i) and τ = C/G (Eq. 5): no conclusion rests on route (ii) alone |
| D-04 | The distance dependence does vanish at 400 mK | yes, in the strongest reading | none: the named resistances are not shown | — |
| D-08 | The trends identify which contributions dominate | yes | none | — |
| D-09 | At the same T/Tc the cited films are far faster than measured | no; the review had it the other way round | verdict lowered to Partially Supported, confidence Medium; severity stays Major | Sec. IV and the cited Fig. 5 answer it for higher-Tc films; not for Tc near 1.1 K at 100 mK [C-004] |
| D-11 | Distance dependence cannot come from one film's recombination; published times are short when warmer | no | verdict lowered to Partially Supported; blocked-by removed; severity stays Major | Sec. IV.b, Fig. 4a supports a thermal contribution, not the named resistances |
| E-03 | The onset is the first departure from baseline; higher thresholds measure rise time | partly | answered in the block; none: one power, and uncertainty not explained | — |
| E-07 | Gating the drive may also act through quasiparticles | no | caveat added; verdict and severity unchanged: nothing tests the attribution | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Coumou's 100 µs was taken to lie inside the measured range without regard to T/Tc | Findings restated with Fig. 5 values | group_D, ref_43, ref_L1, synthesis, citations | D-09, D-10, D-11 | D-09 Contradicted to Partially Supported; D-11 Unsupported to Partially Supported |
| 2 | A-03 judged without the three devices' transients | Qualitative part accepted | group_A, synthesis | A-03 | Unsupported to Partially Supported |
| 3 | D-02 severity higher than its effect | Lowered; moved to minor points | group_D, synthesis | D-02 | severity Major to Minor |
| 4 | Access levels of [15], [19] recorded as full text after partial reading | Recorded as abstract, with what was read | citations, ref_15, ref_19, synthesis | B-01, B-02, F-02, F-03 | no |
| 5 | E-03 quotation and D-04 internal quotation not verbatim | Fixed | registry, group_E, group_D, synthesis | E-03, D-04 | no |
| 6 | E-03, E-07, A-05 lacked the authors' reply or a gap-model caveat | Added | group_E, group_A | E-03, E-07, A-05 | no |

`05_methods.md` states that the deep-dive changed no verdict; that remains true of Phase 5.

Final sweep: after corrections, a search of every phase file found no remaining use of the superseded reading of [43].

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (McSkimin) and C-009 (Kittel), cited by the paper for sound velocities in E-05; the review takes the velocities only as the paper quotes them.
