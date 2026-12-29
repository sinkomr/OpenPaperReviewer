# Verification log

Done in a fresh context: yes
Web access: yes (restricted by the session's network policy)

## 1. Sources

Record lookup (`verify_citations.py`): 7 match, 1 flagged, 2 without an identifier (C-003, C-009). The flag on C-002 is the form of the first author's name ("Ke" against "Qing Ke"), not an error. Abstracts of C-002 to C-006 and C-008 were reopened through OpenAlex and the recorded quotations found. The C-007 quotation was matched in the local copy of arXiv:2510.15680v1. No source was found in error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Blundell et al. 1992 | metadata | could not open | | stays unverified; no finding rests on it |
| C-006 | Filinis et al. 2026 | abstract | could not open (full text) | | stays unverified; A-03 stays Cannot Evaluate |
| C-009 | Honingh et al. 1997 | none | could not open | | stays unverified; no finding rests on it |
| C-010 | Published version of the paper | metadata | could not open | | stays unverified; only v1 reviewed |

Valid: C-002, C-003, C-004, C-005, C-007, C-008 (6 sources). Refused hosts recorded in Phase 4 (nrao.edu, amt.copernicus.org, research.chalmers.se) were not retried or worked around. The other references of the paper listed in the Phase 1 triage support no statement of the review.

## 2. Numbers

Figure values were traced again, independently, from the Fig. 6 and 7 panels.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-2, E-02: Fig. 6a minus Fig. 7a reference | 6.4 K; 7.7 K below 325 GHz | 6.5 K; 7.8 K | mean difference of traces, 282-358 GHz | yes |
| E-02: values at 300 GHz | 28.0 and 21.5 K | 28.0 and 21.9 K | trace | yes |
| E-03: medians | 33.6 K; 25.5 K | 33.7 K; 25.6 K | trace | yes |
| I-2: transmission error per kelvin | 0.3 %; about 2 % | 0.30 %; 2.0 % | 1/(35 + 295); times 6.5 K | yes |
| F-03: band-mean transmission | 0.970 / 0.971 | 0.969 / 0.972 | 283-364 GHz | yes |
| F-03: rms difference; correlation | 0.007; 0.13 | 0.0075; 0.09 to 0.21 | two ways of obtaining the curve (7c trace; Eq. 13 on 7a traces) | correlation restated as about 0.1-0.2 |
| D-03: C at 325 GHz | -9.3 K | -9.31 K | marker centre at pixel 1051.5; 0 K at 904; 15.85 px/K | yes |
| D-02: closure rms | 4.0 K | 3.98 K | root mean square of 13 marker centres | yes |
| F-02: transmission above 325 GHz | 0.961 / 0.969 | 0.961 / 0.969 | Fig. 7c traces | yes |
| F-02: excess of ΔTsys over ΔTRF above 325 GHz | 3-4 K | about 2.5 K | means 12.1 and 9.6 K (dashed curve, about ±0.5 K) | no; corrected |
| F-02: excess expected from the window | 0.8 K | 0.8 K | (1/0.97 - 1) × 25 K; the sign follows from ΔTsys - ΔTRF = (1/τ - 1) P*/m | yes |
| F-04: mean added noise | about 9 K | 9.2 K | 7a traces | yes |
| B-01: multiplier | 354 GHz | 354 GHz | 3 × 118; 18 × (15.8 to 20.3) = 284-365 GHz | yes |
| B-03: sign of mismatch bias | upward | upward | fitted TIF' = (Ta + c)/(1 - abs(Γ)²) ≥ Ta for c ≥ 0; holds for the stated model, with TIF defined as the amplifier's noise | yes |
| Phase 5: load sensitivities | 1.5 K, 0.5 K | 1.49 K, 0.49 K | f = -107/218; dT*/dTc = 1 - f, dT*/dTh = f | yes |
| E-03: hot-load compression | 30.2 K (0.1 %), 31.6 K (1 %) | 30.2, 31.6 K | crossing at s = -107/(218 - 325c), for the same fraction c on every line | yes |
| E-04: extreme-line noise temperatures | about 49 and 92 K | 48 and 92 K | intercept over slope of the two Fig. 3a lines | yes |

## 3. Quotations

`build_claims.py --paper` found 30 of 32 claim texts exactly. A-07 and C-03 were checked by hand against the layout text (Sec. I before Eq. 1; end of Sec. II-C): both are verbatim, the misses being column breaks and a superscript. The paper phrases quoted in the synthesis were spot-checked and found.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the changes. The Appendix A rows of the changed claims were edited to match. No other differences were found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The spread is offered as a diagnostic of the extraction, and overlap checks are also used | yes: a diagnostic, not an uncertainty of TRF; no budget is given anywhere | none | — |
| C-02 | The paper says the slope contains T1/GRF, and the sentence concerns only the other output-noise terms | partly | severity lowered to Minor | Sec. II-C, Eqs. 6-8 and the sentence after Eq. 8: the value "reduces to the RF input noise only when the gain-dependent mixer-noise contribution T1 is negligible". The sentence on Fig. 4a survives in that stated form; its use for robustness and loss is kept under C-03, E-01, E-05 |
| C-03 | The checks are called empirical and consistency checks, claim robustness only over the selected pump range, and the conclusion warns of overestimate | yes: pump concurrency is granted; Sec. III says these diagnostics identify overestimating regions, which they cannot for a gain-proportional term | none | — |
| E-01 | The quantity is called effective input-referred noise and Eq. 8 states its content | yes: the abstract still says "input losses", with no loss value | none | — |
| E-02 | "Reproducible" means a defined procedure; the window test is a paired measurement, and Figs. 6 and 7 may be different set-ups | yes: the paired result is granted (F-04); the paper does not say the set-ups differ, and settings and code are missing | none | — |
| E-03 | The sentence reports the median of one data set, and says it is not a noise budget | yes: the number matches Fig. 6a, but another spectrum of the same receiver in the paper gives about 25 K and no uncertainty is given | none | — |
| E-05 | The wording is "indicate", the numbers are declared not a budget, and a warm window alone adds about 10 K | yes: losses contribute appreciably; the share is not shown | none (Confidence stays Medium) | — |
| F-03 | Only "a quality check" is claimed, the spread is shaded, and the band mean agrees | partly | severity lowered to Minor | Sec. II-E and Fig. 7c caption (propagated spread). TRF does not use the IF gain (Sec. II-B, Eq. 4), and F-04 rests on the band mean, so no conclusion beyond this sentence's wording changes |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-02 did not note that Eq. 5 reduces to the Y-factor noise temperature b/m; "Contradicted" was too strong for a second estimator of the same spectra | Identity added; Partially Supported, Medium | group_F, synthesis | F-02 | yes: Contradicted to Partially Supported |
| 2 | ΔTsys excess over ΔTRF given as 3-4 K | about 2.5 K | group_F, synthesis | F-02 | no |
| 3 | Synthesis asked for the plain Y-factor transmission, which Fig. 7c already shows in effect | Item 8.5 rewritten | synthesis | F-02 | no |
| 4 | E-04 said Tnoise is not a direct Y-factor result | wording corrected | group_E | E-04 | no |
| 5 | Correlation in Fig. 7c stated as 0.13, sensitive to tracing | about 0.1-0.2 | group_F, synthesis, 00_extraction | F-03 | no |
| 6 | C-02 severity | Major to Minor | group_C, synthesis | C-02 | severity only |
| 7 | F-03 severity; main problem I-3 | Major to Minor; moved to Sec. 4 of the synthesis | group_F, synthesis | F-03 | severity only |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (A-03, Cannot Evaluate); C-001 and C-009 (entries in the reference discussion only); C-010 (the statement that the published version was not opened). No Critical or Major finding and no Contradicted verdict rests on an unverified source.
