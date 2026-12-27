# Review of "Interplay of spin-lattice and electronic coupling far above Neel ordering in 2D antiferromagnetic CrPS4 and its interface manifestation"

| | |
|---|---|
| Paper | arXiv:2609.11203, version v2 (15 September 2026) |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: medium |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that in the layered antiferromagnet CrPS4 (TN ≈ 38 K) several properties change near a temperature T* ≈ 120 K: selected Raman phonons depart from a smooth "anharmonic" trend, 1/χ leaves a Curie-Weiss line, the resistance and photocurrent change, and the photoluminescence develops vibronic structure. It attributes all of this to short-range spin correlations that distort the CrS6 octahedra and strengthen electron-phonon coupling, and it reports that the anomaly is passed on to an adjacent In2Se3 layer in a heterostructure. The observations in CrPS4 largely hold in a narrower form: several phonon modes do show anomalies setting in at about 110 ± 15 K, and the other probes do change somewhere between 100 and 170 K. The interpretation does not hold as written: the spin origin, the lattice distortion and the enhanced electron-phonon coupling are inferred, not measured, and the probes do not agree on one temperature (T* is drawn at 110, 120, 133, 140 and 150 K in different figures). The heterostructure result does not stand. The single most important reason is in the paper's own Figs. 7 and 8: below 110 K the In2Se3 linewidths measured on CrPS4 and on the isolated flake agree within their error bars and the frequencies within about 0.1 cm⁻¹ (apart from a constant offset in one mode), and the reported "anomaly" is the difference between two separately fitted baseline curves.

**In plain language.** The authors measured a magnetic layered crystal in several ways and found that a number of its properties change at roughly three times the temperature at which it becomes magnetically ordered. That part is reasonably well shown, although the changes are spread over a range of temperatures and not pinned to one. Their explanation, that small-scale magnetic order distorts the crystal and changes how electrons and vibrations interact, is a reasonable idea that the measurements do not test. Their further claim, that this behaviour spreads into a second material placed on top, is not supported: the second material behaves the same, within the scatter of the measurement, with and without the magnetic crystal underneath once the data are compared directly.

## 2. What the paper establishes

- **The material and its basic characterisation (A-01, A-02, A-04, A-05, C-02).** CrPS4 crystals were grown by a fully described vapour-transport route and identified consistently by 19 Raman modes, c-axis XRD reflections, atomic-resolution STEM and a susceptibility cusp at 37-40 K, in line with an independent report of TN ≈ 36 K [C-002]. A-03 holds for orientation and phase purity along the surface normal.
- **Mode-dependent phonon anomalies above TN (B-03, B-01 in part).** The low-frequency modes B1 and B3 soften on cooling below about 110 K, by 0.3 and 0.6 cm⁻¹, which is opposite to what anharmonicity gives and is visible in the raw points without any baseline; A3 departs by about 4 cm⁻¹; the PS4 breathing modes A8 and A9 change only near TN. The anomalies have opposite signs in different modes, which rules out a calibration or temperature drift. The onset is 110 ± 15 K. This is the paper's most solid new result.
- **No new Raman lines between 4 and 300 K (B-08)**, with the appropriately hedged inference that no symmetry-changing transition occurs.
- **A plateau in the resistance near 110-150 K and saturation below about 40 K (C-03)**, as an observation in one cooling run.
- **Resolved sub-structure in the PL on cooling (D-01)**, with a mean spacing near 29 meV at 120 K, which converts correctly to 234 cm⁻¹ (D-04 in part).
- **Room-temperature In2Se3 peak positions 0.3 cm⁻¹ higher on CrPS4 than on SiO2 (E-01)**, at the spots measured.
- **The existence of short-range ferromagnetic correlations above TN is supported by the cited mPDF preprint (F-03)** [C-005], whose full text shows the chain correlations up to 100 K.
- **Methods done well.** The supplementary material shows the raw spectra stacks (Figs. S4, S10, S11); an isolated In2Se3 reference was measured alongside the heterostructure, which is what allows the comparison in issue I-1; the photocurrent in Fig. 4b can be recomputed from Fig. S7; and the TN anomalies appearing at the nominal 35-45 K in the Raman run show that laser heating of the bulk crystal was small at low temperature.

## 3. Main problems

### 3.1 Critical

#### I-1: The heterostructure and the isolated In2Se3 flake show the same low-temperature data; the reported anomaly is a difference between fitted curves (E-04, E-05, E-06, E-07)

The abstract states that the In2Se3 lattice dynamics are "significantly modified across the magnetic anomaly of CrPS4" and that the paper "demonstrate[s]" an influence of the CrPS4 anomaly on the adjacent layer. The evidence is Fig. 7 (frequencies deviating from a curve below TN) and Fig. 8 (linewidths deviating from a curve below T*), each contrasted with an isolated In2Se3 flake that follows its own curve.

Read from the figures at 300 dpi, the linewidths of the two samples agree at every common temperature from 10 to 110 K: the mean difference (heterostructure minus isolated) is +0.04 cm⁻¹ for the 104 cm⁻¹ mode and +0.05 cm⁻¹ for the 90 cm⁻¹ mode, against error bars of 0.05-0.3 cm⁻¹ (table under E-05). The frequencies of the 27 and 104 cm⁻¹ modes agree within about ± 0.1 cm⁻¹ between 10 and 40 K, and for the 27 and 90 cm⁻¹ modes both samples flatten in the same way below about 30 K. One residual difference remains: the 104 cm⁻¹ mode keeps hardening down to 10 K on SiO2 and not on CrPS4, a relative change of about 0.15 cm⁻¹ in a single run that the other modes and the linewidths do not share and that the paper does not present as its evidence. What differs is the fitted curve: at 5 K the linewidth curves sit at 1.13 and 1.99 cm⁻¹ for the isolated flake and at 0.87 and 1.22 cm⁻¹ for the heterostructure. The isolated-flake curves were drawn through the low-temperature points; the heterostructure curves follow the larger high-temperature widths of the heterostructure (4.3-6.0 against 3.3-4.3 cm⁻¹ at 200-290 K for the 90 cm⁻¹ mode) and so extrapolate lower. Where the two samples clearly differ is therefore above about 150 K, not at TN or T*; the 104 cm⁻¹ linewidths agree within 0.15 cm⁻¹ at all temperatures, and there only the curves differ. None of the curves is Eq. 1 or Eq. 2 with the mode frequency (I-2).

Beyond this, there is one device, one spot of each kind and one run; the control differs from the test in substrate (SiO2 against CrPS4) as well as in magnetism; the CrPS4 modes of the 42 nm flake are not analysed; and the 96 nm In2Se3 thickness makes an interfacial effect on the whole Raman line hard to account for (E-07). The room-temperature shift of 0.3 cm⁻¹ offered as proof of interlayer coupling (E-02) disappears at low temperature.

What would resolve it: the difference between heterostructure and control, for each frequency and width, plotted against temperature with error bars; the same function and fit range for both; a control on a non-magnetic layered underlayer; a second device and an In2Se3 thickness series.

### 3.2 Major

#### I-2: The "anharmonic" baselines are not the stated equations, and the mode-selectivity rule does not hold across all modes (B-01, B-02)

All anomalies are measured from curves said to be Eq. 1 and Eq. 2. With ω taken as the mode frequency, the drawn curves are not those equations: for B1, Eq. 1 fitted to the curve's fall between 120 and 290 K requires a further rise of 0.16 cm⁻¹ below 120 K, where the curve rises 0.002 cm⁻¹; the curves are matched only with a free frequency of about 1360 cm⁻¹ (B1) and 800 cm⁻¹ (B3), above the highest phonon of the crystal; the linewidth curves have Γ(290 K)/Γ(5 K) of 2.5-2.8 where Eq. 2 fixes 9.5, 2.15 and 1.76. No parameters, definition of ω or fit range are given. The baselines are empirical, which leaves the large anomalies (B1, B3, A3) intact and the 0.1-0.3 cm⁻¹ ones dependent on an undisclosed choice. Separately, Fig. S5 shows a Cr-S octahedral breathing mode (A5) with no anomaly at T*, and P-S modes (A4, B5, A10) deviating well above TN, so the rule that CrS6 modes respond at T* and PS4 modes at TN, on which the structural interpretation leans, holds only for the six modes selected for Fig. 2. The linewidths said to deviate are 0.56-1.0 cm⁻¹ against a stated resolution of about 1 cm⁻¹ (B-07, Minor).

What would resolve it: fit parameters and ranges; fits with ω fixed at the mode frequency; Δω(T) for all 19 modes on one criterion; instrument-deconvolved widths.

#### I-3: The spin origin of the anomalies, the lattice distortion and the causal chain are inferred, not measured (B-04, B-09, F-01, F-02)

The paper moves from phonon anomalies that set in near 110 K to "spin-phonon coupling persisting up to T*", "local lattice distortion", and a causal sequence from spin correlations to distortion to enhanced electron-phonon coupling. No measurement separates a spin contribution to the phonon shifts from a lattice (quasi-harmonic) one: Eq. 3, the only quantitative link to magnetism, vanishes above TN, and the fits in Fig. S6 are run to about 100 K with an unstated "TN" (B-05). No structural quantity is measured against temperature; the Raman study is said to have "confirmed" an isostructural modification, where it shows the absence of a symmetry change and anomalies near the temperature of the b-axis minimum reported in [29], and cannot determine a distortion of the octahedra (B-09), and the two XAS spectra, with an unmeasured low temperature, cannot locate a change at T* (C-07). The magnetic evidence in the paper is a departure from a Curie-Weiss line whose parameters are not given and whose slope corresponds to about 0.94 μB per Cr, against 3.87 μB for Cr³⁺ (C-01). The probes place T* anywhere from 110 to 150 K. The cited literature supports the ingredients separately: ferromagnetic chain correlations up to 100 K [C-005], and a minimum of the b parameter at 140 K with a magnetoelastic account of it and of anomalous Raman shifts [C-004] (both read in full text in their arXiv versions). These make the proposal plausible; they are not measurements on these samples and do not show a local distortion. What stands is that several properties change between 100 and 170 K and that a common magnetic origin is a reasonable hypothesis.

What would resolve it: lattice parameters and Cr-S distances against temperature on the same crystal, used to subtract the quasi-harmonic shifts; Raman, PL and transport in a magnetic field between TN and T*; comparison of the phonon shifts with a measured spin correlation function.

#### I-4: The Huang-Rhys analysis does not establish stronger electron-phonon coupling around T* (D-02, D-03)

S is the ratio of two fitted Gaussians. Above about 170 K the spectrum is one broad band fitted with two broad components that are not identified as a zero-phonon line and its replica, so the step in S between 170 and 140 K coincides with a change of fitting model; between 140 and 40 K, where the progression is resolved, S is flat within its scatter (0.72-0.88). A progression becoming visible on cooling is what thermal narrowing gives at constant coupling. An earlier study reports that the CrPS4 emission "bifurcates into fluorescence and phosphorescence depending on thickness, temperature, and defect density" [C-003], an ordinary explanation for a band-shape change in this range that the paper does not test. The full text of that study places the change where the step in S lies: on cooling to 100 K the fluorescence band at 1.13 eV gives way to a multi-peak phosphorescence band near 1.3 eV, and the phosphorescence is "negligible above 150 K". The PL set-up is not described. The step is drawn at 140 K, not 120 K. The assignment of the 29 meV spacing to B4 (D-04, Minor) lacks an uncertainty and a symmetry argument.

What would resolve it: a single constrained Franck-Condon fit over the range where the zero-phonon line is resolved; PL lifetimes across 100-200 K; the PL method.

#### I-5: Transport and photocurrent changes are not located at T* (C-05)

The resistance plateau lies between 110 and 150 K in one cooling run; the photocurrent has no point between 100 and 150 K, and its T* line is at 150 K. The measured resistance rises only 5.4-fold from 270 to 40 K (an effective activation of 0.036 eV between 150 and 270 K, against the 0.166 eV reported for bulk crystals between 175 and 300 K [C-002]) and is flat below 40 K, so it is not ordinary activated bulk transport, and the explanation by reduced spin scattering (C-04, Minor) is not tested against leakage or contact limits.

What would resolve it: a second crystal with stated geometry, warming and cooling runs, and 5-10 K sampling of both quantities.

## 4. Minor and cosmetic points

- A-03: a θ-2θ scan shows orientation, not crystal quality; no rocking curve is given.
- B-03: the onset is 110 ± 15 K given 10-20 K steps; the text gives both 120 and 130 K; the B1 points above 120 K scatter by more than their error bars.
- B-05: Table 1 has no units or uncertainties and lists 12 of 19 modes; λS² reproduces the low-temperature Δω within 10-30% except for A6 (about 45%); the Eq. 3 fits vanish near 100 K, not at TN.
- B-06: A3 is the largest of the 12 tabulated modes; the decomposition of the broad A3 peak next to A2 is not shown.
- B-07: sub-wavenumber linewidths against a 1 cm⁻¹ resolution.
- C-01: Curie-Weiss parameters and fit range missing; implied moment about 0.94 μB per Cr; a departure below about 2θ is generic.
- C-04, C-06, C-07: mechanisms asserted for the resistance saturation, the photocurrent drop and the XAS difference without tests of ordinary alternatives; the XAS low temperature was "expected", not measured.
- D-04: spacing between fitted components ranges from 24 to 36 meV; A4 and B5 lie within 3 meV of 29 meV; ΔQ is written for a breathing coordinate while B4 is a B-symmetry shear mode; "ΔQ = √6 m Δr" is dimensionally inconsistent as printed; an earlier study assigns the same progression (spacing about 32 meV) to B7 at 256.6 cm⁻¹ [C-003].
- D-05: the full text of [30] was not reached; its abstract does not mention a Huang-Rhys factor (Cannot Evaluate).
- E-02, E-03: a 0.3 cm⁻¹ shift between two spots does not establish coupling; the isolated-flake baseline is a straight line to 10 K.
- F-04, F-05, F-06: the significance statement rests on I-1; "2D" refers to bulk crystals of a layered compound; "remain unaddressed" is too strong, since [29] itself offers a magnetoelastic explanation [C-004].
- Cosmetic: TN is given as 38 K and 40 K; "vibrionic" in the abstract; B4 is 231, 233.5 and 234 cm⁻¹ in different places; the label "C2" for the space group and "(00C)" for (00l); detached citation tags "[45,46]" (p. 5) and "[50]" (p. 6); most entries of the reference list are unnumbered and several lack page numbers; the title of [60] differs from the arXiv record; Fig. S5's caption says all panels show anomalies at T*; the paper has no PL methods paragraph and no data-availability statement.

## 5. Concerns raised at intake

Not applicable: this is a standard review and no concerns were given.

## 6. References

Six references were examined. Four were read in full text in their arXiv versions during verification ([29], [31], [52], [59]); [30] was read in abstract only and the text of [45] was not reached.

- [59] (arXiv:2605.16541): **Supports** its use: mPDF shows ferromagnetic intrachain correlations far above TN, up to 100 K.
- [31] (ACS Nano 2022): **Supports in part**: a fluorescence band at high temperature and a multi-peak phosphorescence band below about 100-150 K are confirmed; the figure of 130 K was not found in the source. It supplies an alternative the paper does not test (I-4) and a different mode assignment for the progression.
- [52] (J. Appl. Phys. 2016): **Supports in part**: semiconducting resistivity with Ea = 0.166 eV (fitted between 175 and 300 K), far stronger than the paper's own curve shows (I-5).
- [29] (Adv. Opt. Mater. 2025): **Supports in part**: the b parameter has a minimum at 140 K by powder diffraction (the paper says about 130 K), explained there by magnetoelastic coupling; the source reports no local rearrangement of the CrS6 octahedra.
- [30] (Small 2020): **Could not access** for the Huang-Rhys statement and the slope change of the absorption edge.
- [45] (Phys. Rev. B 1983): **Could not access**; record confirmed only.

Record checks: 11 of the paper's references were looked up by identifier and match, with a title difference for [60]. The remaining references carry no identifier in the paper's list and were not checked.

## 7. Methods

- **Anharmonic baseline (Topic 1): gap.** Empirical curves presented as a physical model; parameters and ranges undisclosed; decisive for all sub-0.3 cm⁻¹ effects and for the heterostructure.
- **Linewidths against resolution (Topic 2): gap.** Plotted widths as low as 0.56 cm⁻¹ against a stated 1 cm⁻¹ resolution.
- **Temperature sampling and T* (Topic 3): gap, partly mitigated.** T* spans 110-150 K across figures; heating in the bulk Raman run is shown to be small by the position of the TN anomalies.
- **Magnetometry (Topic 4): gap.** No Curie-Weiss parameters; implied moment about a quarter of the Cr³⁺ value.
- **Transport and photoconductivity (Topic 5): gap.** No geometry or repeats; temperature dependence not that of bulk activated transport.
- **PL and Huang-Rhys analysis (Topic 6): gap.** No set-up; fit model changes with temperature.
- **Heterostructure control (Topic 7): gap.** A reference flake was measured, which is good practice, but it differs in substrate and was analysed with a different baseline.
- **Structure and XAS (Topic 8): sound for identification, gap for distortion.** No structural data against temperature.
- **Replication, uncertainties, availability (Topic 9): gap.**

## 8. What would settle the open questions

1. **(Smallest set for the Critical finding.)** Plot, for each In2Se3 mode, the heterostructure value minus the isolated-flake value of frequency and width against temperature with error bars, using the existing data; refit both samples with one function and range. If no difference appears at TN or T*, the heterostructure claims fall; if one does, add a non-magnetic control underlayer and a second device.
2. Report all anharmonic fit parameters and windows; refit with ω fixed at the mode frequency; give Δω(T) for all 19 CrPS4 modes.
3. Measure lattice parameters and Cr-S distances from 60 to 200 K on the same crystals and subtract the quasi-harmonic shifts.
4. Raman, PL and resistance in a magnetic field between TN and T*.
5. A constrained Franck-Condon analysis of the PL below 140 K with uncertainties, PL lifetimes across 100-200 K, and the PL method.
6. Curie-Weiss parameters, mass normalisation and χT plot; transport on a second crystal with geometry and 5-10 K sampling of the photocurrent.
7. Instrument functions and deconvolved linewidths; repeat runs; deposited spectra.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: a short-range-correlation-driven coupled spin-phonon-electronic state far above TN is identified | established in part |
| B-04: Raman reveals spin-phonon coupling up to T* with local lattice distortion | established in part |
| D-03: vibronic progression shows stronger electron-phonon coupling around T* | established in part |
| C-05: transport and optoelectronic response change significantly at T* | established in part |
| F-02: spin-phonon coupling above TN originates from distortion induced by magnetic correlations, enhancing electron-phonon coupling | established in part |
| E-07: the CrPS4 anomaly influences the adjacent In2Se3 layer | not established |
| E-06: In2Se3 lattice dynamics are modified across the CrPS4 magnetic anomaly, with coupled dynamics at T* | not established |

For the five "established in part", what is established is the observational core: changes in several probes between 100 and 170 K, well above TN. The attribution to spin correlations, the distortion, the enhanced coupling and the single temperature T* are not.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | CVT growth of CrPS4 crystals | 1 | Supported | none | High |
| A-02 | STEM shows ordered, defect-free structure | 1 | Supported | none | Medium |
| A-03 | XRD confirms quality and orientation | 1 | Partially Supported | Minor | High |
| A-04 | 19 Raman modes matching earlier work | 1 | Supported | none | Medium |
| A-05 | Antiferromagnetic transition near 40 K | 1 | Supported | none | High |
| B-01 | CrS6 modes deviate at T*, PS4 modes at TN | 2 | Partially Supported | Major | Medium |
| B-02 | Curves are fits of Eqs. 1 and 2 | 2 | Partially Supported | Major | Medium |
| B-03 | Deviation below about 130 K and change at TN | 2 | Partially Supported | Minor | High |
| B-04 | Spin-phonon coupling to T* with lattice distortion | 2 | Partially Supported | Major | Medium |
| B-05 | Spin-phonon constants of Table 1 | 2 | Partially Supported | Minor | High |
| B-06 | A3 has the largest constant | 2 | Partially Supported | Minor | Medium |
| B-07 | CrS6 linewidths deviate at T* | 2 | Partially Supported | Minor | Medium |
| B-08 | No new peaks, no structural transition | 1 | Supported | none | Medium |
| B-09 | Raman confirmed isostructural modification | 2 | Partially Supported | Major | Medium |
| C-01 | Curie-Weiss deviation marks short-range order | 2 | Partially Supported | Minor | Medium |
| C-02 | TN about 38 K | 1 | Supported | none | High |
| C-03 | Two anomalies in resistance | 2 | Supported | none | Medium |
| C-04 | Flat resistance from reduced spin scattering | 2 | Unsupported | Minor | Medium |
| C-05 | Transport and optoelectronic change at T* | 2 | Partially Supported | Major | Medium |
| C-06 | Photocurrent drop from octahedral distortion | 2 | Unsupported | Minor | Medium |
| C-07 | XAS reveals ligand-field change | 2 | Unsupported | Minor | Medium |
| D-01 | PL bands and sub-peaks on cooling | 1 | Supported | none | Medium |
| D-02 | Sudden enhancement of Huang-Rhys factor | 2 | Partially Supported | Major | Medium |
| D-03 | Stronger electron-phonon coupling around T* | 2 | Partially Supported | Major | Medium |
| D-04 | 29 meV spacing identifies B4 | 2 | Partially Supported | Minor | Medium |
| D-05 | Earlier work showed similar S enhancement | 1 | Cannot Evaluate | Minor | Low |
| E-01 | In2Se3 peak positions differ on CrPS4 | 1 | Supported | none | Medium |
| E-02 | Shift establishes interlayer coupling | 2 | Unsupported | Minor | Medium |
| E-03 | Isolated In2Se3 follows anharmonic model | 1 | Partially Supported | Minor | Medium |
| E-04 | Heterostructure frequencies deviate at TN | 3 | Partially Supported | Major | Medium |
| E-05 | Heterostructure linewidths deviate from T* | 3 | Unsupported | Major | Medium |
| E-06 | In2Se3 dynamics modified across the magnetic anomaly | 3 | Unsupported | Critical | Medium |
| E-07 | CrPS4 anomaly influences adjacent In2Se3 | 3 | Unsupported | Critical | Medium |
| F-01 | Correlation-driven coupled state above TN | 2 | Partially Supported | Major | Medium |
| F-02 | Causal chain from correlations to coupling | 2 | Partially Supported | Major | Medium |
| F-03 | Consonance with mPDF analysis | 1 | Supported | none | High |
| F-04 | New possibilities for heterostructures | 2 | Unsupported | Minor | Medium |
| F-05 | Scope: 2D CrPS4, techniques used | 1 | Partially Supported | Minor | High |
| F-06 | Earlier anomalies remain unaddressed | 1 | Partially Supported | Minor | Medium |

Counts: 10 Supported, 20 Partially Supported, 8 Unsupported, 0 Contradicted, 1 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Balkanski, R. F. Wallis and E. Haro, Anharmonic effects in light scattering due to optical phonons in silicon, Physical Review B 28, 1928 (1983) (doi:10.1103/PhysRevB.28.1928) | metadata | unverified |
| C-002 | Q. L. Pei et al., Spin dynamics, electronic, and thermal transport properties of two-dimensional CrPS4 single crystal, Journal of Applied Physics 119, 043902 (2016) (doi:10.1063/1.4940948) | full_text | confirmed |
| C-003 | S. Kim et al., Photoluminescence Path Bifurcations by Spin Flip in Two-Dimensional CrPS4, ACS Nano 16, 16385 (2022) (doi:10.1021/acsnano.2c05600) | full_text | confirmed |
| C-004 | T. Fąs et al., Direct Optical Probing of the Magnetic Properties of the Layered Antiferromagnet CrPS4, Advanced Optical Materials 13 (2025) (doi:10.1002/adom.202402948) | full_text | confirmed |
| C-005 | R. Baral et al., Correlation-Driven Spin Reorientation via Competing Anisotropy Channels in CrPS4, arXiv:2605.16541 (2026) (arXiv:2605.16541) | full_text | confirmed |
| C-006 | A. K. Budniak et al., Exfoliated CrPS4 with Promising Photoconductivity, Small 16, 1905924 (2020) (doi:10.1002/smll.201905924) | abstract | confirmed |
| C-007 | J. Pandey et al., Spin-Phonon Coupling and Magnetic Ordering in Layered CrPS4, ACS Applied Materials & Interfaces 18, 19797 (2026) (doi:10.1021/acsami.5c25896) | abstract | confirmed |
| C-008 | Y. Zhang, Applications of Huang-Rhys theory in semiconductor optical spectroscopy, Journal of Semiconductors 40, 091102 (2019) (doi:10.1088/1674-4926/40/9/091102) | abstract | confirmed |
| C-009 | E. Granado et al., Magnetic ordering effects in the Raman spectra of La1-xMn1-xO3, Physical Review B 60, 11879 (1999) (doi:10.1103/PhysRevB.60.11879) | metadata | unverified |
| C-010 | Joint Committee for Guides in Metrology, Evaluation of measurement data: Guide to the expression of uncertainty in measurement, JCGM 100:2008 (2008) (doi:10.59161/JCGM100-2008E) | metadata | unverified |
| C-011 | M. D. Wilkinson et al., The FAIR Guiding Principles for scientific data management and stewardship, Scientific Data 3, 160018 (2016) (doi:10.1038/sdata.2016.18) | abstract | confirmed |
| C-012 | M. R. Munafò et al., A manifesto for reproducible science, Nature Human Behaviour 1, 0021 (2017) (doi:10.1038/s41562-016-0021) | abstract | confirmed |
| C-013 | J. P. A. Ioannidis, Why most published research findings are false, PLoS Medicine 2(8), e124 (2005) (doi:10.1371/journal.pmed.0020124) | metadata | unverified |
| C-014 | G. Buccoliero et al., Ligand Mediated Magnetic Coupling Across Metamagnetic Transitions in CrPS4, arXiv:2602.16083 (2026) (arXiv:2602.16083) | abstract | confirmed |
| C-015 | S. Kim et al., Polarized Raman Spectra and Complex Raman Tensors of Antiferromagnetic Semiconductor CrPS4, The Journal of Physical Chemistry C 125, 2691 (2021) (doi:10.1021/acs.jpcc.0c09938) | metadata | unverified |

## Appendix C: Limits of this review

- Four outside sources were read in full text, in their arXiv versions, which can differ from the published versions (C-002, C-003, C-004, C-005). Six were read in abstract only (C-006, C-007, C-008, C-011, C-012, C-014). Five were confirmed as bibliographic records only, because the publisher pages could not be opened (C-001, C-009, C-010, C-013, C-015). Statements that rest on abstracts are marked as such in the claim blocks. No verdict of Contradicted and no Critical severity rests on an outside source: the Critical finding rests on Figs. 7 and 8 of the paper.
- The statements attributed to [30] could not be checked. The size of the b-axis anomaly in [29] was not compared with the phonon shifts.
- Verification (Phase 7) was done by a separate agent. It re-read a sample of the figure values behind the Critical and Major findings (Figs. 2a, 3a, 7a-f, 8b, 8d) and found them within 0.02 cm⁻¹ of those used; it raised one verdict (B-09), corrected two statements about Fig. 7 and recorded a residual difference in the 104 cm⁻¹ mode that the first draft had missed.
- Most of the paper's 62 references carry no identifier and were not looked up.
- All quantitative findings rest on values read from the published figures (embedded raster images of about 200-250 ppi, re-rendered at 300 dpi) and on fit curves digitised by colour. Reading uncertainties are stated with the values. The underlying data are not available.
- The fits made in this review to the digitised curves (free-frequency versions of Eq. 1) describe the drawn curves; they are not refits of the data.
- The Raman information depth in In2Se3 at 532 nm was not looked up; the thickness argument under E-07 is an order-of-magnitude estimate.
- Ten claim blocks for non-headline claims (B-01, B-02, B-03, B-09, C-01, C-04, D-02, D-04, E-04, E-05) run over the method's 350-word budget, by up to about 200 words, in part through additions made during verification.
- No person has checked this review.
