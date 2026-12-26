# Review of "Hall-Density Collapse as Direct Evidence for Percolative Conduction Onset in Monolayer MoS2 Transistors"

| | |
|---|---|
| Paper | arXiv:2611.06815v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport and Hall data on monolayer MoS2 transistors with HfO2 and concludes that conduction turns on by classical percolation. The measurements show a large shift of the 1 nA threshold voltage on cooling, a Hall density that depends mainly on gate voltage well above threshold, and an apparent activation energy that shrinks with gate voltage. They do not establish percolation. The most decisive reason concerns the scaling fit offered as independent support: the fitted critical density, 5.57 x 10^12 cm^-2, is the lower limit of the range the fit was allowed to scan (0.90 times the density at the assumed transition), and the exponent close to 4/3 follows from that limit. A refit of the plotted points gives exponents from about 0.8 to 2.2 for critical densities between 3.9 and 6.1 x 10^12 cm^-2, and the best R^2 is at about 4.8 x 10^12 with t about 1.7.

**In plain language.** The study measures how electricity starts to flow in an atom-thin transistor. It argues that current first finds a connected path through patches, like water through a sponge. The data fit that idea but do not show it, partly because a key number in the fit was set by a limit the analysis imposed.

## 2. What the paper establishes

- The 1 nA threshold voltage rises by about 0.65-0.68 V on cooling (A-02, A-03).
- Above about 2 V the Hall signal is usable, and Vg orders the density better than overdrive (B-01, B-03). The Hall-derived capacitance agrees with the geometric estimate to 8 % (B-07).
- dσ/dT changes sign between 1.5 and 1.6 V (C-01); the cited work does report that such an estimate exceeds a scaling threshold (C-05).
- The 6 K curve of Fig. S6 behaves as described (D-06), and the apparent activation energy also falls to zero in three further devices (F-02).
- The 6 K offset between the Hall-extrapolated charge onset (near 0.6 V) and the 1 nA threshold (1.09 V) is consistent with localized gate charge near onset (part of B-05).
- The modest statements that no quantum transition is required by these data and that calibrated-density studies are limited stand (E-07, E-09, A-01).
- The scan limits, fit window and both threshold definitions are disclosed, and the fit numbers reproduce from the plotted points.

## 3. Main problems

### 3.1 Critical

#### I-1: Percolation is not established and the Hall data do not show it (E-01, E-02)

The Hall collapse is measured at 2.0 V and above, far from the 1.4 V onset, where a gated channel has n = C(Vg - V0)/q whatever the onset mechanism. The other two lines are weak (I-4, I-5). No alternative is tested. The data remain compatible with percolation among other disorder-related pictures. Resolution: near-threshold, low-temperature σ(n) with free parameters and a test that separates the candidates.

#### I-2: The Ea = 0 point is not shown to be a percolation threshold (C-03)

It is where an apparent slope over 135-285 K reaches zero. [15] fits thresholds from σ(n) at low temperature instead [C-001]. Resolution: an independent low-temperature threshold that agrees with it.

#### I-3: No measurement isolates dielectric disorder (E-03)

No dielectric or channel-quality variation is reported; all devices use HfO2 and MOCVD MoS2. Resolution: a two-factor device comparison.

### 3.2 Major

#### I-4: The scaling fit inherits its answer from a scan limit (D-01, D-02, D-03, D-04, D-07)

S5 scans nc from 0.90 ns,min. The reported nc sits on that floor at all four temperatures. Setting nc = 0.90 n(VMIT) reproduces the 6 K curve of Fig. S6 from 1.4 V upward (the plotted points start at 1.4 V), so its apparent selection of 1.4 V comes from the factor 0.90. At 15 and 20 K, Fig. S6 itself favours 1.35 and 1.30 V. R^2 is higher below the floor. Separately, 4/3 is the 2D correlation-length exponent; the conductivity exponent is 1.310 ± 0.001 [C-002]. The reported 1.31 matches that even better, but it is set by the floor. Resolution: unconstrained fits near threshold with uncertainties.

#### I-5: The activation analysis operates with Ea below kT (C-02, C-04)

Ea is 20 meV or less while kT is 11.6-24.6 meV, ln σ changes by less than 1 over the window, and data below 135 K are excluded. Resolution: other temperature laws and window dependence.

#### I-6: Large barriers come from deep subthreshold, and three of four are not shown (E-04, F-03)

147 meV is at 0.5 V; from 0.75 V up Ea is at most 20 meV. Table S1 values of 57-121 meV for other devices are not plotted; Fig. S7 stops near 22 meV. Resolution: show the Arrhenius data and compare with disorder-free subthreshold behaviour.

#### I-7: The Hall collapse is looser than stated near VHall (B-02)

At 2.0 V the density ranges from 0.85 to 1.9 x 10^13 cm^-2; from 3 V up the spread is about ±4-7 %. Resolution: error bars and ns(T) at fixed Vg.

#### I-8: The Hall-Vth contrast does not by itself show two populations (B-04, B-05)

A subthreshold 1 nA threshold can move with temperature while the charge far above threshold does not, so Hall density need not follow it. The 6 K offset does suggest localized charge near onset, which ordinary band-tail filling describes; no distinct population is measured. Resolution: a band-tail electrostatic model, or capacitance against Hall charge, compared with the data.

#### I-9: nc is an extrapolated gate charge (B-08)

No Hall density is measured at 1.4 V, and ±0.11 x 10^12 omits VMIT; ±0.05 V alone gives ±0.39 x 10^12. Resolution: a measurement at the transition, or the quantity named as total induced charge with the full uncertainty.

#### I-10: The voltage hierarchy depends on the threshold definition (A-06, E-06)

The SM's extrapolated Vth is 1.59, 1.76, 1.70 and 1.43 V at 6, 95, 180 and 270 K, above VMIT = 1.4 V, although the SM states that conclusions are independent of the definition. Resolution: state the hierarchy for the 1 nA criterion only.

## 4. Minor and cosmetic points

- A-04: the hBN work concerns bias-stress instability, not cooldown shift.
- A-05: the extrapolated Vth falls below about 100 K.
- D-05: the two densities differ because of the scan floor, which should be stated.
- B-06, E-05: the supporting sources could not be read to the needed detail.
- E-08: nc as a figure of merit is untested.
- F-01: the third device's Hall data are very noisy; its slope (about 5 uF cm^-2) deserves a stated gate configuration.
- Table S1 gives VMIT ~1.6 V for the 8 nm DG device; Fig. S7(f) marks about 1.7 V.
- R^2 is 0.993 in Fig. 4(b) and 0.992 in Fig. S5(a).
- Temperature range is quoted as 6-270 K; figures reach 285 and 300 K.
- No magnetic field, geometry, sweep protocol or data statement.

## 6. References

[15] and [16] support their use, [15] in part [C-001, C-003]. [26] supports only in part [C-004]. [31] and [28] were read as abstracts [C-005, C-006]; [27] and [33] only as records [C-007, C-009]; [19] as an abstract [C-008]. Han et al. [12] treats band tails in turn-on [C-010].

## 7. Methods

Sound: on-state Hall linearity and capacitance check, disclosure of fit windows and both Vth definitions, replication of trends on further devices. Gaps: activation analysis window, fit bound, no discriminating control, missing experimental details and data.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) low-temperature σ(n) near onset, threshold and exponent free; (2) a test that separates percolation from band-tail activation and localization crossover; (3) the same channel on different dielectrics. Then: Hall or capacitance data through onset with uncertainties; Arrhenius window study; data for all tabulated barriers.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: percolation established | not established |
| E-02: Hall collapse is direct evidence | not established |
| B-02: Hall density temperature independent | established in part |
| C-02: Ea vanishes at 1.4 V | established in part |
| C-03: that point is the percolation threshold | not established |
| B-08: nc = 6.18 x 10^12 cm^-2 | established in part |
| E-03: dielectric disorder is the key parameter | not established |
| E-04: barriers exceed room-temperature kT | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Device description | 1 | Supported | none | Medium |
| A-02 | Vth shifts up on cooling | 1 | Supported | none | High |
| A-03 | Size of the Vth shift | 1 | Supported | none | High |
| A-04 | Trapping as the cause, with hBN comparison | 2 | Partially Supported | Minor | Medium |
| A-05 | Both Vth methods rise on cooling | 1 | Partially Supported | Minor | High |
| A-06 | Conclusions independent of Vth definition | 2 | Contradicted | Major | High |
| B-01 | Hall signal usable only above 2 V | 1 | Supported | none | Medium |
| B-02 | Temperature-independent Hall density | 2 | Partially Supported | Major | High |
| B-03 | Collapse against Vg, not overdrive | 2 | Supported | none | Medium |
| B-04 | Single-population expectation | 2 | Unsupported | Major | Medium |
| B-05 | Two carrier populations | 2 | Partially Supported | Major | Medium |
| B-06 | Similar phenomenology elsewhere | 1 | Cannot Evaluate | Minor | Low |
| B-07 | Measured versus geometric capacitance | 1 | Supported | none | Medium |
| B-08 | Critical density nc | 1 | Partially Supported | Major | High |
| C-01 | Sign change of dσ/dT | 1 | Supported | none | High |
| C-02 | Apparent activation energy falls to zero | 2 | Partially Supported | Major | High |
| C-03 | Ea = 0 identifies the percolation threshold | 2 | Unsupported | Critical | Medium |
| C-04 | Activated conduction describes the insulating side | 2 | Unsupported | Major | High |
| C-05 | dσ/dT crossover lies above the true threshold | 1 | Supported | none | High |
| D-01 | Percolation fit with t = 1.31 | 2 | Partially Supported | Major | High |
| D-02 | Agreement with 4/3 | 2 | Unsupported | Major | High |
| D-03 | Scaling as independent validation of VMIT | 2 | Contradicted | Major | High |
| D-04 | Fitted critical density | 2 | Unsupported | Major | High |
| D-05 | Discrepancy of the two densities is expected | 2 | Partially Supported | Minor | High |
| D-06 | Exponent moves away from 4/3 as VMIT changes | 1 | Supported | none | High |
| D-07 | Robustness across low temperatures | 2 | Unsupported | Major | High |
| E-01 | Percolation established as the mechanism | 2 | Unsupported | Critical | Medium |
| E-02 | Hall collapse as direct evidence (title) | 2 | Unsupported | Critical | High |
| E-03 | Dielectric disorder is the key parameter | 2 | Unsupported | Critical | High |
| E-04 | Large activation barriers | 2 | Partially Supported | Major | High |
| E-05 | Comparison with first-principles fluctuations | 2 | Cannot Evaluate | Minor | Low |
| E-06 | Three voltage scales | 2 | Partially Supported | Major | High |
| E-07 | No quantum phase transition required | 2 | Supported | none | Medium |
| E-08 | nc as figure of merit | 2 | Unsupported | Minor | High |
| E-09 | Few studies with calibrated densities | 1 | Supported | none | Low |
| F-01 | Hall collapse in three more devices | 1 | Partially Supported | Minor | Medium |
| F-02 | Ea approaches zero in three more devices | 1 | Supported | none | Medium |
| F-03 | Barrier range across devices | 2 | Cannot Evaluate | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Das Sarma, M. P. Lilly, E. H. Hwang et al., Two-Dimensional Metal-Insulator Transition as a Percolation Transition in a High-Mobility Electron System, Phys. Rev. Lett. 94, 136401 (doi:10.1103/PhysRevLett.94.136401) | full_text | corrected |
| C-002 | P. Grassberger, Conductivity Exponent and Backbone Dimension in 2-d Percolation, arXiv:cond-mat/9808095 (arXiv:cond-mat/9808095) | full_text | confirmed |
| C-003 | L. A. Tracy, E. H. Hwang, K. Eng et al., Observation of percolation-induced two-dimensional metal-insulator transition in a Si MOSFET, Phys. Rev. B 79, 235307 (doi:10.1103/PhysRevB.79.235307) | full_text | confirmed |
| C-004 | H.-Y. Lan, S.-H. Yang, K.-A. Kantre et al., Reliability of high-performance monolayer MoS2 transistors on scaled high-κ HfO2, npj 2D Materials and Applications 9, 5 (doi:10.1038/s41699-025-00527-7) | full_text | confirmed |
| C-005 | B. Van Troeye, F. Ducry, M. Dossena et al., Impact of Interface and Surface Oxide Defects on WS2 Electronic Properties from First Principles, ACS Nano 19, 11664 (doi:10.1021/acsnano.4c08959) | abstract | confirmed |
| C-006 | T. Kamiya, K. Nomura, H. Hosono, Electronic Structures Above Mobility Edges in Crystalline and Amorphous In-Ga-Zn-O: Percolation Conduction Examined by Analytical Model, Journal of Display Technology 5, 462 (doi:10.1109/JDT.2009.2022064) | abstract | confirmed |
| C-007 | A. Takagi, K. Nomura, H. Ohta et al., Carrier transport and electronic structure in amorphous oxide semiconductor, a-InGaZnO4, Thin Solid Films 486, 38 (doi:10.1016/j.tsf.2004.11.223) | metadata | unverified |
| C-008 | B. H. Moon, J. J. Bae, G. H. Han et al., Anomalous Conductance near Percolative Metal-Insulator Transition in Monolayer MoS2 at Low Voltage Regime, ACS Nano 13, 6631 (doi:10.1021/acsnano.9b00755) | abstract | confirmed |
| C-009 | D. Stauffer and A. Aharony, Introduction To Percolation Theory, 2nd ed. (doi:10.1201/9781315274386) | metadata | unverified |
| C-010 | Z. Han, R. K. A. Bennett, D. Donadio et al., Band Tail States: Speed Bump or End of the Road for Two-Dimensional Semiconductors?, arXiv:2610.10953 (arXiv:2610.10953) | abstract | confirmed |

## Appendix C: Limits of this review

- [27] and [33] not opened beyond their records; [19], [28], [31] and Han [12] read as abstracts.
- Refit uses marker positions from Fig. 4(b); other temperatures were not refit. No raw data.
- Hall densities of Fig. 2(a) and the points of Fig. S6 were read from vector paths; other figure values by eye from renders.
- No search for author information or earlier reviews was made.
