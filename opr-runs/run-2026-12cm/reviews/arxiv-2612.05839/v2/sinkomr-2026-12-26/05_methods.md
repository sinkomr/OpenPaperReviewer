# Phase 5: Methods

## Topic 1: Samples and design

**What the paper does.** Matched 20-period [Cr 1.3/C 1.1 nm] stacks at 0, 5, 10, 15% N2; a thickness comparison of four stacks; three 200-period mirrors (p. 12-19).

**What standard practice requires.** A comparison where the effect should be absent, and replication of the decisive comparisons.

**Assessment.** The XPS pressure series with matched thicknesses and a 0% control is a sound design. Gaps: one sample per condition; no chemistry on passivated samples; N2 fraction of the mirrors not stated; thickness comparison mixes n = 20 and 200.

**Claims affected.** C-06, D-04, E-04, E-05.

**What would close it.** XPS of the mirrors or of matched 20-period passivated stacks; replicates.

## Topic 2: XPS acquisition and assignments

**What the paper does.** Monochromated Al Kα, two instruments, U2 Tougaard background, reference films made in-house (p. 5-11).

**What standard practice requires.** Assignment limited to what binding energy resolves; [27] stresses this for N 1s [C-004].

**Assessment.** Sound: making Cr-C and Cr-N reference films by the same method is good practice, and the Cr2O3 comparison (Fig. 3a) is clear. Gaps: two-phase carbide and Cr2N/CrN assignments exceed the resolution; no atomic ratios; no line-shape or width parameters; area-normalized spectra remove amounts; which instrument measured which sample is not stated.

**Claims affected.** A-02, A-04, B-03, B-05, E-01.

**What would close it.** Fit-parameter table and O/C, N/C, N/Cr ratios.

## Topic 3: Attenuation correction and Table 3

**What the paper does.** Divides component shares by a layer transmission factor F, Eqs. (1)-(2) (p. 16-17).

**What standard practice requires.** Stated mean free paths (TPP-2M has a root-mean-square deviation from optical-data values of about 11% on a test set of ten materials [C-007]) and correction of absolute intensities of each species.

**Assessment.** Gap. The equations as printed give F >> 1. A share of one spectrum divided by one layer's factor is not a concentration. Table 3's stack-1 C1 value is not borne out by Figs. 4a and 5b, including the C1 fit drawn for stack 1 in Fig. 5b (about 8-9% of the area, against 19.8% implied).

**Method of the check.** The curves in Figs. 5b and 4a were digitized from the embedded raster images by colour, axes set from tick positions (about 26 and 24 px/eV), a linear baseline taken between the ends, and five Gaussians fitted with centres held within ±0.2 eV of 282.9, 284.2, 285.0, 286.4, 287.8 eV. The paper's line shapes are unknown, so C1 shares carry about ±0.03 for Fig. 5b.

**Claims affected.** C-02, C-03, C-04, C-05, C-06, E-01.

**What would close it.** Correct equations, λ values, component areas; N1/Cr 2p and C1/Cr 2p ratios.

## Topic 4: Reflectometry model

**What the paper does.** Joint Parratt/Névot-Croce fits in refnx at 0.154 and 4.47 nm (p. 5, 17-19). Measuring at the operating wavelength as well as at Cu Kα is sound and gives direct performance numbers.

**What standard practice requires.** A reproducible model with bounds, resolution, scaling and uncertainties; the refnx paper [22] describes bounds, priors and co-refinement [C-008].

**Assessment.** Gap. Recomputation from Table 4 (described under Group D; the optical constants are those of periodictable 2.1.0 [C-003], not stated by the paper): 4.47 nm peak / area are 0.147/0.144, 0.214/0.240, 0.233/0.226 for Cr/C, Cr/C:N, Cr/Cpass, against 0.128/0.112, 0.127/0.147, 0.183/0.144 plotted. At Cu Kα the model second-to-first peak ratio is 5.7e-4, 1.25e-3, 2.3e-3, against roughly 5e-4, 8e-4, 1.3e-3 read from Fig. 6 (log axis, factor of about 1.5 uncertainty). σ for Cr/C:N is degenerate with Γ, and the 1.01 nm width and the nitrogen placement have almost no optical effect. These statements use composition-based constants; an a-CNx δ about 2.5 times larger would reproduce the plotted Cr/C:N peak with Table 4's σ, so unreported fitted constants are a possible explanation of the mismatch.

**Claims affected.** D-01, D-02, D-06, E-02, E-04, E-05.

**What would close it.** Publish data and script; MCMC posteriors; fix layer compositions from measurement; a model without the nitrogen sublayer for comparison.

## Topic 5: Statistics and uncertainty

**What the paper does.** No uncertainty on any binding energy share, thickness, width, density or reflectance.

**What standard practice requires.** Uncertainties on headline quantities, and replication where a comparison of single samples carries a conclusion.

**Assessment.** Gap. It matters for σ (D-02) and for the Table 3 ratios; less for the large oxide and reflectance differences.

**Claims affected.** D-02, D-04, D-05.

**What would close it.** Fit uncertainties and at least one repeat of each mirror.

## Topic 6: Consistency and availability

**What the paper does.** No data or code statement. The arXiv listing abstract differs from the PDF abstract and says nitriding "prevents the degradation of interface sharpness".

**Assessment.** Gap. Reference [39] year differs from the registry record; Fig. 6 caption lists "(b, e, f)" for (b, d, f).

**Claims affected.** None further.

**What would close it.** Update the listing abstract; deposit spectra and reflectivity curves.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6; A-05 |
| P-2 | Analysis repeatable | departs | Topics 3, 4 |
| P-3 | Uncertainties stated | departs | Topic 5 |
| P-4 | Uncertainty propagation | departs | Topic 3 |
| P-5 | Calibration described | not enough detail to tell | Topic 2 |
| P-6 | Control present | departs for passivation | B-01, E-04 |
| P-7 | Alternatives tested | departs | C-03, C-04, E-05 |
| P-8 | Processing described | departs | Topics 3, 4 |
| P-9 | Robust to fit choices | departs | C-05, D-02 |
| P-10 | Evidence per conclusion | departs | E-01 to E-05 |
| P-11 | Values beyond limits | complies | D-05 |
| P-12 | Same samples and values | departs | Topic 6; D-03 |
| P-13 | Numbers recomputable | departs | C-02, D-01 |
| P-14 | Figures match text | departs | C-05 |
| P-15 | Sample numbers | departs | Topic 1 |
| P-16 | Effect sizes with uncertainty | departs | D-04 |
| P-17 | Assignments within resolution | departs in part | A-02, A-04 |
| P-18 | Attenuation correction defined | departs | C-02 |
| P-19 | XRR fit reported | departs | D-01 |
| P-20 | Non-uniqueness examined | departs | D-02, D-06 |

## Effect on verdicts

No verdict changed.
