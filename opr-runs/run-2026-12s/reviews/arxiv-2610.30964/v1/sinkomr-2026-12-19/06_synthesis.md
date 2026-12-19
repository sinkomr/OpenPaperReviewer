# Review of "Intensity-driven Mott-like transition in a 2D Ruddlesden-Popper perovskite"

| | |
|---|---|
| Paper | arXiv:2610.30964v1 (22 October 2026), with the Supporting Information bound into the PDF |
| Notices on the paper | none found (arXiv abstract page, fetched 2026-12-18) |
| Review | standard; 2026-12-18 to 2026-12-19 |
| Concerns given | none (standard review); the intake question was not asked because the run was automated |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0–6); Phase 7 sub-agent: Claude Sonnet 5.5 (claude-sonnet-5-5); effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: nine outside sources were opened (five in full text, four at abstract level), and seventeen more (C-010 to C-026) were checked against their bibliographic record only or, for two books, not checked (Appendix B). Statements that rest on an abstract-only source, or on a source not opened, are marked as such below.

## 1. Summary

The paper excites a 0.18 µm spin-coated (BA)2PbI4 film with 1030 nm, 370 fs pulses (open- and closed-aperture Z-scan, 18–125 GW/cm²) and, in a separate set-up, 100 fs pulses (transient absorption, 76–255 GW/cm²), and concludes that raising the intensity through about 90 GW/cm² drives an exciton-to-plasma Mott-like transition. What holds is a set of observations in single scans of one kind of film: the open-aperture trace changes from a transmittance maximum to a minimum at the focus between about 81 and 100 GW/cm², the closed-aperture response changes sign near 90 GW/cm², and the fitted slow transient-absorption time rises about fourteen-fold (35 to 500 ps) between 95.5 and 127.3 GW/cm². What does not hold is the interpretation. No carrier density is estimated, no spectrum shows the exciton resonance being screened or ionized as the intensity rises, and the paper's own absorption numbers cannot place the 90 GW/cm² threshold at the quoted Mott density. The assignments that support the story (saturated two-photon against three-photon absorption, a "Kerr-type" linear n2, exclusion of heating, a "very high" two-photon coefficient, the scaling of the TA bleach) are each unsupported or contradicted by the paper's own data. The single most important reason is that the central claim needs a carrier density and a spectral signature of exciton ionization, and the paper has neither.

**In plain language.** The authors shone very intense infrared laser pulses on a thin film of a layered perovskite and saw that the way the film transmits and focuses the light changes character at about 90 GW/cm². They say this marks excitons (bound electron–hole pairs) falling apart into a plasma of free charges. The changes in transmission and focusing are real in their data. But they did not measure how many charges were created or look at the excitons' spectral signature, so other explanations, such as heating from the 100 kHz pulse train or higher-order optical effects, are not ruled out.

## 2. What the paper establishes

- The film: a 0.18 µm thick film (A-01), a sharp excitonic absorption peak at 515 nm (A-03) and a continuous, grained morphology (A-05). The recipe is fully described and was carried out in a nitrogen glovebox; the thickness was measured by a profilometer step.
- In single Z-scan scans at 1030 nm, the open-aperture transmittance has a maximum at the focus for 18–54 GW/cm² (B-03) and a minimum, with no clear saturable shoulders, at 100 and 125 GW/cm² (B-04); the closed-aperture response is peak–valley at low intensity and valley–peak at high intensity, with the extracted n2 changing sign near 90 GW/cm² and lying close to a straight line in I0 (C-01, C-03, C-04). The data are of good signal-to-noise and the peak–valley separation (about 5 mm) agrees with the stated Z0 of 3 mm.
- In the TA data, the peak bleach grows roughly as I^1.2 (D-03) and the fitted amplitude A2 of the slow component changes sign between 95.5 and 127.3 GW/cm² (D-06), with small formal fit uncertainties.
- An earlier abstract-level report of saturable-to-reverse-saturable absorption in (BA)2PbI4 across the band edge exists (B-09).
- In narrower form: three optical observables change qualitatively between about 90 and 127 GW/cm² on one film (B-05, E-03). This is the most the evidence supports.

## 3. Main problems

### 3.1 Critical

None. Each headline claim that does not stand as written has a narrower form that the evidence supports (see Section 9), so none meets the Critical test.

### 3.2 Major

#### I-1: The Mott-like transition is inferred, not shown (E-03, E-04, E-05, C-07)

The title claim, "Our observations clearly reflect an intensity-driven Mott-like transition from an exciton-dominated regime to an optically-induced dense electron-hole plasma phase", rests on three observables that change between about 90 and 127 GW/cm² (OA, n2 sign, TA t2 and A2). None identifies exciton ionization. There is no density (I-2). There is no spectrum of the exciton line against intensity; the only spectra (SI Fig. S4a) show a derivative-like band near 515 nm at 190.9 and 254.7 GW/cm² that is not analysed and is nearly zero at 76–127 GW/cm². Fig. 3b is a single straight line through ten points with its zero at 90 GW/cm² and no feature there: a sum of a negative first-order and a positive higher-order term (see I-4) gives the same zero crossing without a transition. In the quantum-well literature the exciton Mott transition is identified from spectra and is a crossover, "gradually between 1 × 10¹⁰ and 1 × 10¹¹ cm⁻²" with coexistence of excitons and free pairs (Kappei et al., C-005, abstract); the paper calls a zero crossing a "clear phase transition". The mechanism offered for the sign reversal (exciton bleaching, screening, gap renormalization and free-carrier refraction, C-07) is asserted without a calculation, and the terms listed have different signs at 1.2 eV. The earlier report [14] used wavelength tuning (C-001, abstract only), and the second source given for gap renormalization [39] concerns the Mott–Ioffe–Regel mobility limit, not density-driven ionization (C-006, full text). The behaviour also depends on I0 and not on the local intensity: scans at 100 and 125 GW/cm² pass through 36–73 GW/cm² where lower-I0 scans show saturable lobes, and the fitted coefficients change from scan to scan (SI Table 1) (B-04). Alternatives not excluded: higher-order or carrier-induced terms, accumulated heating (I-4), changes to the film. What would resolve it: carrier density at each intensity and the intensity dependence of the exciton resonance (position, width, area) at fixed conditions, plus a reversibility test.

#### I-2: No carrier density; the paper's own numbers do not place I_P at the Mott density (E-02)

The statement that the excitation is "above the estimated Mott density (i.e., I0 > IP)" is not derived. From the film thickness (0.18 µm), photon energy (1.204 eV) and 370 fs, the incident photon number is 3.5 × 10¹⁶ cm⁻² at 18 GW/cm² and 1.7 × 10¹⁷ cm⁻² at 90 GW/cm² (calculation, peak intensity times pulse width). Reaching 9 × 10¹⁸ cm⁻³ in the film takes 1.6 × 10¹⁴ pairs/cm², that is an absorbed fraction of 0.94% at 18 GW/cm² and 0.19% at 90 GW/cm², equivalent to an effective two-photon coefficient of 29 and 1.2 cm/GW. The paper's |β| is 7 × 10⁵ cm/GW at 18 GW/cm² and 6.3 × 10⁶ cm/GW at 90 GW/cm², about four and more than six orders larger than the 29 and 1.2 cm/GW needed. If the paper's coefficients were real, the density would exceed n_M at far lower intensity than I_P; if the effective coefficient is of order 1 cm/GW, the reported β is not the relevant quantity. At 125 GW/cm² the OA trace removes up to about 55% of the light (Fig. 2c, |1 − T| ≈ 0.55 read from the plot), which, if even a tenth makes pairs, implies 10²⁰–10²¹ cm⁻³. Below I_P the trace shows no net absorption (T > 1), so the density there is unconstrained. Sensitivity: the result depends on the film thickness (0.18 µm ± 6%) only linearly and on the assumption that the on-axis intensity equals I0; a factor-of-two error in intensity does not change the conclusion. What would resolve it: the absorbed energy density per intensity from the measured transmittance and reflectance, with uncertainty.

#### I-3: The open-aperture analysis does not identify the processes or support the β value (B-05, B-06, B-07)

Two-photon absorption can only lower the transmittance; a normalized T_OA above 1 at 1030 nm, where the film's absorption spectrum (400–800 nm only) shows no linear absorption, needs a saturable loss at 1030 nm; the linear absorption α0 there is not reported, and the paper separately credits 2PA with "efficient carrier generation" at the same intensities. The slope analysis (Fig. 2b–c, SI Eq. 5–6) cannot separate saturated 2PA from one-photon saturation (both give a slope of 1 at small signal), or 3PA from 2PA followed by free-carrier absorption (slope 2), and it is applied to T > 1 data. The fit coefficients in SI Table 1 depend on I0 (β rises from 6.98 × 10⁵ to 6.29 × 10⁶ cm/GW between 18 and 90 GW/cm², drops to 3.89 × 10⁶ at 95, and γ doubles between 90 and 125 GW/cm²), have no uncertainty, and the saturation intensity Is of SI Eq. 9 is never reported. The values are not consistent in size with the traces: |β|·I0·L is 2.3 × 10² at 18 GW/cm² and 1.0 × 10⁴ at 90 GW/cm², while |1 − T_OA| stays below about 0.55 in Fig. 2b (54 GW/cm², where |β|·I0·L is 1.5 × 10³) and Fig. 2c (125 GW/cm²), the only traces with a scale. The headline "−6.29 × 10⁶ cm/GW" is therefore a scan-specific effective parameter (negative, so a saturation strength) and the comparison with graphene and other 2D materials (SI Table 3, which the SI says is restricted to saturable-absorption literature under "similar" conditions that here span 500–1064 nm and 40–370 fs, with no saturation intensities; graphene's value comes from a colloid with a concentration-weighted path, C-004) is numerically larger than all rows but one (violet phosphorus, 2.2 × 10⁷ cm/GW) but does not show that the coefficients are comparable (B-07, Partially Supported). The narrower statement that stands: the OA trace changes from a maximum to a minimum at the focus, with ln|1 − T| scaling as I² at 125 GW/cm². What would resolve it: α0 at 1030 nm, a global fit of all scans with intensity-independent parameters and stated Is and uncertainties, and the same measurement on a reference material.

#### I-4: Refraction analysis: linear n2 is not a Kerr signature, and heating is not excluded (C-05, C-02)

By SI Eq. 16 n2 is a coefficient with Δφ0 = 2π n2 I0 L_eff/λ. A third-order response gives n2 independent of intensity. Fig. 3b gives n2 proportional to (I0 − 90 GW/cm²), so Δn varies as I0(I0 − 90): a combination of first and higher orders in I. The text reads this as "a characteristic signature of a third-order electronic nonlinear process" (C-05); it points to higher-order or carrier-induced terms. The exclusion of heating relies on trace symmetry and on ΔZp−v = 4.9 against 1.7 Z0 = 5.1, a 4% difference that shows a local response (C-02). The experiment is at 100 kHz: my estimate is 0.1–0.7 µJ per pulse (10–70 mW average) and a thermal relaxation time w0²/4D of 0.3–2.4 ms for D = 1–8 × 10⁻³ cm²/s (assumed), 30–240 pulse spacings. Free carriers with the lifetimes of D-02 are symmetric and non-instantaneous too. No repetition-rate test is shown. A related point: read as labelled, the n2 axis (×10⁻¹ cm²/GW) gives Δφ0 of −12 rad at 18 GW/cm² and +36 rad at 125 GW/cm² for the 0.18 µm film, outside the small-phase condition of SI Eq. 16 (C-08, a Minor point on the units). What would resolve it: closed-aperture scans of one spot at 1 kHz and 100 kHz, a bare substrate and a reference sample.

#### I-5: Transient absorption: scaling, mechanism and the mapping to the Z-scan (D-05, D-08; D-04 is rated Minor)

The text takes the linear dependence of peak |ΔA| on intensity as corroborating "third-order nonlinearity and a very high two-photon absorption coefficient" (D-04). Two-photon generation gives a density, and a bleach, proportional to I²; from 76.4 to 254.7 GW/cm² that is a factor of 11, and the inset shows 4.2 (exponent 1.19 ± 0.07 from values read off the plot). The data argue for saturation or another process; the paper itself allows saturation (pp. 8, 10), so the exponent does not contradict two-photon generation but does not corroborate it either, and D-04 is Unsupported and Minor. The longer t2 above about 100 GW/cm² is attributed to "suppression of the non-radiative recombination channels" with no density, PL or spectral test (D-05); the usual expectation is faster recombination at higher density (textbook expectation, not checked against a source), and SI Fig. S4a suggests a shifted or broadened exciton line at the highest intensities. The abstract says the TA ran "under the same excitation intensities" as the Z-scan (D-08): the sets are 18–125 GW/cm² and 76.4–254.7 GW/cm² with no common value, the pulse widths are 370 and 100 fs, the repetition rates 100 and 1 kHz, and the TA spot size and intensity definition are not given. At equal peak intensity, 100 fs pulses give about 0.27 of the pair density of 370 fs pulses (I²τ scaling, calculation). The TA crossover (between 95.5 and 127.3 GW/cm²) cannot be identified with I_P = 90 GW/cm² without a common density scale. What would resolve it: TA spot size, energy and density estimates; TA traces at more intensities between 95 and 127 GW/cm²; spectra at 100–500 ps.

## 4. Minor and cosmetic points

Minor:

- A-04: the Tauc "direct bandgap" of 2.376 eV is below the 1s exciton peak at 2.407 eV (515 nm), so it cannot be a band-to-band gap; for the n = 1 compound a calculated binding energy is 467 meV (Blancon et al., C-007), and measured values span 180–490 meV (Hansen et al., C-008, which puts the gap near 2.8 eV and says the Tauc method does not apply to excitonic spectra), so the gap is about 2.6–2.9 eV. SI S3 calls the intercept an "optical band gap"; the main text calls it the "direct bandgap".
- A-02, A-06, A-07: the XRD shows a (00l) series without a reference overlay; "phase-pure" is inferred; the PL origin is inferred from one spectrum (TRPL is listed among the performed experiments, p. 26, but not shown).
- B-01: "diameter of the beam waist is 31 µm" gives Z0 = 0.73 mm, not 3 mm; a 31 µm radius gives 2.9 mm, which agrees with the peak–valley separation of Fig. 3a.
- B-02: Fig. 1d plots a transmitted signal, called a transmittance in the text; the point at 95 GW/cm² lies below that at 90; the break between two straight lines is chosen by eye.
- B-08: 2 × 1.204 eV matches the 515 nm peak, but two-photon transitions normally reach p-like exciton states, not the 1s state (Hansen et al., C-008); not discussed.
- D-04: the roughly linear TA bleach (I^1.2) does not show a third-order process or a high two-photon coefficient, but saturation, which the paper itself invokes (pp. 8, 10), gives the same; Unsupported, not Contradicted.
- F-01: "suitable for all-optical operation" has no switching, reversibility or damage data behind it (peak fluence about 7–46 mJ/cm² per pulse by my estimate); the paper's own conclusion (p. 13) says "promising platform", which the intensity-dependent response supports, so the abstract wording is the only change needed.
- C-06, E-06, E-08: plausible but untested mechanisms and hedged claims; [14] read at abstract level only.
- C-08: n2 values in Fig. 3b cannot be used as printed (units); D-01, D-02, D-07, D-09: t1 near the resolution limit, t2 = 500.0 ps at 127.3 GW/cm² and a model-dependent A2, a coincidence offered as corroboration, and a 1.2 THz line assigned without a reference mode; E-01: the Mott density value is not derived (order of magnitude plausible by my estimate); E-07: [39] concerns the Mott–Ioffe–Regel mobility limit.

Cosmetic:

- Fig. 4c caption says A2 changes sign "below IP"; the data change sign above 95.5 GW/cm².
- Figs. 2a and 3a have no y scale, and ΔZp−v is given without units.
- SI Table 3 references: SI ref. 9 (graphene) carries the same journal location as main-text ref. 7 under another title and author list; SI ref. 13 likewise matches main-text ref. 18 (C-012); SI refs. 12, 14, 15 and 16 have titles that differ from the records at the cited locations (C-025, C-026, C-013, C-014; Phase 7 found the records for refs. 12 and 14, which Phase 1 had reported as not found).

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

Opened in full text: [7] (supports the graphene value as a saturable colloid value; it reports Is and α next to β); [39] (does not support the use made of it); [22] and [23] (support strong exciton binding; used for the A-04 and B-08 checks); [44] (supports the general role of carrier-induced index changes, not a sign reversal of n2). Opened at abstract level only: [14] (supports a Mott transition near the exciton resonance with wavelength tuning; details unread), [24] (supports SA→RSA across the band edge; the quoted β not checked), [46] (does not mention a Mott density; full text not reached) and [26] (a different material; supports the definition of the transition and shows that it is gradual). Not opened: [40], [41], [43], [45] and the others; records match. Of the nine SI Table 3 references (SI refs. 9–17), six (SI refs. 9, 12, 13, 14, 15, 16) have records at the cited locations that differ from the printed titles or authors (Section 4).

## 7. Methods

Sound: a fully stated preparation recipe in a glovebox; a profilometer thickness with a stated uncertainty; Z-scan data with good signal-to-noise whose peak–valley separation matches the stated Z0; formal uncertainties on the TA fit parameters. Gaps: no linear transmission at 1030 nm, no saturation intensity, no reference or substrate scan; fit coefficients that depend on I0; no repeat scans, no repetition-rate test; no pulse energy or TA spot size; no carrier density; data on request only (Phase 5, Topics 1–8).

## 8. What would settle the open questions

The smallest set that would settle the most consequential Major findings (I-1, I-2): (1) the absorbed energy density at each intensity from the measured transmittance and reflectance; (2) the exciton absorption or TA spectrum against intensity at fixed conditions (position, width, area of the 1s line); (3) closed-aperture scans of the same spot at a reduced repetition rate. In order:

1. Linear transmission at 1030 nm and a global fit of all OA scans with intensity-independent β, γ and Is, with uncertainties (I-3).
2. Absorbed energy density per intensity, and a common density scale for the Z-scan and TA experiments, with TA spot size and energy (I-2, I-5).
3. Exciton-resonance spectra against density (I-1).
4. CA scans at 1 kHz and 100 kHz on one spot, a bare substrate and a CS2 reference; n2 with ΔTp−v, aperture transmittance and Δφ0 (I-4).
5. TA at more intensities between 95 and 127 GW/cm², fit with the third component, spectra at 100–500 ps, and time-resolved PL (I-5).
6. A reversibility and damage test, and a switching measurement (F-01, Minor).

A finding that would falsify the Mott-like interpretation: an exciton-resonance spectrum that is unchanged in position and width through the intensity range where n2 changes sign.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: SA at I0 < IP | established |
| B-04: only RSA at I0 > IP | established |
| B-05: SA from saturated 2PA, RSA from 3PA | established in part |
| B-06: β = −6.29 × 10⁶ cm/GW | established in part |
| C-02: thermal contribution ruled out | established in part |
| C-03: n2 changes sign across IP | established |
| D-08: TA under the same intensities as the Z-scan | established in part |
| E-02: I0 > IP corresponds to density above the Mott density | established in part |
| E-03: observations reflect an intensity-driven Mott-like transition | established in part |
| E-04: long-lived carriers above the Mott density, clear phase transition | established in part |
| E-05: n2 sign change is direct evidence of the transition | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film thickness 0.18 ± 0.01 µm | 1 | Supported | none | Medium |
| A-02 | XRD agrees with earlier patterns; phase and orientation | 1 | Partially Supported | Minor | Medium |
| A-03 | 1s exciton absorption peak at 515 nm | 1 | Supported | none | High |
| A-04 | "Direct bandgap" 2.376 eV from Tauc plot | 1 | Contradicted | Minor | High |
| A-05 | Continuous, densely packed grained morphology | 1 | Supported | none | Medium |
| A-06 | Film is phase-pure and high quality | 1 | Partially Supported | Minor | Medium |
| A-07 | PL is free-exciton, not defect-mediated | 1 | Partially Supported | Minor | Low |
| B-01 | Beam waist 31 µm diameter; Z0 = 3 mm | 1 | Partially Supported | Minor | High |
| B-02 | Critical intensity IP ≈ 90 GW/cm² from transmitted signal | 2 | Partially Supported | Minor | Medium |
| B-03 | SA at I0 < IP (OA maximum at focus) | 2 | Supported | none | Medium |
| B-04 | Only RSA at I0 > IP | 2 | Supported | none | Medium |
| B-05 | SA from saturated 2PA; RSA from 3PA | 2 | Partially Supported | Major | Medium |
| B-06 | β = −6.29 × 10⁶ cm/GW at 90 GW/cm² | 3 | Partially Supported | Major | Medium |
| B-07 | β higher than graphene, TMDCs, other perovskites | 2 | Partially Supported | Major | Medium |
| B-08 | 1030 nm resonant with two-photon excitonic transition | 2 | Partially Supported | Minor | Medium |
| B-09 | Earlier SA→RSA report in (BA)2PbI4 [24] | 1 | Supported | none | Medium |
| C-01 | Symmetric closed-aperture traces | 1 | Supported | none | Medium |
| C-02 | Symmetry rules out thermal contribution | 2 | Partially Supported | Major | Medium |
| C-03 | n2 changes sign from negative to positive across IP | 2 | Supported | none | Medium |
| C-04 | n2 varies linearly with intensity | 1 | Supported | none | Medium |
| C-05 | Linear n2 confirms electronic origin | 2 | Contradicted | Major | Medium |
| C-06 | Exciton bleaching gives negative n2 | 2 | Partially Supported | Minor | Medium |
| C-07 | Many-body effects reverse the sign of n2 | 3 | Unsupported | Major | Medium |
| C-08 | Extracted n2 values (Fig. 3b) | 2 | Partially Supported | Minor | Low |
| D-01 | Fast TA component: hot-electron relaxation, constant | 1 | Partially Supported | Minor | Medium |
| D-02 | Slow TA time t2 rises from tens to hundreds of ps across IP | 2 | Partially Supported | Minor | Medium |
| D-03 | Peak |ΔA| linear in pump intensity | 1 | Supported | none | Medium |
| D-04 | Linear scaling corroborates third-order, high 2PA | 2 | Unsupported | Minor | Medium |
| D-05 | Longer t2 from suppressed non-radiative recombination | 3 | Unsupported | Major | Medium |
| D-06 | A2 changes sign above IP | 2 | Supported | none | Medium |
| D-07 | A2 sign change corroborates n2 variation | 2 | Unsupported | Minor | Medium |
| D-08 | TA done under the same intensities as Z-scan | 2 | Partially Supported | Major | Medium |
| D-09 | 1.2 THz oscillation is a Pb-I-Pb lattice mode | 1 | Partially Supported | Minor | Low |
| E-01 | Mott density about 9 × 10¹⁸ cm⁻³ | 3 | Partially Supported | Minor | Low |
| E-02 | I0 > IP means density above the Mott density | 3 | Partially Supported | Major | Medium |
| E-03 | Observations reflect an intensity-driven Mott-like transition | 3 | Partially Supported | Major | Medium |
| E-04 | Long-lived carriers above Mott density: clear phase transition | 3 | Partially Supported | Major | Medium |
| E-05 | Sign change of n2 is direct evidence of Mott transition | 3 | Partially Supported | Major | Medium |
| E-06 | SA→RSA suggests a Mott-like transition | 2 | Partially Supported | Minor | Medium |
| E-07 | Screening and gap renormalization drive the transition [14, 39] | 2 | Unsupported | Minor | Medium |
| E-08 | n2 sign change characteristic of Mott transition [14] | 2 | Partially Supported | Minor | Low |
| F-01 | Suitable for all-optical operation in the infrared | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | I. Abdelwahab et al., Giant and tunable optical nonlinearity in single-crystalline 2D perovskites due to excitonic and plasma effects, Adv. Mater. 31, 1902685 (2019) | abstract | confirmed |
| C-002 | W. Y. Liang et al., High optical nonlinearity in low-dimensional halide perovskite polycrystalline films, Opt. Express 28, 24919 (2020) | abstract | confirmed |
| C-003 | T. Ghosh et al., Experimental evidence of free carrier generation in 2D hybrid organic-inorganic perovskites, Adv. Opt. Mater. 14, e03689 (2026) | abstract | confirmed |
| C-004 | S. Kumar et al., Femtosecond carrier dynamics and saturable absorption in graphene suspensions, Appl. Phys. Lett. 95, 191911 (2009) | full_text | confirmed |
| C-005 | L. Kappei et al., Direct observation of the Mott transition in an optically excited semiconductor quantum well, Phys. Rev. Lett. 94, 147403 (2005) | abstract | confirmed |
| C-006 | Y. Gong et al., Boosting exciton mobility approaching Mott-Ioffe-Regel limit in Ruddlesden-Popper perovskites by anchoring the organic cation, Nat. Commun. 15, 1893 (2024) | full_text | confirmed |
| C-007 | J.-C. Blancon et al., Scaling law for excitons in 2D perovskite quantum wells, Nat. Commun. 9, 2254 (2018) | full_text | confirmed |
| C-008 | K. R. Hansen et al., Measuring the exciton binding energy: Learning from a decade of measurements on halide perovskites and transition metal dichalcogenides, Adv. Opt. Mater. 12, 2301659 (2024) | full_text | corrected |
| C-009 | M. B. Price et al., Hot-carrier cooling and photoinduced refractive index changes in organic-inorganic lead halide perovskites, Nat. Commun. 6, 8420 (2015) | full_text | confirmed |
| C-010 | M. Sheik-Bahae, A. A. Said, T.-H. Wei, D. J. Hagan, E. W. Van Stryland, Sensitive measurement of optical nonlinearities using a single beam, IEEE J. Quantum Electron. 26, 760 (1990) | metadata | unverified |
| C-011 | H. Gaur, H. Syed, B. Yendeti, S. V. Rao, Experimental evidence of two-photon absorption and its saturation in malachite green oxalate: A femtosecond Z-scan study, J. Opt. Soc. Am. B 35, 2906 (2018) | metadata | unverified |
| C-012 | R. Zhang et al., Nonlinear optical response of organic-inorganic halide perovskites, ACS Photonics 3, 371 (2016) | metadata | unverified |
| C-013 | A. Mushtaq et al., Femtosecond induced third-order optical nonlinearity in quasi 2D Ruddlesden-Popper perovskite films, Mater. Adv. 3, 8211 (2022) | metadata | unverified |
| C-014 | A. Singh et al., Temperature-dependent excitonic emission characteristics of lead-free inorganic double perovskite, Phys. Chem. Chem. Phys. 24, 4065 (2022) | metadata | unverified |
| C-015 | K. Mondal et al., Unusual higher-order nonlinear optical properties in Au-coated triangular Ag-Au nanostructures, Opt. Lett. 46, 4879 (2021) | metadata | unverified |
| C-016 | A. Seetharaman et al., Tunable nanosecond and femtosecond nonlinear optical properties of C-N-S-doped TiO2 nanoparticles, J. Phys. Chem. C 121, 24192 (2017) | metadata | unverified |
| C-017 | H. Haug and S. Schmitt-Rink, Basic mechanisms of the optical nonlinearities of semiconductors near the band edge, J. Opt. Soc. Am. B 2, 1135 (1985) | metadata | unverified |
| C-018 | N. F. Mott, Metal-Insulator Transitions, Taylor & Francis, London (1990) | none | unverified |
| C-019 | R. W. Boyd, Nonlinear Optics, 4th ed., Academic Press (2020) | none | unverified |
| C-020 | B. S. Kumar et al., Structural reorganization drives exciton relaxation pathways in layered 2D Ruddlesden-Popper (RP) perovskite (BA)2PbI4, Small 22, e09142 (2026) | metadata | unverified |
| C-021 | D. H. Cao et al., 2D homologous perovskites as light-absorbing materials for solar cell applications, J. Am. Chem. Soc. 137, 7843 (2015) | metadata | unverified |
| C-022 | A. Du et al., Structural, vibrational, photoelectrochemical, and optical properties of two-dimensional Ruddlesden-Popper perovskite (BA)2PbI4 crystals, Nanoscale 15, 8675 (2023) | metadata | unverified |
| C-023 | P. S. Mathew and P. V. Kamat, Cation migration in physically paired 2D and 3D lead halide perovskite films, Adv. Opt. Mater. 12, 2300957 (2024) | metadata | unverified |
| C-024 | N. Fallah and A. Ajami, Asymmetry in the closed-aperture Z-scan transmittance curve, J. Opt. Soc. Am. B 42, 2047 (2025) | metadata | unverified |
| C-025 | Y. Wang et al., Ultra-broadband nonlinear saturable absorption for two-dimensional Bi2TexSe3-x nanosheets, Sci. Rep. 6, 33070 (2016) | metadata | unverified |
| C-026 | H. Guo et al., Nonlinear optical saturable absorption properties of 2D VP nanosheets and application as SA in a passively Q-switched Nd:YVO4 laser, Materials 17, 2585 (2024) | metadata | unverified |

## Appendix C: Limits of this review

- Full text could not be reached for [14], [24], [46] and [26]; judgements on them rest on abstracts. The values attributed to [24] (−2.4 × 10⁵ cm/GW) and the Mott density of [46] could not be checked.
- [40] (Z-scan method) and [41], [43], [45] were not opened; statements about the thermal-lens criterion (ΔZp−v = 1.7 Z0) and Z-scan practice rest on the paper's own description and are unverified judgement.
- Pulse energy and average power, the thermal relaxation time, the carrier-density estimates and the TA intensity definition are my calculations from stated inputs with the assumptions named in the text; the paper gives none of them.
- Values read off plots (Fig. 1d, 2b–c, 3b, 4a inset) carry the reading uncertainty of the axis; Figs. 2a and 3a have no y scale. The n2 axis units are read as labelled ("n2 × 10⁻¹ cm²/GW"), and the finding in C-08 depends on that reading.
- The raw Z-scan and TA data were not available (on request only); no fits were redone.
- No reference to a Wiley or Optica full text could be opened from this environment; this limits the Phase 4 reading of [14], [24] and [46].
