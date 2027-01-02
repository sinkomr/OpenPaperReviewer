# Review of "Visible-NIR-Frequency Hyperbolic Response in Nodal-Line Semimetal PbTaSe2"

| | |
|---|---|
| Paper | arXiv:2605.12611v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ellipsometry on one 59 nm PbTaSe2 flake, a Drude-Lorentz fit with separate in-plane (εab) and out-of-plane (εc) dielectric functions, DFT calculations and two reflectance checks, and concludes that the material is naturally hyperbolic from the near-infrared into the visible, with Qmax ≈ 2.8 and |R| ≈ 231. The in-plane metallic response is well supported, and a near-infrared Type-II window near 1 eV is plausible. The visible window and |R| do not stand. The main reason is that the measurement constrains εc weakly: the paper's own 95 % bands span zero in the visible, and reviewer refits of points read from Fig. 2 find other solutions that fit as well or better.

**In plain language.** The material is a metal along its layers, and that part is solid. Whether it behaves oppositely across the layers, which is what "hyperbolic" requires, is inferred from a model fit that the data do not pin down. The headline anisotropy number comes from dividing by a quantity that is passing through zero.

## 2. What the paper establishes

- Lattice parameters and DFT structure agree (A-01, A-02); the flake thickness and flat, cleaved geometry are characterized by AFM (A-03, A-04).
- The cited band-structure background holds (B-01, B-02). The calculations show that SOC moves the DFT spectra (B-04) and that DFT predicts Type-II windows near 0.81–1.13 eV and 4.7–5.3 eV (B-05).
- The in-plane response is metallic, seen in the fit, DFT and high FTIR reflectance (C-04), and the published fit has Re εab < 0 over the measured range (C-06). The negative component in the near-infrared is free-carrier (plasmonic) in origin (D-05).
- The DFT quality factor is consistent with the plotted curves (E-03).
- Done well: three angles of incidence, independently fitted oxide, tabulated oscillator parameters (which let the plotted fit be reproduced here to about 0.1°), and 95 % bands on the spectra.

## 3. Main problems

### 3.1 Critical

#### I-1: The visible-range hyperbolic window is not established (D-02)

In Table 1, Re εc reaches only +1.4 between 1.9 and 2.6 eV and Re εab is −0.9 to −3.1. The paper's 95 % bands (Fig. 3A) span about −6 to +1.5 and −2 to +4 there. DFT has both components positive (Fig. 3B). Reviewer refits that match the points better than Table 1 give the reverse signs near 2.0 eV. The paper calls the upper sign change 'less certain' but keeps 'Visible' in the title. **Resolution:** data that fix both signs in this range; otherwise restrict the claim to the near-infrared.

#### I-2: |R| ≈ 231 is set by a zero crossing (E-02, E-05)

0.78 eV is where the fitted Re εc is zero, and R divides by it. Table 1 gives |R| = 97, 1.6×10³, 158 and 41 at 0.770, 0.780, 0.785 and 0.800 eV. The 95 % band at 0.78 eV includes zero. The ranking built on it in Fig. 4D and in the text falls with it. **Resolution:** remove |R|, or compare tensor components with uncertainties.

### 3.2 Major

#### I-3: The data constrain εc weakly (C-01, C-05, D-01, D-03)

Every experimental hyperbolicity statement needs the sign of εc. The paper's isotropic model already follows the data (SI S4), its cited support [20] warns of low sensitivity to out-of-plane components, and no sensitivity or correlation analysis is given. Reviewer refits (Topic 1 in 05_methods.md) of points digitized from Fig. 2B,C, with approximate Si constants: fits with no Type-II window anywhere give a sum of squared residuals of 208–234 deg², against 219 for Table 1; the best anisotropic refits give 167–178 deg². A second digitization gives the same ordering (271–276, 287, 227). So the data favour a Type-II window near 1 eV within this model family, by about a fifth in sum of squares, but do not single out the published solution. The near-infrared window (≈0.8–1.4 eV, fixed by the bands only for 0.95–1.34 eV) is plausible, not demonstrated; limited c-axis transport is suggested by the fits and DFT, not measured. **Resolution:** sensitivity analysis, several thicknesses, or a probe of Ez such as polariton imaging.

#### I-4: The reflectance checks do not validate the model (C-08, C-09)

FTIR reflectance is ≈0.86 where the model curve is ≈0.98. At 635 nm the measured 0.35 sits against 0.44 from the fit (recomputed 0.444), on a flake drawn as 200 nm thick (a 59 nm film would give the same). The paper's bare-substrate check (0.34 measured, 0.35 simulated) does not recompute: 285–300 nm of SiO2 on Si gives 0.13–0.19 at 635 nm. Both reflectance tests are at normal incidence and cannot test εc. **Resolution:** a calibrated reflectance spectrum of the ellipsometry flake over the fitted range, and a corrected substrate simulation.

#### I-5: The intrinsic-origin argument is incomplete (B-03, D-04)

Fig. 1C projects only in-plane orbitals, so suppression of c-polarized transitions is not shown, and the DFT low-energy response is nearly the same on both axes. DFT does give an SOC-dependent window near 1 eV. Only one flake was fitted. **Resolution:** orbital- and polarization-resolved matrix elements; more flakes.

#### I-6: Performance and application statements exceed the numbers (E-01, E-04, D-09)

Qmax = 2.81 reproduces, but Q falls monotonically across the near-infrared, so the maximum is just the window's lower edge; at 0.95 eV it is about 1.7. It is near-infrared: in the visible window Q ≤ 0.35, contrary to 'competitive Qmax values at visible energies'. No polariton mode is calculated or measured. **Resolution:** Q(E) with uncertainty, correct energy range, and a mode calculation with loss.

## 4. Minor and cosmetic points

- SiO2 thickness appears as 285, 287 and 288 nm (A-05).
- The isotropic model misses more than the anisotropic one; give fit metrics before calling either sufficient (C-02).
- Experiment and DFT agree only qualitatively: Re εab differs in sign above about 1.5 eV and Im ε by factors of two to four, which the paper partly acknowledges (C-03).
- The explanation of the DFT discrepancy is untested (C-07).
- Ref. [23] contains no optical data to support "behavior observed" (C-10).
- "No Type-I regime" holds for the published fit only (D-06).
- Theory-experiment agreement is limited to about 0.81–1.13 eV (D-07).
- The Bi2Se3 comparison could not be checked (D-08).
- Fig. 4A itself shows many materials with broad near-infrared windows, so the contrast drawn with other materials is overstated (E-06).
- The outlook for nodal-line platforms holds only as far as the near-infrared window does (E-07).
- Fig. S6 caption panel letters, a Fig. S1 call-out and duplicate references [15]/[23] need correction (Topic 6).

## 6. References

[17], [18], [10] and [31] support their use. [23] supports the nodal-line statement and not the optical one. [20] supports anisotropic ellipsometry only with extra measures and warns of the weak sensitivity at issue here. [26] was read in full and makes no experiment–theory comparison; [24] and [25] were read as abstracts and [27] not at all, so the Bi2Se3 comparison is unsettled. The other references were checked at record level or not read; [29]'s record was not checked.

## 7. Methods

- Ellipsometry (Topic 1): sound geometry and stack; no sensitivity analysis.
- Derived values (Topic 2): bands shown but not carried into edges, Q or R.
- Reflectance (Topic 3): disagreement with the model; the substrate check does not recompute.
- Sample (Topic 4): good AFM; one flake.
- DFT (Topic 5): structure agrees; broadening and intraband treatment not stated.
- Availability (Topic 6): parameters tabulated; no raw data or code.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 and 2.

1. Release Ψ, Δ with noise estimates, fit bounds and correlations, and show the sensitivity of Ψ, Δ to εc across 0.73–2.6 eV, including a fit with εc forced non-hyperbolic.
2. Quote windows and Q with intervals and drop |R| at the crossing.
3. Fit two or more thicknesses with one tensor, or add a Mueller-matrix or thicker-oxide measurement.
4. Image hyperbolic polaritons near 1 eV.
5. Measure a reflectance spectrum on the ellipsometry flake.
6. Give orbital-resolved matrix elements and DFT broadening.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: near-infrared Type-II window measured | established in part |
| D-02: visible Type-II window measured | not established |
| D-03: validated picture of bulk hyperbolicity | established in part |
| D-04: intrinsic origin | established in part |
| D-05: plasmonic origin | established |
| E-01: Qmax ≈ 2.8 | established in part |
| E-02: \|R\| ≈ 231 | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Lattice parameters from XRD | 1 | Supported | none | High |
| A-02 | DFT relaxed structure | 1 | Supported | none | High |
| A-03 | Flake thickness | 1 | Supported | none | High |
| A-04 | Optic axis along the normal | 1 | Supported | none | High |
| A-05 | SiO2 thickness | 1 | Partially Supported | Cosmetic | High |
| B-01 | Nodal lines survive SOC | 1 | Supported | none | High |
| B-02 | SOC gap trend | 1 | Supported | none | High |
| B-03 | Orbital character and c-axis suppression | 2 | Unsupported | Major | Medium |
| B-04 | SOC shifts the DFT dielectric function | 1 | Supported | none | High |
| B-05 | DFT Type-II windows | 2 | Supported | none | Medium |
| C-01 | Extraction of both tensor components | 2 | Unsupported | Major | Medium |
| C-02 | Isotropic description | 1 | Partially Supported | Minor | Medium |
| C-03 | Agreement of experiment with DFT | 2 | Partially Supported | Minor | High |
| C-04 | In-plane metallic response | 1 | Supported | none | High |
| C-05 | Suppressed out-of-plane conduction | 2 | Partially Supported | Major | Medium |
| C-06 | Fitted Re εab negative throughout | 1 | Supported | none | High |
| C-07 | Reason for the DFT discrepancy | 1 | Unsupported | Minor | Medium |
| C-08 | FTIR validation | 2 | Unsupported | Major | Medium |
| C-09 | 635 nm reflectance validation | 2 | Contradicted | Major | High |
| C-10 | Spectral weight, cited to PbTaSe2 | 1 | Unsupported | Minor | High |
| D-01 | NIR Type-II window measured | 2 | Partially Supported | Major | Medium |
| D-02 | Visible Type-II window measured | 2 | Unsupported | Critical | High |
| D-03 | Validated picture of bulk hyperbolicity | 2 | Partially Supported | Major | Medium |
| D-04 | Intrinsic origin | 2 | Partially Supported | Major | Medium |
| D-05 | Plasmonic origin | 1 | Supported | none | Medium |
| D-06 | No Type-I regime | 1 | Partially Supported | Minor | Medium |
| D-07 | Agreement supports intrinsic window | 2 | Partially Supported | Minor | Medium |
| D-08 | Sensitivity reported in Bi2Se3 | 1 | Cannot Evaluate | Minor | Low |
| D-09 | Hyperbolic polaritons with subwavelength confinement | 2 | Partially Supported | Major | Medium |
| E-01 | Quality factor | 2 | Partially Supported | Major | Medium |
| E-02 | Anisotropy parameter | 3 | Unsupported | Critical | High |
| E-03 | DFT quality factor | 1 | Supported | none | Medium |
| E-04 | Competitive Q at visible energies | 2 | Contradicted | Major | High |
| E-05 | Moderate Q with strong anisotropy | 2 | Unsupported | Major | High |
| E-06 | Other materials limited | 2 | Partially Supported | Minor | Medium |
| E-07 | Platform significance | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ermolaev et al. 2021 [20] | full_text (preprint) | confirmed |
| C-002 | Kumar & Kumar 2025 [17] | full_text (preprint) | confirmed |
| C-003 | Bian et al. 2016 [23] | full_text (preprint) | confirmed |
| C-004 | Zhang et al. 2019 [18] | full_text (preprint) | confirmed |
| C-005 | Shao et al. 2022 [10] | full_text (preprint) | confirmed |
| C-006 | Lingstädt et al. 2021 [26] | full_text (preprint) | confirmed |
| C-007 | Maurya et al. 2021 [25] | abstract | confirmed |
| C-008 | Esslinger et al. 2014 [24] | abstract | confirmed |
| C-009 | Koc et al. 2014 [27] | metadata | unverified |
| C-010 | Gjerding et al. 2017 [31] | full_text | confirmed |
| C-011 | Erratum to [13], Poddubny et al. | metadata | unverified |

For C-006 to C-008, "confirmed" covers the source's topic only, not the comparison the paper cites them for.

## Appendix C: Limits of this review

- The raw Ψ, Δ data are not available. Refits use points digitized from a figure, approximate Si and SiO2 constants, unweighted least squares and a limited number of starts; they show non-uniqueness and do not provide a correct dielectric function.
- [19], [35] and [39], and the literature values re-plotted in Fig. 4, were not checked. [27] was not read; [24] and [25] only as abstracts.
- The refits were repeated in verification on a second digitization and with further constraints; both rest on a published raster, not on the authors' data.
- [10], [17], [18], [20], [23] and [26] were read as preprints.
- DFT was not re-run.
