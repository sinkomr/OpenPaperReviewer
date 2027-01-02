# Review of "Impact of gate stacks on 2D electron transport and electrostatic stability in Si/SiGe heterostructures"

| | |
|---|---|
| Paper | arXiv:2612.18344 v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares Si/SiGe Hall bars with different residual Si cap, gate dielectric and deposition method. The basic observations hold: a surface channel appears at lower gate voltage with a thicker cap, the capless device drifts far less, and Al2O3 gates give lower mobility than SiO2 gates at 1.5 K. Several headline statements go further than the data. The millikelvin statements about ALD SiO2 rest on no ALD SiO2 measurement (the device shown is HDP SiO2). The statement about how the dielectrics behave on cooling rests on one Al2O3 device. The difference in cap consumption between HDP and ALD is not isolated from other process steps. The thickest-cap percolation fit in Fig. 2d looks discrepant, but the gap comes from its fit window and the underlying data agree. The most important single reason is that abstract and conclusions name a sample (ALD SiO2 below 1.5 K) that the figures do not show.

**In plain language.** The authors built test transistors with different top layers and compared how electrons move in them. The broad picture, that removing a thin silicon layer makes the devices more stable and that aluminium oxide is worse than silicon oxide, is supported for the few devices measured. Some sharper statements in the summary are not: one material named there was never measured at the coldest temperature, and a change on cooling was followed in only one device of each dielectric.

## 2. What the paper establishes

- STEM/EDX shows three different cap terminations on the HDP wafers, with A1 capless (A-03, A-04).
- HDP deposition gives a much larger spread of oxide thickness across a wafer than ALD (A-02).
- Surface accumulation sets in earlier with a thicker cap; parallel conduction is seen directly by quantum Hall traces in A2 and is absent in A1 (B-01, B-02, B-05, B-06).
- At 1.5 K, the mobility and conductivity data of the capped devices agree with the capless one over the densities measured, one device each; the thickest-cap device only up to 2.3e11 cm-2 (C-01, C-02).
- The capped A2 device shows large hysteresis, including after excursions that stop short of the collapse, and much more threshold drift than the capless A1 device; the growth of threshold shift while the density stays linear argues against a uniform charge sheet (D-01, D-02, D-03, D-05).
- At 1.5 K, over several devices per wafer, Al2O3 gives lower mobility and a stronger density dependence than SiO2, while HDP and ALD SiO2 coincide in mobility (E-01 to E-04); both ALD wafers have a higher mean percolation density than the HDP one (E-06). Fig. 5 shows all points with median and quartiles.
- Cooling raises mobility in the two devices measured, consistent with screening of charged impurities (F-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Millikelvin statements name a sample that was not measured there (F-01, F-02)

The abstract says Al2O3 has lower mobility and more remote Coulomb scattering than ALD SiO2 at 1.5 K and 300 mK, and that np is temperature independent for ALD SiO2. Fig. 6 (caption and legend) and the Results text show that the millikelvin SiO2 device is A1, an HDP SiO2 wafer with no Si cap. No ALD SiO2 data below 1.5 K appear. What stands: the 1.5 K comparison against ALD SiO2, and a millikelvin comparison of one Al2O3 device with one HDP SiO2 device. The np stability of HDP stacks is also reported in ref 38 [C-008]. Resolve with wafer-B data at 300 mK or a corrected abstract.

#### I-2: The dielectric difference in percolation at low temperature rests on one low-np Al2O3 device (F-03, F-04)

The Al2O3 device's np falls from 6.14 to 5.00e10 cm-2 (Fig. 6e). Its 1.5 K value is at or below the lowest of the five wafer-C devices in Fig. 5d (6.17 to 8.27e10, mean 7.3e10, read from the plot), and the text does not say how it was chosen. The fall (about 1.1e10) and the 1.5 K offset from the SiO2 device (about 0.6e10) are smaller than the wafer's own 1.5 K spread (2.1e10). At 1.5 K the ALD SiO2 wafer itself averages 7.0e10, close to wafer C. The conclusion that the dielectrics differ much less in percolation at qubit temperatures therefore does not follow for the dielectrics. Resolve with temperature series on several typical devices of B and C with a stated gate-history protocol.

#### I-3: The "no effect" of a thicker cap rests on one device each, and Fig. 2d appears to say otherwise (C-02)

Fig. 2d draws the thickest-cap (A3) percolation density at about 0.80e11 cm-2, against 0.64 (A1) and 0.61 (A2). The difference comes from the fit: A3 was fitted over 0.97-2.2e11, the others mostly below 1.5e11. Refitting digitised points of A1 over A3's window gives 0.76, against 0.77 for A3, and the A3 and A1 data agree within about 7% over their common range. So the data do not show a cap effect. What stands: one device per condition, with A3 measured only up to 2.3e11; A2 differs from A1 by about 25% near onset, so a smaller effect is not excluded. Resolve with several devices per condition, one stated window and uncertainties.

![Fig. 2c and 2d of the paper](figures/fig2cd.png)

*What to look at: in (d) the third (A3) fit reaches the axis to the right of the other two, although its data points follow those of A1. From Fig. 2 of Mistroni et al., arXiv:2612.18344v1; cropped to panels c and d.*

#### I-4: Cap consumption is not isolated to the deposition method (A-01)

The HDP wafers span 0 to under 5 nm of residual cap (Table 1), so deposition method alone does not set it; how A1-A3 were made to differ is not stated, and incoming thickness is not shown. The paper says A1's cap was almost completely consumed before oxide deposition (p. 3). The group's earlier preprint on this flow attributes consumption also to native-oxide growth and HF dips before HDP [C-001]. ALD STEM data are in a supplement that was not available. Resolve with a same-lot HDP/ALD split with cap measured before and after.

## 4. Minor and cosmetic points

- A-05: ALD cap terminations cannot be checked without the supplement.
- A-06: plasma-energy explanation is untested.
- B-03: no simulated onset voltages or boundary conditions, so "underestimate" cannot be checked.
- B-04: trap charging and a non-conducting surface population are not distinguished.
- B-07: Fig. 3c-d show about 10% lower resistance at equal density after the collapse, but screening as the cause is not tested.
- C-03, C-05: Fig. 2d draws the thickest-cap (A3) percolation density at about 0.80e11 cm-2, against 0.64 (A1) and 0.61 (A2), so "comparable" fails for the values as plotted; a common window removes the gap (I-3). The step to equal interface defect densities is indirect.
- C-04: the remote-charge attribution of np rests on MOSFET experiments and theory.
- D-04: reproducibility is not tested.
- E-05: ref 9 gives no Al2O3 against SiO2 defect comparison; ref 35 was read only as an abstract.
- F-05: A1's mobility gain vanishes near 6e11.
- F-06: the plotted SiO2 Dingle points give tau_q = 2.14 ps, not 2.61 ps (ratio near 20, not 17); both panels' intercepts and ordinates disagree with Eq. 1 and the insets. The ordering of the two Dingle ratios stands.
- F-07: 184 ueV carries no uncertainty; a refit of digitised points gives roughly 150-280 ueV (95%).
- F-09: ref 41 has no Al2O3 data.
- Fig. 5 caption states 4, 6 and 5 devices; 5, 7 and 5 points are plotted.
- Cosmetic: text refers to Fig. 4(a-d) for Fig. 5 and Fig. 2(c, d) for Fig. 2(b); Fig. 6 caption has "1.5 K <= T <= 0.3 K"; Fig. 1a labels 12 nm against a 10 nm oxide in the text; cap thickness is "2-5 nm" in the abstract and upper bounds in Table 1.

## 6. References

Ref 38 supports its use. Ref 21 supports the capless-device and exponent statements; the A3 np as plotted lies outside its reported variation. Refs 31 and 33 support the remote-charge picture in a different system or by theory. Ref 9 does not give the Al2O3 against SiO2 defect comparison, and ref 41 has no Al2O3 data. Ref 40 supports the activation form. Ref 35 could not be read beyond its abstract. Several background references were not checked.

## 7. Methods

Sound: STEM/EDX of all HDP terminations; simulation using measured composition profiles; wafer-level statistics with all points in Fig. 5; direct quantum Hall test for parallel conduction. Gaps: the A1-A3 treatment is not described; percolation window differs between devices, and window and uncertainties are not stated; most comparisons use one device; the temperature series has no stated charge-history protocol; the Dingle plots are inconsistent with Eq. 1; the supplement is not available.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Data below 1.5 K for wafer-B (ALD SiO2) devices, or correction of the abstract (I-1).
2. np(T) on several wafer-C devices with typical 1.5 K values, with a stated history protocol (I-2).
3. A same-lot HDP/ALD split with measured incoming and final cap thickness, and the supplement posted (I-4).
4. Percolation values for A1-A3 from one window, with uncertainties, over several devices (I-3).
5. Corrected Dingle plots with fit constraint and uncertainties.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: HDP consumes more cap than ALD | established in part |
| A-02: ALD controls thickness better | established |
| B-02: thicker cap, earlier surface accumulation | established |
| B-05: no parallel channel in the capless device | established |
| C-02: 2-5 nm cap has no measurable effect on mobility or np | established in part |
| D-03: capless device much less hysteretic | established |
| E-02: Al2O3 mobility lower at 1.5 K | established |
| F-01: Al2O3 against ALD SiO2 at 1.5 K and 300 mK | established in part |
| F-02: np temperature independent for ALD SiO2 | established in part |
| F-03: Al2O3 np falls to the SiO2 value | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | HDP consumes more cap than ALD | 2 | Partially Supported | Major | Medium |
| A-02 | ALD gives better thickness control | 1 | Supported | none | High |
| A-03 | A1 ends with SiGe/SiO2 interface | 1 | Supported | none | Medium |
| A-04 | Cap ordering A3 > A2 > A1 | 1 | Supported | none | Medium |
| A-05 | ALD samples keep a cap like A2 | 1 | Cannot Evaluate | Minor | High |
| A-06 | Plasma characteristics explain consumption | 2 | Unsupported | Minor | Medium |
| B-01 | Density collapse marks a surface channel | 1 | Supported | none | High |
| B-02 | Thicker cap, earlier surface accumulation | 2 | Supported | none | Medium |
| B-03 | Simulations reproduce the onset trend | 1 | Partially Supported | Minor | High |
| B-04 | Trap charging suppresses A1 surface well | 2 | Partially Supported | Minor | Medium |
| B-05 | No parallel channel in A1 | 2 | Supported | none | Medium |
| B-06 | Parallel conduction in A2 at high bias | 1 | Supported | none | High |
| B-07 | Surface layer improves buried mobility | 2 | Partially Supported | Minor | Medium |
| C-01 | Mobility unaffected by cap | 2 | Supported | none | Medium |
| C-02 | A 2-5 nm cap has no measurable effect | 2 | Partially Supported | Major | Medium |
| C-03 | Equal interface defect densities | 2 | Partially Supported | Minor | Medium |
| C-04 | np governed by remote charge | 1 | Partially Supported | Minor | Medium |
| C-05 | A1-A3 percolation densities called comparable | 2 | Partially Supported | Minor | High |
| D-01 | Hysteresis after exceeding Vsurf | 1 | Supported | none | High |
| D-02 | Shift without crossing Vsurf | 1 | Supported | none | High |
| D-03 | Capless device much less hysteretic | 2 | Supported | none | Medium |
| D-04 | Cap removal may improve reproducibility | 2 | Partially Supported | Minor | Medium |
| D-05 | n and Vthr decouple in A2 | 2 | Supported | none | Medium |
| E-01 | HDP and ALD SiO2 equal mobility | 1 | Supported | none | High |
| E-02 | Al2O3 mobility lower at 1.5 K | 2 | Supported | none | High |
| E-03 | Power-law exponents | 1 | Supported | none | High |
| E-04 | Remote scattering enhanced under Al2O3 | 2 | Supported | none | Medium |
| E-05 | Al2O3/Si has more interface defects | 1 | Cannot Evaluate | Minor | Medium |
| E-06 | ALD devices have higher np | 1 | Supported | none | High |
| F-01 | Al2O3 versus ALD SiO2 at 1.5 K and 300 mK | 2 | Partially Supported | Major | High |
| F-02 | np temperature independent for ALD SiO2 | 2 | Partially Supported | Major | High |
| F-03 | Al2O3 np falls to the SiO2 value | 2 | Partially Supported | Major | High |
| F-04 | Dielectric difference in np shrinks | 2 | Partially Supported | Major | High |
| F-05 | Mobility rises on cooling everywhere | 1 | Partially Supported | Minor | High |
| F-06 | Dingle ratios 35.5 and 17 | 2 | Partially Supported | Minor | High |
| F-07 | Activation energy 184 ueV | 2 | Partially Supported | Minor | Medium |
| F-08 | Charged-impurity scattering at low T | 1 | Supported | none | Medium |
| F-09 | Few shallow traps in SiO2 device | 2 | Partially Supported | Minor | High |
| G-01 | Capless wafers can still be good | 1 | Supported | none | High |
| G-02 | Cap-free termination is low disorder | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mistroni et al. (doi:10.1063/5.0285958) | full_text | confirmed |
| C-002 | Tracy et al. (doi:10.1103/PhysRevB.79.235307) | full_text | confirmed |
| C-003 | Das Sarma (doi:10.1103/PhysRevB.88.155310) | full_text | confirmed |
| C-004 | Huang and Das Sarma (doi:10.1103/PhysRevB.109.125405) | full_text | confirmed |
| C-005 | Connors et al. (doi:10.1103/PhysRevB.100.165305) | full_text | confirmed |
| C-006 | Wilk (doi:10.1063/1.1361065) | abstract | unverified |
| C-007 | Kim (doi:10.1063/1.4979035) | full_text | confirmed |
| C-008 | Visser et al. (arXiv:2608.14224) | full_text | confirmed |
| C-009 | Elsayed et al. (doi:10.1063/5.0305352) | full_text | confirmed |
| C-010 | Coleridge (doi:10.1103/PhysRevB.44.3793) | abstract | confirmed |
| C-011 | Monroe et al. (doi:10.1116/1.586471) | abstract | confirmed |
| C-012 | Laroche et al. (doi:10.1063/1.4933026) | full_text | confirmed |
| C-013 | Su et al. (doi:10.1063/1.5094848) | full_text | confirmed |
| C-014 | Huang et al. (doi:10.1063/1.4884650) | abstract | confirmed |
| C-015 | Degli Esposti et al. (doi:10.1063/5.0088576) | full_text | confirmed |
| C-016 | Lu et al. (doi:10.1063/1.3652909) | abstract | confirmed |
| C-017 | Massai et al. (doi:10.1038/s43246-024-00563-8) | full_text | confirmed |
| C-018 | Simoen et al. (doi:10.1149/1.3628607) | abstract | confirmed |

## Appendix C: Limits of this review

- The supporting information was not available (no arXiv ancillary files, no published version).
- Refs 21, 31-33, 9, 40, 41 and others were read as preprints or manuscripts; published versions were not opened. The C-05 and A-01 findings use the ref 21 preprint.
- Refs 35, 39, 36, 29, 28 and 17 were read as abstracts only; ref 35 remains unverified. Background references without identifiers were not checked.
- Values read from plots carry the stated reading uncertainties; raw data were not available.
- Device-level data behind Figs. 2 and 6 were not available; the A3 refit uses points digitised from Fig. 2d.
