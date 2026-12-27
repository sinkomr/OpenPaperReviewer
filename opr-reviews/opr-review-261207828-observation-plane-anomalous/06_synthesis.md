# Review of "Observation of the In-plane Anomalous Nernst Effect"

| | |
|---|---|
| Paper | arXiv:2612.07828, version v2 (7 Dec 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper derives symmetry conditions under which an in-plane magnetization produces an anomalous Nernst voltage in the same plane as the heat flow. It then reports such signals in a CaRuO3/LCMO/CaRuO3 film (about 5-6 nV/K) and in a bulk hcp Co crystal cut 62 deg from the basal plane (about 0.017 microvolt/K). The symmetry analysis is correct (A-01, A-02). The measured signals are real and obey the predicted selection rules in both platforms, with informative nulls. What is not settled is the attribution to a strictly in-plane magnetization. In LCMO, symmetry-allowed canting of the remanent magnetization is untested (C-04). In Co S2, this review estimates two ordinary contributions that pass every control shown, each at least as large as the signal: anisotropy-driven canting of M toward the tilted c axis, and an internal out-of-plane temperature gradient from the tilted thermal-conductivity tensor (D-05). The abstract's claims of broad accessibility and of a new device configuration are stated more strongly than these results support (E-02, E-03).

**In plain language.** Normally this heat-to-voltage effect in magnets needs the heat flow, the magnetization and the voltage at right angles to one another. The authors show on paper that crystals with low enough symmetry allow all three to lie in one plane, and they measure a small signal of that kind in two materials. The theory checks out, and the signals switch and vanish exactly when the theory says they should. In the cobalt crystal, though, the magnetization may not lie fully in the plane, and the heat may not flow fully in the plane either. Either effect could produce a signal of the same size, so the result is convincing for the film but not yet for cobalt.

## 2. What the paper establishes

- **Symmetry framework (A-01 to A-06).** The End Matter derivation is correct. With a symmetric dipolar tensor Q, an in-plane M gives an in-plane transverse field unless the conversion plane has m_z, C2z or C3z, or an in-plane C3, C4 or -4 axis. An in-plane C2 allows the response only for M perpendicular to it. Cubic crystals forbid the dipolar term in any orientation, and the toroidal and octupolar extensions are stated correctly [C-004], [C-005].
- **LCMO observations (B-03, B-05 to B-09, B-11, B-12, B-14).** An M-odd transverse thermopower switches with the in-plane magnetization at the SQUID coercive field. It is linear in grad T_x near 150 K and follows a single first harmonic in field angle, distinct from the second-harmonic PNE, which is about twice as large in the raw voltage. It vanishes within about 15 deg of M along the C2 axis [001], consistent with the C2h symmetry reported for this trilayer [C-003]. Its temperature dependence follows the magnetization below T_C of about 240 K.
- **LCMO control for heat leakage (C-02).** With M along y, a residual cross-plane gradient gives E_x, and S_xx shows no odd switching at about 1 nV/K resolution, so this channel is bounded for the main geometry.
- **Co observations and nulls (D-03, D-04, D-07, D-10, D-11, D-14, D-15).** The basal-plane crystal S1 shows no in-plane odd signal, as m_z requires. The tilted crystal S2 shows a reproducible odd signal for H along x, none for H along y (C2y), a first-harmonic angular dependence and a linear in-plane ordinary Nernst term. The tilt control bounds field misalignment: about 11 deg would be needed to produce the whole signal (D-12).
- **Correct use of sources.** The Q values in the Co estimate are taken correctly from Weischenberg et al.'s supplementary table [C-001]. The Note added describes Yoneda et al. correctly [C-002].

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**M-1. The Co S2 signal is not shown to come from in-plane magnetization (D-05; also D-09, D-12, D-13, E-01).** In S2 the c axis lies in the xz plane, 28 deg from x. Two effects follow, and the paper models neither. (a) Magnetocrystalline anisotropy (K1 = 4.1 x 10^5 J/m^3 at 300 K [C-007]) tilts M toward c, out of the plane, by about 3-4.5 deg at 3 T and 1.4-1.7 deg at 9 T. With the measured conventional ANE of S2, a linear fit over 3-9 T extrapolates to 0.014-0.021 microvolt/K, against 0.017 reported (05_methods Topic 4). (b) Co's resistivity anisotropy (10.32 vs 5.55 microohm cm [C-001]) implies, under a Wiedemann-Franz assumption [C-011, unverified], a tilted thermal-conductivity tensor. With adiabatic faces this gives grad T_z of about 0.21 grad T_x, hence a conventional ANE M_x x grad T_z of order 0.05-0.1 microvolt/K. Kurumaji warns of such out-of-plane-transport contamination in 3D crystals [C-004]. Both effects reverse with M, flip with the crystal, vanish for H along y and are insensitive to a +/-2 deg field tilt. The field-tilt and crystal-flip controls (Fig. S4) therefore do not exclude them. The fit model aH + bM(H) assumes a fixed M direction. *Resolution:* measure M_z(H_x) and a cross-thickness Delta T in S2, or use a thin plate or film of the same orientation, and model and subtract both terms.

**M-2. LCMO attribution leaves canting of the remanent magnetization untested (C-04, C-01, C-03).** The out-of-plane loop (Fig. S3c) excludes remanence produced by an out-of-plane field, but the signal is evaluated in the remanent state reached by an in-plane field. The trilayer's C2h symmetry with the twofold axis along x [C-003] allows a coupling M_y M_z, so that state may carry a small switching M_z with the same angular signature as IPANE. The conventional ANE of the film is not reported, so how much canting would matter cannot be judged. *Resolution:* an M_z loop with H along y (vector SQUID or polar Kerr), and the film's conventional ANE coefficient.

**M-3. Abstract-level conclusions overstate the results (E-01, E-02, E-03).** "Observe the in-plane ANE in two contrasting platforms" is supported in part for LCMO and not established for Co (M-1, M-2). "Broadly accessible" rests on two systems with nV/K-scale signals, and the paper's own caveats say a measurable amplitude is not guaranteed. "Set by sample geometry" conflicts with the paper's own statements that the point group matters jointly and that cubic crystals are excluded (A-08). "Opens a qualitatively new configuration for devices" is supported only as the existence of the geometry; nothing shows device usefulness at these magnitudes. *Resolution:* narrower wording, or data from more materials and larger coefficients.

## 4. Minor and cosmetic points

- A-07: the measured S_xy includes a -rho S sigma_xy term [C-001], so IPAHE plus a finite Seebeck coefficient already implies a finite in-plane thermopower; the "open question" framing applies to alpha_xy, which is not measured.
- B-04, D-06: no uncertainties; sample dimensions, contact and thermocouple positions, and the geometric factor in S_xy = -V_y/Delta T_x are not stated; the Co intercept varies 0.013-0.021 microvolt/K between figures and changes steeply with T near 300 K.
- B-10: the 10-15 deg phase offset in Fig. 2d is attributed to misalignment without test; a cross-plane-gradient conventional ANE proportional to M_x gives the same shift [C-002], [C-008].
- B-13: "excellent agreement" of coercive fields overstates a systematic 5-10 % offset.
- B-15: the Mott-relation consistency is not tested; no rho, Hall or Seebeck data are given.
- D-01, D-02: one symmetric reflection per crystal; no rocking curve, azimuth, orientation accuracy or twin characterisation (twins can cancel in-plane responses [C-004]).
- D-08: the factor-of-three agreement in absolute value hides a factor of about ten in the IPANE/ANE ratio, because the same theory underestimates the conventional ANE of both crystals about threefold.
- E-04: the introduction still says an all-in-plane ANE "has not been observed", while the Note added reports Yoneda et al. [C-002]. A related in-plane (ordinary) Nernst study is not cited [C-009].
- B-01: layer thicknesses of the measured trilayer are not stated; Fig. 3d shows S_IPANE below 95 K but Fig. 3a shows no loops there.
- References [18]-[20], [24], [33], [34], [41], [42], [44] lack page or article numbers; [35], [36] lack years; [23] and [40]/[S4] lack arXiv identifiers.
- No data or code availability statement.

## 6. References

Five deep-dives (04_references): Weischenberg et al. [S5] supports its use; the values are taken correctly from its supplementary table [C-001]. Dai et al. [40] supports the hard-axis and symmetry statements, and its C2h assignment also permits the canting raised in M-2 [C-003]. Yoneda et al. [49] supports the Note added, and it states that one-fold in-plane signals are hard to separate from extrinsic ANE [C-002]. Kurumaji [18] supports the symmetry conditions and warns about out-of-plane transport and twins in 3D crystals [C-004]. Liu et al. [48] supports the toroidal and octupolar statements [C-005]. Peng et al. [23] was read in Phase 3 and supports E-06 [C-006]. All 47 reference records with identifiers that could be checked match, apart from missing years in [35] and [36]; [6] and [22] carry corrections on which nothing relies.

## 7. Methods

- Thermoelectric set-up and linearity checks are sound in design; geometry, Delta T and calibration are not documented (Topic 1).
- The remanence-difference extraction correctly removes M-even terms. The angular analysis does not separately report the cos theta first harmonic, and the field and procedure for Fig. 2d are not stated (Topic 2).
- The magnetization direction is not measured in either platform, though symmetry allows canting in both (Topic 3).
- The Co high-field extrapolation does not account for anisotropy-driven canting or an internal grad T_z (Topic 4, with calculations).
- The symmetry nulls (S1, H along y, M along the C2 axis) and the field-tilt bound are the strongest controls in the paper (Topic 5).
- Sample characterisation is thin: no thicknesses, no Laue or rocking data, no sample counts (Topic 6).
- No uncertainty budgets or data availability statement (Topic 7).

## 8. What would settle the open questions

1. **(Resolves M-1.)** For Co S2 at 300 K with H along x, 0-9 T: measure M_z(H) by torque or vector magnetometry, and Delta T across the thickness. Alternatively, repeat on a thin plate or film of the same orientation where grad T_z cannot develop. Model and subtract the canting and internal-gradient terms.
2. **(Resolves M-2.)** For the LCMO trilayer: an M_z loop with H along y at the measurement temperatures, with its detection limit, and the conventional ANE coefficient of the same film. Together these bound the canting contribution.
3. Report the sin theta and cos theta first harmonics of the LCMO angular data separately, with a deliberate change of the cross-plane gradient (B-10).
4. Give dimensions, contact and thermocouple geometry, Delta T values and uncertainty budgets (B-04, D-06).
5. Measure rho_xx, in-plane rho_yx and S_xx on the same samples, to separate alpha_xy and test the Mott relation (A-07, B-15).
6. Report more samples or cuts, and narrow the abstract's generality and device claims to what is shown (E-02, E-03).

No finding is Critical. The smallest set that resolves the Major findings is items 1 and 2.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: constraint lifted when the conversion plane breaks the relevant symmetries | established |
| A-02: two geometric conditions for dipolar IPANE | established |
| C-04: LCMO signal has an in-plane M origin, not tilt or heat leakage | established in part |
| E-01: IPANE observed in two contrasting platforms | established in part |
| E-02: IPANE established as a broadly accessible transport phenomenon | established in part |
| E-03: opens a qualitatively new configuration for transverse thermoelectric devices | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | We show that this constraint is lifted when the... | 2 | Supported | none | High |
| A-02 | dipolar IPANE in noncubic ferromagnets requires only two simple... | 2 | Supported | none | High |
| A-03 | Thus an in-plane C2 axis allows dipolar IPANE only... | 1 | Supported | none | High |
| A-04 | In contrast, cubic symmetry enforces Qij = Qδij, forbidding... | 1 | Supported | none | High |
| A-05 | Because d is axial, either Cnz or mz forces... | 1 | Supported | none | High |
| A-06 | the anomalous Hall conductivity is determined by the Berry-curvature... | 1 | Supported | none | Medium |
| A-07 | A material may therefore exhibit a sizable IPAHE while... | 1 | Partially Supported | Minor | Medium |
| A-08 | Crucially, these conditions are set by sample geometry—the film... | 1 | Partially Supported | Minor | High |
| B-01 | Epitaxial CaRuO3/La2/3Ca1/3MnO3/CaRuO3 trilayer heterostructures (CRO/LCMO/CRO) were grown on NdGaO3(110)O... | 1 | Supported | none | High |
| B-02 | No additional reflections attributable to secondary phases are resolved... | 1 | Supported | none | High |
| B-03 | The pronounced H-odd hysteretic signal (red dots) closely tracks... | 2 | Supported | none | High |
| B-04 | According to Fig. 2b, the magnitude of the IPANE... | 1 | Partially Supported | Minor | Medium |
| B-05 | This procedure removes contributions that are even under magnetization... | 1 | Supported | none | High |
| B-06 | Since the measurements were performed near 150 K—a regime... | 1 | Supported | none | Medium |
| B-07 | The proportionality between heating power and ∇Tx (dashed gray... | 1 | Supported | none | Medium |
| B-08 | SIPANE exhibits a clear 360◦ periodicity, consistent with a... | 2 | Supported | none | Medium |
| B-09 | The signal is maximized when M aligns with the... | 2 | Supported | none | Medium |
| B-10 | the small phase offset from zero likely arises from... | 1 | Unsupported | Minor | Medium |
| B-11 | The second-harmonic component (orange), associated with PNE and a... | 1 | Supported | none | High |
| B-12 | Both loops vanish near 240 K, marking the Curie... | 1 | Supported | none | High |
| B-13 | The coercive fields extracted from these loops show excellent... | 1 | Partially Supported | Minor | High |
| B-14 | Below the Curie temperature, the strengthening of magnetic order... | 1 | Supported | none | Medium |
| B-15 | Upon further cooling into the low-temperature regime, SIPANE decreases,... | 1 | Partially Supported | Minor | Medium |
| C-01 | since the out-of-plane direction is a hard axis[40], Mz... | 2 | Partially Supported | Minor | Medium |
| C-02 | the longitudinal thermopower coefficient shows no clear H-odd hysteretic... | 2 | Supported | none | Medium |
| C-03 | confirming the in-plane M origin of the IPANE signal. | 2 | Partially Supported | Minor | Medium |
| C-04 | Together, these controls support an in-plane M origin for... | 2 | Partially Supported | Major | Medium |
| D-01 | High crystal quality is confirmed by XRD (Fig. 4b). | 1 | Partially Supported | Minor | High |
| D-02 | Its orientation is confirmed via XRD of the adjacent... | 1 | Partially Supported | Minor | Medium |
| D-03 | In contrast, no H-odd signal is observed for in-plane... | 1 | Supported | none | Medium |
| D-04 | Crucially, for H ∥ x, an H-odd signal is... | 2 | Supported | none | High |
| D-05 | indicating the presence of the IPANE in cobalt. | 2 | Unsupported | Major | Medium |
| D-06 | we fit the odd-symmetrized Sxy in the saturated regime... | 1 | Partially Supported | Minor | Medium |
| D-07 | which is approximately one order of magnitude smaller than... | 1 | Supported | none | Medium |
| D-08 | and consistent with an estimate based on the anisotropy... | 2 | Partially Supported | Minor | Medium |
| D-09 | supporting the interpretation that Co IPANE originates from tensor... | 2 | Unsupported | Minor | Medium |
| D-10 | Superimposed on the IPANE, a noticeable linear contribution is... | 2 | Supported | none | Medium |
| D-11 | Conversely, the H-odd signal vanishes for H ∥ y... | 1 | Supported | none | High |
| D-12 | Nevertheless, the measured transverse H-odd signal retains the same... | 2 | Partially Supported | Major | Medium |
| D-13 | The sign reversal observed after flipping the crystal [Fig.... | 2 | Partially Supported | Minor | Medium |
| D-14 | The 360◦ angular dependence of the IPANE in S2... | 1 | Supported | none | Medium |
| D-15 | The temperature-dependent measurements reveal a sign reversal near 250... | 1 | Supported | none | High |
| E-01 | Guided by this symmetry analysis, we observe the in-plane... | 2 | Partially Supported | Major | Medium |
| E-02 | Because these conditions are set by sample geometry, our... | 2 | Partially Supported | Major | Medium |
| E-03 | that opens a qualitatively new configuration for transverse thermoelectric... | 2 | Partially Supported | Major | Medium |
| E-04 | An ANE driven by an in-plane magnetization in response... | 2 | Partially Supported | Minor | Medium |
| E-05 | Its three-fold angular dependence, which differs from the one-fold... | 1 | Supported | none | Medium |
| E-06 | This octupolar channel is the thermoelectric counterpart of the... | 1 | Supported | none | High |
Counts: 27 Supported, 18 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate (48 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Weischenberg et al., PRB 87, 060406(R) (2013), with supplement | full_text | confirmed |
| C-002 | Yoneda et al., arXiv:2608.14060 (2026) | full_text | confirmed |
| C-003 | Dai et al., arXiv:2601.05462 (2026) | full_text | confirmed |
| C-004 | Kurumaji, PRR 5, 023138 (2023) | full_text | confirmed |
| C-005 | Liu et al., PRX 15, 031006 (2025) | full_text | confirmed |
| C-006 | Peng et al., arXiv:2402.15741 (2024) | full_text | confirmed |
| C-007 | Ait Atmane et al., J. Solid State Chem. 197, 297 (2013) | full_text | confirmed |
| C-008 | Bui and Rivadulla, arXiv:1404.5553 (2014) | full_text | confirmed |
| C-009 | Zhang et al., PNAS 118, e2111855118 (2021) | abstract | confirmed |
| C-010 | Standard hcp Co lattice parameters and Cu K-alpha wavelength (recalled) | none | unverified |
| C-011 | Jonson and Mahan, PRB 21, 4223 (1980) (Wiedemann-Franz) | metadata | unverified |

## Appendix C: Limits of this review

- The Supplemental Material is included in the PDF. Nothing referred to is missing, and the arXiv page lists no ancillary files.
- Raw data are not available, so all values were read from figures, typically to 5-10 %.
- The estimates in 05_methods Topic 4 are the reviewer's own and order-of-magnitude. They rest on bulk anisotropy constants [C-007], a resistivity anisotropy [C-001], an unverified Wiedemann-Franz assumption [C-011], and an unknown sample shape. Their signs relative to the intrinsic term are not determined.
- C-010 (lattice constants, wavelength) is recalled, not opened; it was used only for consistency checks of XRD peak positions.
- APS pages returned a browser check, so APS full texts were read via arXiv versions. The cited AHE/ANE background references [25]-[28], the Mott-relation references [44]-[46] and the device papers [1]-[14] were checked as records only.
- The prior-work search for E-04 was a single web search plus the references of Yoneda et al.; it was not exhaustive.
- The whole review ran in one agent; no sub-agent tool was available, so Phase 7 was not done in a fresh context.
