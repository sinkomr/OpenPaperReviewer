# Review of "Electronic Structure and Transport Properties of the Dual-Topological Semimetal GeSb4Te4"

| | |
|---|---|
| Paper | arXiv:2612.24324v1 |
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

The paper reports crystal growth, STM, magnetotransport and first-principles calculations on GeSb4Te4. The XRD phase identification, the hexagonal atomic order seen by STM, metallic resistivity and a low-field antilocalization cusp hold up. The claimed Berry phase close to π is not established: the intercept used is a value of 1/B in T⁻¹, not a Landau index, and the fan diagram as plotted gives an index intercept near −10. Several transport figures also disagree with one another in scale or units (carrier density by a factor of about 400, in-plane magnetoresistance by about 100 times the zero-field resistivity), so the Hall, planar-Hall and fit-derived results need the raw data before they can be relied on. The mirror Chern phase is taken from earlier theory rather than calculated here.

**In plain language.** The material was made and imaged, and it behaves like a metal whose electrons keep their wave-like coherence at low temperature. The evidence offered that its electrons are "topological" does not work as presented. Some of the graphs cannot all be right at once.

## 2. What the paper establishes

- A predominantly single-phase layered crystal with (00l) orientation (A-02, in part) and hexagonal atomic order on cleaved surfaces (A-04).
- Metallic ρ(T) (B-01) and a zero-field antilocalization cusp that grows on cooling (B-04), which is a signature of phase coherence (C-05).
- Linear high-field Hall traces (D-01).
- A semimetallic band structure and a strong Z2 index (1;000) in the calculation, agreeing with published theory (F-02, F-03).
- The model Hamiltonian's time-reversal and mirror symmetry statement (F-06).

## 3. Main problems

### 3.1 Critical

#### I-1: The Berry phase does not follow from the fan diagram (C-02, C-03, C-04)

Fig. 2f plots 1/B against N. A straight-line fit to its ten points gives 1/B = 0.1314 + 0.01264 N (T⁻¹). The quoted "intercept c = 0.1308" matches the ordinate intercept, a value of 1/B. The Berry phase is obtained from the intercept on the N axis as 1/B → 0 [C-003], which here is about −10.4 (the first plotted maximum, at 7 T, has index near F/B ≈ 11, not 1). The printed formula applied to 0.1308 would give 0.74π, not the quoted 0.88π. In addition, integers were assigned to maxima of d(MR)/dB, which carry a quarter-period offset [C-003]. The phase is undetermined: from the slope alone the index intercept is uncertain by about ±0.2. The statement that the Berry phase gives independent evidence for topological states (C-04) therefore has no support.

![Fig. 2f of the paper: 1/B against Landau index](figures/fig2f.png)

*What to look at: the ordinate is 1/B, so the line's value at N = 0 (about 0.131) is in T⁻¹. From Fig. 2f of Firdosh et al., arXiv:2612.24324v1; cropped and enlarged.*

To resolve: refit with a slope fixed by a Fourier transform, indices consistent with F/B, σxx extrema and data to 9 T.

### 3.2 Major

#### I-2: Transport figures conflict in scale and units (D-05, D-02, E-01, E-02)

- Fig. 3c gives n = 5×10²⁰ cm⁻³, which requires |ρxy(9 T)| ≈ 0.011 mΩ·cm. Fig. 3a shows 4.6 mΩ·cm (n ≈ 1.2×10¹⁸ cm⁻³). The shallower 300 K trace also implies a higher n at 300 K, while Fig. 3c shows a lower one.
- The low-field Hall feature reaches 28 mΩ·cm at 0.2 T, about 23 times ρxx(2 K) = 1.23 mΩ·cm, and is not visible on that scale in Fig. 3a.
- ρxx in Fig. 4a is zero at 0° and 180° and 145 mΩ·cm at 90°, 118 times ρ(0); Fig. 4c shows it running from about 10 to 155 mΩ·cm.
- AMR and PHE amplitudes differ by about 34 times; one rotating resistivity tensor requires 2 [C-004].

The existence of a low-field Hall nonlinearity and of twofold angular signals survives; their sizes do not. Resolution: raw resistances, sample geometry, processing steps and regenerated figures.

#### I-3: The weak-antilocalization fit and what is derived from it (B-06, B-07, B-08, B-09, B-10)

The fit leaves the 2 K data, and less clearly the 5 K data, between about 0.1 and 1 T. The HLN formula is for a two-dimensional sheet conductance [C-005], applied here to a millimetre-scale metallic crystal with no thickness stated, so α ≈ 1 does not count channels. Lφ ≈ 180 nm is an order-of-magnitude value under an untested 2D assumption. Refitting the plotted Lφ(T) gives exponents 0.69 ± 0.07 (2–100 K) or 0.60 ± 0.11 (2–20 K); 0.62 is compatible with these as an average slope, but the points follow no single power law, and the exponent does not single out electron–electron dephasing; the text also gives two different 3D exponents.

#### I-4: Quantum oscillations are shown only in processed, truncated form (C-01)

Only d(MR)/dB over 4–7 T is shown, without background or smoothing description or Fourier transform, although data reach 9 T. With the Fig. 3c density and Fig. 2a resistivity the average mobility is about 10 cm²/Vs (μB ≈ 0.007 at 7 T), so any oscillations would need a separate high-mobility pocket; a 79 T frequency corresponds to about 4×10¹⁸ cm⁻³ if 3D and isotropic. This mobility estimate falls if the density in Fig. 3c is the wrong one (I-2).

#### I-5: Topological readings of generic transport effects (B-11, E-05, G-02)

Antilocalization occurs in spin-orbit-coupled metals including GeSb2Te4 films [C-006]; twofold in-plane signals and power-law growth arise also from orbital magnetoresistance and tilt [C-004]; an offset of the angle zero is not a probe of a mirror Chern number. No control separates these.

#### I-6: Hall interpretation: two-band exclusion and topological Hall signal (D-03, D-04)

No two-band fit is shown, and no magnetisation or texture measurement supports a skyrmion-like topological Hall effect.

#### I-7: Mirror Chern number not calculated (F-04)

Sec. 3 computes Z2 indices and surface spectra only. The dual-topology statement rests on Bosnar et al. [C-001] for the mirror part (abstract read).

#### I-8: Surface termination not identified (A-05)

Sb-bilayer and Te terminations are both hexagonal with the same in-plane period, and no spectroscopy or simulation distinguishes them.

#### I-9: Intrinsic origin and bilayer tuning (G-03, G-05)

XRD and STM cannot certify transport data as intrinsic, and no comparison compound is measured to show tuning by the Sb bilayer.

## 4. Minor and cosmetic points

- A-01: EDX result not reported. A-02: no refined parameters. A-03: a 1.34 nm step is shorter than the 1.75 nm repeat, so the two terraces likely differ. A-06: priority not checkable.
- B-02: fit mechanisms not unique. B-03, B-12: evidence in unsupplied Figs. S3. B-05: Kohler axis scale.
- G-01: the high-field MR in Fig. 2c is near quadratic (log–log slope about 1.8), not linear as Sec. 2.3 says.
- E-03: exponent 1.73 needs an unstated offset. E-04: plotted points do not follow T^−1.35; panel label says T^1.35.
- F-01: DFT uses a = 4.334 Å, not the cited 4.2466 Å. F-05: crossings hard to verify. F-07: λ called a field strength. F-08: model not compared with data.
- G-04: "rich" transport holds mainly for antilocalization.
- Bulk conductivity here (440–810 S/cm) is far above the 33 S/cm of ref. [18] [C-002], not discussed.
- Reference list: [70]/[74], [16]/[79], [34]/[37], [65]/[87] are duplicates.

## 6. References

[16] supports semimetal and dual topology (abstract only). [18] supports the structure but not the cell used in the DFT. [65] supports the angular forms but in gated, bulk-insulating thin films with controls not repeated here. [45] supports fan-diagram analysis, not the way it was read. [48] links Berry phase to band topology, not to surface states. [28] and the exponent values of [39] could not be checked.

## 7. Methods

Sound: powder and single-crystal XRD identification, atomic-resolution STM, stated DFT convergence. Gaps: units and cross-figure consistency; HLN normalisation; fan-diagram procedure; Hall and angular processing and controls; mirror Chern calculation; uncertainties, sample count and data statement.

## 8. What would settle the open questions

1. Raw resistance data, sample dimensions, contact geometry and processing for Figs. 2–4 (smallest set, with item 2, for the Critical and main Major findings).
2. FFT-constrained Landau-fan refit with σxx and data to 9 T.
3. Antisymmetrised Hall data on a second contact set; remounted AMR/PHE with stated current direction.
4. Thickness series or field-angle dependence of the cusp; fit residuals.
5. Mirror Chern number; dI/dV or simulated STM for termination.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: reveals an atomically ordered ... surface with a well-defined hexagonal atomic arrangement | established |
| A-05: atomically ordered Te-terminated surface | established in part |
| B-04: Our magnetotransport measurements reveal weak antilocalization | established |
| B-06: The modified HLN model reproduces the experimental magnetoconductivity well over the entir… | established in part |
| B-08: weak antilocalization ... with a phase-coherence length of ∼ 180 nm at 2 K | established in part |
| B-09: Its temperature dependence follows Lϕ ∝ T −0.62 | established in part |
| B-10: consistent with dephasing dominated by electron–electron interactions | established in part |
| C-01: it is clearly resolved in the first derivative, d(MR)/dB, revealing the presence of Shubni… | established in part |
| C-03: The Shubnikov–de Haas oscillations with a Berry phase close to π | not established |
| C-05: The Shubnikov–de Haas oscillations ... and long phase-coherence length reveal signatures o… | established |
| D-02: An unconventional low-field Hall response also emerges below approximately 20 K. | established in part |
| E-01: Angular-dependent measurements demonstrate twofold-symmetric anisotropic magnetoresistance… | established in part |
| F-03: With SOC, they become (1; 000) | established |
| F-04: First-principles calculations reveal a non-trivial strong Z2 invariant and a nonzero mirro… | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | EDX is named but no result is reported. | 1 | Cannot Evaluate | Minor | High |
| A-02 | Phase identification is supported; 'high quality' is not quantified. | 1 | Partially Supported | Minor | Medium |
| A-03 | The step fits a septuple layer, so one terrace is probably not septuple-layer terminated. | 2 | Partially Supported | Minor | Medium |
| A-04 | Fig. 1f shows a hexagonal atomic lattice. | 1 | Supported | none | High |
| A-05 | Topography alone cannot separate Te from Sb-bilayer termination. | 2 | Partially Supported | Major | Medium |
| A-06 | Priority cannot be established by this review. | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Fig. 2a shows metallic behaviour. | 1 | Supported | none | High |
| B-02 | The functional forms fit; the mechanism attribution is not unique. | 1 | Partially Supported | Minor | Medium |
| B-03 | The evidence is in an unsupplied figure. | 1 | Cannot Evaluate | Minor | Medium |
| B-04 | The cusp has the sign and temperature trend of weak antilocalization. | 1 | Supported | none | Medium |
| B-05 | Scaling fails only at low field, and the axis scale conflicts with Fig. 2a. | 1 | Partially Supported | Minor | Medium |
| B-06 | The fits visibly miss the 2 K data, and less clearly 5 K, below 1 T. | 2 | Partially Supported | Major | Medium |
| B-07 | α has no meaning without the thickness used, which is not given. | 2 | Unsupported | Major | High |
| B-08 | An order-of-magnitude length that depends on an untested 2D model and a poor 2 K fit. | 2 | Partially Supported | Major | Medium |
| B-09 | 0.62 is compatible as an average slope, but the points follow no single power law. | 2 | Partially Supported | Major | Medium |
| B-10 | Compatible at best; the exponent alone does not identify the mechanism. | 2 | Partially Supported | Major | Medium |
| B-11 | Antilocalization does not show topological protection. | 3 | Unsupported | Major | High |
| B-12 | The feature is in a figure that was not supplied. | 2 | Cannot Evaluate | Minor | Medium |
| C-01 | Candidate oscillations, shown only after differentiation and over a cut range. | 2 | Partially Supported | Major | Medium |
| C-02 | The intercept used is a 1/B value in T⁻¹, not a Landau index. | 2 | Contradicted | Major | High |
| C-03 | The data as plotted do not yield a phase near π. | 2 | Unsupported | Critical | High |
| C-04 | The phase it rests on is wrong and no surface origin is shown. | 3 | Unsupported | Major | High |
| C-05 | The low-field cusp is a signature of phase coherence. | 1 | Supported | none | Medium |
| D-01 | The traces are linear at high field. | 1 | Supported | none | High |
| D-02 | A feature is plotted, but its size conflicts with Figs. 2a and 3a and processing is unstated. | 2 | Partially Supported | Major | Medium |
| D-03 | The exclusion of two-band transport is asserted, not shown. | 2 | Unsupported | Major | High |
| D-04 | No magnetic order or spin texture is measured. | 3 | Unsupported | Major | High |
| D-05 | Fig. 3a and Fig. 3c disagree in scale and temperature trend. | 1 | Contradicted | Major | High |
| E-01 | Twofold periodicity is shown, but the AMR values are unphysical. | 1 | Partially Supported | Major | Medium |
| E-02 | The AMR/PHE amplitude ratio is about 34 instead of 2. | 2 | Contradicted | Major | High |
| E-03 | Monotonic growth holds; exponent needs an unstated offset and units are wrong. | 1 | Partially Supported | Minor | High |
| E-04 | The plotted points do not follow T to the −1.35. | 1 | Contradicted | Minor | High |
| E-05 | Power-law growth does not identify Berry curvature. | 3 | Unsupported | Major | High |
| F-01 | The cell used differs from the cited experimental one. | 1 | Contradicted | Minor | High |
| F-02 | Consistent with the figure and prior work. | 1 | Supported | none | Medium |
| F-03 | Matches the published strong Z2 result. | 1 | Supported | none | Medium |
| F-04 | No mirror Chern number is calculated in the paper. | 2 | Partially Supported | Major | High |
| F-05 | Marked in the figure but hard to verify. | 2 | Partially Supported | Minor | Low |
| F-06 | The symmetry statement is correct. | 1 | Supported | none | High |
| F-07 | λ is the warping strength, not a field. | 1 | Contradicted | Cosmetic | High |
| F-08 | Qualitative only; nothing is computed or compared. | 2 | Unsupported | Minor | High |
| G-01 | High-field MR in Fig. 2c is near quadratic (slope about 1.8), not linear. | 2 | Contradicted | Minor | High |
| G-02 | An offset of the angle zero is not evidence of mirror Chern physics. | 3 | Unsupported | Major | High |
| G-03 | Structure images cannot certify transport data. | 2 | Unsupported | Major | High |
| G-04 | Holds for antilocalization; the rest is uncertain. | 1 | Partially Supported | Minor | Medium |
| G-05 | A tuning effect needs a comparison, and none is made. | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bosnar et al. 2025 | abstract | confirmed |
| C-002 | Schneider and Oeckler 2009 | abstract | confirmed |
| C-003 | Ando 2013 (arXiv:1304.5693) | full_text | confirmed |
| C-004 | Taskin et al. 2017 (arXiv:1703.03406) | full_text | confirmed |
| C-005 | Shi et al. 2023 (arXiv:2210.12973) | full_text | confirmed |
| C-006 | Breznay et al. 2012 (arXiv:1208.1104) | full_text | confirmed |
| C-007 | Altshuler et al. 1982 | abstract | confirmed |
| C-008 | Mikitik and Sharlai 1999 | abstract | confirmed |
| C-009 | Taskin and Ando 2011 (arXiv:1103.3096) | full_text | confirmed |
| C-010 | Hikami et al. 1980 | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Figs. S2 and S3 were not supplied (B-03, B-12; atomic spacing in A-04).
- Figure values were read from rendered crops; no raw data.
- Bosnar et al. and Schneider and Oeckler were read only as abstracts; the original HLN paper was not read; publisher and repository hosts were blocked by the network policy.
- Arxiv copies of C-004, C-005, C-006 and C-009 were read, not the published versions.
- Background references without identifiers were not record-checked.
