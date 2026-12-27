# Review of "Transport regimes in tunnel ferromagnetic Josephson junctions"

| | |
|---|---|
| Paper | arXiv:2610.20268v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial, see Appendix B |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares SIsFS tunnel junctions with an Al or Nb thin interlayer (s) and a 3 nm permalloy layer, and describes their IcRN(T) with a Usadel model. The measured differences are clear: the Al junction behaves like its SIS reference, the 30 nm Nb junction keeps a millivolt-scale IcRN, and the 10 nm Nb junction has an IcRN more than twenty times smaller. The model curves can be reproduced. The interpretation of the Nb results is less secure than stated. The two Nb samples are fitted with different Py and interface parameters, and how much of their difference the thickness explains depends on which set is used. The high-temperature tail of the 30 nm sample can also be fitted without the assumed 6 K interlayer scale.

**In plain language.** The authors built three kinds of superconducting switch-like devices with a thin magnetic layer inside. One kind looks unaffected by the magnet, one is slightly weakened and one is strongly weakened. The measurements show this, but not yet fully why: the computer model that matches the data had to change more than the layer thickness between the two Nb devices.

## 2. What the paper establishes

- The Al junction with Py transports like its reference (A-03).
- The 30 nm Nb junction has IcRN about 30 % below the quoted reference at 10 mK (B-01).
- The 10 nm Nb junction has IcRN more than an order of magnitude lower and no measurable Ic at 4.5 K (C-02, C-03).
- With sample-specific parameters, the Usadel calculation reproduces both Nb curves, and places the 10 nm layer in a state with a small pair potential (D-02, C-07). The reviewer re-implemented the equations and confirmed this.
- A two-parameter long-junction form reproduces the 0.5-4 K data of the 10 nm sample (D-05).
- That a native Al oxide may weaken exchange coupling is a reasonable, hedged suggestion (A-06).

The model is written out completely with a parameter table, which is why it could be checked. The paper states that IcRN(T) does not fix every parameter and that the pi state needs a phase-sensitive measurement.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: The role of thickness in the difference between the Nb samples is not isolated (D-03, D-01, E-03)

Table S1 changes ds/xi_s from 2.80 to 0.935 and also dF/xi (0.35 to 0.50), heff (1.0 to 6.8) and gammaB (2 to 4). The reviewer solved Eqs. (1)-(8) changing only ds. With the Sample C set, thinning takes |I1|RN at 0.5 K from 1435 to 79 µV, most of the observed difference; but that set, at 30 nm, falls to near zero from 5 K, unlike Sample B. With the Sample B set, thinning changes it only from 1554 to 1333 µV. These are the reviewer's calculations. So the attribution to thickness holds for one fitted set and not the other, the "unified" description (D-01) has no Al calculation, and a design boundary at ds about 3 xi_s (E-03) is not located by two thicknesses. To resolve: a common-parameter fit, or a thickness series on one process.

#### I-2: The tail above 6 K rests on an assumed interlayer scale (B-03, B-04)

The 6 K value is cited from [62], which could not be opened. Other Nb films give 6.5 K at 25 nm (C-005) and 8.0-8.6 K at 28-34 nm (C-004), so it depends on deposition. With Tc,s = 8 K the reviewer finds a parameter set (dF/xi = 0.25, heff = 5.8, gammaB = 0.40, zetaI = 0.73) that fits the Fig. S1 data with RMSE 7-12 µV; the published set gives 26 µV in the same solver (paper: 15). The tail and the model description stand; that the interlayer has lost its own pairing above 6 K does not follow from the data. To resolve: Tc of a witness film from the same deposition.

#### I-3: Thermal fluctuations are not considered (C-09, D-04)

For Sample C, EJ/kB is 1.6 K at 1 K, 0.8 K at 2 K and 0.16 K at 4 K, so above 1-2 K the measured values are switching currents reduced by fluctuations, which neither model contains. The shape of IcRN(T) is then not by itself a regime signature. To resolve: switching distributions or a phase-diffusion analysis.

#### I-4: Magnetic state, reference junctions and replicates (B-02, B-09, A-01, E-05)

No field history or Ic(H) is given, and related junctions of the same group show temperature-dependent Ic(H) shifts (C-001). The Nb reference has RN·A = 1.0 kohm µm² against 3.6 (B) and 1.3 (C), and areas 13, 100 and 3 µm². One junction of each type is shown, without uncertainties. The size of the Py effect in Sample B and its reading as a change of regime are therefore not isolated. To resolve: Ic(H) versus temperature, matched references, several devices.

#### I-5: Al design rule extrapolated (E-04)

Only one Al thickness was measured, so free reduction of ds is not shown.

#### I-6: Applications are stated more strongly than tested (E-01, E-02)

No magnetic switching, Ic(H), dynamics, amplification, loss or coherence data are shown; candidacy rests on earlier work.

## 4. Minor and cosmetic points

- The 0.01 K and 0.1 K traces of Fig. 3a switch near 66-70 nA, about 28 µV with RN = 414 ohm; Table I and Fig. 3b give 43-50 µV. From 0.5 to 3 K the figures agree. Please give the sweep and Ic criterion behind the 10 mK point (C-04).
- The falling switching voltage follows from the falling Ic and is not independent evidence (B-07).
- The 1.94 mV gap voltage of Sample C would sit at about 4.7 µA, outside the I-V window shown; the extraction is not shown (C-05).
- No calculation shows that the gap enhancement of thin Al (about 10 %, C-007) contributes to the absence of a Py effect (A-05).
- "20-50 times" (Sec. III): jc of B over C is 30/3.5 = 8.6 (C-01).
- The decay of Sample B is not exponential; its logarithmic slope steepens from 0.8 to 5 per K (B-08).
- The line called self-consistent in Fig. 2b differs slightly from the Fig. S1 curve (B-06); the fitted tail ends near 7.5 K (B-05).
- Al: IcRN and Ir/Ic differ from the reference by up to about 20 % (A-02); IcRN is about 23 % of Ambegaokar-Baratoff (A-04).
- The pi state of Sample C is one solution: a 0-branch set also fits, though with a much smaller tunnel factor (C-08). The paper calls it a prediction.
- Early loss of hysteresis in Sample C follows from its small Ic (C-06).
- Fig. 3c caption says green diamonds; the symbols are blue. Fig. 4 caption mentions connecting lines that are not drawn.
- State the origin of xi_s = 10.7 nm and release code and data.
- Reference [38]: the article number should be e06520 (C-014). References [25] and [30] have published corrections (C-015, C-016).

## 5. Concerns raised at intake

None: standard review.

## 6. References

[34], [39], [46], [59] and [67] support their use or the related observation. [61] supports in part the suggestion that an Al oxide weakens exchange coupling (shown there for EuS, not Py); only the abstract of [60] was read, which does not address it. [62] could not be opened. Most background references were checked for existence only.

## 7. Methods

The measurements go down to 10 mK with reference junctions and filtered lines. Missing are field control, matched Nb references, device statistics, uncertainties, a fluctuation analysis and a test of whether four fitted parameters per curve are constrained. The reviewer's independent solver reproduces the Sample B curve to a few per cent and Sample C to 15-25 %; jc·RN·A = IcRN holds for all rows of Table I.

## 8. What would settle the open questions

Smallest set for the two largest problems (I-1, I-2): items 1 and 2.

1. Fit both Nb samples with common Py and interface parameters, or measure a ds series on one process.
2. Measure Tc of the 30 nm and 10 nm Nb layers from witness films.
3. Ic(H) versus temperature for Samples B and C.
4. Switching distributions for Samples A and C.
5. Matched SIsS references and several devices per type.
6. Questions for the authors: which sweep gives 43 µV at 10 mK; which wafer the Nb SIsS comes from; how many junctions were measured.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: Al devices are SIS-like | established |
| B-01: 30 % lower IcRN in Sample B | established |
| B-03: tail supported by proximity above the interlayer scale | established in part |
| B-09: temperature-driven crossover | established in part |
| C-02: order-of-magnitude reduction | established |
| C-07: strongly suppressed s state in the calculation | established |
| D-01: unified description | established in part |
| D-02: calculation reproduces both curves | established |
| D-03: crossover connected to thickness reduction | established in part |
| D-04: IcRN(T) as regime signature | established in part |
| D-05: reduced long-junction model | established |
| E-01: Nb junctions for memory and amplifiers | established in part |
| E-02: Al junctions for quantum circuits | established in part |
| E-05: three regimes in one set of devices | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Matched reference junctions | 1 | Partially Supported | Major | High |
| A-02 | Al SIsFS coincides with reference | 1 | Partially Supported | Minor | Medium |
| A-03 | Al devices are SIS-like | 1 | Supported |  | Medium |
| A-04 | Ambegaokar-Baratoff dependence | 1 | Partially Supported | Minor | High |
| A-05 | Gap enhancement as a cause | 2 | Unsupported | Minor | Medium |
| A-06 | Weak coupling through interfacial AlOx | 2 | Supported |  | Medium |
| B-01 | Low-temperature reduction | 1 | Supported |  | Medium |
| B-02 | Reduction caused by the ferromagnet | 2 | Partially Supported | Major | Medium |
| B-03 | Proximity-supported tail above 6 K | 2 | Partially Supported | Major | Medium |
| B-04 | Intrinsic interlayer scale | 1 | Cannot Evaluate | Major | Medium |
| B-05 | Model reproduces scale and tail | 2 | Partially Supported | Minor | High |
| B-06 | Line in Fig. 2b | 1 | Contradicted | Minor | Medium |
| B-07 | Switching voltage as independent signature | 2 | Unsupported | Minor | Medium |
| B-08 | Exponential decay after crossover | 2 | Contradicted | Minor | High |
| B-09 | Temperature-driven crossover | 2 | Partially Supported | Major | Medium |
| C-01 | Suppression factors | 1 | Contradicted | Minor | High |
| C-02 | Order-of-magnitude reduction | 1 | Supported |  | High |
| C-03 | No critical current above 4.5 K | 1 | Supported |  | Medium |
| C-04 | Base-temperature values of Sample C | 1 | Contradicted | Minor | High |
| C-05 | Gap voltage and surviving pairing | 2 | Partially Supported | Minor | Medium |
| C-06 | Switching voltage and hysteresis as independent evidence | 1 | Partially Supported | Minor | Medium |
| C-07 | Strongly suppressed s state | 2 | Supported |  | Medium |
| C-08 | π branch prediction | 2 | Partially Supported | Minor | Medium |
| C-09 | Thermal dependence set by the interlayer | 2 | Unsupported | Major | Medium |
| D-01 | Unified description | 2 | Partially Supported | Major | High |
| D-02 | Calculation reproduces both Nb curves | 2 | Supported |  | Medium |
| D-03 | Crossover connected to thickness | 2 | Partially Supported | Major | Medium |
| D-04 | IcRN(T) as regime signature | 2 | Partially Supported | Major | Medium |
| D-05 | Reduced model | 2 | Supported |  | Medium |
| E-01 | Nb junctions for memory and amplifiers | 2 | Partially Supported | Major | High |
| E-02 | Al junctions for quantum circuits | 2 | Partially Supported | Major | Medium |
| E-03 | Design boundary | 2 | Unsupported | Major | High |
| E-04 | Al thickness reduction without penalty | 2 | Unsupported | Major | High |
| E-05 | Three regimes in one set | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [34], arXiv:2503.09175 | full text | corrected |
| C-002 | [39], arXiv:2406.03615 | full text | confirmed |
| C-003 | [46], arXiv:1310.0142 | full text | confirmed |
| C-004 | Pinto et al., Sci. Rep. 8, 4710 (2018) | full text | confirmed |
| C-005 | Cirillo et al., New J. Phys. 19, 023037 (2017) | full text | confirmed |
| C-006 | [62] | none | unverified |
| C-007 | [59], arXiv:2205.06056 | full text | confirmed |
| C-008 | [60] | abstract | confirmed |
| C-009 | [61] | full text | corrected |
| C-010 | [67], arXiv:cond-mat/0606067 | full text | confirmed |
| C-011 | Ambegaokar and Halperin, PRL 22, 1364 (1969) | abstract | confirmed |
| C-012 | [56] | abstract | confirmed |
| C-013 | [40], arXiv:2601.09591 | full text | confirmed |
| C-014 | [38], record and abstract | abstract | confirmed |
| C-015 | [25], correction notice (doi:10.1063/1.4867758) | metadata | unverified |
| C-016 | [30], correction notice (doi:10.1063/1.5037275) | metadata | unverified |

## Appendix C: Limits of this review

[62] was not read, and only abstracts of [38], [56], [60] and Ambegaokar-Halperin were. The corrections to [25] and [30] were seen as record entries only. Background references were not opened. Data were read from figures. The reviewer's solver is an independent implementation, not the authors' code, and is not part of this record; 05_methods.md states the method. No raw data were available.
