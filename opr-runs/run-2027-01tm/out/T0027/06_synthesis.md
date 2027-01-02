# Review of "Signatures of symmetry-stabilized Dirac fermions in correlated oxide CaNbO3 thin films"

| | |
|---|---|
| Paper | arXiv:2610.19276v1 |
| Notices on the paper | none found on the arXiv page or Crossref record; publisher page not accessible |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport on a 4 nm and a 40 nm CaNbO3 film on SrTiO3 and DFT for two octahedral-rotation structures, and concludes that the rotations stabilize Dirac-related states seen in transport. The calculations and the basic observation of metallic, high-mobility, oscillatory transport from the samples stand. The attribution to Dirac states of CaNbO3 does not. The main reason is that the growth conditions are known to make SrTiO3 substrates conduct with high mobility and three-dimensional quantum oscillations, and no control excludes this. In addition, the fan-diagram intercepts quoted as evidence of a Berry phase are not those given by the minima plotted in the paper's own Fig. 3 (they may come from the maxima, with the two films exchanged).

**In plain language.** The authors measured how electricity flows through very thin crystal films and saw signs they link to unusual "Dirac" electrons. The electrons may instead be moving in the supporting crystal underneath, which can become conducting during film growth. One of the key numbers also does not agree with the plotted data. The computer calculations are reasonable but have not been tested by these measurements.

## 2. What the paper establishes

- The samples are epitaxial with different c-axis parameters, and a sharp interface is imaged (A-01). Given the assigned structures, both are nonsymmorphic (A-04).
- The samples are metallic with large resistance ratios (B-01), and the quoted SdH densities follow correctly from the frequencies (C-07). The frequencies agree with the periodicity of the plotted minima (4.5 and 11.7 T from digitized points).
- The calculated ST band structure has zone-boundary crossings near, above, the Fermi level (D-01).
- The 40 nm sample shows clear oscillatory magnetoresistance, and its fitted damping is roughly consistent with the derivative amplitude.

## 3. Main problems

### 3.1 Critical

#### I-1: Where the carriers are is not established (B-05, B-06, E-01, E-02, E-04, E-06)

The films were grown at 650 °C and 4×10⁻⁶ Torr on SrTiO3. Herranz et al. showed that oxide growth below 10⁻⁵ mbar can dope SrTiO3 with oxygen vacancies; in a sample grown at 10⁻⁶ mbar and 750 °C the conducting region was hundreds of micrometres thick, with mobility near 2×10⁴ cm²/Vs, sheet resistance near 10⁻² Ω and three-dimensional SdH oscillations at about 11 T [C-001]. The present pressure is about five times higher and the temperature lower. The paper's argument against a substrate origin is that the Fermi surfaces are three-dimensional; that excludes a thin 2D gas, not doped bulk SrTiO3. Further points (calculations by this review):

- Taken as 4 nm conduction, the ST data imply a mean free path of about 39 µm, about 10⁴ film thicknesses.
- A spherical pocket with F = 4.41 T has kF = 0.0116 Å⁻¹. Size quantization in 4 nm is spaced by π/d = 0.079 Å⁻¹, and the orbit diameter is about 152 nm·T/B. It cannot be a 3D pocket of the film (this assumes near-isotropy).
- Spreading the Hall sheet densities over an assumed 0.5 mm substrate gives about 1.5-2×10¹⁶ (ST) and 3-6×10¹⁷ cm⁻³ (RO), within a factor of about 4 of the SdH densities (speculative; depends linearly on the assumed depth).

Evidence the other way: a homoepitaxial SrTiO3 control was insulating in the authors' earlier SrNbO3 work at similar conditions [C-004], and the reported masses (0.70-0.76 m0) are lighter than the 1.8 m0 of dilute SrTiO3 [C-002]. The fitted ST mobility is also several times that of the substrate-doped sample of [C-001], and the ST Hall fit has a hole channel. The control was not on these samples, the ST mass is not determined (I-3) and the RO mass fit is not available. The hypothesis of substrate conduction would be falsified by an insulating identically processed substrate, or by oscillations that scale with film thickness and survive re-oxidation.

**Would resolve it:** the substrate control, a thickness series at fixed growth exposure, and frequency against angle for both films.

#### I-2: The Berry-phase evidence disagrees with the plotted data (C-05, C-06)

Digitized minima of -d2ρ/dB2 in Fig. 3c-d, indexed as marked, with F as quoted, give intercepts of 0.97 ± 0.02 (ST) and 0.77 ± 0.06 (RO), not 0.28 and 0.57. Integer re-indexing cannot remove the difference. Indexing the maxima instead gives about 0.57 (ST) and 0.30 (RO), the text's values with the films exchanged; that may be the explanation, but the paper says minima. The N = 5 label of the ST panel marks no minimum. Fig. S5 was not available and might use other data; if so it needs to be shown against Fig. 3.

The Berry-phase reading (C-06) does not follow from any of these numbers. Trivial carriers also give nonzero intercepts (±1/8) [C-005], no uncertainty or expected values are given, and with damping this strong the extrema of a second derivative are displaced from those of the oscillation, by up to about 0.4 period for ST with the paper's own fit parameters (calculation by this review).

![Landau fan from plotted minima](figures/fan_intercepts.png)

*Circles: minima digitized from Fig. 3c-d of Park et al., arXiv:2610.19276v1, at the indices marked there. Red: line with the quoted frequency through the points. Blue: same slope with the intercept quoted in the text. Redrawn by this review.*

#### I-3: The calculation-experiment match is not a test (C-09)

The ST agreement (4.37 vs 4.41 T) is obtained by shifting the chemical potential by +220 meV, while the measured pocket corresponds to a Fermi energy near 0.7 meV (using m* = 0.7 m0), so the frequency moves by about 6 T per meV. No angle dependence or mass is compared. The RO match (10.2 vs 11.53 T) is not shown on the Fermi-surface figure.

### 3.2 Major

#### I-4: The ST effective mass is not determined (C-03)

One field sweep at 0.4 K cannot separate m* from the Dingle temperature: pairs from (0.35 m0, 6.1 K) to (1.8 m0, 1.0 K) reproduce the fitted damping to within about 4-11%. Separately, the fitted damping predicts almost no structure at the fields indexed N = 4 and 5, where Fig. 3c shows large swings (05_methods, Topic 2). A temperature series would settle both.

#### I-5: Differences between the two films are not attributable to rotation pattern or Dirac states (B-07, D-03, E-03)

Thickness, strain, structure and substrate exposure change together. The strained sample has the higher residual resistivity. The DFT compares two fixed structures and does not compute a strain evolution. The abstract's transport features are observed in the samples but not shown to belong to the films.

## 4. Minor and cosmetic points

- A-02: phase purity rests on a 18-28° XRD window.
- B-02: the inset power law names no film and matches neither curve of Fig. 2c at 45 K.
- B-04: the RO fit parameters give about twice the measured resistivity; the second channel is omitted in the text. The ST density in the text (2.6×10²¹) differs from the plotted points (≈1.75×10²¹ electrons).
- C-01, C-02: ST oscillations are weak, and no F(θ) is given.
- C-08: RO zero-field resistivity is ≈0.013 µΩ·cm in Fig. 2c and ≈0.05 in Fig. 3b.
- D-02: nodal lines are not marked in the band panel.
- D-04: Eq. (1) lacks a factor of B.
- E-05: "relatively light" is not supported by the cited mobility papers.
- Cosmetic: "Fig.S*" placeholder (p. 7); "τq" used for a Dingle temperature; data-availability statement printed twice; Fig. 1c boxes only a+b−b− while its caption also names a0b+b−; Ref. [6] is a review of van der Waals heterostructures rather than of topological semimetals [C-008].
- Supplement-dependent, not judged: A-03, B-03, B-08, C-04.

## 6. References

[26] and [33] support their use. [32] supports the Dirac-transport expectation but not a lightness comparison. [6] supports its sentence only in part (a review of van der Waals heterostructures that discusses graphene's Dirac spectrum, not topological semimetals as such); [8] supports it. [28] could be read only as an abstract, which supports the two rotation patterns but not the thickness assignment. Herranz et al. [C-001] is relevant and not cited.

## 7. Methods

Epitaxial growth and high-field measurements are carried out and the DFT includes spin-orbit coupling with stated settings. Gaps: no substrate control; background subtraction, fit ranges and uncertainties not stated; one-temperature mass fit for ST; fan indexing inconsistent with the quoted intercepts; Hall parameters inconsistent with resistivity; supplement unavailable.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1-3.

1. SrTiO3 substrate processed identically (bare or with insulating cap), and re-oxidation of the samples.
2. Tabulated oscillation minima, background procedure and fan fits with uncertainties, reconciled with Fig. 3.
3. Temperature- and angle-dependent oscillations for both films, compared with DFT at an independently fixed chemical potential and with SrTiO3.
4. Thickness series at fixed substrate exposure.
5. Hall data with fits; statement of which samples appear in each figure.
6. ARPES on both structures; half-order diffraction on the measured films.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: ST mobility 138,000 | not established |
| B-06: Carriers intrinsic to CaNbO3 | not established |
| C-05: Fan intercepts 0.28, 0.57 | contradicted |
| C-06: Finite Berry phase | not established |
| C-09: DFT frequencies match | not established |
| D-03: Strain-driven evolution (DFT) | established in part |
| E-01: Rotations stabilize Dirac states | not established |
| E-02: Distinct transport signatures | not established |
| E-03: Mobility, multichannel, small pockets | established in part |
| E-04: Oscillations from symmetry states | not established |
| E-06: Design knob for topology | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sharp interfaces | 1 | Supported | none | Medium |
| A-02 | Phase purity | 1 | Partially Supported | Minor | High |
| A-03 | Rotation pattern per thickness | 2 | Cannot Evaluate | Minor | Medium |
| A-04 | Both structures nonsymmorphic | 1 | Supported | none | High |
| B-01 | RRR 10^3-10^4 | 2 | Supported | none | Medium |
| B-02 | T^n, n = 2.08 | 1 | Partially Supported | Minor | Medium |
| B-03 | Nonlinear Hall effect | 1 | Cannot Evaluate | Minor | High |
| B-04 | RO density and mobility | 2 | Partially Supported | Minor | Medium |
| B-05 | ST mobility 138,000 | 3 | Unsupported | Critical | Medium |
| B-06 | Carriers intrinsic to CaNbO3 | 3 | Unsupported | Critical | Medium |
| B-07 | Mobility from Dirac states | 3 | Unsupported | Major | Medium |
| B-08 | Mobility comparison | 1 | Cannot Evaluate | Minor | High |
| C-01 | SdH over wide angles | 2 | Partially Supported | Minor | Medium |
| C-02 | 3D Fermi surfaces | 2 | Partially Supported | Minor | Medium |
| C-03 | ST mass and Dingle temperature | 2 | Unsupported | Major | High |
| C-04 | RO mass and Dingle temperature | 2 | Cannot Evaluate | Minor | Medium |
| C-05 | Fan intercepts 0.28, 0.57 | 2 | Contradicted | Critical | Medium |
| C-06 | Finite Berry phase | 3 | Unsupported | Critical | Medium |
| C-07 | SdH carrier densities | 1 | Supported | none | High |
| C-08 | Reproducible across samples | 2 | Unsupported | Minor | Medium |
| C-09 | DFT frequencies match | 2 | Unsupported | Critical | Medium |
| D-01 | Calculated Dirac crossings (ST) | 2 | Supported | none | Medium |
| D-02 | Calculated nodal lines (RO) | 2 | Partially Supported | Minor | Low |
| D-03 | Strain-driven evolution (DFT) | 2 | Partially Supported | Major | Medium |
| D-04 | Two-band Hall formula | 1 | Partially Supported | Minor | High |
| E-01 | Rotations stabilize Dirac states | 3 | Unsupported | Critical | Medium |
| E-02 | Distinct transport signatures | 3 | Unsupported | Critical | Medium |
| E-03 | Mobility, multichannel, small pockets | 3 | Partially Supported | Major | Medium |
| E-04 | Oscillations from symmetry states | 3 | Unsupported | Critical | Medium |
| E-05 | Carriers unusually light | 2 | Unsupported | Minor | Medium |
| E-06 | Design knob for topology | 3 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Herranz G, Basletic M, Bibes M, et al., High mobility in LaAlO3/SrTiO3 heterostructures: origin, dimensionality, and perspectives, Phys. Rev. Lett. 98, 216803 (2007) | full_text | confirmed |
| C-002 | Lin X, Zhu Z, Fauque B, Behnia K, Fermi surface of the most dilute superconductor, Phys. Rev. X 3, 021002 (2013) | full_text | confirmed |
| C-003 | Allen SJ, Jalan B, Lee S, et al., Conduction-band edge and Shubnikov-de Haas effect in low-electron-density SrTiO3, Phys. Rev. B 88, 045114 (2013) | full_text | removed |
| C-004 | Ok JM, Mohanta N, Zhang J, et al., Correlated oxide Dirac semimetal in the extreme quantum limit, Science Advances 7, eabf9631 (2021) | full_text | confirmed |
| C-005 | Wang CM, Lu HZ, Shen SQ, Anomalous phase shift of quantum oscillations in 3D topological semimetals, Phys. Rev. Lett. 117, 077201 (2016) | full_text | confirmed |
| C-006 | Park Y, Kang SH, Song J, et al., Strain programming of oxygen octahedral symmetry in perovskite oxide thin films, Advanced Materials Interfaces (2024) | abstract | confirmed |
| C-007 | Fujioka J, Yamada R, Kawamura M, et al., Strong-correlation induced high-mobility electrons in Dirac semimetal of perovskite oxide, Nature Communications 10, 362 (2019) | full_text | confirmed |
| C-008 | Geim AK, Grigorieva IV, Van der Waals heterostructures, Nature 499, 419 (2013) | full_text | confirmed |
| C-009 | Li CZ, Wang LX, Liu H, et al., Giant negative magnetoresistance induced by the chiral anomaly in individual Cd3As2 nanowires, Nature Communications 6, 10137 (2015) | full_text | confirmed |
| C-010 | Kim JS, Seo SSA, Chisholm MF, et al., Nonlinear Hall effect and multichannel conduction in LaTiO3/SrTiO3 superlattices, Phys. Rev. B 82, 201407 (2010) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. S1-S5 were not available (none on arXiv; publisher page returned HTTP 403). Verdicts on C-05 and several others could change with them.
- Ref. [28] was read as an abstract only. Other references not listed above were not opened; their records were not all checked.
- Sources C-001 to C-005 and C-008 to C-010 were read as arXiv versions. C-003 was listed in an earlier draft but supports no statement here and is marked removed.
- Values read from figures carry the stated digitization uncertainties. No raw data were available.
- Some statements rest on recollection and are marked as such in the claim blocks.
