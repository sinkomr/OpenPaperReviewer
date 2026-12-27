# Review of "Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet DyPtSb"

| | |
|---|---|
| Paper | arXiv:2612.07675, version 1 (published as Phys. Rev. B 114, doi:10.1103/lqnh-7d73 according to the arXiv record) |
| Notices on the paper | none found (arXiv page and Crossref record checked; no correction or retraction) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (modified: all technique and claim checklist cards removed, seven core cards kept) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetization, heat capacity, transport (resistivity, magnetoresistance, Hall effect, angular magnetoresistance), infrared reflectivity and DFT calculations on Bi-flux crystals of the half-Heusler antiferromagnet DyPtSb (ordering near 2.2 K), and concludes that it is a multiband low-carrier antiferromagnet whose transport reflects a field-induced change of electronic structure near the antiferromagnet-to-spin-polarized crossover, lying near the trivial-inverted boundary. The measurements are largely as described: the ordering, the low-field magnetoresistance anomalies, the nonlinear Hall effect, the angular harmonics, the plasma edge and the flat optical conductivity are all present in the data (26 of 57 claims are Supported). The interpretations do not follow from them. The most important reason is that the 4 T field scale seen in transport (C-07, Critical) is attributed to a change of electronic structure without any probe of the electronic structure, and with ordinary alternatives (orbital magnetoresistance after spin-scattering saturation, moment reorientation, the 0.8 T metamagnetic crossover) untested. In addition, the abstract states that two angular-magnetoresistance components change sign near 4 T, but Fig. S4(c) shows only one doing so (C-04), the three-band Hall parameters do not reproduce the measured resistivity or magnetoresistance (B-12), and the optical comparison with GdPtBi omits the condition under which a linear conductivity is expected (D-05, D-06).

**In plain language.** The authors cooled a crystal of a rare-earth metal alloy, measured how its resistance and light reflection change with temperature and magnetic field, and ran band-structure calculations. The measurements look sound and show real, unusual features. The explanations the authors offer, namely that a magnetic field reshapes the electron states and that the material has several kinds of charge carriers, are plausible but are not tested, and in two places the text says more than the plotted data show.

## 2. What the paper establishes

- **Magnetic ordering and thermodynamics (A-02, A-04, A-06, A-07, A-08, A-09).** A cusp in the susceptibility near 2.2 K and a lambda anomaly in the heat capacity near 2.0-2.1 K show bulk antiferromagnetic order; a negative Curie-Weiss temperature is consistent with it; a broad dM/dB maximum at 0.8 T marks a metamagnetic crossover; a hump near 8 K is plausibly a crystal-field Schottky contribution; and the heat capacity shows the order suppressed by about 3-5 T. Two independent probes (susceptibility and heat capacity) agree on the ordering temperature. The quoted effective moment does not follow from the plotted fit (A-03) and the stated free-ion comparison uses the wrong moment (A-05).
- **Transport phenomenology (B-01, B-04, B-05, B-06, B-08, B-10, B-14).** The resistivity has a broad maximum near 35 K; the transverse magnetoresistance rises to about 1 T, falls, and shows an upturn above 4 T confined to 2-2.5 K; the 2 K transverse magnetoresistance ends near -2% and the longitudinal one near +27% at 9 T; the negative magnetoresistance above TN is at least as large for transverse as for longitudinal fields, which argues against a chiral-anomaly origin; and the Hall signal is negative at low field and turns positive at higher field at low temperature. A single-band estimate from the Hall slope gives about 1.3e18 cm^-3 and about 1100 cm^2/Vs, matching the plotted data.
- **Angular magnetoresistance (C-01, C-03, C-05).** Two- and four-fold harmonics are present; C4 changes from about -0.07 to +0.24 mOhm cm with a zero near 4 T at 2 K (Fig. S4(c)); C4 is positive at all fields at 4 K. The presence of a two-fold term is itself notable, because it is forbidden by symmetry in the ideal geometry (the reviewer's own derivation, an unverified judgement).
- **Optics (D-01, D-02, D-03, D-04, D-07).** The far-infrared reflectivity falls from about 0.8 to 0.4; two phonon modes near 130-150 cm^-1 match those expected for half-Heuslers; the screened plasma frequencies of 29 and 34.5 meV convert correctly to 234 and 278 cm^-1; the optical conductivity is flat near 0.1e3 Ohm^-1 cm^-1 from about 400 to 2000 cm^-1; and the plasma frequency rises on cooling, unlike GdPtBi [C-001].
- **Calculations (E-01, E-03, E-04, E-05).** The reported MBJ gap of 27 meV, the zero-gap inverted GGA bands, the functional dependence of the band order [C-010] and the tens-of-meV changes of valence bands with imposed magnetization direction in the ferromagnetic model are reported as computed.
- **Novelty (F-03).** No single-crystal transport study of DyPtSb turned up in an index search (OpenAlex); a study of the neighbouring compound HoPtSb is not cited [C-008].
- **Where the practice is sound.** The paper shows both the polar and Cartesian forms of the angular data, displays measured magnetoresistance over a wide temperature range, reports the Hall fit parameters in full in the supplement (which made recomputation possible), and states the DFT functionals used.

## 3. Main problems

### 3.1 Critical

**C-07 (headline, Unsupported, Critical): the 4 T scale is not shown to be a field-induced change of electronic structure.**
- *Claim.* The angular-magnetoresistance and magnetoresistance features near 4 T are said to suggest "a field-induced modification of the electronic structure near the crossover from the antiferromagnetic to the spin-polarized regime" (Abstract; Secs. III.C, IV, V).
- *What is wrong.* A 4 T scale is present: the magnetoresistance minimum, the zero of C4 and the heat-capacity suppression lie within about 1 T of each other at 2 K (C-08; Fig. 2(b,c), Fig. S4(c), Fig. 1(d)). But none of the measurements probes the electronic structure (no quantum oscillations, no Fermi-surface spectroscopy, no field-dependent carrier density in the angular geometry), no spin-polarized state is demonstrated at 4 T (the magnetization at 7 T is about 5.7 muB, unsaturated, A-05), and at 4 K the angular crossover occurs without a magnetoresistance upturn. The ordinary alternatives, namely orbital magnetoresistance returning once spin-disorder scattering saturates (B-09, with the paper's own mobilities), reorientation of the moments, and the metamagnetic crossover at 0.8 T, are not tested. The calculations (Sec. IV) use a ferromagnetic model and do not reach the 4 T state.
- *Evidence.* Paper: Fig. 2(b,c), Fig. 1(c,d), Fig. S4(c), Sec. IV. The two cited analogues, [43] and [44], were not read in full (Appendix C), so no verdict rests on them.
- *What would resolve it.* Field-dependent Hall and quantum-oscillation data on this crystal across 3-6 T, with the current and field along the geometry of the angular scan; magnetization or neutron data at 4 T to define the spin state; a transport calculation for the intermediate magnetic state.

### 3.2 Major

**B-11 (headline, Partially Supported): multiband Hall.** The Hall nonlinearity is real (B-10) but its low-field dip coincides with the 0.8 T metamagnetic field (A-06), and no anomalous Hall term proportional to magnetization is considered, so the nonlinearity does not by itself demonstrate several carrier types. Multiband transport is consistent with the data, not shown. A neighbouring antiferromagnetic half-Heusler shows Hall anomalies that arise from the magnetic state [C-011]. Resolve with a joint fit including an anomalous term from the measured M(B).

**B-12 (Contradicted) and B-13 (Unsupported): the three-band decomposition.** Using the Fig. S3 parameters (own recomputation, `07_verification.md` Section 2), the model gives zero-field resistivity 0.65 mOhm cm against about 4.3 measured at 2 K, a magnetoresistance of about +520% at 9 T against about -2% measured, and a Hall resistivity about half the measured value, while the model sigma_xy at 9 T does match Fig. S3. The fit constrains one component of the conductivity tensor only. The change from three bands at 2 K to two at 4 K has no goodness-of-fit test and the parameters change non-monotonically. Resolve with a joint fit of the four tensor components.

**B-09 (Unsupported).** The magnetoresistance upturn above 4 T is offered as evidence of a Fermi-surface modification, citing [43, 44] (not read). An upturn is also expected from orbital magnetoresistance once the spin-scattering contribution saturates, and the paper's own mobility of about 1100 cm^2/Vs gives mu B near 1 at 9 T.

**C-04 (Contradicted).** The abstract states that both angular components change sign near 4 T. Fig. S4(c) shows C2 negative (-0.09 to -0.145 mOhm cm) at all fields at 2 K; only C4 changes sign (C-03, Supported). The headline sign-change claim therefore survives in a narrower form, which is why this is Major and not Critical. The plotted amplitudes are signed and the phases are not reported, so a reply from the authors would need to show a phase convention under which C2 changes sign (a pi shift of the phase is equivalent to a sign change of the amplitude).

**D-05 (headline, Partially Supported) and D-06 (Unsupported): the GdPtBi comparison.** Flat sigma1 above about 400 cm^-1 is shown, but below 300 cm^-1 the Drude tail overlaps, the data stop at 130 cm^-1 and Pauli blocking is not considered. The GdPtBi source states that linear sigma1 is expected when the chemical potential is at the node and the Drude weight is very small [C-001]. The Drude weight of DyPtSb corresponds to a Fermi energy of about 20 meV (own estimate), so the inference that DyPtSb "lacks the three-fold band crossings" does not follow. Resolve with data to lower frequency and a calculated sigma1.

**D-08 (headline, Partially Supported): optics versus transport.** Eq. 3 recovers the plotted optical sigma_dc from the Drude-Lorentz parameters (135 S/cm and about 163 S/cm are reproduced), but optics falls 21% between 295 and 35 K while transport falls 46%, the transport upturn at low temperature is missed, and no uncertainties are given. "Consistent" holds at the order of magnitude and in the sign of the trend, not quantitatively.

**D-11 (Partially Supported).** The evidence against dominant massless Dirac carriers is modest: a degenerate low-density conductor is shown, but the narrow gap is a calculation result only. The T^2 test for the Drude weight (D-10, Minor) is applied below the chemical-potential temperature, where it does not discriminate [C-002, C-003, C-004].

**E-02 (headline, Partially Supported) and E-06 (Unsupported): calculations.** The gap is 27 meV with MBJ, zero with GGA (inverted) and 0.25 eV with 1% strain; no measured gap selects among them (the 2.5 eV in Fig. S6 is a different feature, D-12). The anisotropy of ferromagnetic-model bands for imposed magnetization directions is not linked to rho(theta); no Fermi-surface or transport calculation is shown and the antiferromagnetic state is not calculated.

**F-01 (headline, Partially Supported; blocked by C-07) and F-02 (headline, Partially Supported).** The conclusion that transport is "governed by" multiband conduction and field-induced evolution of states is stronger than the evidence, and the relative roles are not quantified. The calculated band order sits near the trivial-inverted boundary and depends on the functional and the lattice parameter [C-009, C-010], with no experiment testing it.

## 4. Minor and cosmetic points

- A-01: EDS composition Dy 31.3, Pt 35, Sb 33.7 is within about 2 at.% of stoichiometry, with no uncertainty, no diffraction refinement and no lattice parameter; a related compound shows atomic disorder [C-008].
- A-03 (Contradicted, Minor): the plotted Curie-Weiss line implies mu_eff of about 9.7 muB, not 10.41 muB; the Hund's-rule value is 10.65 muB and the saturation value is 10 muB (A-05).
- B-02, B-03, B-07: the resistivity decreases on cooling below about 35 K, so "semiconductor-like" holds above 35 K only; no activation analysis; the weak-antilocalization fit uses four points and two free parameters per curve with alpha near 1e6, in the field range of the metamagnetic crossover.
- C-02: the geometry is labelled (010) in the text, (001) in the Fig. 3 caption and differently again in Figs. S4-S5; C-06: the harmonic fit misses extra peaks at 2 K above 4 T; C-08: the 4 T coincidence holds at 2 K only.
- D-09, D-10, D-12, D-13: ref. [6] has no optical data, so the HoPdBi comparison covers resistivity only; the T^2 test is applied outside its regime; Fig. S6 gives a gap of about 2.5 eV where Sec. IV gives 27 meV (Contradicted, Minor); the optical resemblance to narrow-gap half-Heuslers [53, 54] could not be judged from abstracts (Cannot Evaluate).
- E-07, E-08, E-09, F-04: no calculated sigma1 for the comparison with optics; only Ueff = 8 eV is shown although smaller values are mentioned; the LuPtSb result cited from [16] could not be checked (Cannot Evaluate); the generalization to the Sb-based family rests on one compound.
- Editorial: ref. [32] is cited as J. Phys. Commun. but the record is Communications Physics 6, 346 (2023); ref. [35] reads "[URL will be inserted by publisher]"; the text calls ref. [16] (2010) "recent findings"; malformed brackets in Sec. III.C; Fig. S5's caption refers to panels (c) and (d) that are labelled (b) and (c); the supplement contents list "Fermi surfaces" for a section that shows band structures.

## 5. Concerns raised at intake

None. This is a standard review with no concerns given.

## 6. References

Eleven outside sources are cited in this review (`citations.json`). Full texts were read for [46], [56], [59], [60] and [6] (C-001 to C-005); abstracts only for [53], [54], [62], [16], the uncited HoPtSb paper and [32] (C-006 to C-011). Findings: [46] describes GdPtBi correctly, but the condition it attaches to a linear sigma1 undermines the inference drawn from its absence in DyPtSb (D-05, D-06); [59], [56] and [60] give the T^2 and T^3 laws only for temperatures above the chemical-potential scale (D-10); [6] has no optical data (D-09); [16] and [62] support the sensitivity of band order to lattice parameter and functional, but the abstract of [16] does not give the LuPtSb result (E-09, Cannot Evaluate); the venue of [32] is recorded incorrectly in the paper. References [43], [44] and [33] were not read in full and no verdict rests on them. All 55 references for which a DOI could be found matched on first author, year and title, apart from the venue of [32].

## 7. Methods

Ten topics were examined in `05_methods.md`. Sound: two independent probes agree on the ordering temperature; the measured magnetoresistance features are as described; the supplement gives enough fit parameters to recompute the Hall fits; both polar and Cartesian forms of the angular data are shown; the single-band Hall estimate is consistent with the data; the optical plasma-edge analysis is internally consistent (D-03). Gaps: sample characterization (no diffraction refinement, EDS without uncertainty); fits to a single component of the Hall tensor; angular-magnetoresistance geometry labels and phases; optical window (stops at 130 cm^-1) and low-frequency extrapolation not stated; no uncertainties on most fitted quantities and no stated number of crystals; no data availability statement; antiferromagnetic state not calculated. No verdict changed as a result of the methods review.

## 8. What would settle the open questions

Smallest set for the Critical finding (C-07), marked with an asterisk:
1. *Hall, magnetoresistance and Shubnikov-de Haas or de Haas-van Alphen measurements at 2 K from 2 to 7 T in the angular-scan geometry, with the Fermi-surface cross-sections extracted below and above 4 T.
2. *Magnetization (both sweep directions) and, if possible, neutron diffraction or magnetic torque at 4 T to define the spin state.
3. *A transport calculation for the antiferromagnetic and canted states, or at least orbital magnetoresistance modelled with the measured mobilities, to show whether the 4 T upturn needs a Fermi-surface change.
4. A joint fit of rho_xx, rho_xy, sigma_xx and sigma_xy with an anomalous Hall term from M(B), with a goodness-of-fit comparison of two and three bands (B-11 to B-13).
5. Angular scans with the geometry stated once, phases reported with uncertainties, and a repeat on a second crystal and a second current direction (C-01 to C-04).
6. Optical reflectivity extended below 100 cm^-1 (or time-domain terahertz), with the extrapolation sensitivity and a calculated sigma1 from the band structure (D-05 to D-08).
7. Powder X-ray diffraction and refined composition on several crystals, with the lattice parameter used in the DFT; an antiferromagnetic DFT calculation with the 4f treatment stated (A-01, E-02, E-06).
8. Correct the values and labels (mu_eff, the abstract sentence on "both" components, the Fig. S6 gap, geometry planes, ref. [32]).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-11: Hall nonlinearity points to multiple carrier types | established in part |
| B-14: Single-band Hall estimate matches the plotted data (about 1.3e18 cm^-3) | established |
| C-01: Two- and four-fold angular harmonics occur | established |
| C-03: Sign reversal of the four-fold term near 4 T | established |
| C-07: 4 T features suggest a field-induced change of electronic structure near the AFM to spin-polarized crossover | not established |
| D-05: No clear linear-in-frequency optical conductivity, unlike Dirac and Weyl semimetals | established in part |
| D-08: Plasma edge and Drude response consistent with transport | established in part |
| E-02: Calculations show a narrow-gap semiconductor | established in part |
| E-05: Valence-band shifts with magnetization direction in the FM model | established |
| F-01: Transport governed by multiband conduction and field-induced evolution | established in part |
| F-02: DyPtSb lies near the trivial-inverted boundary, not a topological semimetal | established in part |

The abstract's statement that both angular components change sign (C-04) is contradicted in part: only C4 does, and the abstract's headline therefore stands in a narrower form. A recommendation in a journal's terms was not requested.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Near-stoichiometry holds to about 2 at.% by EDS with no stated uncertainty; no XRD, lattice parameter or Bi-inclusion check. | 1 | Partially Supported | Minor | Medium |
| A-02 | Cusp near 2.2-2.3 K in chi corroborated by the heat-capacity peak; magnetic structure not determined. | 1 | Supported | none | High |
| A-03 | The fit line plotted in Fig. 1(b) implies mu_eff of about 9.7 muB, not 10.41 muB (recomputed from the figure). | 1 | Contradicted | Minor | Medium |
| A-04 | Negative theta and TN = 2.2 K agree on AFM correlations; crystal-field effects limit quantitative use. | 1 | Supported | none | Medium |
| A-05 | M(7 T) is about 5.7 muB and unsaturated; the free-ion comparison uses the wrong moment (10 muB expected) and CEF is not demonstrated. | 2 | Partially Supported | Minor | Medium |
| A-06 | A broad dM/dB maximum at 0.8 T supports a metamagnetic crossover; no hysteresis data shown. | 1 | Supported | none | Medium |
| A-07 | A sharp lambda peak near 2.0-2.1 K in C(T) confirms bulk ordering. | 1 | Supported | none | High |
| A-08 | A broad hump near 8 K is plausibly a crystal-field Schottky anomaly; no fit or lattice subtraction is shown. | 1 | Supported | none | Medium |
| A-09 | C(T) shows order suppressed by about 3-5 T; the 2 K isotherm's exit from the AFM state is not specified. | 1 | Supported | none | Medium |
| B-01 | Fig. 2(a) shows rho rising to a broad maximum near 35 K, then falling; the text's 30 K is approximate. | 1 | Supported | none | High |
| B-02 | dρ/dT is negative only above about 35 K (factor 1.9); below it ρ falls, so the behavior is semiconductor-like only at high T. | 1 | Partially Supported | Minor | Medium |
| B-03 | No activation analysis; the Drude weight rising on cooling (Fig. 5b) and non-monotonic Hall densities argue against the thermal-activation picture. | 2 | Unsupported | Minor | Medium |
| B-04 | Fig. 2(b,c) show the rise to about 1 T, the fall, and an upturn above about 4 T that is confined to 2-2.5 K. | 2 | Supported | none | High |
| B-05 | At 2 K TMR ends near -2% and LMR near +27% at 9 T, as stated. | 1 | Supported | none | High |
| B-06 | Fig. 2(b,c) show negative MR above TN and a positive non-saturating TMR at 300 K. | 1 | Supported | none | Medium |
| B-07 | HLN fits use four points and two free parameters per curve, alpha near 1e6, within the magnetic crossover field range; magnetic origins not excluded. | 2 | Unsupported | Minor | Medium |
| B-08 | Negative TMR at least as large as negative LMR at 4-30 K argues against a chiral-anomaly origin. | 2 | Supported | none | Medium |
| B-09 | Only the MR upturn is offered; orbital MR returning after spin-scattering saturates, with the paper's own mobilities, explains an upturn with no Fermi-surface change. | 2 | Unsupported | Major | Medium |
| B-10 | Fig. 2(d) shows a negative low-field Hall signal turning positive at higher field at low T. | 1 | Supported | none | High |
| B-11 | Hall nonlinearity is real, but its low-field dip coincides with the 0.8 T metamagnetic field and no anomalous Hall term is considered; multiband is consistent, not shown. | 2 | Partially Supported | Major | Medium |
| B-12 | Recomputed, the S3 parameters give rho(0) of 0.65 mOhm cm against 4.3 measured, and a 520% MR against about -2% measured. | 2 | Contradicted | Major | Medium |
| B-13 | Band count changes from 3 to 2 between 2 and 4 K with no goodness-of-fit test; fitted parameters jump non-monotonically. | 2 | Unsupported | Major | Medium |
| B-14 | A single-band estimate from Fig. 2(d) gives n of about 1.3e18 cm^-3 and mobility about 1100 cm^2/Vs, matching the orders stated. | 1 | Supported | none | High |
| C-01 | Both harmonics are visible in Figs. 3 and S4; the two-fold term is symmetry-forbidden in the ideal geometry, so its origin is open. | 2 | Supported | none | Medium |
| C-02 | Text, Fig. 3 caption and Figs. S4-S5 give different planes and axes; amplitudes (3.9-4.65 mOhm cm at 9 T) fit B perpendicular to I. | 1 | Partially Supported | Minor | Medium |
| C-03 | Fig. S4(c) shows C4 going from about -0.07 to +0.24 mOhm cm with a zero near 4 T at 2 K; phases and uncertainties not stated. | 2 | Supported | none | Medium |
| C-04 | Fig. S4(c) shows C2 negative (-0.09 to -0.145 mOhm cm) at all fields at 2 K; only C4 changes sign, contrary to the abstract. | 2 | Contradicted | Major | High |
| C-05 | Fig. S4(d) shows C4 positive at all fields at 4 K. | 1 | Supported | none | High |
| C-06 | The two-harmonic fit is good at 4 K and at 2 K up to 4 T but misses extra peaks at 2 K for 5-9 T; units of C2, C4 differ from Eq. 2. | 1 | Partially Supported | Minor | Medium |
| C-07 | A 4 T scale is seen at 2 K, but no probe of the electronic structure, no spin-polarized state at 4 T, and orbital or moment-reorientation alternatives are untested. | 2 | Unsupported | Critical | Medium |
| C-08 | At 2 K the MR minimum and the C4 zero are near 4 T within about 1 T; at 4 K the AMR crossover has no MR upturn; the data sets are not independent. | 2 | Partially Supported | Minor | Medium |
| D-01 | Fig. 4(a) shows R falling from about 0.8 to 0.4 across the far infrared. | 1 | Supported | none | High |
| D-02 | Two modes near 130-150 cm^-1 match the two infrared-active modes expected for half-Heuslers, including GdPtBi. | 1 | Supported | none | Medium |
| D-03 | 29 and 34.5 meV in Fig. 5(b) convert to 234 and 278 cm^-1, matching the text. | 1 | Supported | none | Medium |
| D-04 | sigma1 is near 0.1e3 Ohm^-1 cm^-1 from about 400 to 2000 cm^-1, with a Drude tail below. | 1 | Supported | none | Medium |
| D-05 | Flat sigma1 above about 400 cm^-1 is shown; below 300 cm^-1 the Drude tail overlaps, the window ends at 130 cm^-1, and Pauli blocking is not considered. | 2 | Partially Supported | Major | Medium |
| D-06 | Linear sigma1 in GdPtBi needs the chemical potential at the node; DyPtSb's large Drude weight puts EF about 20 meV in-band, so no crossing can be inferred. | 2 | Unsupported | Major | Medium |
| D-07 | GdPtBi's screened plasma frequency falls on cooling [46]; DyPtSb's rises, as stated. | 1 | Supported | none | High |
| D-08 | Eq. 3 reproduces the plotted optical sigma_dc, but optics falls 21% against 46% in transport from 295 to 35 K and misses the low-T upturn; no uncertainties. | 2 | Partially Supported | Major | Medium |
| D-09 | Eq. 3 is an identity; ref. [6] has transport but no optical data, so the comparison with HoPdBi covers only rho(T). | 1 | Partially Supported | Minor | Medium |
| D-10 | omega_p does fall on warming, but T^2 scaling applies for T above the chemical potential (about 240 K here), so the test is not discriminating. | 2 | Partially Supported | Minor | Medium |
| D-11 | Evidence against dominant massless-Dirac carriers is modest; a degenerate low-density conductor is shown and the narrow gap is a calculation result only. | 2 | Partially Supported | Major | Medium |
| D-12 | Fig. S6 gives Egap of about 2.5 eV from the sigma1 maximum while Sec. IV gives 27 meV and Fig. 4(b) shows absorption from 0.25 eV. | 1 | Contradicted | Minor | Medium |
| D-13 | Only abstracts reached; the cited compounds are other-chemistry semiconductors without Drude terms, so the claimed resemblance cannot be judged. | 1 | Cannot Evaluate | Minor | Low |
| E-01 | The 27 meV MBJ gap is reported as computed; lattice parameter and f-electron treatment are not stated, and it cannot be read from Fig. 6(a). | 2 | Supported | none | Low |
| E-02 | MBJ gives 27 meV, GGA gives zero gap with inversion, 1% strain gives 0.25 eV; no measured gap decides between them. | 2 | Partially Supported | Major | Medium |
| E-03 | [62] discusses LDA versus MBJ band structures and the paper's own GGA and MBJ results differ qualitatively. | 1 | Supported | none | Medium |
| E-04 | Fig. S7(a) shows inverted GGA bands touching at EF, as stated. | 2 | Supported | none | Medium |
| E-05 | Fig. 7(a) shows tens-of-meV changes of the valence bands with magnetization direction in a ferromagnetic model. | 2 | Supported | none | Medium |
| E-06 | FM band shifts with imposed magnetization direction are not linked to rho(theta); no Fermi surface or transport calculation is shown. | 2 | Unsupported | Major | Medium |
| E-07 | The FM-phase DOS is set against paramagnetic-state optics with no calculated sigma1, so 'consistent' is not a quantitative comparison. | 2 | Unsupported | Minor | Medium |
| E-08 | Only Ueff = 8 eV is shown; the stated result for smaller Ueff is not reported. | 1 | Unsupported | Minor | Medium |
| E-09 | The abstract of [16] lists PtSb compounds but not the LuPtSb band order; full text not accessible; the paper's 'recent' (2010) is a misnomer. | 1 | Cannot Evaluate | Minor | Low |
| F-01 | The conclusion that transport is governed by multiband and field-induced electronic evolution is stronger than the evidence; relative roles are not quantified. | 2 | Partially Supported | Major | Medium |
| F-02 | The calculated order sits near the trivial-inverted boundary and depends on functional and lattice; no experiment tests the band order. | 2 | Partially Supported | Major | Medium |
| F-03 | No single-crystal DyPtSb transport study turned up in an index search; the nearby HoPtSb paper is not cited. | 1 | Supported | none | Medium |
| F-04 | Calculated sensitivity in one compound's ferromagnetic model is generalized to the Sb-based half-Heusler family without further evidence. | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hütt et al., Linear-in-Frequency Optical Conductivity in GdPtBi due to Transitions near the Triple Points, Phys. Rev. Lett. 121, 176601 (2018) (arXiv version read), doi:10.1103/PhysRevLett.121.176601 | full_text | confirmed |
| C-002 | Tabert, Carbotte and Nicol, Optical and transport properties in three-dimensional Dirac and Weyl semimetals, Phys. Rev. B 93, 085426 (2016) (arXiv version read), doi:10.1103/PhysRevB.93.085426 | full_text | confirmed |
| C-003 | Liu et al., Temperature-dependent n-p transition in a three-dimensional Dirac semimetal Na3Bi thin film, Phys. Rev. B 96, 235412 (2017) (arXiv version read), doi:10.1103/PhysRevB.96.235412 | full_text | confirmed |
| C-004 | Rodionov and Syzranov, Conductivity of a Weyl semimetal with donor and acceptor impurities, Phys. Rev. B 91, 195107 (2015) (arXiv version read), doi:10.1103/PhysRevB.91.195107 | full_text | confirmed |
| C-005 | Pavlosiuk et al., Antiferromagnetism and superconductivity in the half-Heusler semimetal HoPdBi, Sci. Rep. 6, 18797 (2016) (arXiv version read), doi:10.1038/srep18797 | full_text | confirmed |
| C-006 | Joshi et al., A theoretical analysis of elastic and optical properties of half Heusler MCoSb (M=Ti, Zr and Hf), Heliyon 5, e01155 (2019), doi:10.1016/j.heliyon.2019.e01155 | abstract | confirmed |
| C-007 | Mansur et al., First-principles investigation of LiSnAl and LiSiIn half-Heusler compounds for optoelectronic applications, RSC Adv. 15, 38562 (2025), doi:10.1039/d5ra04779j | abstract | confirmed |
| C-008 | Ciesielski et al., Structural, thermodynamic and magnetotransport properties of half-Heusler compound HoPtSb, J. Alloys Compd. 829, 154467 (2020), doi:10.1016/j.jallcom.2020.154467 | abstract | confirmed |
| C-009 | Al-Sawai et al., Topological electronic structure in half-Heusler topological insulators, Phys. Rev. B 82, 125208 (2010), doi:10.1103/PhysRevB.82.125208 | abstract | confirmed |
| C-010 | Feng et al., Half-Heusler topological insulators: a first-principles study with the Tran-Blaha modified Becke-Johnson density functional, Phys. Rev. B 82, 235121 (2010), doi:10.1103/PhysRevB.82.235121 | abstract | confirmed |
| C-011 | Zhu et al., Large anomalous Hall effect and negative magnetoresistance in half-topological semimetals, Communications Physics 6, 346 (2023); cited by the paper as J. Phys. Commun. 6, 346 (2023), doi:10.1038/s42005-023-01469-6 | abstract | corrected (misattributed) |

## Appendix C: Limits of this review

- References [43] (NdAlGe), [44] (EuAg4Sb2) and [33] (RAuSn), cited for field-induced Fermi-surface modification, were not read in full; B-09 and C-07 rest on the paper's own data and on the alternatives named, not on these sources. Other background references ([57], [58], [45], [47] to [52], [21], [25], [64] and the rest) were not opened.
- Only abstracts were read for [16], [53], [54], [62], [32] and the uncited HoPtSb paper (C-006 to C-011); the publisher pages for the APS papers returned a bot check and the Heliyon host was refused by the network proxy. D-13 and E-09 are Cannot Evaluate for this reason.
- No raw data were available; values read from figures (the Curie-Weiss slope, S4 amplitudes, resistivity and Hall values) were digitized from page images and carry reading errors of a few percent.
- The DFT results were not reproduced; they are assessed as reported.
- The symmetry argument on the angular geometry (Topic 5, C-01) is the reviewer's own derivation and is marked as an unverified judgement.
- The whole method was run by one agent in one context, without a separate fresh-context verification; see `07_verification.md`.
- The checklist was reduced by design (technique and claim cards removed) for a controlled comparison; checklist items P-22 to P-27 were written ad hoc and are labelled as such.
