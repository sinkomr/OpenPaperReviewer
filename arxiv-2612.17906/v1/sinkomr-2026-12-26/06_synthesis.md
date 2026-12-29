# Review of "Designing cryo-compatible ferroelectric hafnia devices through electrode and interface control"

| | |
|---|---|
| Paper | arXiv:2612.17906v1 (listing gives journal reference Mater. Today Chem. 53, 103581) |
| Notices on the paper | none found on arXiv or OpenAlex; publisher page not reachable |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares 10 nm HZO capacitors on TiN and on Pt bottom electrodes (Pt top electrodes on both) from room temperature to −175 °C. The measured contrast is clear: on cooling, the TiN-bottom device loses negative-polarity switching within its ±4 V window, while the Pt-bottom device keeps switching on both sides (C-01, C-02). The explanation offered, carrier freeze-out in a TiOxNy interlayer that then takes part of the voltage, is not established (E-03, F-01). It rests on one two-temperature sheet-resistance point whose values are hard to reconcile with each other and with the semiconductor model fitted to them, and no measurement on the capacitor tests it.

**In plain language.** Tiny memory capacitors built on one kind of bottom metal stopped working properly in the cold, and ones built on platinum kept working. That comparison is shown, for one example of each. The paper's account of why it happens has not yet been demonstrated.

## 2. What the paper establishes

- The Pt/HZO/TiN capacitor made here degrades on cooling: the negative-side coercive voltage grows from about 1 V at −25 °C beyond the 4 V window (C-01). The onset is already visible at −75 °C.
- The Pt/HZO/Pt capacitor keeps two-sided switching down to −175 °C, with lower 2Pr and a shifted negative coercive field (C-02).
- The contrast ties the effect to the bottom-electrode side (C-08), and electrode choice matters for low-temperature behaviour (G-01).
- Both stacks switch at room temperature with 2Pr near 20 µC/cm² (B-01); the TiN-grown film has a sharper diffraction peak (B-07); falling Pr on cooling agrees with published work (C-06).
- The raw I–V loops are shown at several temperatures, the symmetric Pt/HZO/Pt control is well chosen, and the two derived numbers can be recomputed from the values given.

## 3. Main problems

### 3.1 Critical

#### I-1: Freeze-out of the interlayer and its role in the degradation are not shown (E-02, E-03, F-01, E-05)

The evidence for freeze-out is Fig. 4: one room-temperature and one cold point for an electrode-only film (no HZO), with no R–L data, fit, cold temperature or thickness.

![Sheet resistance of the four electrode films](figures/fig4_sheet_resistance.png)

*What to look at. From Fig. 4 of Ha et al., arXiv:2612.17906v1; cropped and resized. The oxidized TiN film is more conductive at room temperature than the as-deposited one, then about ten orders less conductive cold; the Pt points rise on cooling.*

- **Internal consistency (calculation).** About 11 Ω/sq over 20 nm is 2×10⁻⁵ Ω·cm, a good metal. The model fitted to it assumes a nondegenerate semiconductor with E_c−E_f = 0.294 eV, which predicts roughly 60 to 2×10⁴ Ω·cm at room temperature (N_c = 2.5×10¹⁹–10²¹ cm⁻³, μ = 1–10 cm²/Vs): 6 to 9 orders higher. A metallic remnant of the film would also short the lateral measurement when cold.
- **Two points (calculation).** 0.294 eV follows correctly from the ratio 8.2×10⁹, but two points cannot show activated behaviour.
- **Voltage drop (calculation, assumptions stated).** If the cold value (ρ ≈ 2×10⁵ Ω·cm for 20 nm) applied through a 2.4 nm interlayer of area 3.9×10⁻⁴ cm², its resistance would be about 120 Ω, or 0.1 V at 1 mA, against the 1.86 V required (ρ ≈ 3×10⁶ Ω·cm). A depletion or contact barrier could still block, but the TLM does not measure it. The 1.86 V is also read at −100 °C, where the paper's own ratio law gives only about 3×10³ times the room-temperature resistance, against 8.2×10⁹ at 98 K.
- **No test on the capacitor.** No capacitance, impedance or thickness series against temperature. The reversed-bias test is "data not shown".

- **The authors' best case.** Of the four films in Fig. 4, only oxidized TiN changes strongly, XPS finds oxidized Ti, the Pt stack without it does not collapse, and the body says "likely" (Sec. 3.4) and "support a scenario" (Sec. 4). The controls make a general instrument fault unlikely, but not a contact or film fault particular to the oxidized surface, and a resistance rise is not by itself freeze-out. The electrode comparison locates the effect (C-08) without selecting a mechanism, and the Abstract states the cause without hedging.

The mechanism may still be right. It would be tested by resistivity and carrier density against temperature on a film of measured thickness, and by a Pt/HZO/TiN capacitor with oxidation suppressed: if the one-sided shift persists without the oxynitride, the mechanism is falsified.

### 3.2 Major

#### I-2: The interlayer is not localized and its thickness is not measured (D-01, F-02)

Fig. 3c shows oxidized Ti in the analysed sample, and oxidation of TiN against hafnia is reported [C-012, C-013], in one PEALD system as a sub-nanometre TiO₂ layer [C-013]. The paper does not say how the interface under 10 nm of HZO was reached, gives contradictory charge-referencing statements (pp. 8, 11), and the HRTEM (Fig. S2) was not available. The 2.4 nm follows from ε = 5, which could not be confirmed from the cited abstracts [C-015, C-016], and from a C_tot with unstated conditions. Over ε = 5–100 the same formula gives 2.4–48 nm; other defensible inputs give d from 0.35ε to 1.4ε nm. STEM-EELS on the measured stack would settle both.

#### I-3: The design conclusions go beyond the two stacks and the temperature range (A-03, G-02, G-03)

Two stacks were compared and nothing was optimized. No barrier layer or modified TiN process was made. TiN/HZO/TiN capacitors made by a different process (in-situ PEALD) keep their polarization at 4 K [C-002], so the collapse seen here should not be read as a property of TiN electrodes in general. The supported statement is that Pt/HZO/Pt did better than this Pt/HZO/TiN down to −175 °C.

## 4. Minor and cosmetic points

- A-01 (Minor, Contradicted): hafnia polarization comes from oxygen-ion, not oxygen-vacancy, displacements [C-001].
- A-02: [14] could not be shown to support the perovskite limitations; [12], [13] are uncited.
- B-02: 2Pr comparison uses one device each at different drive voltages.
- B-03 (Contradicted), B-04: the symmetric Pt device is itself offset. From Fig. 1b the Pt current peaks sit near +2.8 and −1.95 V (midpoint +0.42 V; TiN +0.57 V); from Fig. 2c at −25 °C the midpoints are +0.78 V (Pt) and +1.03 V (TiN). The stacks differ by 0.15–0.25 V where the work-function difference predicts 0.9 V. The room-temperature attribution needs correcting; the cryogenic conclusions rest on how the loops change on cooling (Sec. 3.2, Fig. 2) and do not use it.
- C-03: the Pt negative coercive field changes from −1.75 to −0.95 MV/cm (about 45 %; −1.35 at −150 °C), which is not negligible. The paper itself notes a "minor" shift (Sec. 3.2) and the Pt loops stay two-sided.
- G-03 (Unsupported): nothing was measured below 98 K, so the expectation for 4 K and below (Sec. 3.6) is a conjecture; neither the Abstract nor the Conclusion draws on it.
- B-05 (Cosmetic): "negative" should read "positive" in the direction of the built-in field's opposition.
- B-06: the XRD peak is the unresolved o/t reflection.
- C-04, C-05: both tests are "data not shown".
- C-07: low-temperature TiN Vc points are bounds set by the ±4 V window but are plotted as values. Fig. 2c is labelled coercive field while text and caption say coercive voltage (numerically equal for 10 nm). The "RT" value −0.94 V used on p. 14 is the −25 °C point.
- D-02, D-03, D-04: XPS fractions lack uncertainties; 14.6 % Pt2+ is not negligible; the three oxidation routes are not separated.
- D-05: HRTEM not available.
- E-01: TiOxNy conduction depends on composition; one cited film is nearly metallic [C-007].
- E-04: Pt values rise on cooling and look low for the film thickness (the latter from recalled bulk resistivity, not verified).
- E-06: [53] supports the TiO2 vacancy level only [C-006].
- TiN loop in Fig. 2a does not close (about 14 against 8.5 µC/cm² switched); not discussed.

## 6. References

[29], [35] support the Pr trend; [36], [38] support it in part; [37] could not be judged from its abstract. [49] supports n-type behaviour but not freeze-out; [48] could not be judged. [53] supports the TiO2 level only. [14], [52], [54]–[56] could not be judged. [17] has a publisher correction that no claim here depends on. In the Phase 1 record lookup of 52 entries with a DOI, 49 matched, two differed only in how a name is written, and [34] was not found, apparently because its DOI is broken across a line in the PDF; entries without a DOI, and some others, were not checked.

## 7. Methods

PUND timing, amplitude and Vc definition are not stated. No device counts, spreads or warming sweeps. The XPS specimen preparation is missing. TLM shows one number per condition. Both models are unconstrained. Sound points: a symmetric control, raw I–V loops, and TLM films processed like the device electrodes.

## 8. What would settle the open questions

The first two are the smallest set for the Critical findings.

1. ρ and carrier density against temperature (≥5 points, 298–98 K) on oxidized TiN of measured thickness, with R–L fits and four-point checks.
2. Pt/HZO/TiN with suppressed oxidation (in-situ or barrier), and C–V and impedance against temperature on both.
3. STEM-EELS of the measured stacks.
4. Several devices per stack, both bias directions, cooling and warming, stated pulse timing.
5. Measurement at 4 K, with endurance and retention.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: architecture optimized for cryogenic use | established in part |
| C-01: TiN-bottom device degrades severely | established |
| C-02: Pt/HZO/Pt switches down to −175 °C | established |
| D-01: TiOxNy interlayer at HZO/TiN | established in part |
| E-03: the oxidized layer freezes out | not established |
| F-01: freeze-out causes the degradation | not established |
| G-01: electrode and interface matter | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Origin of polarization in HfO2 | 1 | Contradicted | Minor | High |
| A-02 | Perovskite limits cited to [14] | 1 | Cannot Evaluate | Minor | Low |
| A-03 | Architecture optimized for cryogenic compatibility | 2 | Partially Supported | Major | High |
| A-04 | HZO as a promising material | 1 | Supported | none | Medium |
| B-01 | 2Pr values | 1 | Supported | none | Medium |
| B-02 | TiN gives higher polarization | 1 | Partially Supported | Minor | Medium |
| B-03 | Pt/HZO/Pt peaks nearly symmetric | 1 | Contradicted | Minor | High |
| B-04 | Asymmetry from work-function difference | 2 | Partially Supported | Minor | High |
| B-05 | Direction of the built-in field | 1 | Partially Supported | Cosmetic | High |
| B-06 | o-phase peak dominant | 1 | Partially Supported | Minor | High |
| B-07 | TiN promotes the o-phase | 1 | Supported | none | Medium |
| C-01 | Severe degradation of the TiN-bottom device | 2 | Supported | none | Medium |
| C-02 | Pt/HZO/Pt stable to −175 °C | 2 | Supported | none | Medium |
| C-03 | Negligible Vc change in Pt devices | 1 | Partially Supported | Minor | High |
| C-04 | Reversed bias moves the shift to positive side | 1 | Cannot Evaluate | Minor | High |
| C-05 | Pt shift from vacancy redistribution | 2 | Cannot Evaluate | Minor | High |
| C-06 | Pr falls on cooling in the literature | 1 | Supported | none | Medium |
| C-07 | Vc saturated at the window | 1 | Partially Supported | Minor | High |
| C-08 | Degradation is electrode dependent | 2 | Supported | none | Medium |
| D-01 | TiOxNy interlayer at HZO/TiN, absent in Pt | 2 | Partially Supported | Major | Medium |
| D-02 | Ti 2p fractions | 1 | Partially Supported | Minor | Medium |
| D-03 | Negligible oxidation of Pt | 2 | Partially Supported | Minor | Medium |
| D-04 | Three oxidation routes | 1 | Partially Supported | Minor | Medium |
| D-05 | HRTEM of the interfaces | 1 | Cannot Evaluate | Minor | High |
| E-01 | TiOxNy reported n-type semiconductor | 1 | Partially Supported | Minor | Medium |
| E-02 | Sheet resistance of oxidized TiN reaches 10^11 Ω/sq when cold | 2 | Unsupported | Major | Medium |
| E-03 | Carrier freeze-out in the oxidized layer | 2 | Unsupported | Critical | Medium |
| E-04 | Pristine films and Pt stay conductive | 1 | Partially Supported | Minor | Medium |
| E-05 | E_c − E_f ≈ 0.294 eV | 2 | Unsupported | Major | Medium |
| E-06 | Nitridation statement cited to [53] | 1 | Partially Supported | Minor | High |
| F-01 | Freeze-out in the interlayer causes the degradation | 2 | Unsupported | Critical | Medium |
| F-02 | Interlayer thickness 2.4 nm | 2 | Unsupported | Major | Medium |
| G-01 | Electrode and interface matter at low temperature | 1 | Supported | none | High |
| G-02 | Design guidelines | 2 | Partially Supported | Major | High |
| G-03 | Worse at 4 K | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhu, Ma, Deng, Liu, Progress in Computational Understanding of Ferroelectric Mechanisms in HfO2, arXiv:2405.03558 (2024) | full_text | confirmed |
| C-002 | Hur et al., Characterizing Ferroelectric Properties of Hf0.5Zr0.5O2 From Deep-Cryogenic Temperature (4 K) to 400 K, IEEE J. Explor. Solid-State Comput. Devices Circuits 7, 168 (2021) | full_text | confirmed |
| C-003 | Xiong et al., Epitaxial Hf0.5Zr0.5O2 films: A temperature dependence study, Appl. Phys. Lett. 124, 052901 (2024) | abstract | confirmed |
| C-004 | Jindal et al., Temperature-Dependent Field Cycling Behavior of Ferroelectric HZO MFM Capacitors, IEEE Trans. Electron Devices 69, 3990 (2022) | abstract | confirmed |
| C-005 | Ram, Dahlberg, Wernersson, Cryogenic Ferroelectricity of HZO Capacitors on a III-V Semiconductor, IEEE Electron Device Lett. 45, 1827 (2024) | abstract | confirmed |
| C-006 | Lee, Clark, Robertson, Calculation of point defects in rutile TiO2 by the screened-exchange hybrid functional, Phys. Rev. B 86, 075209 (2012) | full_text | confirmed |
| C-007 | Li et al., Titanium oxynitride electron-selective contact for crystalline silicon solar cells, Appl. Phys. Lett. 127, 153901 (2025) | abstract | confirmed |
| C-008 | Ali et al., Effect of O/N content on the phase, morphology, and optical properties of titanium oxynitride thin films, J. Mater. Sci. 58, 10975 (2023) | abstract | confirmed |
| C-009 | Böscke et al., Ferroelectricity in hafnium oxide: CMOS compatible ferroelectric field effect transistors, IEDM (2011) | abstract | confirmed |
| C-010 | Fields et al., Asymmetric Electrode Work Function Customization via Top Electrode Replacement in Ferroelectric and Field-Induced Ferroelectric HZO Thin Films, Adv. Mater. Interfaces 10, 2202232 (2023) | abstract | confirmed |
| C-011 | Park et al., The effects of crystallographic orientation and strain of thin Hf0.5Zr0.5O2 film on its ferroelectricity, Appl. Phys. Lett. 104, 072901 (2014) | abstract | confirmed |
| C-012 | Hamouda et al., Physical chemistry of the TiN/Hf0.5Zr0.5O2 interface, J. Appl. Phys. 127, 064105 (2020) | abstract | confirmed |
| C-013 | Suvorova et al., Structure, Oxygen Content and Electric Properties of Titanium Nitride Electrodes in TiNx/La:HfO2/TiNx Stacks Grown by PEALD on SiO2/Si, Nanomaterials 12, 3608 (2022) | full_text | confirmed |
| C-014 | Adkins et al., Thermal evolution of ferroelectric behavior in epitaxial Hf0.5Zr0.5O2, Appl. Phys. Lett. 117, 142902 (2020) | full_text | confirmed |
| C-015 | Schroeder et al., Synchrotron radiation x-ray photoelectron spectroscopy study on the interface chemistry of high-k PrxAl2-xO3 dielectrics on TiN, J. Appl. Phys. 102, 014103 (2007) | abstract | confirmed |
| C-016 | Wenger et al., Influence of the electrode material on HfO2 metal-insulator-metal capacitors, J. Vac. Sci. Technol. B 27, 286 (2009) | abstract | confirmed |
| C-018 | Major et al., Practical guide for curve fitting in x-ray photoelectron spectroscopy, J. Vac. Sci. Technol. A 38, 061203 (2020) | abstract | confirmed |
| C-019 | Reeves, Harrison, Obtaining the specific contact resistance from transmission line model measurements, IEEE Electron Device Lett. 3, 111 (1982) | metadata | unverified |
| C-020 | Mucha et al., Electrical and optical properties of titanium oxynitride thin films, J. Mater. Sci. 55, 5123 (2020) | metadata | unverified |
| C-021 | Zhang et al., Unveiling Ferroelectric HZO Cryogenic Performance (4-300 K): Kinetic Barrier Engineering and Underlying Mechanism, IEEE Trans. Electron Devices 72, 1788 (2025) | abstract | confirmed |
| C-022 | Wenger et al., The role of the HfO2-TiN interface in capacitance-voltage nonlinearity of Metal-Insulator-Metal capacitors, Thin Solid Films 517, 6334 (2009) | metadata | unverified |
| C-023 | Publisher Correction: The fundamentals and applications of ferroelectric HfO2, Nat. Rev. Mater. 7, 670 (2022) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Figs. S1 and S2 not available; publisher page returned HTTP 403, so publisher notices and the published text were not checked.
- Several references read at abstract level only; C-019, C-020, C-022 and C-023 are record only. [37] (abstract) and [56] were not judged. CEA HAL and MDPI were blocked by the network settings.
- No raw data. Plot readings carry about ±0.1 V, ±0.1 MV/cm or ±0.1 decade.
- The estimates of ρ for a nondegenerate semiconductor use assumed N_c and μ ranges; the interlayer estimate assumes TLM resistivity is isotropic and that the full 20 nm film conducts.
- A bulk platinum resistivity source could not be opened (host not reachable), so that remark is recall.
