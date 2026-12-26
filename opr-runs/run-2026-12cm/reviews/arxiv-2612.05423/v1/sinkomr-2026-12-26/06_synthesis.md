# Review of "Combined surface-potential mapping and photocurrent microscopy with finite-element simulations reveal key electronic properties of CdS nanowires"

| | |
|---|---|
| Paper | arXiv:2612.05423v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper combines Kelvin-probe force microscopy (KPFM) under local laser excitation with a current-voltage curve and finite-element simulation on one contacted CdS nanowire, and reports mobilities, effective doping and a recombination factor. The measurement itself stands: illumination produces a clear, large surface-potential peak and reshapes the biased profile, and the data rule out treating light as a weak probe of fixed fields. The parameter extraction does not yet stand as written. The set is not shown to be unique, carries no uncertainties, misses the width of the fitted peak, and on an ohmic estimate predicts about 1 pA of dark current where below 0.2 pA was measured. The most important reason for caution is that the recombination factor and hole mobility depend on model choices and inputs that the main text does not test.

**In plain language.** The authors shine a laser on a single thin semiconductor wire and map the voltage along it with a very fine probe. The map clearly shows charge building up where the light hits. They then use a computer model to turn the maps and a current measurement into material properties. Those numbers are less certain than the paper says, because other values might fit as well or better.

## 2. What the paper establishes

- Surface potential can be mapped with KPFM while a laser excites a chosen spot (A-01).
- Illumination raises the potential at the spot by about 0.7-0.8 V, consistent with excess holes left behind by electrons (B-02, B-03), and reshapes the +2 V profile (E-05).
- In the dark the potential is flat without bias and drops across the wire with bias, matching the applied 2 V (B-01, B-06). Dark current is reported below 0.2 pA (B-08).
- Holes contribute negligibly to the current; this follows from trap-hopping transport whatever the exact fitted value (F-03, E-03).
- Within the model, electron density on the source side is higher at +2 V than at -2 V (E-02).

## 3. Main problems

No Critical finding: each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Uniqueness and generality are not shown (F-01, C-09, F-07, F-08)

Two sequential two-parameter fits to one profile and one I-V curve on one wire, with no uncertainties, correlations or alternative starting points in the main text. That three values end far from their initial guesses does not test uniqueness. No photocurrent map appears; the "photocurrent microscopy" data are one I-V at one spot. The established statement is that a set of values approximately reproduces the fitted curves for this device. Multi-start fits with a covariance matrix, and more wires, would resolve it.

#### I-2: The hole mobility and recombination factor are not determined (C-01, C-02, C-03, F-04)

The simulated central peak is about 1.1 µm wide at the 0.57 V level and 1.07 V tall; the measured one is about 1.7 µm and 0.92 V (±0.05 µm, ±0.03 V).

![Measured and simulated surface-potential profiles under central illumination, and at 2 V bias](figures/fig2a_crop.png)

*What to look at: in the upper panel the dashed (simulated) peak is narrower and taller than the solid (measured) one. From Fig. 2 of Höhmann et al., arXiv:2612.05423v1; cropped from the page.*

By the paper's own description, a larger hole mobility widens the peak and a larger C lowers it, so the reason the optimum sits here needs showing. Calculation: with D = µh kT/q = 2.0×10^-12 cm^2/s and lifetime 1/(Cn) = 0.34 ms at n = 2×10^20 cm^-3, holes diffuse about 0.3 nm before recombining, so the peak core should hardly depend on µh (assumes direct recombination only, as described; wings at low density keep some sensitivity). When recombination dominates, n = sqrt(G/C), so C scales with the absorbed photon flux G, whose value and error are only in the SI. The paper's own ref. 6 reports a 1 ns electron lifetime in CdS nanowires [C-002]; this is a different device and does not by itself contradict the fit, but it is about 3×10^5 times shorter. The suggested explanation by poor electron-hole overlap (D-10, minor) is not modelled or measured. What would falsify the concern: simulated profiles that change visibly when µh is varied by ×0.01 and ×100, and a measured lifetime near 0.3 ms.

#### I-3: The fitted doping does not match the dark current, and donor trapping is inferred (C-06, F-02, D-01)

Calculation: I = q Nd µe (V/L) πr² = 1.1 pA at 2 V, with Nd = 9.66×10^12 cm^-3, µe = 22.8 cm^2/Vs, L = 6 µm, r = 17 nm and ideal contacts, as the model assumes. The measured limit is 0.2 pA (p. 6). Light-induced trap filling, contact blocking in the dark or back-electrode gating could reconcile them, but then Nd,eff is not the dark, intrinsic property described. The dark limit does support very few mobile electrons. The fraction of donors that are trapped, and their location, rest on a literature doping of 10^16 cm^-3 that could not be checked from the abstracts of refs. 6 and 27 [C-002, C-008]; the donor density of these wires was not measured. A simulated dark I-V and a measurement that changes the trap density (passivation, gating) would settle it.

#### I-4: Agreement away from the fitted data is weaker than stated (C-12, C-13, F-05)

At +2 V the dark simulation is about 0.27 V below the data at 4 µm; the illuminated one is about 0.2 V below at 2 µm, and uses a reduced bias whose value is not given. End potentials, trends and the near-drain peak agree. Residuals, the reduced bias, and whether the Fig. 3 fit used it would settle how predictive the model is.

#### I-5: The simulated band picture depends on untested recombination physics (E-01, F-06)

The model puts 2×10^20 cm^-3 electrons at the spot. That follows from a very long lifetime: at the model's generation rate (C n² = 5.8×10^23 cm^-3 s^-1) a 1 ns lifetime would give about 6×10^14 cm^-3. Trap-assisted and Auger recombination are not included in the description. Fig. 4b also ends at about 3×10^19 cm^-3 at the drain, where an ideal flat-band contact would be expected to hold the density near 10^13; the text does not explain this (contacts wrapped round the wire may mean a line inside it never reaches the boundary value). The main text also does not say whether the grounded ITO layer 300 nm below the wire is in the simulation. An electrostatic estimate (methods Topic 2) suggests it matters.

## 4. Minor and cosmetic points

- E-04: the diode shape is attributed to diffusion. Calculation from Fig. 4 at x = 1 µm: drift q n µe E A is about 11 pA at +2 V (n = 5.3×10^13 cm^-3, E ≈ 6.5 kV/cm) and 2.3 pA at -2 V (n = 1.0×10^13, E ≈ 7 kV/cm); diffusion is about 0.1 pA. Diffusion matters only in the 0.1 µm layer at the source contact, where it does carry the difference. The asymmetry follows from the higher electron density on the source side, which the paper's own opening sentence on this (p. 13) says.
- B-05: the edge maxima are not shown to measure the built-in potential. They vanish on the contacts (trace about 0.2 V, as mid-wire), the metal surface is Au over In, and topographic-step artefacts are not excluded [C-013]. The fitted µe and Nd,eff barely depend on the assumed 0.25 V (p. 10).
- D-10: poor electron-hole overlap is offered as the reason for the small C without a radial profile or lifetime measurement.
- D-08: ref. 31's abstract gives B = 0.96×10^-10 cm^3/s for In0.53Ga0.47As and does not mention GaAs [C-001].
- B-04: the edge rise "toward the metal contacts" is a bump that falls again on the contact.
- B-07: the contact drop under illumination is not quantified.
- B-09: the centre-illumination I-V that would show the symmetric case is not displayed.
- C-07: the simulated I-V is about 40% low at +0.5 V.
- D-07, F-09: "confirmed by our results" and "cannot be extracted reliably from any single method alone" are not demonstrated.
- E-03 (supported): the mobility ratio is 11.5 orders rather than "about 12".
- D-03: the 10^16 electron count is right (54); the fitted density corresponds to 0.05 electrons between the contacts, worth stating when using continuum doping.
- Cannot Evaluate, mostly for want of the SI: A-03, C-04, C-05, C-08, C-10, C-11, D-02, D-04, D-06.

## 6. References

Ref. 31 does not support the GaAs statement. Refs. 25 and 32 support their use. Refs. 28 and 30 support trap-to-trap hopping; the Cd-trap statement and the diffusion value could not be checked from abstracts. Refs. 6 and 27 could not be checked for the 10^16 cm^-3 doping. A published upper bound on trapped-hole diffusivity [C-004] corresponds to µ ≤ 4×10^-6 cm^2/Vs, well above the fitted 7.7×10^-11; an upper bound does not contradict it.

## 7. Methods

The illuminated KPFM measurement is the strength. Gaps: probe response not applied to the simulation; electrostatic environment and recombination channels not described; no identifiability analysis; dark state not used as a test; one device; no uncertainties; no data or model deposit.

## 8. What would settle the open questions

1. Simulated dark I-V and profiles with the fitted set (no new experiment).
2. Sensitivity of the Fig. 2a fit to µh, C and G, with covariance and residuals.
3. Model with SiO2, ITO and probe response included.
4. A carrier-lifetime measurement at the same excitation.
5. Further wires, and spot positions fitted with no adjusted inputs.
6. Release of the SI and model files.

There are no Critical findings; items 1-3 address most of the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: KPFM under local illumination | established |
| F-01: unique, self-consistent parameter set | established in part |
| F-02: few donor electrons mobile | established in part |
| F-03: hole transport negligible | established |
| F-04: recombination weak | established in part |
| F-05: model reproduces other conditions | established in part |
| F-06: detailed band picture | established in part |
| F-07: general quantitative framework | established in part |
| F-08: title, key properties of CdS nanowires | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Local-illumination KPFM works | 1 | Supported | none | High |
| A-02 | Device geometry | 1 | Supported | none | Medium |
| A-03 | Indium ohmic contact | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Little prior KPFM under local illumination | 1 | Supported | none | Low |
| B-01 | Flat dark profile | 1 | Supported | none | Medium |
| B-02 | Potential rise at the spot | 1 | Supported | none | High |
| B-03 | Rise is from excess holes | 1 | Supported | none | Medium |
| B-04 | Edge rise near contacts | 1 | Partially Supported | Minor | High |
| B-05 | Edge rise is the built-in potential | 2 | Unsupported | Minor | Medium |
| B-06 | Dark 2 V profile | 1 | Supported | none | High |
| B-07 | Contact resistance under light | 1 | Partially Supported | Minor | Medium |
| B-08 | Dark current limit | 1 | Supported | none | Medium |
| B-09 | Asymmetry from asymmetric excitation | 1 | Partially Supported | Minor | Medium |
| C-01 | Which parameters set the peak | 2 | Cannot Evaluate | Major | Low |
| C-02 | Fitted µh and C | 2 | Unsupported | Major | Medium |
| C-03 | Profile agreement | 2 | Partially Supported | Major | High |
| C-04 | Ohmic contact needed for I-V | 2 | Cannot Evaluate | Minor | Medium |
| C-05 | Interface states resolve the contradiction | 2 | Cannot Evaluate | Minor | Medium |
| C-06 | Fitted µe and Nd,eff | 2 | Partially Supported | Major | Medium |
| C-07 | I-V agreement | 1 | Partially Supported | Minor | High |
| C-08 | Repeat fit changes little | 1 | Cannot Evaluate | Minor | Medium |
| C-09 | Uniqueness from moving away from start | 2 | Unsupported | Major | High |
| C-10 | Alternative doping excluded | 2 | Cannot Evaluate | Minor | Medium |
| C-11 | Vbi affects µh and C only | 2 | Cannot Evaluate | Minor | Medium |
| C-12 | Dark 2 V simulation | 2 | Partially Supported | Major | High |
| C-13 | Illuminated 2 V simulation | 2 | Partially Supported | Major | High |
| D-01 | Donor electrons trapped | 2 | Unsupported | Major | Medium |
| D-02 | Traps are surface Cd atoms | 2 | Cannot Evaluate | Minor | Medium |
| D-03 | Electron count at 10^16 | 1 | Supported | none | High |
| D-04 | Mobility far above gate measurements | 1 | Cannot Evaluate | Minor | Medium |
| D-05 | Mobility below bulk | 1 | Supported | none | Low |
| D-06 | Hole mobility below TA estimate | 2 | Cannot Evaluate | Minor | Low |
| D-07 | Slow hole diffusion confirmed | 2 | Unsupported | Minor | Medium |
| D-08 | GaAs coefficient | 1 | Unsupported | Minor | Medium |
| D-09 | Silicon coefficient | 1 | Supported | none | Medium |
| D-10 | Small C from poor overlap | 2 | Unsupported | Minor | Medium |
| E-01 | Degenerate metal-like spot | 2 | Partially Supported | Major | Medium |
| E-02 | Concentration asymmetry | 1 | Supported | none | High |
| E-03 | Holes negligible in the current | 1 | Supported | none | Medium |
| E-04 | Diode shape from diffusion | 2 | Unsupported | Minor | Medium |
| E-05 | Light reshapes the fields | 2 | Supported | none | High |
| F-01 | Unique self-consistent parameters | 2 | Partially Supported | Major | Medium |
| F-02 | Few donor electrons mobile | 2 | Partially Supported | Major | Medium |
| F-03 | Hole transport negligible | 1 | Supported | none | Medium |
| F-04 | Recombination weak | 2 | Partially Supported | Major | Medium |
| F-05 | Model reproduces other conditions | 2 | Partially Supported | Major | Medium |
| F-06 | Detailed band picture | 2 | Partially Supported | Major | Medium |
| F-07 | General quantitative framework | 2 | Partially Supported | Major | Medium |
| F-08 | Title: properties of CdS nanowires | 2 | Partially Supported | Major | Medium |
| F-09 | Single methods cannot do this | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zielinski et al. 1986 (ref. 31) | abstract | confirmed |
| C-002 | Dufaux et al. 2012 (ref. 6) | abstract | confirmed |
| C-003 | Schäfer et al. 2011 (ref. 25) | abstract | confirmed |
| C-004 | Cline et al. 2018, arXiv:1804.03408 | full_text | confirmed |
| C-005 | Gerlach et al. 1972 (ref. 32) | abstract | confirmed |
| C-006 | Utterback et al. 2019 (ref. 30) | abstract | confirmed |
| C-007 | Utterback et al. 2020 (ref. 28) | abstract | confirmed |
| C-008 | Zhu and Xiao 2025 (ref. 27) | abstract | confirmed |
| C-009 | Shikler et al. 2000 | abstract | confirmed |
| C-010 | Lengle thesis (ref. 24) | none | unverified |
| C-011 | Hong et al. 2000 (ref. 29) | metadata | unverified |
| C-012 | Sze and Ng (ref. 26) | metadata | unverified |
| C-013 | Wagner et al. 2015 (ref. 8) | abstract | confirmed |

## Appendix C: Limits of this review

- The Supporting Information (Figures S2-S7, Tables S1-S3) was not available on arXiv; several findings concern analysis that may be there.
- Full texts of the cited journal papers were not read; most were checked from abstracts. HAL, the publisher pages and some institute hosts were not reachable from this session.
- Ref. 24 (thesis), ref. 26 (book) and ref. 29 were not opened.
- Values from plots are manual readings.
- No raw data or model files. Auger rates for CdS were not verified and no finding rests on a value for them.
