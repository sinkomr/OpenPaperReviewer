# Review of "Gate-tunable weak localization and magnetoconductance in La-doped SrSnO3 thin-film devices"

| | |
|---|---|
| Paper | arXiv:2611.37817, v1 |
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

The paper reports weak localization (WL) in gated La-doped SrSnO3 Hall bars and extracts phase-coherence and spin-relaxation lengths from Iordanskii-Lyanda-Geller-Pikus (ILP) fits. The WL observation, its angle dependence, its gate tuning and the rise of Lφ on cooling and with positive gate voltage hold. One headline conclusion is contradicted: the printed spin-relaxation lengths grow with gate voltage, which in the paper's own model means weaker, not stronger, spin-orbit coupling. Electron-electron dephasing and D'yakonov-Perel (DP) spin relaxation are compatible with the data but are stated more firmly than shown: the printed electron-electron equation does not reproduce the trend it is said to fit, and the DP test cannot be checked. The 1.7 K lengths and the gate-series spin parameters also need correction or further analysis.

**In plain language.** The measurements show electrons interfering with themselves in a thin oxide film, and a gate voltage changes how strongly. The paper's explanations of why this happens are plausible but not proven. Its statement that the gate strengthens the coupling between the electron's spin and motion is opposite to what its own numbers indicate.

## 2. What the paper establishes

- The film thickness and growth are consistent with the XRD data (A-01). ALD capping of one channel lowered its resistivity and raised room-temperature density and mobility substantially (A-02, A-03); the data are compatible with charge transfer and better screening, without selecting them (A-04). Unreliable uncapped low-temperature data are disclosed and set aside (A-08).
- A large positive magnetoconductance from WL appears on cooling (B-01). Its low-field part scales with the perpendicular field, up to about 1 T (B-07), consistent with quasi-2D coherence (B-08); high-field deviations are discussed with suitable caution (B-09).
- A top gate changes the WL signal (C-01). Lφ rises by about 40-55% from 0 to 4 V, which an independent refit reproduces (C-02), with a nearly constant τφ consistent with D proportional to σ (C-03).
- The Lφ values are compatible in size and trend with electron-electron dephasing (C-07), and the fall in τso with DP relaxation (D-02, D-04).
- The introduction's summary of prior work checks out where read (E-01, E-02, E-04).

## 3. Main problems

### 3.1 Critical

#### I-1: Spin-orbit coupling is reported as enhanced but the fitted values say it weakens (D-03)

In the ILP model the coupling is set by Bso = ħ/(4eLso²), or α = ħ²/(2m*Lso) [C-003]. Printed Lso rises from 38.54 to 44.46 nm, so Bso falls from 0.111 to 0.083 T and α by 13% (15% in the refit). The shorter τso reflects faster diffusion and scattering-controlled relaxation, not larger α. The splitting 2αkF cannot be computed because kF of the gated device is not reported.
**Would resolve it:** α(Vg) from the fitted Bso, or a corrected parameter table.

### 3.2 Major

#### I-2: The electron-electron argument does not show what it claims (C-04, C-06, C-07)

Fig. 5(d) is presented as a linear AAK fit. Eq. (8) is not linear in σ: it goes as g/√ln g with g = σh/e² = 1.27-2.50, and at the plotted conductances predicts Lφ(Vg)/Lφ(0) = 1.00, 0.93, 0.90, 0.91, 0.95, 1.01, against measured 1.00 to 1.41. The line has a 28 nm intercept the theory lacks. The ln g form is for g ≫ 1; the self-consistent form of the same theory, evaluated by this review with m* = 0.4 me, gives 40-65 nm against 48-68 nm measured [C-014]. So the data do not count against interaction dephasing, but the paper has not shown it dominates: a gate-independent τφ does not identify it, other sources are untested, and there is no gate-resolved temperature series.
**Would resolve it:** Lφ(T) at several gate voltages compared with a rate valid at g ≈ 1-3.

#### I-3: The DP mechanism is consistent but not confirmed (D-04)

Lso changes by under 20% while D nearly doubles, as DP with little change in αkF would give. The stated test, τso against 1/τtr (Fig. S5, not supplied), spans gate voltages at which α and kF also change; τtr and density of the gated device are not reported, and the printed parameters are inconsistent (I-5).
**Would resolve it:** gate-resolved Hall data and 1/τso against α²kF²τtr, with alternatives.

#### I-4: The 1.7 K lengths conflict with the low-field data and depend on fit choices (B-02, B-03)

At 1.7 K, Lso = 39.6 nm with Lφ = 112 nm implies weak antilocalization below the fit range: a dip of about 0.15 e²/πh near 0.13 T relative to zero field. Fig. 3(a) shows a monotonic rise from zero. Data and model were referenced at 0.1 T and fitted from 0.11 T, so the fit never tests this region. With the same model, windows ending at 1, 2 and 4 T give Lφ = 52, 63 and 113 nm, and sampling the field points differently within 0.11-4 T gives 80-113 nm. The stated reason for the 4 T limit, classical magnetoresistance, is negligible here ((μB)² ≈ 2 × 10^-4). The 20 K values refit as printed. What survives: Lφ increases strongly on cooling; 112.1 nm is not established, nor is the 1.7 K Lso (B-04, Minor).
**Would resolve it:** fits from B = 0 with prefactor A reported and a window study.

#### I-5: The gate-series Lso is inconsistent with the paper's own curves and equations (D-01, D-02)

The plotted fit curves of Fig. 5(a) imply Lso = 31.5-37.0 nm, not 38.5-44.5 nm, while reproducing Lφ. Independently of any refit, Eq. (5) requires Lso²/τso = Lφ²/τφ; from Fig. 5(b,c) the two differ by factors of 1.32-1.44. The fall in τso survives (D-02, Minor).
**Would resolve it:** the fit output table and the D used for each τ.

#### I-6: Ranking ILP above HLN does not show spin-orbit coupling (B-05)

Both models contain spin-orbit terms. A comparison with no spin-orbit term is needed. In the refit that form fits less well but still follows the overall shape, and no antilocalization feature is visible.
**Would resolve it:** nested-model fits to the same data, from B = 0.

## 4. Minor and cosmetic points

- A-05: the density drop below 20 K matches an interaction correction to RH (ΔRH/RH ≈ 0.22, ΔR/R ≈ 0.25), reported for this material [C-001]; freeze-out is not shown for degenerate carriers.
- A-06: a small mobility exponent does not identify surface roughness.
- A-07: the exponent 1.5 for ionized impurities applies to non-degenerate carriers.
- B-06: p = 1.32 ± 0.03 is 1.21-1.36 depending on how the four printed points are weighted.
- B-04: the 1.7 K Lso rests on the same fit as I-4; the paper draws no conclusion from Lso(T).
- D-02: τso falls, but its printed values are not consistent with the printed Lso (I-5).
- C-05: Eq. (8) is four times the expression in the cited reference 26 [C-002]; it matches reference 24 [C-012]. This review's derivation gives a value 2^(3/2) smaller than Eq. (8).
- C-08: for MoS2 the electron-electron inference came from temperature dependence.
- C-09: mobility modulation is not measured.
- E-03 (cosmetic): the on/off ratio in reference 8 is about 10^11, not over it.
- E-05: whether reference 19 reports modulation doping could not be judged from its abstract.
- E-06: the guidance for growth and operation is not specific enough to test.
- Fig. 4(b) uses an undefined θ0. The Fig. 5 caption says "zero magnetic field" for field sweeps and "red line" for a blue line; page 14 carries stray text "New Figure 5.3".

## 6. References

Reference 13 supports its use and also bears against the freeze-out reading [C-001]. References 23, 24 and 26 support their uses in part. Reference 19 could not be judged from its abstract. Reference 9 carries a publisher correction of notation that affects nothing here. Reference 20 was not opened and no finding rests on it. Reference 15 has no DOI and was not checked. The other records match.

## 7. Methods

Sound: XRD thickness, a before-and-after comparison on one channel, disclosed exclusion of unreliable data, an angle study that isolates the orbital response, and fit curves that reproduce their data within the chosen window. Gaps: separate devices with no Hall data for the gated one; no interaction correction in the low-temperature Hall analysis; a fit that omits 0-0.1 T, with unreported prefactor and no window study; inconsistent spin parameters; mechanism equations not evaluated against the data or used outside their range; supplement, data and code not posted.

## 8. What would settle the open questions

Item 2 addresses the Critical finding; items 1-3 address the three mechanism conclusions.

1. Overlay an interaction-dephasing rate valid at g ≈ 1-3, with a derived prefactor, on Fig. 5(d) using the measured σ.
2. Publish Bφ, Bso, A, D and α at each gate voltage.
3. Measure n and μ at each gate voltage, then test 1/τso against α²kF²τtr.
4. Refit from B = 0, show the fit-window dependence, and compare with a no-spin-orbit model.
5. Measure Lφ(T) at several gate voltages.
6. Plot ΔRH and ΔR against ln T.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: capping raises density and mobility | established |
| A-04: consistent with modulation doping and screening | established |
| B-01: positive magnetoconductance from WL | established |
| B-03: Lφ from 23.3 nm (20 K) to 112.1 nm (1.7 K) | established in part |
| B-07: low-field response set by perpendicular field | established |
| B-08: predominantly in-plane coherence | established |
| C-01: gate tunes WL | established |
| C-07: electron-electron dephasing dominant at 1.7 K | established in part |
| D-03: stronger spin-orbit coupling at positive bias | contradicted |
| D-04: DP mechanism confirmed | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 15.4 nm hMBE film | 1 | Supported | none | High |
| A-02 | capped channel less resistive | 1 | Supported | none | High |
| A-03 | capping raises n and μ | 2 | Supported | none | Medium |
| A-04 | modulation doping, screening | 2 | Supported | none | Medium |
| A-05 | freeze-out | 2 | Unsupported | Minor | High |
| A-06 | surface roughness | 2 | Partially Supported | Minor | High |
| A-07 | roughness plus ionized impurity | 2 | Unsupported | Minor | Medium |
| A-08 | caution on uncapped data | 1 | Supported | none | Medium |
| B-01 | WL magnetoconductance | 1 | Supported | none | High |
| B-02 | 4 T window rationale | 2 | Unsupported | Major | Medium |
| B-03 | Lφ 23.3 to 112.1 nm | 2 | Partially Supported | Major | Medium |
| B-04 | Lso against T | 2 | Partially Supported | Minor | Medium |
| B-05 | ILP residuals show SOC | 2 | Unsupported | Major | Medium |
| B-06 | p = 1.32 | 2 | Partially Supported | Minor | Medium |
| B-07 | perpendicular-field collapse | 1 | Supported | none | High |
| B-08 | in-plane coherence | 1 | Supported | none | Medium |
| B-09 | high-field origins | 1 | Supported | none | Medium |
| C-01 | gate tunes WL | 2 | Supported | none | High |
| C-02 | Lφ against Vg | 2 | Supported | none | Medium |
| C-03 | τφ gate independent | 2 | Supported | none | Medium |
| C-04 | constant τφ implies e-e | 2 | Unsupported | Major | Medium |
| C-05 | Eq. (8) | 1 | Contradicted | Minor | High |
| C-06 | linear AAK fit | 2 | Partially Supported | Major | Medium |
| C-07 | e-e dominant at 1.7 K | 2 | Partially Supported | Major | Medium |
| C-08 | trends elsewhere | 1 | Partially Supported | Minor | High |
| C-09 | gate modulates mobility | 2 | Unsupported | Minor | High |
| D-01 | Lso against Vg | 2 | Contradicted | Major | Medium |
| D-02 | τso against Vg | 2 | Partially Supported | Minor | Medium |
| D-03 | enhanced SOC | 2 | Contradicted | Critical | High |
| D-04 | DP confirmed | 2 | Partially Supported | Major | Medium |
| E-01 | no prior comprehensive study | 2 | Supported | none | Low |
| E-02 | 70 cm²/Vs | 1 | Supported | none | High |
| E-03 | mobility and on/off records | 1 | Partially Supported | Cosmetic | Medium |
| E-04 | prior WL reports | 1 | Supported | none | High |
| E-05 | prior modulation doping | 1 | Cannot Evaluate | Minor | Low |
| E-06 | guidance for growth | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yue, J., Thoutam, L. R., Prakash, A., Wang, T., Jalan, B., Unraveling the effect of electron-electron interaction on electronic transport in La-doped SrSnO3 films, Appl. Phys. Lett. 115, 082102 (2019) | full_text | confirmed |
| C-002 | Shi, Y. et al., Weak localization and electron-electron interactions in few layer black phosphorus devices, 2D Materials 3, 034003 (2016) | full_text | confirmed |
| C-003 | Miller, J. B., Zumbühl, D. M., Marcus, C. M., Lyanda-Geller, Y. B., Goldhaber-Gordon, D., Campman, K., Gossard, A. C., Gate-controlled spin-orbit quantum interference effects in lateral transport, Phys. Rev. Lett. 90, 076807 (2003) | full_text | confirmed |
| C-004 | Truttmann, T. K. et al., Combined experimental-theoretical study of electron mobility-limiting mechanisms in SrSnO3, Commun. Phys. 4, 241 (2021) | full_text | confirmed |
| C-005 | Truttmann, T., Prakash, A., Yue, J., Mates, T. E., Jalan, B., Dopant solubility and charge compensation in La-doped SrSnO3 films, Appl. Phys. Lett. 115, 152103 (2019) | full_text | confirmed |
| C-006 | Koo, J. et al., Demonstration of High-Performance Ultra-Wide Bandgap SrSnO3 Top-Gated MOSFETs, IEEE Electron Device Lett. 47, 1133 (2026) | abstract | confirmed |
| C-007 | Jung, S. et al., Discovery of Energy-Localized Trap States via Opto-Electrical Spectroscopy in UWBG Perovskite La:SrSnO3 FETs, Adv. Funct. Mater. 36, e77854 (2026) | abstract | confirmed |
| C-008 | Wang, T. et al., Defect-driven localization crossovers in MBE-grown La-doped SrSnO3 films, Phys. Rev. Materials 1, 061601 (2017) | abstract | confirmed |
| C-009 | Thoutam, L. R. et al., Electrostatic Control of Insulator-Metal Transition in La-doped SrSnO3 Films, ACS Appl. Mater. Interfaces 11, 7666 (2019) | abstract | confirmed |
| C-010 | Saran Kumar Chaganti, V. R. et al., Optimizing Ohmic contacts to Nd-doped n-type SrSnO3, Appl. Phys. Lett. 118, 142104 (2021) | abstract | confirmed |
| C-011 | Papadopoulos, N., Watanabe, K., Taniguchi, T., van der Zant, H. S. J., Steele, G. A., Weak localization in boron nitride encapsulated bilayer MoS2, Phys. Rev. B 99, 115414 (2019) | full_text | confirmed |
| C-012 | Niu, C. et al., Gate-tunable strong spin-orbit interaction in two-dimensional tellurium probed by weak antilocalization, Phys. Rev. B 101, 205414 (2020) | full_text | confirmed |
| C-013 | Takagi, S., Toriumi, A., Iwase, M., Tango, H., On the universality of inversion layer mobility in Si MOSFET's: Part I, IEEE Trans. Electron Devices 41, 2357 (1994) | abstract | confirmed |
| C-014 | Minkov, G. M., Germanenko, A. V., Gornyi, I. V., Magnetoresistance and dephasing in a two-dimensional electron gas at intermediate conductances, Phys. Rev. B 70, 245423 (2004) | full_text | confirmed |

## Appendix C: Limits of this review

- The supplementary material (Notes 1-3, 5; Figs. S3-S5) was not available; symmetrization, the HLN comparison, D, Lso(T) and the DP fit could not be checked.
- No raw data or code. The refits use curves read from the figures and this review's own implementation of the linear-Rashba model; the original point weighting and any smoothing are unknown.
- References 6, 13, 23, 24 and 26, and C-014, were read as preprints. References 7, 8, 12, 14, 18 and 19 were read as abstracts only. Reference 20 was not opened.
- The AAK prefactor derived in C-05 and the self-consistent values in C-06 are this review's calculations and were not checked against the original 1982 paper; the theory is at the edge of its validity at g ≈ 1-3. The Critical finding does not depend on either.
- The literature search for prior angle- and gate-resolved studies was limited.
