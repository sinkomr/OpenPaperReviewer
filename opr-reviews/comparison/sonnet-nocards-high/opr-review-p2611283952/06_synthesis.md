# Review of "Intertwined Magneto-Structural Criticality Driving Heterogeneous Collective-Pseudospin Dynamics in Sr2IrO4"

| | |
|---|---|
| Paper | arXiv:2611.28395v2 (A. Singh, J. Kwon, A. M. M. Abeykoon); supplementary file `Supplemental_Sr2IrO4.pdf` was read |
| Notices on the paper | none found (arXiv abstract page checked in this run; no correction, expression of concern or retraction shown) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (modified copy: technique and claim checklist cards removed for an ablation test; see prompt.md) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It is a draft for an expert to check, not a referee decision.

## 1. Summary

The paper combines resonant X-ray diffraction (RXD) on a Sr2IrO4 crystal, synchrotron powder diffraction with Rietveld refinement, and X-ray photon correlation spectroscopy (XPCS) at two magnetic Bragg reflections. It claims that a two-dimensional (2D) XY-like critical magnetic component and a three-dimensional (3D) component can be separated, that the octahedral rotation and the c-axis strain inherit the 2D XY-like criticality, and that the lattice distortion therefore drives (and is dynamically imprinted by) heterogeneous, compressed-exponential magnetic dynamics. What holds: the (1 2 0) rocking curve has two components with different temperature dependence, the lattice parameters are continuous, and the XPCS correlation functions show slow, temperature-dependent decay with exponents above 1. What does not: no measurement connects the lattice to the dynamics (the structure is measured statically on powder, the dynamics only at magnetic reflections), so the title claim and the proposed mechanism are not established. The exponents on which the 2D-versus-3D and structure-versus-magnetism comparisons rest depend on a seven-parameter fit with a baseline subtraction, on rotation values without uncertainties, and on an extrapolated c-axis baseline; the XPCS baselines are large relative to the speckle contrast.

**In plain language.** The authors shine X-rays on a magnetic oxide and watch both its atomic structure and the slow flickering of its magnetic order. They conclude that small twists of the atomic cages drive the flickering. Their separate measurements are real and in places convincing, but the structure was never measured on the same timescale as the flicker, and several of the numbers that tie the two together are uncertain or rest on analysis choices that are not tested. The link is therefore a plausible idea, not a demonstrated result.

## 2. What the paper establishes

- **Sample and structure (A-01, A-02, A-05, C-02).** The powder is consistent with the established I41/acd average structure; the (1 2 0) rocking curve has two angularly offset components, a low-angle one that disappears near 225 K and a high-angle one that persists to about 240 K; powder and crystal transition temperatures agree within about 1.8 sigma; the a and c lattice parameters vary smoothly with temperature without a discontinuity.
- **Line widths (B-10).** The narrow (1 2 0) component has a nearly temperature-independent width.
- **Dynamics (D-04, D-07).** At 100 K the (1 2 0) correlation functions give compressed shape exponents between about 1.3 and 2.4; the (3 2 -4) correlations are static at 170-190 K and decay by 200 K.
- **Narrower statements that stand (partly supported claims).** Two components with different temperature dependence exist (A-03, without a dimensional assignment); the persistent component has an effective exponent of about 0.25 +/- 0.06, compatible with 2D XY but also with 3D XY (B-03, B-04); the 3D-like part has an effective exponent of about 0.33-0.36 (B-05); the rotation and the c axis show anomalies at TN of the same order as the order parameter (C-03, C-04, C-06); the (3 2 -4) decorrelation time rises from 217 to 658 s between 200 and 220 K (D-08).
- **Practices that strengthen the paper.** A 13-page supplement is provided with the Landau derivation, raw correlation functions for several temperatures and the Rietveld table; fit parameters with uncertainties are printed for the (3 2 -4) relaxation (SM Fig. 11) and agree with the main figure; the transition-temperature and exponent tables carry fit uncertainties; the paper itself calls the 2D/3D assignment of the fast and slow dynamics "highly suggestive rather than definitive".

## 3. Main problems

### 3.1 Critical

**3.1.1 The lattice is not shown to drive, or to be imprinted by, the magnetic dynamics (E-07, E-08, E-09; blocked by C-09 and D-03).**
The title says magneto-structural criticality drives the dynamics; the Conclusions say distortions are "dynamically imprinted" on the lattice; the Abstract proposes spin-orbit coupling and local distortions as the mechanism. The structural information comes from X-ray powder diffraction of ground crystals (Sec. II, IV.B, Fig. 3) and is static; the dynamics come from XPCS of resonant magnetic reflections (Sec. II, IV.C, Fig. 4) on a crystal, at 100 K for (1 2 0) and 200-220 K for (3 2 -4). No measurement follows the lattice in time, no XPCS is done on a structural reflection, no quantity is measured on the same sample in the same experiment, and no alternative (for example intrinsic magnetic domain-wall dynamics without lattice participation) is tested. Static exponent agreement (C-06, C-08, C-09) is the only link, and it is itself only partly supported (see 3.2.2 and 3.2.3). The abstract's mechanism sentence is hedged, but it is the paper's statement of the mechanism and nothing narrower is tested. Spin-orbit coupling is not varied in any way. **What would resolve it:** XPCS or time-resolved diffraction on a structural reflection sensitive to the octahedral rotation (the neutron work [C-006] shows reflections that report on the rotation) at the temperatures where the magnetic dynamics are measured, on the same crystal, with the rotation exponent measured on that crystal.

### 3.2 Major

**3.2.1 Two-component critical-scaling fit (A-03, B-02, B-03, B-07; affects C-09).**
Eq. 3 has seven free parameters, is applied to roughly 25-30 points, and the intensity is first reduced by its value at the highest temperature (243 K), which forces the plotted curve to zero close to the fitted TN of 244 K (Sec. IV.A.1, Fig. 2a). The fit range is stated as 100-250 K although data end at 243 K. T3D is 225 and 227 K with +/-0.03 K in Table I, a difference of about 47 sigma between two fits of the same quantity, and TN is 240-244 K elsewhere (B-01). No test of the sensitivity to TN, window or subtraction is shown, although the cited work [C-001] scans beta against TN for this reason. Hence the claim that the fit "accurately decouples" 2D-like and 3D-like correlations is unsupported, and the exponent beta1 of about 0.25 +/- 0.06 does not separate the 2D XY, 2D XY h4 and 3D XY classes (B-03). The assignment of the two components to 2D and 3D correlations (A-03) has no l-scan; the paper itself suggests "orientational textures", and [C-001] attributes a narrow central peak in the same material to defects. **What would resolve it:** an l-scan of (1 2 l) at several temperatures; fits without the subtraction, over restricted windows, with TN scanned.

**3.2.2 Octahedral rotation from powder X-ray Rietveld refinement (C-04, C-06, C-08, C-09).**
Fig. 3a plots rotations of 8.3-9.2 deg without error bars; SM Table I has Rwp about 15 percent, goodness of fit 62-66, a negative Uiso for Sr, and identical O1 and O2 displacement parameters with a five-fold jump for O1. The neutron value is 11.8 deg and 1.981 A [C-006]; a rotation derived from the SM table coordinates is about 10.6-10.8 deg, which differs from Fig. 3 (this is a low-confidence reviewer derivation and is not a basis of any verdict). Oxygen positions next to Ir are weakly determined by X-ray powder data. The rotation exponent 2 beta = 0.372 +/- 0.044 is about 7 sigma from the 3D XY value of 0.69 but within 1 sigma of 2 beta1 = 0.50 +/- 0.12, which is how it is read as 2D XY-like (C-06); the quantity rests on values with no stated uncertainty. **What would resolve it:** uncertainties on the refined rotation, refinement details (constraints, software, definition), and an independent check against a neutron structure.

**3.2.3 The c-axis baseline and strain exponent (C-05, C-07, C-08).**
The c-axis strain used for the exponent is obtained after subtracting an extrapolated high-temperature linear baseline (Fig. 3c inset), whose construction is not described and whose influence on the exponent is not tested. The plotted ordinate "Delta(dc/dT)" has values 0.85-1.35 labelled A/K, and the fitted beta is 0.258 +/- 0.11 (+/-43 percent), which does not discriminate universality classes. **What would resolve it:** the c(T) data with the baseline varied, fits with and without the subtraction, and a direct plot of strain against the measured order-parameter intensity.

**3.2.4 XPCS baselines, contrast and the compressed exponent (D-01, D-02, D-05, D-10).**
SM Fig. 9 lists g2(1) - 1 = 0.094 and 0.085 at 200 and 210 K, speckle contrast of 0.009 and 0.012, and long-time plateaus g2(infinity) of 1.0847 and 1.0728, i.e. 86-90 percent of the decay sits in an offset, while the contrast is about 1 percent (the 100 K data have contrast about 0.005). The ISF is built with a baseline that SM Fig. 11 fixes at zero. The shape exponent gamma is known to be sensitive to baseline and contrast, and no sensitivity test, static-peak control or dose test is shown; the longest times at 100 K (about 0.9-3 x 10^3 s) equal or exceed the 1800 s record. The two-channel, five-parameter fit at 100 K is not compared with a single-channel model. Hence gamma above 1 as evidence for correlated collective dynamics (D-05) and the multiscale picture (D-10) are not established as written. **What would resolve it:** gamma and tau re-extracted over a range of baselines, ROI widths and fit models; an XPCS control on a static charge reflection at the same conditions; the contrast reported at each temperature.

**3.2.5 Slow and fast channels, and critical slowing down (D-03, D-08).**
The assignment of the slow channel to 3D-like and the fast to 2D XY-like fluctuations rests on adjacent-ROI windows across overlapping components and on [C-003], where the 2D/3D timescales are of photoexcited recovery (ps-hundreds of ps), a different physical situation. It also inherits A-03. The critical slowing down in (3 2 -4) rests on four decorrelation times (217, 361, 400, 658 s at 200, 210, 215, 220 K); a rough power-law fit (reviewer's, of z times nu) gives 0.66-0.79 depending on the assumed T3D, with no divergence shown. **What would resolve it:** more temperatures closer to T3D, a stated T3D, and q-dependence of the relaxation time.

**3.2.6 The theory sections (E-01, E-02, E-03, E-04, E-06).**
Eq. 4 is a generic linear-response cross-correlation and is not connected to the intensity autocorrelation that is measured; the statements that the uncoupled limit forces gamma = 1 and that coupling makes a jammed elastic-dipole network are not derived; the claim that the timescales are "convoluted by magnetostructural coupling" cannot be tested because only magnetic reflections were followed. [C-005] gives compressed exponents of 3/2 at early times, 5/4 at intermediate times and 1 in other regimes with q-dependence, and [C-004] reports 1.5 as an empirical value in a different material; the data span 1.3-2.4, so the "canonical" model (E-05) is only partly applicable. **What would resolve it:** a derivation of the expected line shape and of its q and temperature dependence, compared with measured q-dependence.

## 4. Minor and cosmetic points

- B-01: TN (240, 243, 244 K) and T3D (210, 225, 226, 227 K) take different values in different places; +/-0.03 K precision is implausible.
- B-04: the 2D XY benchmark is quoted as 0.26 where [C-001] gives 0.231.
- B-05, B-08: beta2 does not separate 3D XY from 3D Heisenberg; the exponent benchmark is cited to [32], a study of Sr3Ir2O7 (not opened beyond the record).
- B-06, B-09, C-10: crossover temperature, nu = 0.69 and the "leveling" of the bond length are readings of features comparable to the scatter.
- A-04, A-06: the in-plane/3D sensitivity of the two reflections is asserted, while the paper's own decomposition shows the (1 2 0) dominated by its 3D-like component at 100 K; "total scattering" is named in the Abstract but not analysed.
- C-01, C-03, C-11: the M^2 proportionality is a mean-field relation extended to the critical region; the c-axis anomaly is of order 1e-4; the orbital-overlap mechanism for the a-axis is untested.
- D-06, D-09, E-05, E-10, E-11: "comparable" is not quantified, agreement with time-resolved RIXS is qualitative, the model exponent covers one regime, the XY anisotropy attribution is contested by [C-002], and novelty could not be checked.
- Cosmetic: "Fig. ??" in the SM Fig. 9 caption; a main-text reference to "SM Fig. S6" for the 100 K data that are in SM Fig. 7; an SM caption that refers to its own figure number; Ir L3 edge energies of 11.218 and 11.229 keV in SM Figs. 2-3 (the SM attributes the shift to monochromator calibration); the grinding of crystals is mentioned as "flux-grown crystals" when lattice parameters are quoted (C-02).

## 5. Concerns raised at intake

None. This was a standard review, with no concerns given at intake.

## 6. References

- Records: 60 reference identifiers were run through the record check; 58 match. [62] ("Falcao et al., PRE 66, 011405") resolves to a different paper (Gotze and Sperl, logarithmic relaxation in glass-forming systems); [63] ("El Shawish et al., PRL 121, 177601") has the same volume and page as [49] and no other record was found. [13] and [40] are the same paper listed twice. The record of [36] carries a publisher correction. These are cited for the compressed exponent and background only; no verdict rests on them.
- Supports the use: [25] (C-001) gives the order-parameter method and the 2D XY h4 interpretation, but quotes 0.231 for 2D XY and finds beta = 0.195, and it attributes a narrow central peak to defects; [18] (C-006) is the neutron structure; [29] (C-008) supports the Landau relation at mean field; [48] (C-004) and [61] (C-005) support the existence of compressed exponents, with 1.5 as an empirical or early-time value.
- Supports in part or not as used: [24] (C-002) supports 2D fluctuations but finds isotropic Heisenberg behaviour, opposing "driven by strong XY anisotropy"; [50] (C-003) concerns photoexcited dynamics at ps-ns scales, not equilibrium critical dynamics.
- Could not be read: [38] (C-007), abstract only; [32] (C-009) and [59] (C-010), metadata only. One expected work, Boseggia et al. 2013 (C-011), is not cited and was seen only in metadata.

## 7. Methods

Eight topics were examined (05_methods.md). Sound: the lattice parameters and their continuity, the supplementary raw correlation functions, the tabulated fit uncertainties for the (3 2 -4) decay, the long equilibration before XPCS acquisition, and the Landau derivation at mean field. Gaps: the critical-scaling fit design (subtraction, free TN, no sensitivity), the rotation values without uncertainties from a weakly constrained oxygen refinement, the c-axis baseline, the XPCS baseline-versus-contrast relation, the absence of stability and dose controls, the theory-to-measurement link, one sample and no replicate, and no data or code availability statement. Of 32 checklist items, 28 depart from the standard, 2 comply, 1 is not applicable and 1 lacks the detail to tell.

## 8. What would settle the open questions

1. (Resolves the Critical findings) XPCS or time-resolved diffraction on a structural reflection that reports on the octahedral rotation, on the same crystal and temperatures as the magnetic XPCS.
2. The rotation and c-axis strain exponents with uncertainties, on a crystal or by neutron diffraction, with baseline variations.
3. An l-scan of (1 2 l) to test whether the persistent component is a rod; the critical fit with restricted windows and TN scanned, without the subtraction.
4. XPCS control on a static reflection; re-extraction of gamma and tau across baselines and ROIs; contrast per temperature; more temperatures near T3D.
5. A derivation of the compressed-exponential line shape and its q-dependence; a data and code availability statement, with the speckle time series and the refinement files.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-07: 2D XY-like behaviour with dimensionality d = 2 near TN | established in part |
| C-08: Distortions scale quadratically with the order parameter | established in part |
| C-09: The lattice distortion inherits 2D XY-like criticality | established in part |
| D-03: Slow channel is 3D, fast channel is 2D XY-like critical | established in part |
| D-05: gamma > 1 signifies correlated collective dynamics | established in part |
| D-08: Critical slowing down | established in part |
| D-10: Multiscale, temperature- and wave-vector-dependent dynamics | established in part |
| E-07: Distortions locked to canting, "dynamically imprinting" magnetic fluctuations on the lattice | not established |
| E-08: Magneto-structural criticality "driving" the dynamics (title) | not established |
| E-09: Spin-orbit coupling and local distortions as the mechanism | not established |

No journal-style recommendation was requested.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Room-temperature structure | 1 | Supported | none | Medium |
| A-02 | Two components of the (1 2 0) rocking curve | 1 | Supported | none | High |
| A-03 | The two components reflect distinct magnetic correlations | 2 | Partially Supported | Major | Medium |
| A-04 | Sensitivity of the two reflections | 1 | Partially Supported | Minor | Medium |
| A-05 | Powder from the same batch | 1 | Supported | none | Medium |
| A-06 | "Total scattering ... on single crystals" | 1 | Partially Supported | Minor | High |
| B-01 | TN and T3D | 1 | Partially Supported | Minor | High |
| B-02 | The composite fit "accurately decouples" 2D-like and 3D-like correlations | 2 | Unsupported | Major | Medium |
| B-03 | beta1 about 0.25 for the persistent component | 2 | Partially Supported | Major | Medium |
| B-04 | Closeness to "2D XY (beta about 0.26)" | 1 | Partially Supported | Minor | High |
| B-05 | beta2 within 3D XY and 3D Heisenberg limits | 2 | Partially Supported | Minor | Medium |
| B-06 | The 2D-3D crossover temperature | 2 | Partially Supported | Minor | Medium |
| B-07 | 2D XY-like behaviour with dimensionality d = 2 near TN | 2 | Partially Supported | Major | Medium |
| B-08 | 3D XY-like behaviour below T3D | 2 | Partially Supported | Minor | Medium |
| B-09 | nu = 0.69 from the FWHM | 2 | Unsupported | Minor | Medium |
| B-10 | Pk1 width is nearly temperature independent | 1 | Supported | none | Medium |
| C-01 | Landau minimisation gives strain proportional to M^2 | 1 | Partially Supported | Minor | Medium |
| C-02 | Continuous lattice parameters | 1 | Supported | none | High |
| C-03 | c-axis anomaly at TN | 2 | Partially Supported | Minor | Medium |
| C-04 | Octahedral rotation increases abruptly below about 245 K | 2 | Partially Supported | Major | Medium |
| C-05 | The c-axis baseline | 2 | Unsupported | Major | Medium |
| C-06 | Rotation exponent consistent with 2D XY h4 | 2 | Partially Supported | Major | Medium |
| C-07 | c-strain exponent | 2 | Partially Supported | Major | Medium |
| C-08 | Distortions scale quadratically with the order parameter | 2 | Partially Supported | Major | Medium |
| C-09 | The lattice distortion inherits 2D XY-like criticality | 2 | Partially Supported | Major | Medium |
| C-10 | Structural "leveling" matches the 3D crossover | 1 | Unsupported | Minor | Medium |
| C-11 | Mechanism of the a-axis contraction | 1 | Unsupported | Minor | High |
| D-01 | Baseline and contrast of g2 | 2 | Partially Supported | Major | Medium |
| D-02 | Two timescales at 100 K | 2 | Partially Supported | Major | Medium |
| D-03 | Slow channel is 3D, fast channel is 2D XY-like critical | 3 | Partially Supported | Major | Medium |
| D-04 | Range of gamma at 100 K | 1 | Supported | none | Medium |
| D-05 | gamma > 1 signifies correlated collective dynamics | 2 | Partially Supported | Major | Medium |
| D-06 | (3 2 4̄) and (1 2 0) 3D-like dynamics "comparable" | 1 | Partially Supported | Minor | High |
| D-07 | Static below 190 K, decorrelated by 200 K | 1 | Supported | none | High |
| D-08 | Critical slowing down | 2 | Partially Supported | Major | Medium |
| D-09 | Consistent with time-resolved RIXS | 1 | Partially Supported | Minor | High |
| D-10 | Multiscale, temperature- and wave-vector-dependent dynamics | 2 | Partially Supported | Major | Medium |
| E-01 | Timescales "convoluted by the magnetostructural coupling" | 2 | Unsupported | Major | Medium |
| E-02 | A "rigorous theoretical foundation" for the XPCS dynamics | 2 | Unsupported | Major | High |
| E-03 | The uncoupled limit forces gamma = 1 | 2 | Unsupported | Major | Medium |
| E-04 | g > 0 creates elastic dipoles and a jammed network | 2 | Unsupported | Major | Medium |
| E-05 | "Canonical Cipelletti-Bouchaud" model forces gamma about 1.5 | 2 | Partially Supported | Minor | High |
| E-06 | Slow-jammed fluctuations from discrete domain-wall rearrangements | 3 | Unsupported | Major | Medium |
| E-07 | Distortions locked to canting, "dynamically imprinting" magnetic fluctuations on the lattice | 3 | Unsupported | Critical | High |
| E-08 | Magneto-structural criticality "driving" the dynamics (title) | 3 | Unsupported | Critical | High |
| E-09 | Spin-orbit coupling and local distortions as the mechanism | 3 | Unsupported | Critical | Medium |
| E-10 | Quasi-2D critical fluctuations driven by XY anisotropy | 1 | Partially Supported | Minor | High |
| E-11 | Novelty statement | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. G. Vale et al., The importance of XY anisotropy in Sr2IrO4 revealed by magnetic critical scattering experiments, Phys. Rev. B 92, 020406(R) (2015) | full_text | confirmed |
| C-002 | S. Fujiyama et al., Two-Dimensional Heisenberg Behavior of Jeff = 1/2 Isospins in the Paramagnetic State of the Spin-Orbital Mott Insulator Sr2IrO4, Phys. Rev. Lett. 108, 247212 (2012) | full_text | confirmed |
| C-003 | M. P. M. Dean et al., Ultrafast energy- and momentum-resolved dynamics of magnetic correlations in the photo-doped Mott insulator Sr2IrO4, Nature Materials 15, 601 (2016) | full_text | confirmed |
| C-004 | O. G. Shpyrko et al., Direct measurement of antiferromagnetic domain fluctuations, Nature 447, 68 (2007) | full_text | confirmed |
| C-005 | J.-P. Bouchaud and E. Pitard, Anomalous dynamical light scattering in soft glassy gels, Eur. Phys. J. E 6, 231 (2001) | full_text | confirmed |
| C-006 | F. Ye et al., Magnetic and crystal structures of Sr2IrO4: A neutron diffraction study, Phys. Rev. B 87, 140406(R) (2013) | full_text | confirmed |
| C-007 | A. Zafar et al., When spin-orbit coupling meets local lattice distortions in Mott-like insulator iridates: The case of Sr2IrO4, Phys. Rev. Research 8, L032024 (2026) | abstract | confirmed |
| C-008 | S. Sharma et al., Magnetostriction of AlFe2B2 in high magnetic fields, Phys. Rev. Materials 5, 064409 (2021) | full_text | confirmed |
| C-009 | J. G. Vale et al., Critical fluctuations in the spin-orbit Mott insulator Sr3Ir2O7, J. Phys.: Condens. Matter 31, 185803 (2019) | metadata | unverified |
| C-010 | L. Cipelletti, S. Manley, R. C. Ball, D. A. Weitz, Universal Aging Features in the Restructuring of Fractal Colloidal Gels, Phys. Rev. Lett. 84, 2275 (2000) | metadata | unverified |
| C-011 | S. Boseggia et al., Locking of iridium magnetic moments to the correlated rotation of oxygen octahedra in Sr2IrO4 revealed by x-ray resonant scattering, J. Phys.: Condens. Matter 25, 422202 (2013) | metadata | unverified |

## Appendix C: Limits of this review

- A single agent ran all phases; the verification phase was not done in a fresh context (07_verification.md).
- Reference [38] (C-007) was read only at the abstract; [32] (C-009), [59] (C-010) and the uncited Boseggia record (C-011) were confirmed only as bibliographic records, so statements resting on them are unverified. No Critical or Contradicted verdict rests on them.
- The reviewer did not have the raw speckle images, the refinement files or the fit code; all recomputed quantities were read from the figures, tables and supplement. The rotation derived from SM Table I coordinates is a low-confidence estimate.
- Reference lists of cited works and the background references [1]-[12], [14]-[17], [21]-[22], [26]-[28], [33]-[37], [39]-[47], [49], [51]-[58], [60] were checked only as records.
- The novelty statement (E-11) could not be evaluated from a limited literature search.
- The technique and claim checklist cards of the method were removed for this test; only the seven core cards and ad hoc items P-24 to P-32 were used.
- No human checked this review.
