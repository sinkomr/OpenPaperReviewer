# Review of "Toward spin-inertial magnonics with ferromagnets"

| | |
|---|---|
| Paper | arXiv:2611.39231, v1 (29 Nov 2026) |
| Notices on the paper | none found (arXiv landing page opened 2026-12-17: no correction, withdrawal or retraction shown) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0 (commit 539be44), unmodified |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0 to 6 and, in a separate context, phase 7) |
| Tool | Claude Code 2.1.351 (Claude Code) |
| Citation verification | partial. Of the 16 sources in Appendix B, 8 are confirmed (full text or abstract opened); C-006 and C-007 were read as abstracts that do not settle the statement they serve and stay unverified; C-011 to C-016 are checklist benchmarks whose records were checked and whose content was not opened. All 46 records of the paper's references match their reference text. Phase 7 was done by a separate agent. |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Phase 7 (verification) was done in a separate context; its log is `07_verification.md`.

## 1. Summary

The paper reports a tandem Fabry-Pérot Brillouin light scattering (BLS) peak at about 0.5 THz in a 50 nm Permalloy film, identifies it with the spin-inertial (nutation) mode, and reports that the peak (i) shifts to higher frequency with field, (ii) has a field-reversible Stokes/anti-Stokes intensity asymmetry for k ⊥ M that vanishes for k ∥ M, and (iii) rises in frequency with wave vector by about 25 GHz between 5 and 23 rad/µm, which it converts to a group velocity about 100 times the exchange value and ascribes to a nonlocal inertial parameter. What holds: the peak is clearly resolved, magnetic and field tunable (about 21 GHz/T), at a frequency close to the earlier uniform-excitation result of [19]; the asymmetry and its absence for k ∥ M are cleanly shown; the recomputed dispersion curvature really is about 90 times the exchange value if the stated stiffness is right. What does not yet hold: the control-sample data on which the identification and the replication rest are described and not shown; the "chiral surface wave" reading of the asymmetry rests on theory that is not derived and on an asymmetry-against-k that is not shown; the group velocity is the derivative of a fit, with the 62 GHz linewidth implying a decay length of about 0.1 to 0.3 wavelength, so "propagating" and "route to terahertz wave functionality" go beyond the evidence; and the nonlocal-inertia reading describes the curvature by construction without excluding other k² contributions. The single most important reason is that each headline interpretation is consistent with the data shown but is not distinguished from ordinary alternatives by a measurement the reader can see.

**In plain language.** The authors detected a very fast magnetic oscillation, about half a terahertz, in a thin nickel-iron film by scattering laser light from it, and they found that it responds to a magnetic field and to the direction of the light as theory for "spin inertia" would suggest. They conclude that this oscillation can travel through the film as a wave, with an unexpectedly high speed. The measurements do show a real oscillation with these properties. But the paper does not show the second film it relies on as a check, it does not show how far the wave actually travels (the data suggest only a fraction of its wavelength), and the explanation for the high speed is one of several that fit.

## 2. What the paper establishes

- A pronounced BLS peak at about 0.5 THz (−523 ± 2 GHz Stokes, FWHM 62 ± 3 GHz), far above noise, for both k ⊥ M and k ∥ M (B-01). It is not a uniform, Damon-Eshbach or low-order standing precessional mode, and an exchange standing wave of order 11 to 15 is disfavoured by its intensity, field slope and k dependence (B-03); it is not acoustic (B-07).
- Its frequency rises monotonically with field, 503.5 to 540.5 GHz over 0.17 to 1.9 T, about 21 ± 2 GHz/T (B-04), in the sense and at about the size predicted for the nutation resonance ([25], C-002), and it lies within the uncertainty of the frequency reported in [19] (B-10, C-001).
- A field-odd Stokes/anti-Stokes intensity asymmetry of about a factor 3 for k ⊥ M (C-04), absent for k ∥ M (C-09): the symmetry of a nonreciprocal Damon-Eshbach-type excitation.
- The peak exists at seven finite in-plane wave vectors from 5 to 23 rad/µm (C-02), with a frequency that rises by about 25 GHz over that range (D-01), against 0.3 GHz from exchange at the stated stiffness (recomputed ratio about 90, D-05); Stokes and anti-Stokes branches agree within the error bars (D-02).
- The algebra of Eqs. 3 and 4 and the numbers derived from Fig. 2a are internally consistent (η2 < 0, E-04; a variation of η of about 5%, E-06; ℓη ≈ 10 nm, E-05 in part).
- Methods done well: the raw spectra with fits are shown for both field polarities and both sides, the k ∥ M control is clean, and the field dependence argument against acoustic modes is sound.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: The identification of the peak as the inertial mode lacks the control it relies on (B-08, B-09)

Evidence: p. 3 states that a control film "with a different film thickness and substrate" shows "the same peak" and that this "strongly" supports the identification; Figs. 1 and 2 show no control data and do not say which film each panel shows. The field slope (21 ± 2 GHz/T) matches an inertial prediction of about 14 to 20 GHz/T ([25], C-002; [19], C-001) but also lies not far from the 28 GHz/T that a precessional mode would show, and the "secular-equation fit" of Fig. 1c has no stated parameters and misses the end points by 4 to 8 GHz. The BLS line has FWHM 62 GHz against 520 to 580 GHz in [19] (C-001), a difference of a factor of about 9 not discussed. The peak position's independence from the interferometer's mirror spacing (free spectral range 750 GHz; the peak at 0.7 of it) is not shown. Narrower statement that stands: a magnetic, field-tunable 0.5 THz BLS line with frequency and field shift consistent with the inertial mode. Resolution: the control spectra and their field dependence, the fit parameters, a second mirror spacing and a discussion of the linewidth.

#### I-2: "Propagating" is not demonstrated; the linewidth implies a short decay length (C-01)

Evidence: BLS fixes the in-plane k, so a finite-k peak with a k-dependent frequency is shown, but no propagation length is given. With FWHM 62 GHz (Fig. 1d) and the fitted velocity of 9.5 to 14.6 km/s (D-05), the amplitude decay length is about 50 to 75 nm against wavelengths of 420 to 270 nm, i.e. 0.1 to 0.3 of a wavelength (my estimate; it holds if the width is homogeneous and is longer if part of the width is inhomogeneous). Resolution: a measurement or a width analysis that separates homogeneous from inhomogeneous broadening, or spatially resolved detection.

#### I-3: The "chiral surface wave" reading is not demonstrated (C-05, C-06, C-07, C-08)

Evidence: the field-odd asymmetry (C-04) and its absence for k ∥ M (C-09) are shown, and have the symmetry of a Damon-Eshbach-type excitation. But (i) the localization at the top and bottom surfaces (Eq. 2) is stated without derivation or mode profile, and the cited [30], [31], [32] do not contain the film result ([32], C-005, treats an unbounded medium); the paper that does treat nutation surface waves in films, which predicts backward waves of low group velocity in the magnetostatic limit, is not cited (C-010); (ii) the asymmetry increasing with k is asserted with no figure (C-08); (iii) an asymmetry with this symmetry is also expected from the magneto-optics of an absorbing film for a mode with elliptical precession ([33], abstract only, C-006), so "directly corroborates" surface localization is stronger than the data; (iv) the frequency is not shown to be nonreciprocal (f(k) ≈ f(−k), D-02). Narrower statement that stands: a field-odd intensity asymmetry with Damon-Eshbach symmetry. Resolution: the calculated profile and cross-section, the asymmetry against k and a thickness or capping-layer test.

#### I-4: The two-orders-of-magnitude group velocity rests on one sample, a fit and an unshown stiffness (D-05, D-06)

Evidence: Figs. 2a, 2b recompute: 15 km/s at 24 rad/µm against 0.17 km/s from exchange, ratio about 91 (78 to 103). The velocity is the derivative of a fitted parabola that a straight line fits almost as well (Δχ² ≈ 4.7), with no uncertainty shown; the stiffness Dω = γ · 2·10⁻¹⁷ T m² is stated without extraction (D-04), and the standing-wave peaks of Fig. 1b read at face value give 3.6·10⁻¹⁷, which would make the ratio about 50; the dipolar term is called "minuscule" without calculation (D-03); instrument alternatives (laser heating that changes with incidence angle, frequency calibration at 0.7 of the free spectral range, rotation axis, k resolution) are not tested; the control-sample "similarly large enhancement" is not shown (D-06). Narrower statement that stands: the peak frequency rises by about 25 GHz between 5 and 23 rad/µm in the main film, 50 to 100 times the exchange expectation. Resolution: fit with uncertainty, stiffness extraction, the control dispersion, and a repeat at a second wavelength and power.

#### I-5: Nonlocal inertia is one description of the curvature, not an indicated cause (E-03)

Evidence: η2 is fitted to the one curvature, so the nonlocal form reproduces it by construction; a dipolar term, a k-dependent damping (which enters the inertial coefficient in the convention of [19], C-001, and which the paper itself calls established), hybridization and instrument effects are not excluded; [9] (C-004) derives nonlocal inertia for a light-driven chain with lattice-scale nonlocality and gives no 10 nm scale; [38] (C-003) predicts no enhancement. Narrower statement that stands: if the curvature is real, a k-dependent inertial parameter with ℓη ≈ 10 nm can describe it. Resolution: the dependence of the curvature on thickness, material or damping, and the control data.

#### I-6: "A route to terahertz wave functionality" is a prospect (F-04)

Evidence: only thermal detection by BLS is shown; no excitation by a signal, no transport, no device, and the decay length of 50 to 75 nm (I-2) is not mentioned. Narrower statement that stands: BLS can detect thermally excited inertial magnons at finite k in Py. Resolution: driven excitation and detection at finite k and a measured propagation length.

## 4. Minor and cosmetic points

- A-03: polarization selection against phonons is asserted; no polarization-resolved spectrum or settings (Minor).
- B-02: "several orders of magnitude" stronger than precessional modes is not shown on a common scale (Minor).
- B-05: the fit band of Fig. 1c is unspecified and misses the end points (Minor). B-06: priority is hedged and checked only against [19] (Minor).
- D-01: the parabolic form is not distinguished from a linear form; the fit has no uncertainty (Minor). D-03: dipolar contribution asserted "minuscule"; a rough estimate gives up to about 10% of the effect (Minor). D-04: Dω not shown and 1.8 times larger on a face-value reading of Fig. 1b (Minor). D-07: the comparison with antiferromagnetic magnons leaves out propagation distance (Minor).
- E-02: [9] is a light-driven chain model (Minor). E-05: ℓη ≈ 10 nm on refit against a stated 10 to 20 nm (Minor). E-07: retardation and environment coupling are discussed, not measured (Minor).
- F-03, F-05, F-06: priority, bandwidth and directional transport are prospects (Minor).
- Fig. 1: wave vector, field and sample of panels 1b, 1d and 1e are not stated; the peak in Fig. 1e (about 500 GHz) differs from 1d (about 522 GHz) without comment; the fitted curves of Fig. 1d for Stokes(+H) and anti-Stokes(−H) are identical in shape. Fig. 1c has no error bars. Stokes frequencies are above anti-Stokes at all seven k by 3.6 GHz on average.
- The data statement is "on reasonable request"; there is no supplementary material.
- No text addressed to a reviewer or to an AI system was found.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Read in full (arXiv versions): [19] (supports the statement made; notes a linewidth of 0.5 to 0.6 THz and no field dependence to 100 mT), [25] (supports the sign and order of magnitude of the field shift; not the quantitative fit), [38] (supports the exchange baseline), [9] (supports in part: a model with nonlocal inertia, not a film result or a length scale), [32] (supports in part: elliptical polarization and nutation waves; no film geometry). Abstract only: [33] (could not judge from the abstract, unverified; the abstract suggests an absorption and polarization origin of the asymmetry), [14] (could not judge from the abstract, unverified), [37] and [36] (confirmed at abstract level for the velocities the review quotes; as support for the paper's comparison, in part: comparable velocities, not comparable propagation). An uncited paper (C-010, full text) predicts nutation surface waves in films as backward waves of low group velocity in the magnetostatic limit; it is relevant to Eq. 2 and the dipolar term. References [1] to [8], [10] to [13], [15] to [18], [20] to [31], [34], [35], [39] to [51] were not opened beyond their records. All 46 records with identifiers match their reference text; [37] carries an erratum.

## 7. Methods

BLS: standard technique, k from the incidence angle within the allowed range, but laser power, aperture, calibration and mirror-spacing independence are not stated (Topic 1). Samples: one film and one undocumented control (Topic 2). Field fit: monotonic and large, quantitative agreement not shown (Topic 3). Fitting: the dispersion is well above the noise; the functional form and the uncertainty of the curvature are not given (Topic 4). Baseline: the stiffness is not shown (Topic 5). Theory: algebra checked and correct; Eq. 2 and the dipolar terms are not derived (Topic 6). Controls: the k ∥ M null and the field dependence are sound; the control sample and polarization tests are not shown (Topic 7). Availability: on request only (Topic 8).

## 8. What would settle the open questions

Smallest set that resolves the six Major issues (marked *): 

1. * The control-film data: spectra, field dependence, f(k), asymmetry (I-1, I-4).
2. * A propagation length, or a decay-length estimate from a width analysis separating homogeneous and inhomogeneous broadening (I-2, I-6).
3. * The calculated mode profile and BLS cross-section for the 50 nm film, with the asymmetry measured against k (I-3).
4. * The fit parameters of Fig. 1c and the fit of Fig. 2a with uncertainty, plus the extraction of Dω from the standing waves of Fig. 1b (I-1, I-4).
5. A repeat of f(k) at a second laser wavelength and a different power, and at two mirror spacings (I-1, I-4).
6. The dependence of the curvature on thickness, material or damping, to separate nonlocal inertia from dipolar and damping contributions (I-5).
7. A dipole-exchange calculation of the dispersion (I-4, I-5).
8. Deposit of the spectra (all issues).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: "a pronounced peak around 0.5 THz" | established |
| B-09: peak identified with the inertial mode | established in part |
| C-01: "propagating inertial spin waves" | established in part |
| C-04: field-reversible Stokes/anti-Stokes asymmetry | established |
| C-05: "chiral surface waves with field-reversible nonreciprocity" | established in part |
| D-05: group velocity "about two orders of magnitude" above exchange | established in part |
| E-03: "a nonlocal contribution to spin inertia" | established in part |
| F-04: "route to terahertz wave functionality" | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample description | 1 | Supported | none | Medium |
| A-02 | Wave vector from incidence angle | 1 | Supported | none | High |
| A-03 | Phonon suppression by polarization selection | 2 | Partially Supported | Minor | Medium |
| B-01 | A pronounced peak around 0.5 THz | 2 | Supported | none | High |
| B-02 | Intensity several orders of magnitude above precessional modes | 2 | Unsupported | Minor | Medium |
| B-03 | Not precessional dynamics | 2 | Supported | none | Medium |
| B-04 | The peak blue-shifts with field | 2 | Supported | none | High |
| B-05 | Agreement with the secular equation | 2 | Partially Supported | Minor | Medium |
| B-06 | First direct measurement of the field dependence | 2 | Partially Supported | Minor | Low |
| B-07 | Field dependence rules out acoustic waves | 1 | Supported | none | Medium |
| B-08 | Control sample shows the same peak | 2 | Unsupported | Major | Medium |
| B-09 | The peak is the inertial mode | 2 | Partially Supported | Major | Medium |
| B-10 | Frequency close to the mode seen in [19] | 1 | Supported | none | High |
| C-01 | Propagating inertial spin waves | 3 | Partially Supported | Major | Medium |
| C-02 | The peak persists at larger k, so it carries momentum | 2 | Supported | none | Medium |
| C-03 | An independent higher-frequency branch | 2 | Supported | none | Medium |
| C-04 | Field-reversible Stokes/anti-Stokes asymmetry | 2 | Supported | none | High |
| C-05 | Chiral surface waves with field-reversible nonreciprocity | 2 | Partially Supported | Major | Medium |
| C-06 | Inertial Damon-Eshbach-type localization at the surfaces | 2 | Unsupported | Major | Medium |
| C-07 | The asymmetry directly corroborates the surface localization | 2 | Partially Supported | Major | Medium |
| C-08 | The asymmetry increases with wave vector | 2 | Unsupported | Major | Medium |
| C-09 | No asymmetry for k parallel to M | 2 | Supported | none | High |
| D-01 | The frequency rises with k and follows a parabola | 2 | Partially Supported | Minor | Medium |
| D-02 | Stokes and anti-Stokes dispersions are nearly the same | 2 | Supported | none | Medium |
| D-03 | Dipolar interaction has a minuscule effect on the frequency | 2 | Partially Supported | Minor | Medium |
| D-04 | Exchange stiffness of the samples | 1 | Partially Supported | Minor | Low |
| D-05 | Group velocity about two orders of magnitude above the exchange expectation | 3 | Partially Supported | Major | Medium |
| D-06 | Control sample shows a similar enhancement | 2 | Unsupported | Major | Medium |
| D-07 | Velocities comparable to antiferromagnetic magnons | 2 | Partially Supported | Minor | Medium |
| E-01 | Current theory does not account for the enhancement | 2 | Supported | none | Medium |
| E-02 | Nonlocal inertia derived microscopically | 2 | Partially Supported | Minor | Medium |
| E-03 | The enhancement points to a nonlocal contribution to spin inertia | 3 | Partially Supported | Major | Medium |
| E-04 | The extracted η2 is negative | 2 | Supported | none | Medium |
| E-05 | ℓη of 10 to 20 nm | 2 | Partially Supported | Minor | Medium |
| E-06 | A modest variation of the inertial parameter | 1 | Supported | none | Medium |
| E-07 | Retarded and spatially nonlocal coupling to the environment | 3 | Unsupported | Minor | Medium |
| F-01 | Ferromagnetic magnonics is limited to GHz | 1 | Supported | none | Medium |
| F-02 | Inertial mode previously observed only in the uniform limit | 2 | Supported | none | Medium |
| F-03 | First observation by BLS; BLS as a versatile probe | 2 | Partially Supported | Minor | Low |
| F-04 | A route to terahertz wave functionality | 3 | Partially Supported | Major | Medium |
| F-05 | Short transit times and large bandwidth | 2 | Unsupported | Minor | Medium |
| F-06 | Directional transport enabled by the nonreciprocity | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. Neeraj et al., Inertial spin dynamics in ferromagnets, Nat. Phys. 17, 245 (2021), doi:10.1038/s41567-020-01040-y; read as arXiv:1910.11284 | full text (preprint) | confirmed (used for B-09, B-10, F-02) |
| C-002 | M. Cherkasskii et al., Phys. Rev. B 106, 054428 (2022), doi:10.1103/physrevb.106.054428; read as arXiv:2204.11057 | full text (preprint) | confirmed (it supports the sign and size of the field shift, which is what the review attributes to it; not the fit) |
| C-003 | R. Mondal and L. Rózsa, Phys. Rev. B 106, 134422 (2022), doi:10.1103/physrevb.106.134422; read as arXiv:2208.00131 v1 | full text (preprint) | confirmed |
| C-004 | F. Reyes-Osorio and B. K. Nikolić, Phys. Rev. Lett. 135, 246701 (2025), doi:10.1103/sl4k-pcvq; read as arXiv:2504.17769 v2 | full text (preprint) | confirmed (a light-driven chain model, as the review states) |
| C-005 | S. V. Titov et al., Phys. Rev. B 105, 214414 (2022), doi:10.1103/physrevb.105.214414; read as arXiv:2112.12503 v3 | full text (preprint) | confirmed (the review attributes only the unbounded-medium theory and the elliptical polarization to it) |
| C-006 | R. E. Camley et al., Phys. Rev. B 26, 2609 (1982), doi:10.1103/physrevb.26.2609 | abstract | unverified (abstract only) |
| C-007 | R. Rodriguez et al., Phys. Rev. Lett. 132, 246701 (2024), doi:10.1103/physrevlett.132.246701 | abstract | unverified (abstract only) |
| C-008 | H. Wang et al., Phys. Rev. Lett. 130, 096701 (2023), doi:10.1103/physrevlett.130.096701 | abstract | confirmed (the abstract gives the velocity and the 10 µm propagation the review uses); erratum PRL 131, 079903, content not seen |
| C-009 | M. Hamdi et al., Phys. Rev. Mater. 7, 054407 (2023), doi:10.1103/physrevmaterials.7.054407 | abstract | confirmed (the abstract gives the velocities the review uses) |
| C-010 | M. Cherkasskii, M. Farle, A. Semisalova, Phys. Rev. B 103, 174435 (2021), doi:10.1103/physrevb.103.174435; read as arXiv:2103.07864 | full text (preprint) | confirmed (cited in the review only; not cited by the paper) |
| C-011 | Demokritov, Hillebrands, Slavin, Phys. Rep. 348, 441 (2001), doi:10.1016/s0370-1573(00)00116-2 | metadata | unverified (checklist benchmark P-23) |
| C-012 | Scarponi et al., Phys. Rev. X 7, 031015 (2017), doi:10.1103/physrevx.7.031015 | metadata | unverified (benchmark P-24) |
| C-013 | JCGM 100:2008, doi:10.59161/JCGM100-2008E | none | unverified (benchmark P-28) |
| C-014 | Kalinikos and Slavin, J. Phys. C 19, 7013 (1986), doi:10.1088/0022-3719/19/35/014 | metadata | unverified (benchmark P-29, P-30) |
| C-015 | Wilkinson et al., Sci. Data 3, 160018 (2016), doi:10.1038/sdata.2016.18 | none | unverified (benchmark of card C-AVAILABILITY) |
| C-016 | Munafò et al., Nat. Hum. Behav. 1, 0021 (2017), doi:10.1038/s41562-016-0021 | none | unverified (benchmark of card C-AVAILABILITY) |

## Appendix C: Limits of this review

- Not opened beyond their bibliographic records: [1] to [8], [10] to [13], [15] to [18], [20] to [31], [34], [35], [39] to [51]; of these [20], [11] (prior observations), [31] (nonreciprocal inertial waves), [34] (asymmetry against k) and [39] to [42] bear on claims. [14], [33], [36] and [37] were read as abstracts only; the full text of [33] would decide how the Stokes/anti-Stokes asymmetry is attributed. Published versions of [19], [25], [38], [9], [32] were not opened; the arXiv versions were read.
- All values read off figures were read from 300 to 500 dpi crops with the uncertainties stated in 00_extraction.md; the refit in D-01 and the estimates of decay length, standing-wave stiffness, dipolar scale and exchange-standing-wave mode number are my own calculations from those values and from the standard constants stated; they are not from the authors' data.
- Missing from the paper: control-sample data, the derivation of Eq. 2, wave vector, field and sample for several panels, fit parameters, any propagation-length estimate. No supplementary material exists, so none was looked for beyond the arXiv page.
- The comparison in B-06 and F-03 (priority) is limited to the sources opened and one web search.
- Phases 0 to 6 were run by a single agent in one context, without sub-agents; Phase 7 was done by a separate agent that had the phase files and not the reasoning behind them (`07_verification.md`).
