# Review of "A broadband superconducting rectenna based on nonreciprocal transport in infinite-layer nickelates"

| | |
|---|---|
| Paper | arXiv:2612.05350, version v1 (3 December 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a roughly 10 nm Nd0.8Sr0.2NiO2 film shows an odd-in-field second-harmonic resistance under in-plane field, peaked inside its superconducting transition, and that the same film produces an odd-in-field DC voltage when a nearby resistor is driven with microwaves, at frequencies up to 34.6 GHz. The measurements themselves are clearly shown: the odd second-harmonic signal (B-02, B-03), its in-plane angular dependence (B-09), the RF-induced DC voltage and its on/off control (D-01, D-07, E-04), and its close resemblance to the second-harmonic signal (D-03). What is not established is the physics the title and abstract attach to them. Neither the second-harmonic signal nor the DC voltage is separated from a thermoelectric (Nernst) voltage driven by heating, which in this geometry has the same field symmetry, angular form and temperature dependence (B-04, D-06); the vortex-to-paraconductivity crossover rests on fits whose forms and parameters are not given (C-06, C-07); and the microwatt sensitivity rests on a linearity criterion rather than a noise-based detection limit, with the attenuation in a supplementary figure not supplied (E-06, E-07). The single most important reason is the missing control against heat-driven signals.

**In plain language.** The authors grew a very thin superconducting film and found that, in a magnetic field, it responds slightly differently to current flowing one way than the other, and that it turns microwaves from a nearby source into a small DC voltage. Those signals are real and are shown clearly. But the paper does not rule out a simpler cause: the film being warmed unevenly, which in a magnetic field also produces voltages of exactly this kind. Claims that the device is an ultra-sensitive microwave detector also rest on a definition of the detection limit that does not measure sensitivity.

## 2. What the paper establishes

- The film is the infinite-layer phase (A-01), superconducts with an onset of 12.1 K by a stated criterion and reaches zero resistance near 4 K (A-03), and has a cusp-like Bc2(α) better described by the 2D Tinkham form than by the 3D mass model (A-04). The in-plane and out-of-plane rotations of Rω show the anisotropy expected of a thin superconductor (B-05, B-08), and the four-fold in-plane anisotropy agrees with published work on these films [C-006].
- The first-harmonic resistance is even in field (B-01). The second-harmonic resistance is odd in field, up to about 0.13 Ω at 9 T, near zero at B = 0, and largest inside the resistive transition (B-02, B-03). In the plane, it is largest for field perpendicular to the current and near zero for field along it (B-09), and the two rotations agree at the shared orientation (B-06).
- The two cited observations behind the proposed mechanism are reported accurately (C-03, C-04).
- Applying microwaves to a nearby resistor produces an odd-in-field DC voltage in the film, up to about 36 μV at 0 dBm and 2.05 GHz, with the same field and temperature dependence as R2ω (D-01, D-03). The voltage switches cleanly with the RF on and off at 2 GHz and at 14.8, 21.6 and 34.6 GHz, so it is caused by the applied RF and not by ambient fluctuations (D-07, E-04). The phenomenological equation linking the DC and 2ω terms is applied correctly [C-001] (D-05).
- The highest frequency with a shown DC response (34.6 GHz) is above the operating frequencies reported in the cited superconducting rectifier works (F-01) [C-001, C-002, C-009, C-010].
- Sound practice: the growth conditions are given in full; the ×20 scaling of the high-frequency data is stated and checks against the on/off steps; the paper states the antisymmetrization of the DC data and the criterion for Tc and Bc2.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails outright: each has a narrower form that the data support.

### 3.2 Major

**3.2.1 Thermoelectric alternative not excluded (B-04, B-10, D-06, F-02).** In this geometry (current along x, field along y, film on a substrate), a temperature gradient across the film thickness produces a Nernst voltage along the current that is odd in B, varies with the in-plane field angle exactly as a term ∝ I·(P×B), and can be sizeable near a superconducting transition, where fluctuating pairs alone generate a Nernst signal [C-012]. Joule heating by the measuring current produces such a gradient at 2ω [C-011]; heat from the RF emitter, which dissipates 1–100 mW next to the film, would produce one at DC. The paper itself attributes the fall of VDC at high power to RF heating (p. 7). Nothing in the paper separates these signals from nonreciprocal transport: no excitation current or frequency is given, R2ω is not shown against current, no DC current-reversal measurement is shown, and the emitter is never driven without RF. The close resemblance of VDC and R2ω (D-03) is expected under either explanation. What would resolve it: R2ω against current and frequency; VDC with the emitter driven by DC at matched dissipation; an on-chip thermometer with RF on.

**3.2.2 The vortex-to-paraconductivity crossover is proposed, not shown (C-06, C-07).** The two segments of |γ|(T) at 1–2 T are real. Their assignment rests on fits at one field of γ ∝ (T−TBKT)^−3/2 and γ ∝ (1−R/RN)^2, with no TBKT, RN, ranges, parameters or residuals given. The first form has theoretical support [C-007]; the second has no source. The low-temperature divergence is a ratio of two quantities going to zero, and the same theory expects two features in γ(T) from vortex physics alone [C-007]. No BKT transition is measured (C-01). What would resolve it: an independent location of the mean-field T0 (for example from fluctuation conductivity) set against the change in γ(T) at each field, and fits with sourced forms and stated parameters.

**3.2.3 Sensitivity not established (E-06, E-07, F-03, F-04).** The "lowest detection power" of 0.3 mW is the point where VDC leaves a linear fit (Fig. 5d), and the deviation is upward, as a 1–2 μV offset makes it (the RF-off baseline in Fig. 5b is about 1.2 μV). No voltage noise or noise-equivalent power is given. The text also gives a different threshold, −20 dBm (10 μW), for the same data (E-05). The conversion to "a few μW" uses a 15–20 dB attenuation from Fig. S8 (not supplied) measured between two emitters, not at the film. The arithmetic is right (0.3 mW less 15–20 dB is 3.0–9.5 μW), and a response is visible at source powers down to about 0.1 mW, but the starting value is not a detection limit and the attenuation cannot be checked. What would resolve it: a measured noise spectral density and NEP at 3.6 GHz, referred to a calibrated power at the film.

**3.2.4 "Up to 34.6 GHz" is at selected frequencies (E-01, E-03).** Below about 13 GHz the response is continuous but strongly structured; from 14 to 40 GHz, at 100 mW source power, it is resolved only at narrow peaks near 14.8, 21.6, 33 and 34.6 GHz, and per unit source power it is two to three orders of magnitude weaker than near 2–5 GHz. The claim that the emitter, not the film, sets this limit and that the intrinsic cutoff lies well beyond 34.6 GHz rests on Supplementary Note 5, which was not available. Whether the high-frequency response is odd in field is not shown. What would resolve it: a response normalized by delivered power, and VDC(±B) at the high frequencies.

**3.2.5 Platform claim from one film (F-03).** All data come from one film; no second device, no ageing information, no efficiency (D-10) and no NEP. "Versatile materials system" and "ultralow-power" go beyond what one sample with these metrics shows.

## 4. Minor and cosmetic points

- Fig. 4c's field colour scale gives VDC the opposite sign to Fig. 4b at the same frequency and power (D-04).
- Fig. 4f peaks near RL ≈ 0.4 kΩ, said to match the sample resistance "around 350 Ω", but Figs. 2b, 2d give about 75 Ω at 4 K and 9 T (D-08); the measured power curve is about twice the plotted guide away from the peak and the guide's formula is not given (D-09). The RF power and frequency for Fig. 4f are not stated.
- The symmetric part removed by antisymmetrization is never shown (D-02); whether R2ω was also antisymmetrized is not stated (B-02).
- The yz rotation (Fig. 3c) is not described by the I·(P×B) form invoked for the xy rotation: R2ω falls by about 95% when the field is tilted 10° out of plane, although the perpendicular in-plane component changes by under 2% (B-10). The switching function claimed from it is not demonstrated (B-07). The about 20° phase offset in Fig. 3f is attributed to a residual out-of-plane field without a measurement (B-11).
- The temperature of the Fig. 3 rotations, and T and B for Figs. 4e and 5, are not stated.
- The 2D GL fit parameters (ξGL, dSC) are not reported (A-05); the film thickness is not measured; the "consistent with previous reports" statement has no comparison (A-06).
- The polarity from nonuniform reduction and the vortex-density picture are argued by analogy with other samples and are not measured or calculated for this film (C-02, C-05).
- The phase-diagram regime points have no stated extraction criterion (C-08).
- Responsivity is in a missing note; from Fig. 5d it is about 0.02–0.03 V/W at 2–3.6 GHz on a source-power basis and lower at higher frequency (E-08).
- The introduction's comparison with semiconductor rectifiers carries no citation or figures of merit (F-05).
- Crystalline-quality evidence is in the missing Fig. S1 (A-02); the emitter attribution of the spectral features is in the missing Note 5 (E-02).
- The comparison of operating frequency with [16] compares tested ranges; [16] states that its 900 MHz limit was set by its equipment (F-01).

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Five references were read in depth. [16] supports the γ definition, the DC/2ω equation and the 0.9 GHz figure, and notes that 0.9 GHz was an equipment limit [C-001]. [43] supports "up to 4 GHz" (read as its arXiv preprint) [C-002]. [18] supports the comparison only in part, because it rectifies ambient noise dominated by a few MHz and reports no driven frequency range [C-003]. [40] reports asymmetric residual oxygen at superlattice interfaces and nonreciprocal transport with a cosine angular form and current-dependent R2ω; the paper applies this to its own film by analogy [C-004]. [14] supports vortex and fluctuation nonreciprocity and the (T−TKT)^−3/2 form, but not the paraconductivity form fitted, and expects a two-peak γ(T) from vortices alone [C-007]. Abstracts of [39] and [41] support what they are cited for [C-005, C-008]. Two uncited works bear on the thermoelectric alternative [C-011, C-012]. No reference record carries a notice; one record differs from the cited year only by online against print date ([20]).

## 7. Methods

- Film preparation (Topic 1): growth conditions complete; thickness and composition not measured; no structural measurement of the interface on which the mechanism is placed.
- Harmonic transport (Topic 2): excitation current, frequency, lock-in phase, time constant and symmetrization not stated; no current dependence of R2ω; field alignment not described.
- Thermal alternatives (Topic 3): not addressed; the main gap of the paper.
- Fitting (Topic 4): no fitted parameter reported anywhere; γ fits at one field with one unsourced form.
- RF setup and detector metrics (Topic 5): emitter undescribed; no noise or NEP; detection threshold defined by linearity; two thresholds disagree.
- Processing and consistency (Topic 6): stated scaling checks out; sign and resistance inconsistencies in Fig. 4.
- Replication and availability (Topic 7): one sample; no data statement; supplement not available.

## 8. What would settle the open questions

Most decisive first. The first three settle the Major findings on mechanism; there are no Critical findings.

1. VDC with the emitter driven by DC (or kHz) current at the same dissipated power as the RF runs, at the same T and B; and an on-chip thermometer reading with RF on (D-06, F-02).
2. R2ω against excitation current over at least a decade and against excitation frequency, with the current stated, and a DC V(+I) − V(−I) measurement (B-04).
3. A noise spectral density and NEP at 3.6 GHz, with the power at the film from a calibrated transfer measurement (E-06, E-07).
4. VDC(+B) and VDC(−B) at 21.6 and 34.6 GHz, and the response normalized by delivered power from 1 to 40 GHz (E-01, E-03, F-02).
5. An independent determination of T0 (fluctuation-conductivity analysis of Rω) set against the change in γ(T), with all fit forms sourced and parameters stated (C-06, C-07); V–I exponents for the BKT claim (C-01).
6. A second, independently grown film (F-03); the supplementary file (A-02, E-02, E-03, E-08).
7. Corrected Fig. 4c labels and the two-terminal source resistance for Fig. 4f (D-04, D-08).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: R2ω is odd in field | established |
| B-03: R2ω strongest near the transition | established |
| B-04: the odd R2ω is nonreciprocal superconducting transport | established in part |
| C-07: γ(T, B) shows a vortex-to-paraconductivity crossover and gives a phase diagram | established in part |
| D-06: the rectenna builds on the nonreciprocal superconducting response | established in part |
| D-07: microwave excitation is converted into a measurable DC voltage | established |
| E-01: DC response up to 34.6 GHz | established in part |
| E-07: detection down to a few μW incident power | established in part |
| F-01: operating frequency exceeds earlier superconducting rectifiers | established |
| F-03: nickelates established as a versatile system for broadband, ultralow-power sensing and harvesting | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The emergence of the Nd0.8Sr0.2NiO2 (001) and (002) reflections confirms the formation… | 1 | Supported | none | Medium |
| A-02 | The optical image of the nickelate thin film and the X-ray diffraction… | 1 | Cannot Evaluate | Minor | High |
| A-03 | The superconducting transition onset temperature is 12.1 K, defined by the crossing… | 1 | Supported | none | High |
| A-04 | The sharp peak around 90° fits well with the Tinkham model, indicating… | 1 | Supported | none | Medium |
| A-05 | The consistency between the G-L formula fitting and the experimental data further… | 1 | Partially Supported | Minor | Medium |
| A-06 | The basic transport properties of the Nd0.8Sr0.2NiO2 thin film are consistent with… | 1 | Unsupported | Minor | Medium |
| B-01 | the Rω(B)-T curves nearly overlap with the corresponding Rω(-B)-T curves, indicating that… | 1 | Supported | none | High |
| B-02 | R2ω displays a pronounced antisymmetric behavior with respect to the magnetic field,… | 2 | Supported | none | Medium |
| B-03 | The nonlinear response becomes most pronounced near the superconducting transition | 1 | Supported | none | High |
| B-04 | we report the observation of nonreciprocal superconducting transport ... in Nd0.8Sr0.2NiO2 thin-film… | 2 | Partially Supported | Major | Medium |
| B-05 | Such behavior is consistent with the strong sensitivity of two-dimensional superconductivity to… | 1 | Supported | none | Medium |
| B-06 | the second-harmonic resistance shows a highly anisotropic angular dependence (Figure 3c), with… | 1 | Supported | none | Medium |
| B-07 | by controlling the out-of-plane field component, one can switch the nonreciprocal response… | 2 | Partially Supported | Minor | Medium |
| B-08 | the first-harmonic resistance shows a four-fold modulation (Figure 3e), consistent with the… | 1 | Supported | none | Medium |
| B-09 | the nonreciprocal response reaches its maximum when the magnetic field is perpendicular… | 1 | Supported | none | High |
| B-10 | Such angular dependence is consistent with the nonreciprocal transport observed in inversion-asymmetric… | 2 | Partially Supported | Minor | Medium |
| B-11 | the maximum position deviates slightly from 0°, which may originate from a… | 1 | Unsupported | Minor | Medium |
| C-01 | In the low-temperature vortex-motion regime (i), the system undergoes a Berezinskii-Kosterlitz-Thouless (BKT)… | 2 | Unsupported | Minor | Medium |
| C-02 | The out-of-plane polarity potentially arising from nonuniform topochemical reduction can break inversion… | 2 | Unsupported | Minor | Medium |
| C-03 | scanning SQUID measurements on Nd1−xSrxNiO2 thin films revealed spatially inhomogeneous superfluid density… | 1 | Supported | none | Medium |
| C-04 | asymmetric residual oxygen distributions near the interfaces have recently been observed in… | 1 | Supported | none | High |
| C-05 | For positive current (j+), vortices are driven through regions with higher vortex… | 2 | Unsupported | Minor | Medium |
| C-06 | The inset of Figure 2f shows that the high-temperature response can be… | 2 | Partially Supported | Major | Medium |
| C-07 | The temperature- and field-dependent nonreciprocal coefficient reveals a crossover from vortex-motion-dominated transport… | 2 | Partially Supported | Major | Medium |
| C-08 | The evolution of |γ| with temperature and magnetic field allows us to… | 2 | Partially Supported | Minor | Medium |
| D-01 | Figures 4b and 4c show the DC response of the nickelate device… | 1 | Supported | none | High |
| D-02 | all the data are antisymmetrized to exclude other minor effects | 1 | Unsupported | Minor | Medium |
| D-03 | The field- and temperature-dependent DC responses exhibit similar characteristics to those of… | 2 | Supported | none | Medium |
| D-04 | Rectification response versus temperature with RF signal applied under different magnetic fields. | 1 | Partially Supported | Cosmetic | High |
| D-05 | According to this equation, the nonreciprocal (2ω) term and the DC term… | 1 | Supported | none | High |
| D-06 | Building on this nonlinear superconducting response, we demonstrate a nickelate superconducting rectenna | 2 | Partially Supported | Major | Medium |
| D-07 | a nickelate superconducting rectenna that converts microwave excitation into a measurable DC… | 1 | Supported | none | High |
| D-08 | The maximum output power occurs when the load resistance is comparable to… | 1 | Partially Supported | Minor | Medium |
| D-09 | The evolution of the output power under different load resistances fits the… | 1 | Partially Supported | Minor | Medium |
| D-10 | These dynamic responses and load-dependent output-power measurements demonstrate the feasibility of infinite-layer… | 2 | Partially Supported | Minor | Medium |
| E-01 | We conducted RF detection measurements up to 40 GHz and found that… | 2 | Partially Supported | Major | Medium |
| E-02 | the discrete spectral features arise from the emitter response rather than the… | 1 | Cannot Evaluate | Minor | High |
| E-03 | Crucially, the highest detectable frequency is not limited by the intrinsic material… | 2 | Cannot Evaluate | Major | High |
| E-04 | The switchable, stable DC response at selected frequencies (Fig. 5b) confirms that… | 1 | Supported | none | High |
| E-05 | In Figure 5c, we resolve a non-zero DC response down to −20… | 1 | Unsupported | Minor | Medium |
| E-06 | The lowest detection power is 0.3 mW for the 3.6 GHz RF… | 2 | Unsupported | Major | Medium |
| E-07 | we estimate that the attenuation of the RF signal in the wiring… | 2 | Partially Supported | Major | Medium |
| E-08 | We further estimate the responsivity in Supplementary Note 7; the device achieves… | 1 | Cannot Evaluate | Minor | Medium |
| F-01 | This demonstrated operating frequency exceeds those reported for representative earlier superconducting rectifiers,… | 2 | Supported | none | Medium |
| F-02 | the present demonstration of rectification at frequencies up to 34.6 GHz extends… | 2 | Partially Supported | Major | Medium |
| F-03 | These results establish infinite-layer nickelates as a versatile materials system for nonlinear… | 2 | Partially Supported | Major | Medium |
| F-04 | The combination of μW-level sensitivity, magnetic-field-tunable nonreciprocity, and a bandwidth advantage over… | 2 | Partially Supported | Minor | Medium |
| F-05 | Compared with conventional semiconductor rectifiers, superconducting rectifiers exhibit high sensitivity, low dissipation,… | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | E. Zhang et al., Nonreciprocal superconducting NbSe2 antenna, Nat. Commun. 11, 5634 (2020) [paper's ref. 16] | full_text | confirmed |
| C-002 | H.-X. Lou et al., Quantized radio-frequency rectification in a kagome superconductor Josephson diode, Nat. Nanotechnol. 21, 554 (2026) [paper's ref. 43] | full_text | confirmed |
| C-003 | J. Lustikova et al., Vortex rectenna powered by environmental fluctuations, Nat. Commun. 9, 4922 (2018) [paper's ref. 18] | full_text | confirmed |
| C-004 | T. Nishida et al., Nonreciprocal charge transport in asymmetric oxygen-reduced La0.8Sr0.2NiO2 superlattices, Commun. Phys. 9, 200 (2026) [paper's ref. 40] | full_text | confirmed |
| C-005 | Z. Li et al., Correlation between superfluid density and transition temperature in infinite-layer nickelate superconductor Nd1-xSrxNiO2, Natl. Sci. Rev. 13, nwag068 (2026) [paper's ref. 39] | abstract | confirmed |
| C-006 | H. Ji et al., Rotational symmetry breaking in superconducting nickelate Nd0.8Sr0.2NiO2 films, Nat. Commun. 14, 7155 (2023) [paper's ref. 35] | full_text | confirmed |
| C-007 | S. Hoshino, R. Wakatsuki, K. Hamamoto, N. Nagaosa, Nonreciprocal charge transport in two-dimensional noncentrosymmetric superconductors, Phys. Rev. B 98, 054510 (2018) [paper's ref. 14] | full_text | confirmed |
| C-008 | P. Dong et al., Nonreciprocal superconductivity at Ti2O3/GaN interface, APL Quantum 2, 016114 (2025) [paper's ref. 41] | abstract | confirmed |
| C-009 | M. Castellani et al., A superconducting full-wave bridge rectifier, Nat. Electron. 8, 417 (2025) [paper's ref. 44] | full_text | confirmed |
| C-010 | J. Ingla-Aynés et al., Efficient superconducting diodes and rectifiers for quantum circuitry, Nat. Electron. 8, 411 (2025) [paper's ref. 17] | full_text | confirmed |
| C-011 | C. O. Avci et al., Interplay of spin-orbit torque and thermoelectric effects in ferromagnet/normal metal bilayers, Phys. Rev. B 90, 224427 (2014) | abstract | confirmed |
| C-012 | A. Pourret et al., Observation of the Nernst signal generated by fluctuating Cooper pairs, Nat. Phys. 2, 683 (2006) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary material was not available: no supplement accompanies the arXiv PDF and the abstract page lists no ancillary files. Missing items: Fig. S1, Supplementary Notes 5, 6 and 7, Table S1, Fig. S8. Claims A-02, E-02, E-03 and E-08 are Cannot Evaluate for this reason, and E-07 and F-04 depend partly on missing items.
- No raw data were available; all values read from figures are approximate readings of the plotted curves at 100–300 dpi.
- [43] was read as its arXiv preprint (publisher full text paywalled). [14], [17] and [44] were read as arXiv versions. [39], [41], and the two uncited works C-011 and C-012, were read at abstract level only; the verdicts that cite C-011 and C-012 use them only for the existence of thermoelectric second-harmonic and superconducting Nernst signals, which their abstracts state.
- References not deep-dived: [24], [36], [37], [38], [42] and the background references; their records were checked, not their content. [37] (a book) was not checked.
- The thermoelectric alternative is raised as an untested explanation with the same symmetry; this review did not estimate its magnitude for this device, which would need the excitation current, the thermal resistances and the Nernst coefficient of the film.
- The whole review was run by one agent; no sub-agents were available in this environment, so Phase 7 was not done in a fresh context (see 07_verification.md).
