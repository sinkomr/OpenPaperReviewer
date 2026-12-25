# Review of "Observation of correlations beyond the single-particle picture in fermionic counting statistics"

| | |
|---|---|
| Paper | arXiv:2610.19950v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper counts single-electron ejections from one InAs quantum dot, read out optically, and finds factorial cumulants with the "wrong" sign at 0.5, 2 and 3.25 T, which no generalized binomial (independent single-particle) distribution can produce. That observation holds, and a three-state Coulomb-blockade rate model with rates taken from waiting-time distributions reproduces its main features. Three statements go further than the evidence: the violation alone does not prove electron-electron interaction; data and model do not agree everywhere outside 6 T (the fourth cumulant at 2 T has a sign the model lacks); and in the paper's own model the waiting times already determine the cumulants. A smaller point: earlier single-electron counting had already reported super-Poissonian noise, a second-order sign-rule violation when counting is unidirectional.

**In plain language.** Electrons leaving a tiny semiconductor "box" were counted one at a time. The counting statistics show that the electrons cannot be treated as acting independently. A simple model explains most of the measurements, but not all, and the test by itself cannot say what causes the dependence unless other sources of randomness are ruled out.

## 2. What the paper establishes

- Clear sign-rule violations in the measured cumulants at three fields, most strongly in the second order (C-01, D-01, D-03, D-05), and none at 0 and 10 T (C-02).
- A rate model whose Table I rates, fed through the finite-time-resolution propagator, reproduce the plotted model curves (checked by recomputation), so the m = 2 violations and most higher-order trends are accounted for (B-04 to B-06, B-08).
- A correct proof that an ideal two-state process with one counted transition cannot violate the rule (B-09), hence three states are needed but not sufficient (D-06, C-07, D-09).
- Correct background results (A-01 to A-03, B-11).
- A calculation made for this review supports the role of blockade: with double occupancy allowed and the same rates, the violations at 0.5, 2 and 3.25 T disappear (a toy model, not a fit).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The violation is not by itself proof of electron-electron interaction (A-04, D-02, D-08)

The Abanov-Ivanov theorem covers non-interacting fermions in one scattering problem [C-001]. A classical mixture also breaks the sign rule: Poisson counting with a fluctuating rate λ has C_F,2 = t² Var(λ) > 0. Drift, spectral wandering or switching can therefore violate it, as can couplings to other baths; slow configuration switching gives super-Poissonian counting [C-007]. The blockade model is a good explanation, and the saturating cumulants argue against slow drift at the violating fields, so the finding is narrower wording ("explained by blockade", not "unambiguously proves"), not a rival result. Resolution: split-record stationarity tests and a statement of the premises.

#### I-2: Agreement between data and model is overstated (C-03, C-04)

At 2 T the measured (-1)³C_F,4/t lies between about -0.01 and -0.045 ms⁻¹ for t = 4 to 10 ms while the model is +0.001 ± 0.008 (read from Fig. 3c). Smaller misses lie outside the bands at 3.25 T (m = 2), 0.5 T and 2 T (m = 3) and 10 T (m = 2). Trends and most low orders agree to within about 25%. The bands carry no rate uncertainty. Resolution: residuals with full uncertainties, or wording that names the exceptions.

#### I-3: Waiting times do determine the cumulants in the model used (D-07)

Each ejection empties the dot, so successive intervals are independent and the process is renewal. w_emp and w_occ then fix every factorial cumulant; the paper computes its Fig. 3 curves from rates fitted to waiting times only. Cumulants add information when the process is not renewal (possibly the 6 T case) and they make the violation visible.

## 4. Minor and cosmetic points

- B-07: Fig. 4 axes labelled ms and ms⁻¹ are in fact in units of the 60 µs bin (rates differ by a factor 16.7 from Table I otherwise), and the colours in panel f are swapped. No rate uncertainties.
- A-05 (Contradicted): "no experimental realization has been demonstrated so far" does not stand as written. For unidirectional counting C_F,2 = κ2 - κ1, so a Fano factor above 1 is a violation, and real-time single-electron counting reported one in 2007 [C-007] (also Andreev-pair events [C-011]; [C-008] mixes directions and is weaker). Those works did not use the sign-rule language, and two studies that plotted factorial cumulants saw no violation [C-004], [C-006]. The abstract and Sec. VI make no priority claim, so rewording suffices.
- C-08: the 6 T data, where the fourth cumulant changes sign, are assigned to a bistability of about 100 ms that is not shown or tested (no trace, histogram or time-segmented analysis). The paper discloses this and rests no violation on 6 T.
- C-10: "no qualitative changes" from time resolution holds at 3.25 T for the signs, but at 2 T the fourth cumulant changes sign between ideal (-0.053 ms⁻¹) and 60 µs (+0.001) models, and m = 3 changes by factors of about 2 to 3.4 at 0.5 and 2 T.
- D-04: laser intensity and rates change along with field.
- C-05: the model reduction is supported as a first approximation.
- C-06: the cause proposed for the 10 T offset is not tested.
- B-03: no count histograms or false-event rate.
- B-10: needs "and no other zeros".
- D-10: mapping of the laser-driven Auger step onto the theorem's premises is not shown.
- D-11: the Andreev source attributes bunching to avalanches, not to boson statistics [C-011]; [50] was not opened.
- Cosmetic: "where fitted" (p. 7); the data record in [51] has a different title from the paper.

## 6. References

Refs. [12], [20] and [23] support their use [C-002], [C-009], [C-010]. Ref. [3] supports the theorem as quoted but not, alone, the inference to electron-electron interaction [C-001]. Ref. [49] supports the avalanche picture but not the bosonic explanation [C-011]. Looked-up records matched; [42] could not be looked up.

## 7. Methods

Optical charge readout and the adiabatic reduction are established; the finite-time-resolution propagator is included and reproduces the plotted curves. The 0 and 10 T measurements act as controls. Gaps: no detector error statistics, no stationarity test, no rate uncertainties, and a time-resolution correction that is large at some fields but described as small.

## 8. What would settle the open questions

Smallest set for the Major points:
1. Cumulants from time segments of each record, including the 6 T record sorted by its two states (I-1; also C-08).
2. Residuals with rate and time-resolution uncertainties, and a second bin width at 2 T (I-2).
3. Rewording of the proof and waiting-time statements (I-1, I-3); also the novelty sentence (A-05).

Also: corrected Fig. 4, count histograms, a field sweep at fixed laser settings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: sign-rule violation observed in a single-level dot | established |
| C-01: pronounced violation at intermediate fields | established |
| D-03: statistics not an effective single-particle picture | established |
| D-05: violation for an intermediate range of fields | established |
| C-04: modelling quantitatively reproduces the data | established in part |
| D-02: proves electron-electron interaction | established in part |
| D-08: tool to unambiguously prove interaction | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Scope of the Abanov-Ivanov theorem | 1 | Supported |  | High |
| A-02 | Sign rule for generalized binomial statistics | 1 | Supported |  | High |
| A-03 | Finite-support distributions and complex p_j | 1 | Supported |  | High |
| A-04 | Is electron-electron interaction necessary for a violation? | 2 | Partially Supported | Major | High |
| A-05 | No earlier experimental violation | 2 | Contradicted | Minor | Medium |
| B-01 | Single occupancy | 1 | Supported |  | Medium |
| B-02 | Real-time optical readout | 1 | Supported |  | High |
| B-03 | Detector noise negligible | 1 | Unsupported | Minor | Medium |
| B-04 | Three-state reduction | 1 | Supported |  | High |
| B-05 | Two-state behaviour at 0 and 10 T | 1 | Supported |  | High |
| B-06 | Biexponential occupied-time distribution | 1 | Supported |  | High |
| B-07 | Fig. 4 and Table I | 2 | Partially Supported | Minor | High |
| B-08 | Spin relaxation increases with field | 1 | Supported |  | Medium |
| B-09 | Two-state proof | 2 | Supported |  | High |
| B-10 | Single complex pair needs x ≤ 0 | 1 | Partially Supported | Minor | High |
| B-11 | Factorial cumulants from moments | 1 | Supported |  | High |
| B-12 | Resilience to detector errors | 1 | Supported |  | Medium |
| C-01 | Sign-rule violation in the data | 2 | Supported |  | High |
| C-02 | Sign rule at 0 and 10 T | 1 | Supported |  | High |
| C-03 | Good agreement at all fields but 6 T | 2 | Partially Supported | Major | High |
| C-04 | Quantitative reproduction (abstract) | 2 | Partially Supported | Major | High |
| C-05 | Justification of the three-state reduction | 2 | Partially Supported | Minor | Medium |
| C-06 | Cause of the 10 T deviation | 1 | Unsupported | Minor | Medium |
| C-07 | Model fulfils sign rule at 6 T | 1 | Supported |  | High |
| C-08 | 6 T data dismissed as artefact | 2 | Unsupported | Minor | Medium |
| C-09 | Example in Ref. [20] | 1 | Supported |  | High |
| C-10 | Time resolution causes no qualitative change | 2 | Partially Supported | Minor | High |
| D-01 | Observation of a violation | 2 | Supported |  | High |
| D-02 | Attribution to electron-electron interaction | 2 | Partially Supported | Major | Medium |
| D-03 | Not an effective single-particle picture | 2 | Supported |  | High |
| D-04 | Magnetic field as the control parameter | 2 | Partially Supported | Minor | Medium |
| D-05 | Violation at intermediate fields | 2 | Supported |  | High |
| D-06 | Three states necessary, not sufficient | 2 | Supported |  | High |
| D-07 | Information beyond waiting times | 2 | Partially Supported | Major | High |
| D-08 | Tool to unambiguously prove interaction | 2 | Partially Supported | Major | Medium |
| D-09 | Minimal model | 2 | Supported |  | Medium |
| D-10 | Equivalence to two-terminal transfer | 2 | Partially Supported | Minor | Medium |
| D-11 | Bosonic nature explains earlier positive cumulants | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. G. Abanov and D. A. Ivanov et al. doi:10.1103/PhysRevB.79.205315 | full_text | confirmed |
| C-002 | D. Kambly et al. doi:10.1103/PhysRevB.83.075432 | full_text | confirmed |
| C-004 | A. Kurzmann et al. doi:10.1103/PhysRevLett.122.247403 | full_text | confirmed |
| C-006 | Y. Komijani et al. doi:10.1103/PhysRevB.88.035417 | full_text | confirmed |
| C-007 | C. Fricke et al. arXiv:0705.2420 | full_text | confirmed |
| C-008 | S. Gustavsson et al. arXiv:cond-mat/0605365 | full_text | confirmed |
| C-009 | E. Kleinherbers et al. doi:10.1103/PhysRevResearch.5.043103 | full_text | confirmed |
| C-010 | E. Kleinherbers et al. doi:10.1103/PhysRevLett.128.087701 | full_text | confirmed |
| C-011 | V. F. Maisi et al. doi:10.1103/PhysRevLett.112.036801 | full_text | confirmed |
| C-012 | F. Brange et al. doi:10.1103/PhysRevB.99.085418 | abstract | confirmed |
| C-013 | Joint Committee for Guides in Metrology et al. doi:10.59161/JCGM100-2008E | none | unverified |

## Appendix C: Limits of this review

- The deposited data could not be reached (host blocked), so all data values were read from the figures.
- Recomputations used a re-implementation of Eqs. 8-10 and D1-D3 with Table I rates.
- Sources were read in arXiv versions, not the published ones; passages, not every page.
- Ref. [50], Ref. [19] and the JCGM guide [C-013] were not opened (the guide's host is blocked); the one general statement citing it, on uncertainties and units, rests on an unverified source. The other background references were not read.
- Unidirectionality in [C-007] and [C-008] was judged from their text.
