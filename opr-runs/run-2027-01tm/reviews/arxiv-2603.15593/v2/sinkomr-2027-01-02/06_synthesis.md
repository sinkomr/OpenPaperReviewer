# Review of "Flat-Band Generation in InAs/GaSb Quantum Wells through Vertically Engineered Heterostructures"

| | |
|---|---|
| Paper | arXiv:2603.15593v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper designs a 6,9,9,8-nm InAs/GaSb quad layer with eight-band k·p, grows it, and reports quantum Hall transport and far-infrared cyclotron resonance. The measurements are real and useful: two experiments give conduction masses of about 0.05 mₑ, and the calculation shows flat band edges near Γ. The measurements do not show the flattening, though. The carriers sit outside the calculated flat region, their mass is in the range reported for InAs-based wells at higher density, and no like-for-like control is compared. The comparison with theory uses a curvature mass instead of the cyclotron mass.

**In plain language.** The authors stacked four very thin semiconductor layers to make electrons behave as if they were heavy. Their computer model says this should happen for electrons of very low energy. The electrons they measured had higher energy, and their mass alone does not show that the layering flattened anything. So the "flat band" remains a prediction.

## 2. What the paper establishes

- A quad-layer InAs/GaSb structure grown by MBE shows SdH oscillations and quantum Hall plateaus at a density near 1.9 × 10¹¹ cm⁻² (A-03, C-02).
- The eight-band calculation gives a lowest conduction band flat within about 0.5 meV out to about 0.05 nm⁻¹ for this structure (B-03), consistent with known hybridization behaviour (A-01, B-01).
- The conduction mass is about 0.05 mₑ from SdH (D-04, D-01) and 0.055 mₑ from cyclotron resonance (E-01), about twice bulk band-edge InAs (B-06).
- With disclosed adjusted parameters (C-06), the model reproduces the main Hall plateau and filling-factor sequence (C-04).
- Good practice shown: raw temperature sweeps are plotted, the amplitude construction is illustrated, and model parameters are listed.
- Background claims A-04 and A-06 stand as stated.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The measurements do not show the flattening (B-07, F-02)

The evidence offered that the band is flatter is a mass about twice that of bulk InAs. The comparison with bulk shows that the band at E_F is less dispersive than bulk InAs, not that the design caused it. Confinement and non-parabolicity also raise InAs masses: a near-surface InAs well gives 0.04 mₑ (C-004) and InAs/GaSb bilayers 0.04 to 0.055 mₑ (C-003). Both were measured at higher density, so they are not like-for-like controls; no such control exists in the paper. In Fig. 2A the Fermi level is about 4.4 meV above the band edge, at k ≈ 0.10 nm⁻¹, while the flat part ends near 0.05 nm⁻¹. Filling only the flat part would take roughly 3 to 4 × 10¹⁰ cm⁻² (calculation from the digitized figure). Transport and infrared data are consistent with the model near E_F; the flat edge is a prediction. **Resolves it:** mass or density of states against gate voltage down to the band edge, compared with a bilayer or non-inverted control.

#### I-2: "Flatter than any bilayer" has no comparison (B-02)

No bilayer is calculated or measured. Measured masses overlap bilayer values reported at higher density (C-003, C-005); this does not disprove the statement, since mass at E_F is not the width of the flat region. **Resolves it:** one flatness measure computed for a grid of bilayers and quad layers.

#### I-3: The theory mass is not the measured quantity (B-05, E-04)

Eq. 2 gives the curvature mass ħ²/(d²E/dk²). SdH and cyclotron resonance measure ħ²k_F/(dE/dk). The distinction is standard kinetic theory (no source opened). From the digitized Fig. 2A (calculation, fit orders 6 to 10, E_F 0.1327 to 0.1330 eV), the dominant subband has a cyclotron mass of 0.060 to 0.064 mₑ against the quoted 0.049; its curvature mass is strongly fit-dependent (0.037 to 0.049). The agreement with 0.053 to 0.055 mₑ is then within about 15%, not "excellent". The two experiments still agree with each other. **Resolves it:** cyclotron masses from the numerical bands or Landau levels.

#### I-4: The model's agreement is narrower than stated (F-03)

Hall plateaus and the cyclotron slope agree. Calculated R_xx peaks near 1.1 to 1.25 T are 1.7 to 2.4 times the measured ones, the calculated absorption sits 2 to 9 cm⁻¹ low, and density, offset and broadenings were set for the transport comparison. None of these comparisons tests the flat edge. **Resolves it:** a parameter scan showing which data would reject a non-flat band.

#### I-5: Reproducibility and scalability are not tested (F-01)

One structure, no repeated growth or structural characterization. Twist-free MBE design stands; reproducible high-quality flat bands remain a prospect. **Resolves it:** repeated growths and a thickness-tolerance calculation.

## 4. Minor and cosmetic points

- D-05: the Fourier cross-check is not established. Fig. S5 marks a peak at 1.32 T that drifts to 1.04 T on warming; my transform of the digitized lowest-temperature Fig. S3 trace peaks near 2.5 and 5.2 T, about 1.9 times the two plotted positions. An axis compressed by about 2 would reconcile the positions and leave the 0.056 mₑ of Fig. S6 unchanged, but not explain the drift. Table 1 does not depend on this. The authors could settle it with the FFT code, window and field range.

![Fourier transform of the digitized Fig. S3 trace against the frequencies marked in Fig. S5](figures/fft_check.png)

*What to look at: the red dashed lines (the paper's Fig. S5 peaks) against the black curve. Redrawn by this review from data digitized from Fig. S3 of Enderson et al., arXiv:2603.15593v2; field window 0.55 to 2.3 T, quadratic background removed, Hann window. Blue lines are computed from the stated density.*

- A-02: no optimization is shown for the choice of thicknesses.
- A-05: the cited flat-band work leaves the pairing mechanism open.
- B-04: the two-band Hall fit is not shown.
- C-01 (cosmetic): plateaus start near 1 T, not 0.5 T.
- C-03: mobility given as 7.1 × 10⁴ and as about 10⁵ cm²/Vs; W/L not stated.
- C-05: ν = 11 "at 0.62 T" conflicts with Table 1's ν = 12 there; low-field labels are uncertain by about one.
- C-07: γ_ext is an extended-state width, not a transport rate.
- D-02: T_D cannot be fixed by a temperature sweep at one field unless the prefactor is given.
- D-03: the level-crossing explanation of 0.243 mₑ is not calculated.
- D-04 (Supported, note): ν ≥ 5 gives 0.049; quote about 0.05 ± 0.005.
- E-02, E-03: splitting origin not identified; calculated ridge offset at low field.
- E-05: the Fig. 6A background of about 1.25 is incompatible with a ratio to the field average.
- F-04: the summary says the measured density was used; the transport model uses 1.8 × 10¹¹ cm⁻².
- F-05: the outlook has no estimate of interaction strength.
- Also: Fig. 5 inset labelled 1.6 K against 0.75 K in the caption; temperature range 0.75–10.75 K against 0.61–10.62 K; Fig. S4 appears to plot backgrounds, not subtracted data; second density on p. 5 misprinted as n_CB1.

## 6. References

[34] (read as preprint) supports the method and the width-inversion relation in double wells, not a quad-layer advantage. [40] supports the transport model. [2] and [3] support only part of the intro sentence on superconductivity. [39], the paper's source for 0.023 mₑ, was not opened; [34] independently determines 0.024 mₑ. The abstract of [15] supports the fabrication difficulty (C-008). Relevant uncited benchmarks: C-003, C-004, C-005.

## 7. Methods

Transport amplitude analysis and the cyclotron resonance measurement are basically sound. Gaps: uncertainties, the Fourier processing, the normalization description, the choice of theory mass, absence of self-consistent electrostatics and of any control structure.

## 8. What would settle the open questions

1. Gate-tuned mass or capacitance to about 3 × 10¹⁰ cm⁻² with a bilayer or non-inverted control (smallest set for I-1, together with item 2).
2. Calculated cyclotron masses and a flatness measure for bilayers and quad layers.
3. FFT details and an index plot of all SdH minima.
4. Parameter-sensitivity study of the model.
5. Repeated growths with XRD or TEM.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: calculated flat band edges near Γ | established |
| D-04: SdH mass 0.053 mₑ | established |
| E-01: cyclotron mass 0.055 mₑ | established |
| E-04: excellent agreement with theory and SdH | established in part |
| F-01: reproducible, scalable flat-band materials | established in part |
| F-02: measurements and k·p illustrate flattening | established in part |
| F-03: k·p accurately reproduces experiment | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Band topology tunable by well thickness | 1 | Supported | none | High |
| A-02 | Structure chosen to maximize the flat region | 2 | Unsupported | Minor | High |
| A-03 | High-quality near-surface quad layer | 1 | Supported | none | High |
| A-04 | Calculation parameters validated previously | 1 | Supported | none | Medium |
| A-05 | Flat bands and Coulombic superconductivity | 1 | Partially Supported | Minor | Medium |
| A-06 | Twisted moiré fabrication has reproducibility limits | 1 | Supported | none | Medium |
| B-01 | Hybridization can flatten inverted bands | 1 | Supported | none | Medium |
| B-02 | Flatter than any bilayer | 2 | Unsupported | Major | High |
| B-03 | Calculated flat band edge near Γ | 2 | Supported | none | Medium |
| B-04 | Two-band Hall fit | 1 | Cannot Evaluate | Minor | Medium |
| B-05 | Calculated masses of the two subbands | 2 | Partially Supported | Major | Medium |
| B-06 | Calculated mass exceeds bulk InAs | 1 | Supported | none | High |
| B-07 | Higher mass taken to indicate a flatter band at E_F | 2 | Partially Supported | Major | Medium |
| C-01 | SdH and quantum Hall from about 0.5 T | 1 | Partially Supported | Cosmetic | High |
| C-02 | Density from SdH and Hall agree | 1 | Supported | none | High |
| C-03 | Hall mobility 7.1 x 10^4 cm^2/Vs | 1 | Partially Supported | Minor | Medium |
| C-04 | Model reproduces Landau level occupancy | 2 | Supported | none | High |
| C-05 | Missing ν = 6 and ν = 11 from level crossings | 2 | Partially Supported | Minor | Medium |
| C-06 | Agreement obtained with model parameters | 1 | Supported | none | High |
| C-07 | Transport lifetime consistency check | 1 | Partially Supported | Minor | Medium |
| D-01 | Amplitude temperature dependence and LK fit at ν = 5 | 1 | Supported | none | High |
| D-02 | Dingle temperature | 1 | Unsupported | Minor | High |
| D-03 | Heavy value at ν = 3 from a level crossing | 1 | Unsupported | Minor | Medium |
| D-04 | Average SdH mass 0.053 m0 | 2 | Supported | none | Medium |
| D-05 | Fourier analysis agrees | 2 | Unsupported | Minor | Medium |
| E-01 | Cyclotron mass 0.055 m0 | 2 | Supported | none | High |
| E-02 | Origin of the high-field splitting | 1 | Unsupported | Minor | Medium |
| E-03 | Calculated absorption matches onset and slope | 2 | Partially Supported | Minor | Medium |
| E-04 | Excellent agreement of FIRMS, theory and SdH | 2 | Partially Supported | Major | Medium |
| E-05 | FIRMS normalization | 1 | Contradicted | Minor | Medium |
| F-01 | Reproducible and scalable flat-band materials | 2 | Partially Supported | Major | High |
| F-02 | Experiments and calculation illustrate flattening | 2 | Partially Supported | Major | High |
| F-03 | Model accurately reproduces experiment | 2 | Partially Supported | Major | High |
| F-04 | Measured density used | 1 | Contradicted | Minor | High |
| F-05 | Platform for flat-band physics and applications | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jiang et al., PRB 95, 045116 (arXiv:1610.05784) | full_text | confirmed |
| C-002 | Knobel et al., PRB 65, 235327 (arXiv:cond-mat/0103376) | full_text | confirmed |
| C-003 | Xiao et al., arXiv:1812.05238 | full_text | confirmed |
| C-004 | Yuan et al., arXiv:1911.02738 | full_text | confirmed |
| C-005 | Qu et al., arXiv:1502.05714 | full_text | confirmed |
| C-006 | Kopnin et al., PRB 83, 220503 (arXiv:1103.2033) | full_text | confirmed |
| C-007 | Norman, Science 332, 196 (arXiv:1106.1213) | full_text | confirmed |
| C-008 | Lau et al., Nature 602, 41 (2022) | abstract | confirmed |
| C-009 | Pan et al., arXiv:2506.06627 | abstract | confirmed |

## Appendix C: Limits of this review

- C-001 to C-007 and C-009 were read as arXiv versions; published versions were not opened. C-008 was read as the publisher's abstract only. Only the passages relevant to each use were read closely.
- Refs [4], [5], [14], [16]–[23], [33], [38], [39], [41] and other background were not opened.
- Numbers read from figures were digitized from the embedded images (stated reading ranges); no raw data or code was available.
- The k·p calculation was not rerun.
- Supplementary material was included in the PDF.
