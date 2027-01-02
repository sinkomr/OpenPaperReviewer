# Review of "Observation of light-induced topological state in graphene"

| | |
|---|---|
| Paper | arXiv:2610.39695, v1 |
| Notices on the paper | none found on the arXiv abstract page (2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper drives monolayer graphene on SiC with circularly polarized 1.2 eV pulses, measures XUV circular dichroism in momentum-resolved photoemission, and reports a helicity-odd signal that changes sign across the Dirac energy, which it reads as spectroscopic evidence for a Floquet topological insulating state. A helicity-dependent change of the dichroism just above the Dirac energy is visible in the measured maps. The sign reversal is not: subtracting the two published helicity maps gives the same sign on both sides of the Dirac energy near k = 0, as far down as the maps are not saturated, where the published difference (Fig. 3a) has the opposite sign, is exactly mirror-symmetric and looks processed in ways the paper does not describe (D-03). The single most important reason the headline does not stand is that the measured signature cannot be traced from the data shown. Independently, no gap is measured, the sample is strongly electron-doped, and the paper's own optics imply an in-plane Floquet gap of only about 5-13 meV (E-03).

**In plain language.** The authors shine twisting (circularly polarized) laser light on a single sheet of carbon and look at the electrons it ejects, to see whether the light briefly turns the sheet into an exotic "topological" material. There is a small change in the signal that depends on which way the light twists. But the key pattern in the summary figure does not seem to follow from the measurements shown beside it. So the exotic state has not been demonstrated here, although it may well exist.

## 2. What the paper establishes

- The equilibrium bands and static circular dichroism of the sample are measured clearly (B-01, B-02), with probe-polarization matrix elements shown to matter (C-04). Recording circular and linear XUV dichroism in one modulated scan is a sound technique (B-03).
- A linear s-polarized pump produces no clear extra feature near the Dirac point (C-01). With circular pumps the σ+ and σ− maps differ there (C-02, in part; D-02, in part).
- The background and prior-work statements are supported by the sources opened (A-01 to A-05). The two-band relations between pseudospin and curvature are correct (E-02), and the cited theory of dichroism is used appropriately (E-01, E-04).
- Within the model, geometry alone produces practically no helicity-odd signal, and the full simulation is reproduced by an effective Floquet model (E-06, E-08). The pump fluence is determined from the measured beam profile.

## 3. Main problems

### 3.1 Critical

#### I-1: The sign reversal of the double dichroism does not follow from the measured maps (D-03, D-04, D-05, C-06)

Fig. 3a is stated to be the difference of Fig. 2b and 2c. Values recovered from the images embedded in the PDF, near k_y = 0 (|k_y| < 0.03 Å⁻¹), on ±1 colour scales:

| E − E_F (eV) | Fig. 2c − 2b | Fig. 3a |
|---|---|---|
| −0.42 to −0.35 | +0.89 | +0.67 |
| −0.58 to −0.50 | +0.48 | −0.31 |
| −0.73 to −0.66 | (+0.42; most pixels saturated, not a test) | −1.00 |

![Difference of Fig. 2c and 2b beside Fig. 3a](figures/dd_from_fig2_vs_fig3a.png)

*Compare the region between the dashed lines (−0.50 to −0.58 eV) near k_y = 0: red on the left, blue on the right. From Figs. 2b, 2c and 3a of Fragkos et al., arXiv:2610.39695v1; CC BY 4.0; values read from the colour maps, subtracted, replotted on a common window; saturated pixels in grey; dashed lines added.*

In the −0.58 to −0.50 eV window most pixels are unsaturated and all unsaturated ones are positive; this holds when each map is re-centred in k on its own zero crossing or one is shifted by ±0.1 eV. The same reading applied to the calculated maps (Fig. 2e, f) gives the reversal that the calculation should have, so the measured and calculated maps differ in sign there (C-06). Below about −0.6 eV saturation hides most of Fig. 2, so Fig. 3a cannot be checked there. The page 10 statement that the light-induced feature has one sign across the Dirac energy (C-05) agrees with the maps and not with the reversal. The EDC (Fig. 3c) is a cut through Fig. 3a and adds nothing (D-04).

Even taking Fig. 3 as plotted, agreement with theory is not quantitative: the negative lobe peaks at −0.85 eV in the data and −0.62 eV in the calculation, and the measured map is a broad central column where the calculation follows the bands (D-05). Fig. 3a is also mirror-symmetric to within rounding and zero above about −0.1 eV, while the Fig. 2 maps are noisy there; no symmetrization, mask or smoothing is described.

**Assumption and what would change this.** The comparison assumes Fig. 2b and 2c share a linear colour scale; the bars carry no numbers. The sign at −0.55 eV would flip only if their ranges differed by more than about a factor of three, or if an unstated step lies between Fig. 2 and Fig. 3. The numerical arrays and processing script would settle it.

#### I-2: The signal is not shown to be pseudospin texture or Berry curvature (F-01, F-02, F-05, C-02, D-01, E-09, F-06)

The maps come from separate acquisitions, with no negative-delay reference, repeat, noise level or numerical colour scale. The static dichroism below the Dirac energy saturates the scale, and the lower-lobe zero crossings differ by about 0.01 Å⁻¹ between Fig. 2b and 2c, so a drift between runs could leave a helicity-odd residue (D-01), although a rigid k shift alone does not remove the difference. Pump-induced electrons and interference with laser-assisted photoemission also depend on pump polarization [C-005]. The s-pump and low-fluence maps do not exclude these. The paper's calculation gives a broadened feature (Fig. 3e, about 0.07-0.08 Å⁻¹) comparable to the measured 0.09 Å⁻¹, but that width is not a measure of the texture (about 0.002 Å⁻¹ at the in-plane field), and the same calculation reverses across the Dirac energy where the measured maps do not (F-01, F-05). Berry curvature enters only through the model (F-02), and no texture is extracted from data (F-05). The simulation checks test the model, not the apparatus (E-09). That dichroism is a robust probe of topology is a theoretical prediction [C-001], not something these data establish (F-06). What survives is a helicity-dependent change near the Dirac energy in one data set.

**What would resolve it:** alternating-helicity acquisitions with negative-delay maps and error bars, a fluence series, and the K′ valley.

#### I-3: A Floquet topological insulating state is not demonstrated (F-03, F-04, D-06, E-05, B-04)

No light-induced gap is observed. The sample is electron-doped (µ = 0.5 eV in the model), so it is not insulating during the measurement. A topological phase needs the Floquet gap to exceed the equilibrium sublattice gap. The paper measures no gap and gives no bound. About 0.26 eV has been reported for monolayer graphene on SiC [C-003] (debated, and measured on 6H-SiC), which is close to the 240 meV case the Supplementary Information argues against with data that cannot resolve it (D-06). Features in a simulation with a trivial gap show that the dichroism can exist without topology (E-05). The depletion at the Dirac point is attributed to matrix elements without a resolution or fit (B-04). Independent groups state that the equilibrium gap of epitaxial graphene obstructs exactly this identification [C-007, C-004]. The validation of the Oka-Aoki prediction follows only if the state is established (F-04).

**What would resolve it:** a circular-drive, delay-resolved measurement on gapless graphene showing gap and dichroism together, or a measured equilibrium gap on this sample well below the in-plane Floquet gap.

### 3.2 Major

#### I-4: The field and gap quoted for the experiment are too large (E-03)

Calculation. F = 3.5 mJ/cm² and 135 fs give a linear-polarization vacuum peak field of about 4300 kV/cm, which matches the quoted 4000. With circular polarization each component is about 3000 kV/cm, and Fresnel factors for ε = 6.7 at 65° (0.39 and 0.30) leave about 1180 and 900 kV/cm at the graphene. The Floquet gap 2(ħv_F/ħω)² E_x E_y/ħω, with E in V/Å, ħv_F = 6.6 eV·Å and ħω = 1.2 eV, is then about 5 meV (about 13 meV if the fluence is per sample area), against about 67 meV in Fig. 4f at 4000 kV/cm. Sensitivity: the gap scales linearly with fluence and with v_F². The paper's ab initio runs apply the Fresnel reduction (Fig. S6e); Fig. 4 does not appear to.

## 4. Minor and cosmetic points

- The single-sign description of the light-induced feature holds for the helicity difference; for σ− alone it is not uniform below about −0.45 eV (C-05).
- The matrix-element model has three fitted factors, and Fig. S3 shows no dichroism despite the sentence citing it for that (B-05).
- The cited EELS paper behind the 22 eV plasmon could not be read (B-06).
- The low-fluence null is not a scaling test without noise levels (C-03).
- The positive part of the double dichroism above the Dirac energy has no stated uncertainty (D-02).
- "Extracted DD" scaling quadratically with field is simulated, not measured (E-07).
- Helicity control "on the optical-pulse timescale" is theory; one delay is shown (F-07).
- Text gives DD = σ− − σ+; the Fig. 3 caption names the two in the other order.
- Methods typos: "µ = 0.5 eV s used"; "photomission" in the Conclusions.

## 6. References

The sources opened support the statements they are cited for [1, 5, 6, 7, 8, 9, 10, 30, 34, 35, 37]. Reference 50 could not be read. The paper does not cite the reported substrate gap of graphene on SiC [C-003], which bears directly on the topological reading. A circular-drive gap preprint posted a day later [C-004] is used here only as context; it does not affect the paper's statement about earlier work.

## 7. Methods

XUV-polarization modulation, beam-profile fluence determination and the in-model geometry checks are sound. The gaps are: no drift or delay control between pump states; undescribed processing into Fig. 3; no uncertainties or colour-scale values; incident field used as sample field in Fig. 4; no measured equilibrium gap; data deposit promised without identifier.

## 8. What would settle the open questions

1. **(Resolves I-1.)** Release the arrays behind Figs. 2b, 2c and 3a and the script, with every processing step.
2. **(Resolves I-2.)** Repeat with alternating helicity, negative delay and error bars.
3. **(Resolves I-3.)** Measure the equilibrium gap at k_D, or use gapless graphene, and observe a circular-drive gap at overlap.
4. State the in-plane field and recompute Fig. 4 and the expected asymmetry with the instrument resolution.
5. Measure the K′ valley and a fluence series.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: Circular pump adds a helicity-dependent feature near the Dirac point | established in part |
| D-03: Double dichroism reverses sign across the Dirac energy | contradicted |
| D-05: Quantitative agreement with ab initio theory | established in part |
| F-01: Dichroic features reflect pseudospin modification | not established |
| F-02: Response linked to the Berry curvature | not established |
| F-03: Evidence for a Floquet topological insulating state | not established |
| F-05: Pseudospin texture resolved in excellent agreement with theory | not established |
| F-06: Wavefunction geometry is a direct, robust probe of topology | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Circular light is predicted to give a Floquet Chern insulator | 1 | Supported | none | High |
| A-02 | Earlier transport and optical work does not resolve the states | 1 | Supported | none | High |
| A-03 | Earlier trARPES used linear driving | 1 | Supported | none | High |
| A-04 | Theory predicts dichroism survives when the gap is obscured | 1 | Supported | none | High |
| A-05 | Earlier integrated measurements could not separate Floquet and population terms | 1 | Supported | none | High |
| B-01 | Linear pi-band dispersion at equilibrium | 1 | Supported | none | High |
| B-02 | Static dichroism signs | 1 | Supported | none | High |
| B-03 | One modulated scan gives both dichroisms | 1 | Supported | none | Medium |
| B-04 | Gap-like depletion attributed to matrix elements | 2 | Partially Supported | Major | Medium |
| B-05 | Matrix-element model agrees with equilibrium spectra and dichroism | 1 | Partially Supported | Minor | Medium |
| B-06 | A 22 eV plasmon sets the probe-side dielectric constant | 1 | Cannot Evaluate | Minor | Low |
| C-01 | Linear pump leaves the dichroism unchanged | 2 | Supported | none | Medium |
| C-02 | Circular pump adds a helicity-dependent feature near the Dirac point | 2 | Partially Supported | Major | Medium |
| C-03 | No helicity dependence at 1.6 mJ/cm2 | 2 | Partially Supported | Minor | Medium |
| C-04 | Matrix elements redistribute spectral weight | 1 | Supported | none | High |
| C-05 | Light-induced feature has a single sign | 2 | Partially Supported | Minor | Medium |
| C-06 | Calculations reproduce the measured dichroism for all pumps | 2 | Partially Supported | Major | Medium |
| D-01 | Double difference isolates the helicity-odd response | 2 | Partially Supported | Major | Medium |
| D-02 | Double dichroism is positive just above the Dirac energy | 2 | Partially Supported | Minor | Medium |
| D-03 | Double dichroism reverses sign across the Dirac energy | 2 | Contradicted | Critical | Medium |
| D-04 | The EDC confirms the reversal | 2 | Unsupported | Major | High |
| D-05 | Quantitative agreement with ab initio theory | 2 | Partially Supported | Major | High |
| D-06 | No large trivial gap in the samples | 2 | Unsupported | Major | Medium |
| E-01 | Intrinsic dichroism is proportional to sigma_z | 1 | Supported | none | Medium |
| E-02 | Berry curvature falls faster than pseudospin | 1 | Supported | none | High |
| E-03 | The grey band marks the experimental field strength | 2 | Contradicted | Major | Medium |
| E-04 | Extended pseudospin helps with small gaps | 2 | Supported | none | Medium |
| E-05 | Trivial gap need not vanish for the dichroic features | 2 | Partially Supported | Major | Medium |
| E-06 | Linear proxy pump gives practically no double dichroism | 1 | Supported | none | Medium |
| E-07 | Simulated double dichroism scales quadratically with field | 1 | Partially Supported | Minor | High |
| E-08 | Full simulation reduces to a pure Floquet model | 1 | Supported | none | Medium |
| E-09 | Checks establish the Berry-curvature fingerprint | 3 | Unsupported | Major | High |
| F-01 | Dichroic features reflect pseudospin modification | 3 | Unsupported | Critical | Medium |
| F-02 | Response linked to the Berry curvature | 3 | Unsupported | Critical | Medium |
| F-03 | Evidence for a Floquet topological insulating state | 3 | Unsupported | Critical | High |
| F-04 | Validates the Oka-Aoki prediction | 3 | Unsupported | Major | High |
| F-05 | Pseudospin texture resolved in excellent agreement with theory | 3 | Unsupported | Critical | High |
| F-06 | Wavefunction geometry is a direct, robust probe of topology | 2 | Partially Supported | Major | Medium |
| F-07 | Pump helicity switches mass, curvature and moment on the pulse timescale | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Schüler, M. et al., How circular dichroism in time- and angle-resolved photoemission can be used to spectroscopically detect transient topological states in graphene, Phys. Rev. X 10, 041013 (2020) | full_text | confirmed |
| C-002 | Kim, Y. et al., Visualizing Berry curvature in a Floquet-Chern insulator (2026) | full_text | confirmed |
| C-003 | Zhou, S. Y. et al., Substrate-induced bandgap opening in epitaxial graphene, Nature Materials 6, 770 (2007) | full_text | confirmed |
| C-004 | Wang, F. et al., Observation of light-induced Haldane gap in graphene (2026) | full_text | confirmed |
| C-005 | Merboldt, M. et al., Observation of Floquet states in graphene, Nature Physics 21, 1093 (2025) | full_text | confirmed |
| C-006 | Choi, D. et al., Observation of Floquet-Bloch states in monolayer graphene, Nature Physics 21, 1100 (2025) | full_text | confirmed |
| C-007 | Wang, F. et al., Observation of Floquet-induced gap in graphene, Nature Materials 25, 1140 (2026) | full_text | confirmed |
| C-008 | Fragkos, S. et al., Time- and polarization-resolved extreme ultraviolet momentum microscopy, Review of Scientific Instruments 96, 115201 (2025) | full_text | confirmed |
| C-009 | McIver, J. W. et al., Light-induced anomalous Hall effect in graphene, Nature Physics 16, 38 (2020) | full_text | confirmed |
| C-010 | Sato, S. A. et al., Microscopic theory for the light-induced anomalous Hall effect in graphene, Phys. Rev. B 99, 214302 (2019) | full_text | confirmed |
| C-011 | Sentef, M. A. et al., Theory of Floquet band formation and local pseudospin textures in pump-probe photoemission of graphene, Nature Communications 6, 7047 (2015) | full_text | confirmed |
| C-012 | Oka, T. & Aoki, H., Photovoltaic Hall effect in graphene, Phys. Rev. B 79, 081406 (2009) | full_text | confirmed |
| C-013 | Lesko, D. M. B. et al., Optical control of electrons in a Floquet topological insulator, arXiv:2407.17917 (2024) | full_text | corrected |
| C-014 | Yang, S. et al., Electron energy-loss spectroscopic evaluation of depth-dependent swelling of He+ ion-irradiated 4H-SiC correlated with defect type, Journal of Applied Physics 127, 175106 (2020) | metadata | unverified |

## Appendix C: Limits of this review

- Values from figures were recovered from colour maps without numerical scales; they are on an arbitrary ±1 scale and cannot be read where saturated.
- The raw data are not available.
- Sources were read as arXiv preprints, not published versions.
- The Yang et al. EELS paper [C-014] was not read: its repository host was refused by this run's network policy.
- References 2-4, 11-29, 31-33, 35-49 were mostly checked for their record only, or not checked where no identifier was supplied.
- The drive-field estimate assumes the quoted fluence is the incident fluence, a flat substrate interface with ε = 6.7, and v_F = 1.0e6 m/s.
