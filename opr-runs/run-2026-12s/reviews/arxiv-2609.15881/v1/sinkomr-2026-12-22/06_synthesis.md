# Review of "High-Temperature Hydrogen Sensors Based on Gallium Oxide Heterojunction Diodes"

| | |
|---|---|
| Paper | arXiv:2609.15881v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper holds one Pt/β-Ga2O3 Schottky diode and two Pt/Cr2O3/β-Ga2O3 diodes (Mg- or N-doped Cr2O3) at 600 C for roughly 800 to 1800 h, cycling 500-1500 ppm H2 in N2. The core observation holds: each device shown keeps the three concentrations apart for weeks. The summaries of how the devices degrade are stronger and more uniform than the plots allow (for example, only one of the three declines gradually, and the N-doped device failed near 800 h although the conclusion says the p-n devices exceeded 1000 h), and each architecture is represented by a single device. The mechanistic statements (proton dipole, Mg migration, Pt restructuring as cause, nitrogen confinement) are consistent with the data in places but are not established by them.

**In plain language.** The sensors respond to small amounts of hydrogen at very high temperature for a long time, which is a useful result. Only one sensor of each kind is shown, and tests were done only in nitrogen. Some sentences in the text do not match the graphs. The explanations of why the sensors work and why they wear out still need direct tests.

## 2. What the paper establishes

- Each device shown separates 500, 1000 and 1500 ppm H2 in N2 at 600 C for weeks (D-01).
- The Mg-doped device loses about 70 % of its signal in 200 h and then declines slowly to about 1085 h (D-02, D-03, D-21).
- The N-grown device has a nearly flat signal until it fails near 800 h (D-04).
- The Pt Schottky device gives the largest response and changes strongly after about 1100 h (D-06, D-08).
- No H2 steps at 200 C or below and clear steps at 300 C in the Mg device, with matching up and down staircases (C-02, C-03); the largest H2/N2 contrast is near zero bias (C-01).
- The rectification ratios in Table 1 agree with the J-V panels (D-20).
- As-grown nitrogen is uniform in the Cr2O3 film (F-01); the aged Pt film has broken into particles (F-06); Cr2O3 is far on the stable side of reduction (B-01).
- Sound practice: long continuous data with raw transients plotted, a stated caution on parameter correlation, and post-mortem comparison with reference samples.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Degradation summaries do not match the plots (D-05, D-07, D-11, D-12, D-13)

Figs. 4b, 5b, 6b and 7a show three different histories. Only the Mg device declines gradually (D-11). The Pt response is not stable to 1000 h: sensitivity goes 64 to 32 to 46 uA cm^-2 ppm^-1 between 170 and 990 h (D-07). The common three-stage pattern with p-n decline at about 800 h does not describe the Mg device (D-12). The N device did not exceed 1000 h (D-13). After about 300 h the N device has a higher sensor signal than the Mg device, although it is called the lowest performing; it is lowest in current and sensitivity (D-05). Resolution: per-device statements with defined metrics and functional lifetimes.

#### I-2: One device per architecture (D-14)

The architecture comparison rests on single long-term devices, while S2 reports large device-to-device variation that is not shown and says characterizing it would need a movable-probe-tip instrument; the abstract and conclusion do not carry that caveat. Resolution: replicate devices, starting with the other diodes already measured on each chip.

#### I-3: Barrier lowering is an effective fit quantity and the dipole mechanism is not identified (E-05, E-06)

A higher zero-bias current in H2 gives a smaller fitted barrier. J0, n and Rsh are not reported, the printed diode equation lacks "-1" and q, and doping of Ga2O3 or Cr2O3 by hydrogen, trap-assisted transport and surface paths are not excluded. Resolution: C-V and temperature-dependent J-V in both gases, or a work-function measurement under H2.

#### I-4: Causes of degradation are not tested (E-09, F-08, F-09)

The Mg device has no post-mortem. An order-of-magnitude estimate with the N2 series resistance gives a drop of only about 16-24 mV across it at -0.1 V, not growing with time, so the resistance rise linked to MgO, treated as ohmic, does not by itself explain the loss of H2 current (a non-ohmic interfacial layer is not excluded). TEM shows Pt agglomeration and voids in one device after failure; no intermediate time ties them to the electrical events. Resolution: SIMS/TEM of the Mg and N devices and of Pt devices stopped at several times.

#### I-5: Nitrogen retention and the N-doping alternative (F-02, F-03, F-04)

In Fig. 8a the NO- signal of the aged film is about tenfold below the reference and near the noise. No in-diffusion is detected, but loss of nitrogen is not excluded, the reference is a different thicker growth, and which "1000-hour" sample was measured is unclear since the device failed near 800 h. Resolution: as-grown and aged pieces of one film, quantified.

#### I-6: The N-doped layer is not shown to be p-type (B-07)

No carrier-type or thickness measurement is given; rectification alone does not show a p-n junction. Resolution: Seebeck or Hall data on a companion film.

#### I-7: Viability for extreme environments (G-01)

Tests are in H2/N2 only, without O2, steam or other gases, response or recovery times, detection limit or replicates. The intended hypoxic streams make N2 testing relevant, but do not remove these gaps. The supported statement is that these diodes are candidates for further study in inert atmospheres.

## 4. Minor and cosmetic points

- A-02: Langasite SAW devices keep working far above 550 C.
- A-03: The full texts that could settle the window were not reached.
- A-04: The measured p-n diodes leak more in N2 than the Schottky diode.
- A-05: The cited work reports a 140-hour soak.
- B-02: Thermodynamics gives the direction of reaction, not its rate.
- B-03: The response collapses near 260-290 h but the device keeps conducting to 450 h.
- B-04: Fig. S5 shows H2-to-N2 current ratios near 8-11 around 200-260 h.
- B-05: No materials analysis of the NiO device is shown.
- B-06: No adhesion test or comparison with a fast recipe is shown.
- C-04: Only the Mg-doped device was measured, and no activation energy was extracted.
- C-05: No model, equation or calculation is given.
- C-06: One cycle is shown, and the 500 ppm step has not reached its plateau.
- D-09: The N2 curves are stable; the H2 leakage does not rise progressively.
- D-10: The collapse in Fig. 6b is near 1740 h, and no exponential fit is shown.
- D-15: No temperature-dependent J-V data for this device appear.
- D-16: 2.6 is the value at 0 h, not at 130 h, and 0.28 is not stable.
- D-17: The rise accelerates after about 700 h and reaches about 6.
- D-18: Fig. 7c starts at 0.26 and exceeds 0.5 late in the test.
- D-19: Series resistance in H2 is not plotted or tabulated.
- E-01: One fitted pair is shown; no error statistics or parameters are given.
- E-02: True only if prefactor, field term and fitted ideality are unchanged by H2.
- E-03: The Mg values fall to 0.12-0.19 eV after about 830 h.
- E-04: The absolute barrier heights are not plotted or tabulated.
- E-07: No tunneling analysis is made; the analysis assumes emission over a barrier.
- E-08: The change in barrier is steady for N, but falls by about 40 % for Mg.
- E-10: No evidence on this device, and no account of how a buried layer attenuates a surface dipole.
- F-05: The high-resolution images of the pristine film are not shown.
- F-07: The EDS map is qualitative and the film is no longer uniform.
- "Fig.SX" placeholder (p. 5); "nominal H2 setpoints of based on" (p. 4); Fig. 3b axis unit printed as A for a current density; A* unit printed without the square of K (p. 12); captions of Figs. 4b and 5b omit "concentrations"; Fig. 6b is described as at "start and end" for Fig. 6c although the curves stop near 1010 h; the discussion cites "Figure 6" for sensitivity shown in Fig. 7a.

## 6. References

Ref 44 supports the Mg/MgO statements but reports a 140 h soak, not more than 160 h. Ref 48 supports the NiGa2O4 statement (abstract). The statement that SAW sensors lose piezoelectric response above 550 C is contradicted by a review of langasite devices. The YSZ window could not be checked. Records of the references carrying a DOI match, apart from a small title difference for ref 53; ref 20 carries an erratum that no claim depends on. No notice of retraction was found on the records checked.

## 7. Methods

Sound: long continuous testing, raw transients shown, reference samples for microscopy and SIMS, stated caution about fit correlations. Gaps: one device per type; "sensor signal" undefined; no uncertainties; ascending concentration order only; fit parameters and code absent; gas purity and flows unstated; unmatched SIMS reference; no data statement. Ad hoc checklist items are unverified judgement, with no benchmark source opened.

## 8. What would settle the open questions

1. Signal-versus-time and lifetime for several devices of each type (I-1, I-2).
2. C-V and temperature-dependent J-V in N2 and H2, with all fit parameters (I-3).
3. SIMS/TEM of aged Mg and N devices, and of Pt devices stopped at about 100, 1000 and 1700 h (I-4).
4. As-grown and aged SIMS on one N-doped film with a standard; Seebeck or Hall on a companion film (I-5, I-6).
5. Tests with O2 and humidity, reversed concentration order, response and recovery times (I-7).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: Concentrations distinguished for weeks | established |
| D-05: N lowest but most stable | established in part |
| D-08: Pt changes after 1000 h | established |
| D-11: Signals declined gradually | established in part |
| D-12: Common three-stage pattern | established in part |
| D-13: p-n devices ran over 1000 h | established in part |
| D-14: Degradation depends on architecture | established in part |
| E-05: H2 lowers effective barrier | established in part |
| E-06: Proton dipole mechanism | established in part |
| E-09: Mg migration behind decline | established in part |
| F-03: N stays in the layer | established in part |
| F-04: N doping a stable alternative | established in part |
| F-08: Pt restructuring causes degradation | established in part |
| F-09: Degradation is microstructural | established in part |
| G-01: Viable for extreme environments | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Long-duration studies are scarce | 1 | Supported | none | Medium |
| A-02 | SAW sensors fail above 550 C | 1 | Contradicted | Minor | High |
| A-03 | YSZ window 400-600 C | 1 | Cannot Evaluate | Minor | Low |
| A-04 | p-n diodes leak less | 2 | Unsupported | Minor | High |
| A-05 | Prior work ran over 160 h | 1 | Contradicted | Minor | High |
| A-06 | Prior Mg/MgO finding | 1 | Supported | none | High |
| A-07 | NiGa2O4 formation | 1 | Supported | none | Medium |
| B-01 | Cr2O3 stable when reducing | 1 | Supported | none | Medium |
| B-02 | NiO reduces at once | 2 | Partially Supported | Minor | Medium |
| B-03 | NiO device failure | 1 | Partially Supported | Minor | Medium |
| B-04 | NiO response below 5 | 1 | Contradicted | Minor | Medium |
| B-05 | NiO reduced in first cycle | 2 | Unsupported | Minor | Medium |
| B-06 | Slow Pt improves adhesion | 1 | Unsupported | Minor | Medium |
| B-07 | N-doped Cr2O3 is p-type | 2 | Unsupported | Major | High |
| C-01 | Large response at -0.1 V | 1 | Supported | none | High |
| C-02 | Staircase symmetry | 1 | Supported | none | Medium |
| C-03 | Onset above 200 C | 2 | Supported | none | Medium |
| C-04 | Response thermally activated | 2 | Partially Supported | Minor | High |
| C-05 | Langmuir-Helmholtz explanation | 2 | Unsupported | Minor | High |
| C-06 | Logistic fits are good | 1 | Partially Supported | Minor | Medium |
| D-01 | Concentrations distinguished for weeks | 1 | Supported | none | Medium |
| D-02 | Mg burn-in | 1 | Supported | none | High |
| D-03 | Response confined to low bias | 1 | Supported | none | High |
| D-04 | N-device signal steady | 2 | Supported | none | High |
| D-05 | N lowest but most stable | 2 | Partially Supported | Major | High |
| D-06 | Pt has highest response | 1 | Supported | none | High |
| D-07 | Pt stable to 1000 h | 2 | Contradicted | Major | Medium |
| D-08 | Pt changes after 1000 h | 1 | Supported | none | High |
| D-09 | Pt N2 stable, H2 rising | 2 | Partially Supported | Minor | High |
| D-10 | Pt fails near 1600 h | 1 | Partially Supported | Minor | Medium |
| D-11 | Signals declined gradually | 2 | Partially Supported | Major | High |
| D-12 | Common three-stage pattern | 2 | Partially Supported | Major | High |
| D-13 | p-n devices ran over 1000 h | 2 | Partially Supported | Major | High |
| D-14 | Degradation depends on architecture | 2 | Partially Supported | Major | High |
| D-15 | N device 50-600 C J-V | 1 | Unsupported | Minor | High |
| D-16 | Pt series resistance | 1 | Partially Supported | Minor | High |
| D-17 | N series resistance | 1 | Partially Supported | Minor | High |
| D-18 | Mg series resistance | 1 | Contradicted | Minor | High |
| D-19 | Rs differs in H2 and N2 | 1 | Cannot Evaluate | Minor | High |
| D-20 | Table 1 rectification ratios | 1 | Supported | none | High |
| D-21 | Mg sensitivity trend | 1 | Supported | none | High |
| E-01 | Fits within 5 % | 1 | Cannot Evaluate | Minor | Medium |
| E-02 | TE and PF give same form | 2 | Partially Supported | Minor | Medium |
| E-03 | Barrier change above 0.18 eV | 1 | Contradicted | Minor | High |
| E-04 | N2 barrier constant | 1 | Cannot Evaluate | Minor | Medium |
| E-05 | H2 lowers effective barrier | 2 | Partially Supported | Major | Medium |
| E-06 | Proton dipole mechanism | 2 | Partially Supported | Major | High |
| E-07 | Barrier thinning and tunneling | 2 | Unsupported | Minor | High |
| E-08 | Barrier stable over time | 1 | Partially Supported | Minor | Medium |
| E-09 | Mg migration behind decline | 2 | Partially Supported | Major | Medium |
| E-10 | MgO attenuates the dipole | 2 | Unsupported | Minor | Medium |
| F-01 | As-grown N profile | 1 | Supported | none | High |
| F-02 | Aged N profile | 2 | Partially Supported | Major | Medium |
| F-03 | N stays in the layer | 2 | Partially Supported | Major | Medium |
| F-04 | N doping a stable alternative | 2 | Partially Supported | Major | High |
| F-05 | Pristine grain size | 1 | Cannot Evaluate | Minor | High |
| F-06 | Pt coarsening | 2 | Supported | none | Medium |
| F-07 | Pt metallic, thickness kept | 2 | Partially Supported | Minor | Medium |
| F-08 | Pt restructuring causes degradation | 2 | Partially Supported | Major | High |
| F-09 | Degradation is microstructural | 2 | Partially Supported | Major | Medium |
| G-01 | Viable for extreme environments | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Callahan et al., arXiv:2401.07166 | full_text | confirmed |
| C-002 | Greve et al., Sensors 13, 6910 (2013) | full_text | confirmed |
| C-003 | Egbo et al., Appl. Phys. Lett. 124, 173512 (2024) | abstract | confirmed |
| C-004 | Febba et al., arXiv:2605.00868 | full_text | confirmed |
| C-005 | Martin and Glass, J. Electrochem. Soc. 152, H43 (2005) | abstract | confirmed |

## Appendix C: Limits of this review

- Refs 26, 27 and the full texts of refs 28-31 and 54, 55 were not read; the MDPI full text of ref 28 was blocked by the network settings.
- Refs 4, 12, 14, 16, 24, 36, 49, 50 were not record-checked.
- No raw data or fit code is available; values were read from panels with the stated reading uncertainty.
- The ad hoc checklist items have no verified benchmark.
- The D1/D2/D3 data mentioned in S2 are not in the paper.
