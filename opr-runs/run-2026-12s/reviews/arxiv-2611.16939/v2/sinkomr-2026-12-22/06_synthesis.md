# Review of "Symmetry-preserving gapped Dirac state revealed by site-selective 13C NMR in α-(BETS)2I3"

| | |
|---|---|
| Paper | arXiv:2611.16939v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports angle- and temperature-dependent 13C NMR on α-(BETS)2I3 and concludes that the insulating state is a gapped Dirac state preserving inversion and time-reversal symmetry. The spectra support the inversion-symmetry result well: the two inversion-related sites stay equivalent down to 2 K, and the spin response is strongly suppressed. The time-reversal statement is narrower than written (no static order seen at 6 T, while reported low-field magnetic order is not addressed). The absolute susceptibility scale is not established, because the bulk susceptibility used to calibrate it has no stated field direction or corrections and differs from published data on the same compound. The statement that linewidths do not change across the transition does not hold for one site in the paper's own Fig. 3(a). The data are compatible with a spin-orbit gap but do not select it, as the paper partly acknowledges.

**In plain language.** The measurements show that the crystal's mirrored molecules stay alike when it becomes insulating, so it is not the usual charge ordering. They do not rule out every kind of magnetism, and the sizes of the reported magnetic responses are uncertain. Why the gap opens remains open.

## 2. What the paper establishes

- No resolvable extra NMR lines down to 2 K (B-01), and shifts change smoothly (B-02).
- Inversion symmetry is preserved at the strength relevant to charge order (B-06, B-07), in agreement with earlier diffraction, NMR and infrared work.
- The spin shift and 1/T1 are strongly suppressed (E-06), with no 1/T1 peak near 50 K (D-03).
- The B site shows no ET-like negative excursion (C-10, E-05).
- The B site has the smallest response and the ordering suggests tilted Dirac cones (E-02).
- The statement that the data are not evidence for a quantum spin Hall state is sound (F-01).
- Method strengths: many temperatures and angles, site resolution, two echo sequences, two recovery-fit forms shown.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: One line does broaden near the transition (B-03)

Fig. 3(a): the C-site doublet is a broad low hump at 45 K, sharp at 30 K and above 100 K; lines at θ = 31° also widen near 45–70 K. A spread of temperature or gap acting on a steeply varying shift is one possible cause; none is discussed. Static order is unlikely since the lines narrow again. Resolve with widths for all sites against temperature, and T2.

#### I-2: Time-reversal symmetry is tested only partly (E-01, E-07)

The null is at 6 T, without an internal-field bound. Konoike et al. [C-006] report magnetic order in this compound seen only at low fields; the paper cites it as unconventional behaviour and does not return to it. Orbital-current states with little local field are also not covered. "Demonstrate ... a symmetry-preserving gapped Dirac state" (E-07) should be narrowed to an inversion-symmetric state with no static order detected at 6 T, compatible with a gapped Dirac state.

#### I-3: The susceptibility scale is not fixed (C-05, E-03)

Fig. 7's bulk χ has no stated field direction, corrections or mole definition. It goes negative with a minimum near 40 K. Fujiyama et al. [C-001], not cited, found that in-plane χ of this compound falls monotonically to about zero from about 2.8e-4 emu/mol; the minimum and large negative values are strongest along c (orbital diamagnetism) and also appear in their powder curve. Calibrating against the in-plane curve gives Aiso ≈ 5 and Aaniso ≈ 4.7 kOe/µB (calculation by this review, assuming moles of formula units), about 1.4 times the paper's 3.66 and 3.39; the comparison with ET couplings would then reverse (C-06). If the paper's own mole is a formula unit, its A would instead be 1.8, which is less likely. The conclusion that BETS has a smaller spin susceptibility than ET is supported by the published in-plane data, not by the paper's calibration.

#### I-4: The site ordering rests on an assumed common coupling and is not resolved at all temperatures (C-08; with C-03)

Equal Kiso/Kaniso ratios do not show equal couplings (C-03, Minor); the paper's further argument that the molecular orbital sets the coupling is a first approximation. In the ET salt the isotropic coupling is 3.54, 2.80 and 4.29 kOe/µB on A, B, C [C-002]. With ET-like factors, χC and χA coincide at 295 K; below about 30 K all three are about zero. χB smallest and χC > χA at intermediate temperatures remain, and 77Se NMR reported the same ordering [C-005]. State the ordering for the temperature range where it is resolved, with error bars.

## 4. Minor and cosmetic points

- B-04: Fig. 4's width is probably a half width; define it.
- B-05: the 3 % charge bound treats a splitting as a linear width increase; a line-shape estimate gives about 5–15 % (still far below ET charge order).
- B-08: earlier single-crystal 13C NMR [C-004] and 77Se NMR [C-005] on this compound already reported inversion symmetry and the site ordering; say so.
- C-01, C-09: the zero of the spin shift is set by the 2 K reference.
- C-02, C-04: B-site fit residuals up to about 50 ppm; θ0 has no uncertainty.
- C-03: state the common coupling as an assumption (I-4).
- C-06: the comparison of couplings with ET depends on I-3.
- E-08: "most natural" for a spin-orbit gap is not argued against ref. [31], which attributes the transition to electron-phonon localisation [C-007] and is not discussed for this. Bare calculated spin-orbit gaps are about 2 meV [C-010] against a quoted 18 meV (210 K); ref. [22] finds that repulsion can enlarge them [C-011]. The paper itself says NMR cannot identify the origin.
- C-07: the ET constants equal averages from ref. [28]; ref. [6] appears to be the wrong source.
- D-02, D-04, D-05: component assignment, fit range and impurity origin are untested.
- E-04: a missing negative χB does not separate a gap from weak interaction.
- F-02: ref. [36] proposes a 3D topological insulator, not a quantum spin Hall state.
- F-03: "rare" is not compared, and depends on I-2.
- Cross-references: "Fig. 5(d)" for the angle should be Fig. 1(d); "Fig. 6(b), 6(c)" should be 7(b), 7(c); "Fig. 9(b)" for χB should be 8(b); Fig. 7 caption writes Kiso, Kaniso for Aiso, Aaniso. Article numbers are wrong or missing in several references (for example [11] [C-012], [23] [C-006], [30] [C-005]). Typos: "preparatoin", "susceptibilty", "possibile", "etimated", "Constraits".

## 6. References

Ref. [3], [28] and [19] support their use. Ref. [31] supports the symmetry statement but argues for another gap mechanism. Refs [23], [25], [30], [36] support their use only in part. Ref. [22] supports the quantum spin Hall proposal (abstract). Ref. [6] was read in abstract only. Refs [29], [34], [35], [37] were not read. Fujiyama et al. (2022) is directly relevant and not cited.

## 7. Methods

Line positions are well measured and the inversion test is sound (Topics 1, 5). Gaps: line widths for all sites (Topic 1); shift reference and site couplings (Topic 2); SQUID description (Topic 3); relaxation fit range and alternatives (Topic 4); magnetic bound (Topic 5); number of crystals, uncertainties, data statement (Topic 6).

## 8. What would settle the open questions

1. Give the SQUID field direction, corrections and units, and redo K–χ with the in-plane spin susceptibility.
2. Low-field NMR or µSR, and a stated internal-field bound.
3. Linewidths and T2 for all sites from 30 to 100 K.
4. Site-resolved coupling tensors (measured or calculated) and error bars on χ.
5. Site-resolved T1 with activated and power-law fits over stated ranges.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: no additional splitting | established |
| B-03: linewidths constant across TMI | established in part |
| B-06: inversion symmetry preserved | established |
| C-08: χC > χA > χB to 2 K | established in part |
| D-03: no critical 1/T1 enhancement | established |
| E-01: no magnetic order or TRS breaking | established in part |
| E-02: tilted Dirac cones suggested | established |
| E-05: ET-like excitations absent | established |
| E-07: symmetry-preserving gapped Dirac state | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | measurement conditions | 1 | Supported | none | High |
| A-02 | spin-pair equivalence | 1 | Supported | none | High |
| B-01 | no extra lines | 1 | Supported | none | Medium |
| B-02 | shifts continuous | 1 | Supported | none | High |
| B-03 | linewidths across TMI | 2 | Partially Supported | Major | High |
| B-04 | A-site width of order ppm | 1 | Partially Supported | Minor | Medium |
| B-05 | 3 % charge limit | 2 | Partially Supported | Minor | Medium |
| B-06 | inversion symmetry preserved | 2 | Supported | none | High |
| B-07 | against charge ordering | 2 | Supported | none | High |
| B-08 | description of prior work | 1 | Partially Supported | Minor | High |
| C-01 | 2 K shifts as chemical shift | 2 | Partially Supported | Minor | Medium |
| C-02 | sinusoidal fit | 1 | Partially Supported | Minor | High |
| C-03 | site-independent coupling | 2 | Unsupported | Minor | High |
| C-04 | B-site axis offset | 2 | Unsupported | Minor | Medium |
| C-05 | hyperfine constants | 2 | Unsupported | Major | Medium |
| C-06 | comparison with ET couplings | 2 | Unsupported | Minor | Medium |
| C-07 | source of ET values | 1 | Partially Supported | Cosmetic | Medium |
| C-08 | site ordering at all temperatures | 2 | Partially Supported | Major | Medium |
| C-09 | susceptibility approaches zero | 1 | Partially Supported | Minor | Medium |
| C-10 | no negative B-site value | 2 | Supported | none | Medium |
| D-01 | two components above 100 K | 1 | Supported | none | Medium |
| D-02 | site assignment of components | 2 | Partially Supported | Minor | Medium |
| D-03 | no 1/T1 peak | 1 | Supported | none | Medium |
| D-04 | activation energy | 2 | Partially Supported | Minor | Medium |
| D-05 | impurity spins | 2 | Unsupported | Minor | Medium |
| E-01 | no magnetic order or TRS breaking | 2 | Partially Supported | Major | Medium |
| E-02 | tilted Dirac cones suggested | 2 | Supported | none | Medium |
| E-03 | smaller susceptibility and DOS | 2 | Partially Supported | Major | Medium |
| E-04 | weaker inter-band Coulomb | 2 | Partially Supported | Minor | Medium |
| E-05 | no ET-like excitations | 2 | Supported | none | Medium |
| E-06 | low-energy excitations depleted | 1 | Supported | none | High |
| E-07 | symmetry-preserving gapped Dirac state | 2 | Partially Supported | Major | Medium |
| E-08 | spin-orbit gap most natural | 2 | Partially Supported | Minor | Medium |
| F-01 | not evidence for QSH | 1 | Supported | none | High |
| F-02 | proposals of a QSH state | 1 | Partially Supported | Cosmetic | High |
| F-03 | rare symmetry-preserving example | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Fujiyama et al. 2022 | full_text | confirmed |
| C-002 | Hirata et al. 2011 | full_text | confirmed |
| C-003 | Hirata et al. 2016 | full_text | confirmed |
| C-004 | Kitou et al. 2021 | full_text | confirmed |
| C-005 | Hiraki et al. 2011 | abstract | confirmed |
| C-006 | Konoike et al. 2022 | abstract | confirmed |
| C-007 | Priya et al. 2025 | full_text | confirmed |
| C-008 | Tajima et al. 2006 | abstract | confirmed |
| C-009 | Nomoto et al. 2023 | full_text | confirmed |
| C-010 | Tsumuraya and Suzumura 2021 | full_text | confirmed |
| C-011 | Ohki et al. 2022 | abstract | confirmed |
| C-012 | Kakiuchi et al. 2007 | abstract | confirmed |

## Appendix C: Limits of this review

No supplementary material or data were available. Sources read in abstract only: C-005, C-006, C-008, C-011, C-012; full texts read for the others are arXiv versions, not journal versions. Refs [29], [34], [35], [37] were not opened; the records of other background references were not all checked. Values from figures were read by eye or from embedded trace images and are approximate; the width and charge-bound estimates are rough. No independent reanalysis of spectra was possible.
