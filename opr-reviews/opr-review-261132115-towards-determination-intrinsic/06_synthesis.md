# Review of "Towards determination of intrinsic spin properties in MAPbI3 crystals using spin noise spectroscopy"

| | |
|---|---|
| Paper | arXiv:2611.32115, v1 (24 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports spin noise spectra of one 15.9 µm MAPbI3 crystal at 3–15 K and 2.5–20 mT, in transmission and reflection. It separates an electron line and two hole lines, reads hyperfine (nuclear-field) offsets from their low-field Larmor frequencies, fits activated broadening with temperature, and infers from geometry-dependent line strengths that electrons sit near the surface and weakly localized holes in the bulk. The spectroscopy is well executed and several results stand: the line assignment (B-01), hyperfine-dominated hole dephasing at low temperature (D-06), compatibility of the temperature broadening with activated hopping (D-02), the probe-power dependence that a hyperfine mechanism alone cannot explain for electrons (D-09), and an upper bound on spin diffusion (E-01). The headline spatial-distribution claim (E-05) is not established. It rests on area ratios with no uncertainties and no measured absorption coefficient, and the detection-phase and resonance alternatives are not excluded. The quantitative consistency between localization lengths and hyperfine widths (D-07) is one comparison, not the two the abstract describes, and it depends on a hyperfine constant whose cited source gives a different value.

**In plain language.** The authors listen to the tiny random flickering of electron and hole spins in a perovskite crystal. They show convincingly that the holes are trapped and that their spins are mostly scrambled by the magnetic noise of lead nuclei. Their most striking claim is that electrons and the two kinds of holes sit at different depths in the crystal. It comes from comparing light reflected from the crystal with light passing through it, and other explanations for the difference have not been ruled out. Some numerical cross-checks also depend on an input constant that does not match the source the paper cites for it.

## 2. What the paper establishes

- **Line assignment and g-factors (B-01, B-03).** The peaks scale linearly with field at the positions expected for electrons (g = 2.64) and holes (g = −0.39), inside the ranges reported in Ref. [29] [C-005]. The quoted zero-field offsets f0 reproduce the plotted points.
- **Localized carriers (B-05, E-01).** The low-field Larmor offsets and the equal widths in transmission and reflection (D < 0.5 × 10^-3 cm²/s, recomputed from Eq. (8)) show that the carriers are not mobile on the spin-lifetime scale.
- **Two hole groups of different localization (B-07, part of B-04).** The h2 line has both a larger f0 and a larger activation energy than h1, so two indicators agree on the ordering.
- **Hyperfine-dominated hole dephasing at ≈ 4 K (D-06).** Hole widths at low temperature are mainly Gaussian and show nuclear-field offsets that a common residual field cannot produce. This agrees with Hanle/PR results on a similar crystal [C-001].
- **Temperature dependence (D-01, D-02, D-03).** Widths saturate below about 6 K and rise in an Arrhenius-like way. As the paper words it, this is compatible with activated hopping out of the probed ensemble (model of [C-003]).
- **Power dependence (C-05, C-07, D-09).** Areas grow roughly linearly with probe power (log slopes about 0.9–1.1), not quadratically. Hole T2* falls with power, and electron T2* changes with power from the lowest power used, which is enough to show that a hyperfine mechanism alone cannot account for electron widths.
- **Derived numbers recompute.** T2* from Eq. (4), aloc from Eq. (6), σ from Eq. (7) and D from Eq. (8) all reproduce the tabulated values (07_verification.md, Numbers).
- **Method design.** The probe enters the same face in both geometries, so excitation conditions are identical and only detection differs. Homodyne detection reaches 7 W/cm2. The paper states plainly that the two-hole decomposition is an effective description of a distribution (Sec. VIII).

## 3. Main problems

### 3.1 Critical

**Spatial distribution of carriers (E-05; also E-04, E-03, E-06).** The abstract and conclusions state that electrons lie near the surface, weakly localized holes in the bulk and strongly localized holes between them. The evidence is Table II, double ratios of fitted areas between reflection and transmission at two energies, interpreted through Eqs. (9)–(10). Problems, all checkable in the paper:
- Table II has no uncertainties. The h1 area in reflection at 1.624 eV is "extremely weak" and overlaps h2 and the two background Lorentzians (Fig. 8c; B-02, A-03).
- The absorption coefficient of the crystal is not measured. Under the paper's own Eq. (10), a double ratio of 0.3 at the "weak absorption" energy requires αL ≥ 0.6 (at least about 45% absorption) even if the species were at opposite faces (E-04).
- The homodyne phase (VPR setting) in each geometry is not stated (Sec. II). The detected amplitude of each spin depends on this phase and on the carrier's detuning from its own resonance, as in the model of Ref. [28] [C-003, Eq. 16]. The paper itself proposes that electron and hole resonances lie at different energies (Sec. IV). Phase or detuning differences between the two detection paths would change the relative weights without any depth dependence.
- Sec. VII itself calls the result a hypothesis ("we can hypothesize that, on average").

What would resolve it: repeat the comparison with the crystal flipped so the probe enters the other face, which should invert the double ratios if the distribution is spatial; measure α(Ep) on this crystal; state and vary the homodyne phase in both geometries; give uncertainties on Table II.

### 3.2 Major

- **"Consistent with both" is one comparison, with an unverified constant (D-07, D-05, D-04).** σ0 is defined as f0/√2 (Eq. 2) and fixed in all fits, so the hyperfine dephasing rates are not independent of the zero-field shifts. The single comparison gives agreement for h2 (26 ± 3 vs 25 ± 7 MHz) and a factor of about 1.8 for h1 (15 ± 4.5 vs 8.5 ± 3.5 MHz). The input A_Pb = 72 µeV is attributed to [3, 4, 6]. Ref. [3] gives "about A = 100 µeV" [C-006], the [4] preprint gives no value [C-001], and only the abstract of [6] was reachable [C-008]. With 100 µeV the estimates become 20.6 and 36.7 MHz. The effective mass (m^3/4 dependence) and the hydrogenic interpretation of Ea are not propagated. The resolution is to give the source and convention of A and a full uncertainty budget.
- **Same carrier families as PL-based methods (F-01).** The number of components matches Ref. [4] [C-001], but the nuclear-field scales do not. Converted to field, SN f0 gives about 0.7, 2.2 and 6.4 mT (e, h1, h2), against Hanle widths of 9, 0.5 and 37 mT, ratios of about 3–14. The ordering of the electron relative to the holes is reversed. The paper acknowledges that direct comparison is "not straightforward". The resolution is SN and Hanle on the same crystal.
- **Intrinsic electrons (C-08).** Linear area scaling (C-07) shows that the spin count does not grow with probe power. But electron T2* depends on power from 7 W/cm2 up (C-06), and the abstract says the electrons are "affected by the probe light". Photo-charging that saturates below the lowest power is not excluded. The resolution is lower-power or duty-cycled SN showing power-independent electron widths.
- **Electron T2* rises with power (C-06).** It rises from 3 to 7 ns up to 210 W/cm2, then falls to about 5.5 ns at 350 W/cm2, the power used for the whole temperature series. An error bar is shown for only one point.
- **Degree of localization for electrons (B-04, D-08).** The electron f0 (25 MHz) rests on a single 2.5 mT point. It equals the shift a 0.68 mT transverse residual field would cause, and no field calibration is described. The paper's own two electron localization indicators disagree by a factor of 3 (D-08).
- **Absorption interpretation (E-04).** As in 3.1.

## 4. Minor and cosmetic points

- A-03: field independence of the two zero-frequency Lorentzians is asserted, not shown; their origin is unknown.
- B-02: no single-Voigt fit, residuals or model comparison for the hole spectrum.
- B-06: Sec. III attributes all carriers' dephasing to nuclei; Secs. VI and VIII argue otherwise for electrons.
- C-02: the trion ordering rests only on the area trend (Unsupported as stated).
- C-03: h2 T2* does not decrease with energy; Ref. [5] reports constant hole times in films [C-007].
- C-04: the free-parameter robustness check is not shown.
- C-09: h2 T2* drops about 20% between the two lowest powers.
- D-08: the electron hyperfine constants used for σe = 6 MHz are not given.
- D-10: exchange is offered without an estimate.
- E-01: l = sqrt(D T2*) is about 13–23 nm (1.4–3.8 aloc), not "1–2 aloc".
- E-03: the 0.6 → 0.4 change in Table II has no uncertainty.
- F-04: whether Refs. [5], [6] state the absence of weakly localized holes in films could not be checked (abstracts only).
- Q-4: γa = 5000 ± 2500 MHz is identical for electrons and h2; Q-9: the forward SN is largest at 1.624 eV, the energy at which transmission is said to vanish.
- Laser heating at 350 W/cm2 during the temperature series is not checked (D-02, D-03).
- Cosmetic: "Phys. Chem. Lett." for J. Phys. Chem. Lett. in Refs. [5], [14], [40]; Ref. [19] lacks a year; Ref. [40] title "ts relation"; "Fog. 1" (Sec. VII); the garbled sentence "Thus, we means that" around Eq. (8); two sections titled Conclusions (VIII, IX).

## 5. Concerns raised at intake

None (standard review).

## 6. References

- Supports: Ref. [7] [C-002] is accurately summarized (F-03). Ref. [29] [C-005] gives the g-factor ranges used (B-01).
- Supports in part: Ref. [4] [C-001] supports three carrier families and HF-dominated dynamics, but not the A_Pb value, and its widths differ from the SN-derived nuclear-field scales. Ref. [28] [C-003] supplies the model and Eq. (7) (for donor electrons in CdTe, with a factor 1.5 between measured and estimated widths there). Ref. [30] [C-004] supplies Eqs. (1)–(2); its regime δe τs ≫ 1 is only marginally met (δe τs ≈ 2–3.5). Ref. [3] [C-006] gives A ≈ 100 µeV, not 72 µeV.
- Could not access (abstracts only): Refs. [5] [C-007] and [6] [C-008].
- Records: 38 of 39 DOIs match; Ref. [19] lacks a year. Ref. [39] has a published erratum whose text was not read [C-011].

## 7. Methods

- Topic 1 (homodyne SN in two geometries): sound in design; the background procedure and the homodyne phase per geometry are not stated.
- Topic 2 (fitting): no residuals, correlations, uncertainty method or model comparison, and the components overlap.
- Topic 3 (HF model): formulas reproduced and numbers recompute; the regime is marginal, the A constant is unverified and model inputs are not propagated.
- Topic 4 (field and temperature): no field-offset calibration; the T series is run at the highest power with no heating check.
- Topic 5 (absorption): α not measured, so the depth model is qualitative.
- Topic 6 (samples): one crystal; differences from the comparison crystals are not analysed.
- Topic 7: no data or code availability statement.

## 8. What would settle the open questions

1. **(Resolves the Critical finding)** Forward/back comparison with the crystal flipped, with α(Ep) measured, the homodyne phase stated and varied, and uncertainties on Table II (E-05, E-04).
2. Source and convention of A_Pb, and a σ-from-aloc estimate with the uncertainties of A, m and vc included; an independent measure of the Gaussian width (D-05, D-07).
3. SN and Hanle/PR on the same crystal at the same temperature, with nuclear-field widths compared component by component (F-01).
4. A field-offset check (±B, or a magnetometer at the sample) and electron f0 from several low fields (B-04, D-08).
5. Lower-power electron SN with per-point fit uncertainties (C-06, C-08).
6. Residuals, fit covariances and a one- vs two-hole-component comparison (B-02, Topic 2).
7. Temperature series repeated at low probe power (D-02, D-03).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: electrons and holes with different degrees of localization | established in part |
| D-06: hole relaxation at ≈ 4 K dominated by HF | established |
| D-02: temperature broadening attributable to activated hopping | established |
| D-07: localization lengths consistent with both HF rates and zero-field shifts | established in part |
| D-09: electron dynamics not explained by HF alone; affected by probe light | established |
| C-06: electron spin relaxation slows with increasing power | established in part |
| C-08: intrinsic electrons and holes | established in part |
| E-05: electrons near surface, h1 in bulk, h2 between | not established |
| F-01: SN and PL-based methods probe the same families | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Orthorhombic, EX = 1.636 eV (cited) | 1 | Supported | none | Medium |
| A-02 | Homodyne allows fixed field, low power | 1 | Supported | none | High |
| A-03 | Two field-independent zero-frequency terms | 1 | Partially Supported | Minor | Medium |
| B-01 | e and h lines assigned by g | 1 | Supported | none | High |
| B-02 | Hole spectrum needs ≥ 2 Voigts | 2 | Partially Supported | Minor | Medium |
| B-03 | g and f0 values | 2 | Supported | none | Medium |
| B-04 | Different degrees of localization | 2 | Partially Supported | Major | Medium |
| B-05 | All carriers localized at 3.5 K | 2 | Supported | none | Medium |
| B-06 | All carriers' dephasing from nuclei | 2 | Partially Supported | Minor | High |
| B-07 | h2 more localized than h1 | 2 | Supported | none | Medium |
| B-08 | T2* values in Table I | 1 | Supported | none | High |
| C-01 | Areas rise with energy, electron faster | 1 | Supported | none | High |
| C-02 | Negative trion below positive trion | 2 | Unsupported | Minor | Medium |
| C-03 | T2* decreases with energy | 1 | Partially Supported | Minor | High |
| C-04 | Free fits do not change T2* | 1 | Unsupported | Minor | Medium |
| C-05 | Hole T2* decreases with power | 1 | Supported | none | High |
| C-06 | Electron T2* 3 → 7 ns with power | 2 | Partially Supported | Major | Medium |
| C-07 | Linear, not quadratic, area vs power | 1 | Supported | none | Medium |
| C-08 | Intrinsic electrons and holes | 2 | Partially Supported | Major | Medium |
| C-09 | Hole T2* near intrinsic | 1 | Partially Supported | Minor | Medium |
| D-01 | Electron SN fades faster with T | 1 | Supported | none | High |
| D-02 | Broadening attributable to activated hopping | 2 | Supported | none | Medium |
| D-03 | Activation energies | 2 | Supported | none | Medium |
| D-04 | Ea as binding energy gives aloc | 2 | Partially Supported | Major | Medium |
| D-05 | σ from aloc agrees with σ0 for holes | 2 | Partially Supported | Major | Medium |
| D-06 | Hole relaxation HF-dominated at ≈ 4 K | 2 | Supported | none | Medium |
| D-07 | Consistent with both HF rates and shifts | 2 | Partially Supported | Major | High |
| D-08 | Electron σ 3× smaller than σ0 | 2 | Partially Supported | Minor | Medium |
| D-09 | Electron dynamics not HF alone | 2 | Supported | none | Medium |
| D-10 | Exchange as plausible candidate | 2 | Unsupported | Minor | Medium |
| E-01 | D < 0.5 × 10^-3 cm²/s; not mobile | 2 | Supported | none | Medium |
| E-02 | Amplitudes differ; h1 weak in back at HE | 1 | Supported | none | Medium |
| E-03 | Double ratios further from 1 at HE | 1 | Partially Supported | Minor | Medium |
| E-04 | Differences due to absorption | 2 | Partially Supported | Major | Medium |
| E-05 | Spatial distribution e/h2/h1 | 2 | Unsupported | Critical | Medium |
| E-06 | Bulk h1 consistent with film data | 2 | Unsupported | Minor | Medium |
| F-01 | Same families as PL methods | 2 | Partially Supported | Major | Medium |
| F-02 | DP not relevant for holes | 2 | Supported | none | Medium |
| F-03 | Summary of Ref. [7] | 1 | Supported | none | High |
| F-04 | h1 absent in films [5, 6] | 1 | Cannot Evaluate | Minor | Low |
| F-05 | Combined geometries promising | 1 | Supported | none | Medium |

Counts: 20 Supported, 15 Partially Supported, 5 Unsupported, 0 Contradicted, 1 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kotur et al., PRB 113, 245203 (2026) [4] (arXiv v1) | full_text | confirmed |
| C-002 | Kozlov et al., PRL 134, 256901 (2025) [7] (arXiv v1) | full_text | confirmed |
| C-003 | Zibinskiy et al., PRB 113, 205418 (2026) [28] (arXiv v1) | full_text | confirmed |
| C-004 | Glazov & Ivchenko, PRB 86, 115308 (2012) [30] | full_text | confirmed |
| C-005 | Kirstein et al., Nat. Commun. 13, 3062 (2022) [29] | full_text | confirmed |
| C-006 | Kirstein et al., ACS Photonics 9, 1375 (2022) [3] (arXiv) | full_text | confirmed |
| C-007 | Garcia-Arellano et al., J. Phys. Chem. Lett. 12, 8272 (2021) [5] | abstract | confirmed |
| C-008 | Lagüe et al., Nano Lett. 26, 4126 (2026) [6] | abstract | confirmed |
| C-009 | Smirnov et al., Phys. Usp. 64, 923 (2021) [18] | full_text | confirmed |
| C-010 | Oestreich et al., PRL 95, 216603 (2005) [17] | full_text | confirmed |
| C-011 | Cronenberger et al., PRB 103, 205208 (2021) [39] and erratum | metadata | unverified |
| C-012 | Cronenberger et al., PRL 123, 017401 (2019) [27] | abstract | confirmed |

## Appendix C: Limits of this review

- Refs. [3], [4], [7], [28] were read as arXiv preprints, not the published versions.
- Refs. [5], [6] and [27] were reachable only as abstracts; Ref. [39] and its erratum only as records (C-011, unverified: E-01's diffusion formula was checked by recomputation instead).
- References not opened: [14] (also cited for sample properties), [33] (D-01 consistency), [36], [37] (effective mass), [40] (absorption variation).
- No supplementary material, raw data or code exist to check fits; values were read from figures where needed (Fig. 3b, 4c, 6a, 6b, 7b), with reading uncertainty of a few percent.
- The whole review, including Phase 7, was run by one agent; no fresh-context verifier was available.
