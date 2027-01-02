# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. Sources not opened:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | de Gennes 1964 (paper ref. [27]) | metadata | could not open (not opened in this run) | | added as unverified; C-01 and C-02 take the laws as the paper states them |
| C-014 | Ding et al. 1996 (ref. [45]) | metadata | could not open (not opened) | | added as unverified; D-07 does not rest on it |
| C-015 | Hashimoto et al. 2014 (ref. [46]) | metadata | could not open (not opened) | | same |
| C-016 | Fradkin et al. 2015 (ref. [47]) | metadata | could not open (not opened) | | same |

Valid: C-001 to C-012 (12 sources). Records looked up with `verify_citations.py`: 11 matched; C-001 differed only in the spelling of the first author (Mueller for Müller), now corrected. Quotations of C-001 to C-006, C-011 and C-012 were matched mechanically against the downloaded copies; those of C-007 to C-010 against the OpenAlex abstracts opened in this phase. Ref. [10] (C-002, on which C-05 rests) was re-read, including its Fig. 2; the passage of ref. [18] (C-001) behind B-11 was re-read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07, C-08, Topic 3: first-term fit 11-41 K, ET | 0.68, 0.47, 0.47 meV | 0.675, 0.470, 0.466 | linear regression of ln V - 1.5 ln T on sqrt(T), independent of the grid search in the refit script | yes |
| C-07, I-1: in-window deviation | 2, 8, 8% | 2.1, 7.9, 7.7% | refit script re-run | yes |
| C-07, I-1: data/model at 3.2 and 63 K | 1.2-1.7; 0.3-0.5 | 1.24-1.72; 0.28-0.50 | same | yes |
| Topic 3: sum of linearized terms | 0.82, 0.51, 0.51 | 0.815, 0.510, 0.505 | same sum with 400 terms | yes |
| Topic 3, C-08: other windows | table | 3-41: 0.55/0.44/0.44; 11-57: 0.60/0.39/0.37; all T: 0.46/0.38/0.37; 30-73 (268): 0.29 | script | yes |
| C-07: Gaussian form rms | 0.005, 0.008, 0.008 | same | script | yes |
| I-1: ET range, 268 ions/nm | 0.29-0.82 | 0.21-0.92 | all windows and both sums | no; corrected |
| D-01: ET ratio between doses | 0.70-0.77, at most 30% | 0.58-0.97, at most about 40% | 10 windows, both sums | no; corrected |
| C-08: dose difference | 25-30% | 3-42% | same | no; corrected |
| D-01: IcRn fall | 6.0 | 6.0 | 1721/287 | yes |
| C-04, I-1: regime onset | 29-37 K (synthesis) | 29-39 K | 5 ET/kB for 0.50 and 0.67 meV | no; corrected |
| C-04: fitted points in regime | two or three | one to three | points above 36.6-38.9 K (268), 29 K (others) | no; corrected |
| C-02: n = 2 intercepts | 72-82 K | 83.6, 75.4, 74.4 K | linear fit of sqrt(Ic), 36 K upward | no; corrected |
| Topic 2: E_J/kT at 63 K | 0.9, 3.0 | 0.9, 3.0 | hbar Ic/(2 e kB T) | yes |
| D-04: 1/(ET Rn) | 1550 to 475, factor 3.3 | 1535 to 474, factor 3.2 | Fig. 7(a) ET, Rn at 3.2 K | slightly off; corrected |
| B-11: IcRn decay dose of ref. [18] | 76, 260 | 76, 260 | 2 x 38, 2 x 130, from Vc ~ exp(-D/2D0) | yes |
| C-10 | 22% | 21.6% | second-term formula at kT/ET = 1.286 | yes |
| C-13 | 2.3, 1.7 cm2/s; L = 12.9 nm | same | ET L^2/hbar; Rn A/rho | yes |
| A-08 | 1.68, 0.198, 0.068 MA/cm2 | same | Ic / 1e-9 cm2 | yes |

## 3. Quotations

All 46 claim texts were matched with `build_claims.py`: 38 exact. The other 8 (A-09, B-01, B-05, B-08, B-10, C-07, C-11, D-01) were compared by hand with the extracted text and are verbatim; they fail the match because of subscripts in IcRn, hyphenation and interleaved figure text. Their locations agree. The quoted phrases in the Major blocks match the paper.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis table was compared with it mechanically after correction: no difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | Linear SIS law is visibly worse; barrier conducts; the 268 n = 2 line reaches zero at 83.6 K, near Tc; paper says "suggests" | in part: range not near Tc, noise and free intercept remain for the model choice | intercepts corrected; verdict and severity kept | — |
| C-04 | Paper states kT >> ET is poorly met and uses Eq. 2 only as leading order for the T dependence (Sec. IV A) | yes; the conclusions use the fit and ET without that caveat | none | — |
| C-05 | Gap is still shrinking above 45 K and Eq. 1 needs kT << Delta | no | answered in block and I-2; confidence lowered to Medium (reading of "developed") | — |
| C-07 | A one-term formula is not meant to hold at low T | no | answered with evidence: summed terms fit low T, high-T misfit stays | — |
| C-08 | Values are called "effective"; only a weak dose dependence is claimed | yes | spread corrected | — |
| C-09 | Claim is hedged ("suggesting") and the barrier is shown to conduct | yes | none | — |
| D-02 | Hedged; Sec. IV B says the mechanism cannot be identified conclusively | yes; no measurement separates the candidates | none | — |
| D-03 | With ET near constant and L not shrinking, N(0) must fall | yes (interface resistance) | none | — |
| D-04 | L is expected to grow, so the trend is in N(0) | yes (interface resistance in series) | none | — |
| D-05 | The claim is only one of consistency, and both proposed mechanisms raise Rn | no: the non-independence objection does not make the claim as written fail | verdict changed to Supported, severity removed | Abstract and Sec. V say "consistent with"; Sec. IV B calls it "a plausible explanation". The stronger inference stays under D-04 |
| E-02 | The paper calls its description phenomenological (abstract, Sec. IV A) | yes; no prediction is tested and the understanding part rests on C-09 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 rated Partially Supported although the claim of consistency holds | Supported, no severity; removed from issue I-4 heading; added to section 2 | group_D, synthesis | D-05 | yes: Partially Supported (Major) to Supported |
| 2 | BCS value cited to "textbook" recall; authors' best reading not addressed | Taken from Fig. 2(i) of ref. [10]; reply added; confidence Medium | group_C, synthesis, citations | C-05 | confidence High to Medium |
| 3 | Low-temperature misfit given without noting it is mostly truncation | Qualified | group_C, methods, synthesis | C-07 | no |
| 4 | Spread of ET and of its dose ratio understated | Corrected | group_C, group_D, synthesis | C-08, D-01 | no |
| 5 | Regime onset, points in regime, n = 2 intercepts, 1/(ET Rn) | Corrected | group_C, group_D, synthesis | C-02, C-04, D-04 | no |
| 6 | Refs. [27], [45]-[47] mentioned without citation entries | Added as unverified | citations, synthesis | C-02, D-07 | no |
| 7 | "Mueller" for "Müller" | Corrected | citations, ref_18, synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (the n = 1 and n = 2 laws as used in C-01 and C-02, taken as the paper states them); C-014 to C-016 (only that the paper cites them for the pseudogap; D-07 rests on the absence of a measurement). No Critical severity or Contradicted verdict rests on them.
