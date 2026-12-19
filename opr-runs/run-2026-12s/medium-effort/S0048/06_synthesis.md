# Review of "Interplay of spin-lattice and electronic coupling far above Neel ordering in 2D antiferromagnetic CrPS4 and its interface manifestation"

| | |
|---|---|
| Paper | arXiv:2609.11203, v2 (15 Sep 2026) |
| Notices on the paper | none found (arXiv listing opened 2026-12-19) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: medium |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports temperature-dependent Raman, magnetisation, transport, photoconductivity, photoluminescence and XAS data on CrPS4 and Raman data on a CrPS4/In2Se3 heterostructure, and concludes that short-range magnetic correlations induce a local lattice distortion below T* ~ 120 K that couples spin, phonon and electronic degrees of freedom and acts across the interface on In2Se3. The measurements show real features between about 100 and 170 K in several properties (a Curie-Weiss departure, phonon-frequency departures in some Cr-related modes, a plateau in R(T), a photocurrent crossover, a step in a PL intensity ratio). They do not show that these have a common onset, that the phonon anomalies are of spin origin, that a local distortion exists, or that the In2Se3 layer is affected by the magnetism of CrPS4. The most important reason is that each anomaly is defined by eye against a baseline whose fit range is not given, the T* assigned to the different properties ranges from 110 to 150 K, and the heterostructure result has no non-magnetic control and arises in part from the fit baseline.

**In plain language.** The authors cooled a magnetic layered crystal and looked at how its vibrations, light emission and electrical behaviour change. They see changes around 100 to 170 K, well above the temperature (38 K) where the magnetism orders, and say these changes share one cause: small magnetic correlations that distort the crystal. The data are consistent with something happening in that temperature range, but they do not tell us that it is one process, nor what causes it. A second experiment stacks the crystal under a nonmagnetic ferroelectric layer and reports that the top layer feels the magnetism; the differences seen are tiny and no comparison stack without magnetism was made.

## 2. What the paper establishes

- The sample is an ordered CrPS4 crystal with (00l) orientation and TN near 38 K (A-01, A-03; A-02 for orientation only).
- 1/chi departs from a high-temperature Curie-Weiss line below about 120-130 K (A-04); short-range correlations above TN are credible and are supported to ~100 K by an independent mPDF study (C-001) (A-05, in part).
- Several Cr-related Raman modes (B1, B3, A3, B4 clearly; A5, B6, A7, maybe B2 by ~0.1 cm-1) depart from an extrapolated anharmonic baseline below about 100-130 K, while the P-S modes A8, A9 do not (B-02, B-03, B-07, in part); no new Raman modes appear (B-01). An anomalous b lattice parameter with a minimum near 140 K is documented independently in the full text of [29] (C-002). The Raman data are taken densely with error bars and stated resolution, which makes the departures visible.
- R(T) has a plateau near 105-135 K and flattens below ~35 K (C-01). The photocurrent at -10 V has a broad maximum near 150 K and a low plateau below ~40 K, with raw I-V curves given (C-02, in part).
- The PL shows a resolved vibronic-like structure below ~150 K, and the ratio I(0-1)/I(0-0) steps from ~0.8 to ~0.25 between 140 and 170 K; the 120 K decomposition is internally coherent (D-02, D-03, in part).
- The isolated In2Se3 region follows an anharmonic model over 10-300 K (F-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The heterostructure results are attributed to magnetic proximity without a control (F-06, F-07, F-08)

The claim that the In2Se3 lattice dynamics are modified by the magnetic anomaly of CrPS4 rests on one heterostructure, with the isolated In2Se3 region on SiO2 as the only reference. No non-magnetic partner flake is measured, so strain, differential thermal contraction, laser heating and fit artefacts are not separated from a magnetic effect (Sec. 4, pp. 11-14; Methods p. 3). The coincidence of the departures with TN does not discriminate, because CrPS4 has lattice anomalies at TN itself: a cell-volume minimum at 38 K in the full text of [29] (C-002) and Cr-Cr distance anomalies in [59] (C-001). The In2Se3 layer is ~96 nm thick (Fig. 6c), whereas an interface effect reaches a few van der Waals layers; for an assumed coupling range of ~1.5 nm the interface is ~1.6% of the layer, an estimate that shows the probed signal is dominated by material far from the interface. The frequency departures are ~0.1-0.2 cm-1, 1-2 error bars (Fig. 7), and the paper itself calls the E-mode deviation at T* "marginal" (p. 12). What would resolve it: the same experiment on In2Se3 over a non-magnetic flake of the same thickness, several devices, and a thickness series.

### 3.2 Major

#### I-2: Heterostructure linewidth anomaly arises from the fit baseline (F-05)

In Fig. 8, isolated and heterostructure linewidths agree at low temperature in both modes and the 104 cm-1 data are indistinguishable (8b against 8d; re-read at 500 dpi in Phase 7). The "deviation" arises because the heterostructure fit curves end at lower low-temperature limits (~1.2 against ~2.0 cm-1, ~0.87 against ~1.15 cm-1) with the fit range unstated. Resolved by a joint fit with common parameters and several spots.

#### I-3: The Raman anomaly is defined by eye against a baseline, and a lattice origin is not excluded (B-03)

T* is the point where the data leave an anharmonic fit whose range is not given (the text says only that it "matches well up to 130 K", p. 5). The low-temperature departures are large (A3 +3.8 cm-1, B3 -0.6, B1 -0.3, Fig. 2), but their onset at 100-120 K is ~0.1 cm-1 and is read by eye; in Fig. S5 (p. 21, re-read at 400-800 dpi) A5, B6 and A7 also lie ~0.1-0.15 cm-1 below their baselines at 45-100 K, and so does the PS4 mode B5, so the split between CrS6 and PS4 modes is clean only for A8 and A9. The spin-phonon curves in Fig. S6 run to ~95-100 K while Eq. 3 vanishes at TN. No thermal-expansion term is included although a lattice anomaly near 130-140 K is the premise of the paper (p. 14): the full text of [29] (C-002, arXiv preprint) reports a b-parameter minimum at 140 K and models Raman shifts above TN as "primarily of structural origin". Resolved by a table of all 19 modes with fit ranges, an objective change-point analysis of T* with uncertainty, a quasi-harmonic term from measured lattice parameters, and a field-dependence of the anomaly.

#### I-4: No direct evidence for a local CrS6 distortion or for the causal chain spin, lattice, phonon (B-04, E-02)

The paper has no diffraction, EXAFS or pair-distribution data at T*; the support is the Raman anomalies, a lattice minimum cited from [29] (140 K in the arXiv preprint, read in full, C-002; the paper says ~130 K), and two XAS spectra (C-03). [29] ascribes the b anomaly to magnetostriction, lattice dynamics and/or crystal-field effects in the average structure, not to a CrS6 distortion. The cited mPDF study (C-001) shows correlations to ~100 K and Cr-Cr anomalies at TN. The order of cause and effect is not tested; the lattice anomaly could be primary. Resolved by a local-structure measurement at 80-160 K and field or strain tuning of the Raman anomaly.

#### I-5: The photoconductivity feature is a broad crossover in a contact-limited measurement (C-02)

A 12-point smoothed curve with a maximum near 150 K, from two-probe, strongly non-linear I-V curves at 2 mW; the "T*" marker in the panel is at 150 K, not 120 K (Fig. 4b, Fig. S7). The steepest change is between 70 and 100 K, and there is no point between 100 and 150 K. Resolved by a contact-independent measurement at fine temperature steps.

#### I-6: The PL step and the electron-phonon argument (D-02, E-03)

The step in S lies at 140-170 K; above it S is computed from two Gaussian components ~87 meV apart and not from the same progression (Fig. 5e); thermal broadening and a change of radiative channel are not excluded, and the full text of [31] (C-008) reports exactly such a switch, from resolved 2E phosphorescence (dominant below 100 K, negligible above 150 K) to broad 4T2 fluorescence, with a ~10 meV activation barrier. PL methods are missing. The link from S to an enhanced electron-phonon coupling caused by a distortion rests on a formula with no measured Delta r. Resolved by replicated PL with uncertainty, a common model across temperature, and resonant or polarised Raman.

#### I-7: The unifying claim of one coupled state outruns the evidence (E-01, E-04)

T* is 120 K in Raman and magnetisation, ~135 K in R(T), ~150 K in the photocurrent and S panels and ~110 K in Fig. 8, none with an uncertainty; all measurements come from one crystal batch and one device. A common onset and a link between properties in one experiment are not shown. Resolved by quantified onset temperatures and replication.

## 4. Minor and cosmetic points

- A-02: XRD shows orientation, not crystal quality; A-05: the Curie-Weiss fit range and parameters are not given.
- B-02: the CrS6-versus-PS4 split of the Raman anomalies is clean only for A8 and A9 (B5 also departs), with onset departures of 0.1-0.2 cm-1 and no fit uncertainties.
- B-05: Table 1 has 12 of 19 modes, no units, exponent, range or uncertainty, and values from ~25% below to ~40% above those implied by the Fig. S6 intercepts (A3, B1, B4, A11 low; A6 high). B-06: "A3 is the largest" holds among the listed modes only, and Table S1 labels A3 "in-plane Cr-S breathing".
- D-04: the 29 meV spacing is compatible with B4, but [31] (C-008, full text) assigns a ~32 meV spacing to a mode at 256.6 cm-1 (B5 here, a P-S mode), so "confirming" B4 is too strong. F-02: two unquantified 0.3 cm-1 shifts do not "establish the coupling" (the interface claims rest on the temperature series, not on them).
- B-07: the A3 width is too noisy to show a deviation; D-03: most points of the S curve have no visible error bar; F-01, F-04: shifts of 0.1-0.3 cm-1 given without uncertainties.
- C-03: the XAS "low temperature" is not measured and no spectrum is at T*; C-04: the structure-transport link is asserted; F-09: vague novelty statement; E-05: "unexplored" is too strong given [29] (C-002), which reports and discusses the b-lattice anomaly.
- Inconsistencies: TN 38 K (abstract), ~40 K (caption); T* marked at 110-150 K in different figures; "234 cm-1" (p. 15) against 231 cm-1 (Table S1) for B4; Methods mention In2Se3 STEM but the shown STEM is of CrPS4; Methods give R(T) from 300 K, data end at ~270 K; reference [60] has a different title in its arXiv record; there is no data and code availability statement.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Opened in full: [59] (C-001), which supports persistent short-range correlations above TN to ~100 K but not a 120 K onset or any phonon effect; [29] (C-002), read in Phase 7 as the full text of its arXiv preprint (arXiv:2407.17912; the published version was not opened), which documents a b-parameter minimum at 140 K (the paper says ~130 K) and models Raman shifts above TN as primarily structural; [31] (C-008), read in Phase 7 as the full text of its arXiv version, which supports the 2E to 4A2 assignment, the phosphorescence-to-fluorescence switch at 100-150 K and a ~32 meV spacing assigned to a mode at 256.6 cm-1. Opened at abstract level only: [30] (C-003, the abstract does not settle what it is cited for; unverified), [24] (C-004, supports TN = 38 K), [60] (C-005, title differs from the paper's). Record checked only: [45] (C-006), [48] (C-007), [62] (C-009), [28] (C-010), [46] (C-011) and [47] (C-012); no record found for [49] (C-013) and [58] (C-014). Not opened: [50], [51], [55]-[57], [61] and the other background references.

## 7. Methods

Dense temperature stepping with error bars on Raman frequencies, stated spectral resolution and laser powers, raw I-V curves and raw spectra in the supplement, and an internally coherent PL decomposition at 120 K are sound. Gaps are the unstated fit ranges and baselines (Topic 1), the order-parameter form (Topic 2), a single run, two-probe photoconductivity (Topic 3), missing PL methods and uncertainty on S (Topic 4), no control layer and no replication of the heterostructure (Topic 5), and no data availability statement (Topic 7). Details are in `05_methods.md`.

## 8. What would settle the open questions

1. In2Se3 stacked on a non-magnetic flake of the same thickness, several devices, a joint fit with common parameters (settles I-1, I-2; smallest set to resolve the Critical finding).
2. Raman of all 19 modes with fit ranges, a change-point analysis of T* with uncertainty, a quasi-harmonic term from measured lattice parameters, and field dependence at 60-130 K (I-3, I-4).
3. Local structure (diffraction or EXAFS) at 80-160 K (I-4).
4. Photoconductivity in a contact-independent geometry at 5 K steps across 90-170 K; warming and cooling R(T) on several devices (I-5).
5. Replicated PL with uncertainties and a common model, plus resonant or polarised Raman for the mode assignment (I-6).
6. Quantified onset temperatures with uncertainty from one geometry, and replication on several crystals (I-7).
7. A statement of data availability and the raw spectra and fit tables (all).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: Raman reveals spin-phonon coupling persisting up to T* | established in part |
| B-04: local isostructural distortion around T* | established in part |
| C-01: R(T) anomalies at T* and TN | established |
| C-02: photoconductivity anomaly at T* | established in part |
| D-02: vibronic progression suggests stronger electron-phonon coupling around T* | established in part |
| E-01: single spin-phonon-electronic state far above TN | established in part |
| E-02: spin-phonon coupling originates from short-range-correlation-induced lattice distortion | established in part |
| E-03: distortions enhance the electron-phonon interaction | established in part |
| E-04: robust multifunctional correlations above TN | established in part |
| F-06: In2Se3 anomalies due to a proximity effect | not established |
| F-07: CrPS4 anomaly influences the adjacent In2Se3 | not established |
| F-08: In2Se3 lattice dynamics significantly modified, coupled dynamics at T* | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | STEM shows an ordered structure | 1 | Supported |  | High |
| A-02 | Out-of-plane XRD | 1 | Partially Supported | Minor | High |
| A-03 | TN from susceptibility | 1 | Supported |  | High |
| A-04 | 1/chi departs from the Curie-Weiss line | 1 | Supported |  | Medium |
| A-05 | Short-range spin order from the 1/chi deviation | 2 | Partially Supported | Minor | Medium |
| B-01 | No new Raman modes | 1 | Supported |  | Medium |
| B-02 | CrS6-related modes deviate at T*, PS4 modes only at TN | 2 | Partially Supported | Minor | Medium |
| B-03 | Spin-phonon coupling persists up to T* | 2 | Partially Supported | Major | Medium |
| B-04 | Local isostructural distortion of the CrS6 octahedra | 2 | Partially Supported | Major | Medium |
| B-05 | Spin-phonon coupling constants in Table 1 | 2 | Partially Supported | Minor | Medium |
| B-06 | A3 has the largest coupling | 2 | Partially Supported | Minor | Medium |
| B-07 | Linewidth deviations at T* | 2 | Partially Supported | Minor | Medium |
| C-01 | Two anomalies in R(T) | 2 | Supported |  | Medium |
| C-02 | Photoconductivity anomalies at T* and TN | 2 | Partially Supported | Major | Medium |
| C-03 | XAS line-shape change | 2 | Unsupported | Minor | High |
| C-04 | Octahedral distortion modifies hopping and transport | 2 | Unsupported | Minor | High |
| D-01 | PL assignment | 1 | Supported |  | High |
| D-02 | Vibronic progression shows strengthened electron-phonon coupling around T* | 2 | Partially Supported | Major | Medium |
| D-03 | Sudden rise of S | 2 | Partially Supported | Minor | Medium |
| D-04 | The 29 meV spacing identifies B4 as the vibronic mode | 2 | Unsupported | Minor | Medium |
| E-01 | A single coupled spin-phonon-electronic state far above TN | 3 | Partially Supported | Major | Medium |
| E-02 | Origin of spin-phonon coupling in local lattice distortions induced by short-range correlations | 3 | Partially Supported | Major | Medium |
| E-03 | Distortions enhance the electron-phonon interaction | 3 | Partially Supported | Major | Medium |
| E-04 | Robust multifunctional correlations | 3 | Partially Supported | Major | Medium |
| E-05 | The origin of the 120-140 K anomaly is unexplored | 1 | Partially Supported | Minor | Medium |
| F-01 | Mode positions in heterostructure versus isolated layer | 1 | Partially Supported | Minor | Medium |
| F-02 | The shifts establish coupling between the layers | 2 | Unsupported | Minor | Medium |
| F-03 | Isolated In2Se3 follows the anharmonic model | 1 | Supported |  | Medium |
| F-04 | Heterostructure mode frequencies deviate at TN | 2 | Partially Supported | Minor | Medium |
| F-05 | Heterostructure linewidth deviations from T* | 2 | Partially Supported | Major | Medium |
| F-06 | Anomalies due to a magnetic proximity effect | 3 | Unsupported | Critical | Medium |
| F-07 | CrPS4 anomaly influences the adjacent In2Se3 | 3 | Unsupported | Critical | Medium |
| F-08 | Lattice dynamics of In2Se3 significantly modified; coupled dynamics at T* | 2 | Partially Supported | Major | Medium |
| F-09 | Novelty of interfacial effect | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. Baral, H. O. Jeschke, I. I. Mazin, J. Liu, D. Mandrus, S. Calder, Correlation-Driven Spin Reorientation via | full_text | confirmed |
| C-002 | T. Fas et al., Direct Optical Probing of the Magnetic Properties of the Layered Antiferromagnet CrPS4, Advance | full_text | confirmed |
| C-003 | A. K. Budniak et al., Exfoliated CrPS4 with Promising Photoconductivity, Small 16, 1905924 (2020) | abstract | unverified |
| C-004 | Y. Peng et al., Magnetic Structure and Metamagnetic Transitions in the Van Der Waals Antiferromagnet CrPS4, Ad | abstract | confirmed |
| C-005 | G. Buccoliero et al., Ligand Mediated Magnetic Coupling Across Metamagnetic Transitions in CrPS4, arXiv:2602.1 | abstract | confirmed |
| C-006 | M. Balkanski, R. F. Wallis, E. Haro, Anharmonic effects in light scattering due to optical phonons in silicon, | metadata | unverified |
| C-007 | E. Granado et al., Magnetic ordering effects in the Raman spectra of La1-xMn1-xO3, Physical Review B 60, 11879 | metadata | unverified |
| C-008 | S. Kim et al., Photoluminescence Path Bifurcations by Spin Flip in Two-dimensional CrPS4, ACS Nano 16, 16385 ( | full_text | confirmed |
| C-009 | K. Huang and A. Rhys, Theory of Light Absorption and Non-radiative Transitions in F-centres, Proceedings of th | metadata | unverified |
| C-010 | J. Pandey et al., Spin-phonon Coupling and Magnetic Ordering in Layered CrPS4, ACS Applied Materials & Interfa | metadata | unverified |
| C-011 | P. G. Klemens, Anharmonic decay of optical phonons, Physical Review 148, 845 (1966) | metadata | unverified |
| C-012 | A. Ghosh et al., Spin-phonon coupling and magnon scattering in few-layer antiferromagnetic FePS3, Physical Rev | metadata | unverified |
| C-013 | D. J. Lockwood, M. G. Cottam, The spin-phonon interaction in FeF2 and MnF2 studied by Raman spectroscopy, Jour | none | unverified |
| C-014 | D. Jangra et al., Anisotropic Light-matter Interaction in alpha-In2Se3: Wavelength-dependent Study, ACS Applie | none | unverified |

## Appendix C: Limits of this review

- The full texts of the published versions of [29] and [31] were not opened; their arXiv versions were read in Phase 7 (C-002, C-008) and values may differ in print. The full texts of [30], [28], [55], [58] and the spin-phonon method papers [47]-[51] were not opened (paywall, no open copy or no identifier): statements resting on them are marked unverified or abstract-level.
- Values read from plots carry reading uncertainties of the order of the point size (stated where used); no numerical data were supplied. The Phase 7 re-reading of Fig. S5 and S6 corrected two readings of Phase 4 (modes A5, B6, A7; the extent of the Fig. S6 curves).
- I did not see raw spectra or fit tables; fit ranges are unknown, so statements about baselines are read from the plotted curves.
- No outside source was opened on magnetic proximity effects on phonons of a non-magnetic layer; the reasoning on probed depth is an order-of-magnitude estimate with a stated assumption.
- The symmetry argument in D-04 is my reasoning, not a verified result.
