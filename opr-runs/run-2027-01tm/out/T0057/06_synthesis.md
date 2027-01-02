# Review of "High-resolution angle-resolved photoemission spectroscopy with tunable magnetic field"

| | |
|---|---|
| Paper | arXiv:2609.08498v1 (a published version, doi:10.1063/5.0343229, exists and was not reviewed) |
| Notices on the paper | none found on the arXiv page or the Crossref record of the published version |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper does laser ARPES on Bi2Se3 inside a small coil (up to 8.6 mT measured), simulates the photoelectron trajectories and undoes the rotation and contraction of the spectra in post-processing. The core demonstration holds: rotation and contraction follow the Fig. 5 simulations and the corrected Fermi surface comes back to within about 1° (about 10% of kF). The wording goes further than the data in three places. Momentum resolution is not maintained over the whole range: line widths grow by about 1.8 times at the largest fields and nothing is resolved near the focal point. The statement that broadening agrees with simulation fails for the 20 V data at −4.3 and −5.4 mT. Circular dichroism shows no field effect and none was resolvable. The main reason for narrowing the claims is that the paper's own numbers limit them.

**In plain language.** A magnet next to the sample bends the electrons that the experiment is trying to image. The authors show that much of this bending can be calculated and reversed. The picture still gets blurrier as the field rises, and at some field values it is lost altogether. The dichroism measurements do not yet show anything about how the field acts on electron spin.

## 2. What the paper establishes

- A coil with a characterised dipole field for ARPES (A-01, A-04, A-05). An independent calculation from Table I reproduces the measured profile for a sample 3.0 mm above the coil centre.
- The coil field acts as an electron lens with recurring focal points, and at zero bias the contraction and rotation collapse onto one variable (B-01, B-02, B-03, B-05). The independent calculation reproduces the collapse.
- Rotation and contraction of the measured Fermi surface follow the Fig. 5 simulations, before and beyond the first focal point, and a larger bias reduces them (C-01 to C-04).
- Post-processing returns the Fermi-surface contour and the cone dispersion at fields away from the focal point, with raw and corrected data shown side by side (D-01 in its narrower form).
- The apparent gap at 6.7 mT is a broadening artifact (D-10). The convolution control is a good test, and the size argument is stronger still: the Zeeman gap at 6.7 mT is about 7 µeV (g ≈ 18, [C-004]).
- For this geometry a small spot, 2D mapping and computed trajectories are needed, and the scaling gives design guidance (F-01, F-02, B-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "High resolution" holds only over part of the field range (D-06, D-07)

Added broadening is 0.29° at 3.6 mT and 1.17 ± 0.35° at 6.7 mT on an intrinsic 0.8° (80 V), and 1.60 ± 0.48° at −8.6 mT on 1.1° (20 V). Total widths at the largest fields are 1.42° and 1.94°, about 0.016 and 0.022 Å−1 against 0.009 and 0.013 at zero field (E = 1.7 eV, θ = 11°). The introduction says high resolution is kept over the whole accessible field range, but Sec. IV says that near the focal point (about 7 mT at 20 V, inside the 10 mT range) no angular distribution can be resolved, and Sec. VI says high-resolution measurements are prevented there. What stands: the added width is small up to about 4 mT and moderate elsewhere away from focal points, and far below the 4.4° at 3.2 mT of an earlier coil setup with a different source [C-001]. The paper bounds the broadening (Sec. IV) and names the focal regions (Sec. VI), and the field range may be meant to exclude them, but the Abstract and Sec. I state no limit and the width at −8.6 mT is still 1.8 times the zero-field one. A table of width against field and bias would settle the wording.

#### I-2: "High accuracy" has no error budget and excludes line shapes (D-01)

The one number given is the Fermi angle, off by up to −1.1° in about 11°. No uncertainty is attached, the zero-field scale factor is not reported, and broadening is not removed, so the Dirac region at 6.7 mT differs from zero field (Fig. 6). The narrower statement that stands is recovery of the contour and dispersion to about 10% at the fields shown away from the focus. Sec. IV notes that the residual is comparable to the intrinsic width, which gives its size but no uncertainty. Quantitative peak and width comparisons with uncertainties, plus the correction parameters, would settle more.

#### I-3: Circular dichroism gives no information on field-spin coupling here (E-03)

Fig. 7 shows a pattern that does not change with field, which is what the size of the effect predicts: gµB B is about 10 µeV at 10 mT [C-004], and Sec. V itself says changes at the Dirac point cannot be resolved. CD at one photon energy also carries final-state contributions [C-003]. The Abstract nevertheless says "We show how". What stands is that CD maps can be measured and angle-corrected in field. A system with a resolvable field-induced change would be needed to show the proposed use.

## 4. Minor and cosmetic points

- D-08: the 80 V points and the −8.6 mT point match the simulated broadening, but at 20 V the curve is about 0.82° at 4.3 mT and 2.15° at 5.4 mT while the points are 0 (+0.15) and 0.42 ± 0.13°. The sentence on agreement needs correcting. It is Minor because the points fall below the curve and under the 2Δθ0 bound (Sec. IV), so no conclusion about small broadening depends on the match. The curve may use a different width measure; an independent estimate for a ±10 µm spot gives 0.2 to 0.5° and 0.5 to 1.5° at these two fields (sample 2.0 to 3.0 mm above the coil centre, two angle definitions).

![Fig. 5(h): measured field broadening and simulated curve at 20 V](figures/fig5h.png)

*Compare the points at 4.3 and 5.4 mT with the grey curve. From Fig. 5(h) of Obando-Guevara et al., arXiv:2609.08498v1; cropped and downscaled.*

- B-04: Fig. 2(e) has first focal fields of 6.3 and 8.6 mT (20, 80 V); Fig. 5(g,a) curves have 6.6 and 10.1 mT. The sample height, energy reference and angle definition are not stated. An independent calculation reproduces the Fig. 2(e) values with the sample 2.0 mm above the coil centre, but Fig. 1 implies about 3.0 mm.
- Topic 2: with 6 eV photons and a 5.5 eV work function the electron leaves the surface with about 0.5 eV, not 1.7 eV. Say how the work-function difference enters the model.
- D-11: a smaller spot cannot reveal a gap of about 10 µeV with 1 meV resolution; only far larger fields (about 1 T for 1 meV) could.
- D-02: one residual is −1.10°, outside the stated ±1°.
- D-03: at −5.4 mT the x and y residuals have the same sign.
- D-04: the beam-offset explanation is plausible (10 µm shifts the inferred angle by about 0.2 to 2° at 4.3 to 8.6 mT, and at most 0.3° at 3.6 mT) but untested.
- B-06: "order of the momentum" holds at 1.7 eV, not at 20 to 80 eV.
- F-03: recovery of resolution beyond the first focal point is a simulation; at −8.6 mT broadening is still the largest.
- E-01: the helical CD pattern is observed; calling it OAM is model-dependent.
- A-02, A-03: resolution and spot size are quoted without measurement or definition.
- Cosmetic: Fig. 5(k) labels a curve −2.2 mT, a field not listed elsewhere (Fig. 5(j,l) have −4.3, −5.4, −8.6 mT); Fig. 2(e) legend reads "20 B".
- No data or code availability statement.

## 6. References

All 32 records match, with no notices. Refs. 16, 18, 19 and 28 support their use. Refs. 29, 31 and 32 support it in part (different quantity or photon energy, or a texture reading that needs a rotation analysis). Ref. 30 (abstract and opening read) predicts the coupled spin-orbital texture it is cited for [C-010]. Two sources a reader would expect are not cited: Fu et al. on the surface-state g factor [C-004] and Scholz et al. on final-state effects in CD [C-003].

## 7. Methods

Sound: field characterisation, side-by-side raw and corrected data, and the convolution control. Gaps: unstated sample height, energy reference and scale factor; two versions of the simulation across figures; undefined simulated width; no resolution or spot measurement; sample, bias and polarisation change together; CD from one geometry and photon energy.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Give one parameter set (sample height, energy reference, work-function treatment, angle definition, scale factor) for all simulations, and release code and cubes (I-2, B-04).
2. Tabulate line width against field and bias with uncertainties, and state the usable field intervals (I-1).
3. Show CD difference maps, and reserve field-spin statements for a system with a resolvable effect (I-3).
4. Define the simulated broadening and compute it as for the data (D-08).
5. Measure the spot and vary it, or offset it deliberately, at one field (D-04, D-09).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: electronic structure recovered with high accuracy | established in part |
| D-06: high momentum resolution maintained | established in part |
| F-01: 2D mapping, small spot, field simulations are critical | established |
| E-03: CD provides information on field-spin coupling | established in part |
| F-02: road map to larger fields | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Coil field and FEA | 1 | Supported | none | High |
| A-02 | Quoted resolution | 2 | Cannot Evaluate | Minor | Medium |
| A-03 | Spot size | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Residual field neglected | 1 | Supported | none | Medium |
| A-05 | Heating | 1 | Supported | none | Medium |
| B-01 | Lens action and focal points | 2 | Supported | none | High |
| B-02 | Zero-bias scaling | 2 | Supported | none | High |
| B-03 | Scaling fails with bias | 1 | Supported | none | High |
| B-04 | First focal field at 20 V | 1 | Partially Supported | Minor | High |
| B-05 | Higher photon energy | 1 | Supported | none | High |
| B-06 | Large spots lose momentum | 2 | Partially Supported | Minor | High |
| B-07 | Micro-spot needed | 2 | Supported | none | Medium |
| B-08 | Minimum between focal points | 2 | Supported | none | Medium |
| C-01 | Zero-field band structure | 1 | Supported | none | High |
| C-02 | Rotation and contraction follow simulation | 2 | Supported | none | Medium |
| C-03 | Bias reduces distortion | 1 | Supported | none | High |
| C-04 | Imaging beyond the first focal point | 2 | Supported | none | Medium |
| D-01 | High-accuracy recovery | 2 | Partially Supported | Major | Medium |
| D-02 | Fermi angle deviations within ±1° | 2 | Contradicted | Minor | High |
| D-03 | Sign pattern of the residuals | 1 | Contradicted | Minor | High |
| D-04 | Offset as cause | 2 | Unsupported | Minor | Medium |
| D-05 | Zero-field distortions | 1 | Supported | none | Medium |
| D-06 | High momentum resolution kept | 2 | Partially Supported | Major | Medium |
| D-07 | Whole accessible range | 2 | Contradicted | Major | Medium |
| D-08 | Broadening agrees with simulation | 2 | Contradicted | Minor | High |
| D-09 | Origin of broadening | 2 | Partially Supported | Minor | Medium |
| D-10 | Apparent gap is an artifact | 2 | Supported | none | High |
| D-11 | What would reveal the gap | 2 | Partially Supported | Minor | High |
| E-01 | Helical OAM pattern | 2 | Partially Supported | Minor | Medium |
| E-02 | CD unchanged in field | 2 | Supported | none | Medium |
| E-03 | CD informs field-spin coupling | 2 | Partially Supported | Major | Medium |
| F-01 | Technical requirements | 2 | Supported | none | Medium |
| F-02 | Road map | 2 | Supported | none | Medium |
| F-03 | Resolution recovered between focal points | 2 | Partially Supported | Minor | High |
| F-04 | Prior aberrations | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Huang et al. (2023), doi:10.1063/5.0157031 | full_text | confirmed |
| C-002 | Gauthier et al. (2026), arXiv:2601.17099 | full_text | confirmed |
| C-003 | Scholz et al. (2013), doi:10.1103/PhysRevLett.110.216801 | full_text | confirmed |
| C-004 | Fu et al. (2016), doi:10.1038/ncomms10829 | full_text | confirmed |
| C-005 | Wang et al. (2011), doi:10.1103/PhysRevLett.107.207602 | full_text | confirmed |
| C-006 | Pfau et al. (2020), doi:10.1103/PhysRevMaterials.4.034801 | full_text | confirmed |
| C-007 | Park et al. (2012), doi:10.1103/PhysRevLett.108.046805 | full_text | confirmed |
| C-008 | Li et al. (2025), doi:10.1021/acs.jpclett.5c03075 | full_text | confirmed |
| C-009 | Ryu et al. (2023), doi:10.1016/j.elspec.2023.147357 | full_text | confirmed |
| C-010 | Zhang, Liu, Zhang (2013), doi:10.1103/PhysRevLett.111.066801 | abstract | confirmed |

## Appendix C: Limits of this review

- The published version (Review of Scientific Instruments 97, 093907) was not read.
- No data, code or FEA files are available; plot values were read from the figures.
- Sources C-001 and C-003 to C-010 were read as arXiv versions.
- Of ref. 30 only the abstract and opening were read; refs. 1-15, 17, 20-27 were checked as records only.
- The independent trajectory calculation is a reimplementation with assumed sample heights of 2.0 to 3.0 mm above the coil centre (the paper states none), a uniform bias field over 35 mm, and the coil as current loops; it does not model the analyzer lens.
- No person has checked this review.
