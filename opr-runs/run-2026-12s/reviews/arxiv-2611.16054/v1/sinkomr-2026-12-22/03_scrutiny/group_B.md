# Phase 3: Group B: Thermometry and its uncertainties

### B-01: Lattice expansion converted to Au temperature

**Claim (verbatim).** "Using in situ x-ray diffraction, we relate lattice expansion to temperature within a 1-µm-thick Au sample for commonly used 25-µm and 75-µm-thick Kapton-B (polyimide) ablators over a range of laser irradiances." (Abstract)

**Internal evidence.** Peak shifts to lower angle are large and grow with irradiance (Figs. 3 inset, S1, S2). The three reflections give the same strain to within about 0.15%. Two problems with the absolute scale. (1) Every solid+liquid point reads 1365–1420 K, above the 1337 K ambient-pressure melting point (Figs. 3, 4). (2) Peak positions from the vector paths of Figs. S1 and S2, measured against the drawn 'ambient Au peak' lines (31.58°, 36.62°, 52.76°), give strains about 0.2% larger than the legend ΔT implies (0.13–0.27% over the ten profiles), from r330 (0.29% against 0.08% for ΔT = 57 K) to r37 (2.07% against about 1.9%). Fig. 1(b), where the ambient lines are at the nominal Au positions, shows the same sense (strain 2.2% against about 2.0% at 1420 K). If the drawn lines were the reference, the legend ΔT would be low by roughly 100–150 K; more likely the lines are not the reference used, but the paper does not say. At the stated ~9.61 keV, ambient Au (111) would also fall at 31.80°, not 31.58°. The ambient patterns and measured ambient lattice parameters are not given.

**Literature.** The thermal-expansion reference [31] measured Au up to the melting point and reports that its Grüneisen fits fail close to melting [C-001]. The expected strains above use its Δa/a of 1.815% at 1333 K, with intermediate values recalled from standard expansion tables.

**Alternatives.** A different zero (drawn lines that are only nominal, detector distance with the 200-µm offset, or ambient offset) would explain the mismatch; an error in the zero actually used would shift all temperatures; uncertainty term (5) names an ambient offset but gives no value. Pressure or stress would change the lattice without temperature; the agreement of three reflections argues against a large anisotropic stress.

**Standard practice.** Ambient patterns overlaid on driven ones, the reference lattice parameter per shot, and a table of shots (P-3, P-14) are needed here.

**Strongest reading.** Heating of hundreds of kelvin to melting is established; individual temperatures are reliable to perhaps 100–200 K, not to the quoted 50–70 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, S1, S2; paper: §II A–C; C-001
- **Would settle it:** Show the measured ambient pattern for each driven shot and state its lattice parameter and how ΔT is referenced to it.
- **Summary:** Large thermal expansion is clearly measured, but absolute temperatures carry unresolved systematics of order 100 K or more.

### B-02: Temperature of shot r363

**Claim (verbatim).** "The shift of the fcc peaks relative to the ambient-temperature reference is consistent with a temperature of 1420 ± 47 K (∆T = 1122 K)." (§II A, Fig. 1(b))

**Internal evidence.** 1420 − 298 = 1122 K, consistent. In Fig. 1(b) the fcc (111) peak is at Q = 2.607 Å⁻¹ against 2.664 for the drawn ambient line, a strain of 2.2%, above the 1.8% of Au at melting and about 0.2% above what 1420 K would give by extrapolation.

**Literature.** Au melts at 1337 K at ambient pressure, and [31] has data only up to there [C-001].

**Alternatives.** Brief superheating of the solid; a biased zero (B-01); vacancy expansion near melting beyond the model; residual pressure (which would lower, not raise, the reading). Nothing in the paper separates these.

**Standard practice.** A value above a known limit should be stated and explained (P-12); the paper calls it a possible lower limit instead.

**Strongest reading.** The crystalline part of the foil is at or near the melting point.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b); C-001
- **Would settle it:** Refit r363 with the zero verified on the ambient shot and state why a solid reads above 1337 K.
- **Summary:** The crystalline Au value lies 83 K above the ambient melting point, outside what the error bar comfortably allows.

### B-03: Temperatures within model validation range

**Claim (verbatim).** "The inferred temperatures fall well within the range over which the Pamato model has been validated" (§II A)

**Internal evidence.** Figs. 1(b), 3 and 4 report 1365, 1398, 1409 and 1420 K.

**Literature.** Pamato et al. determined the expansion from 40 K to the melting point, 1337 K, fitted 298–1335 K for the polynomial form, and state that both Grüneisen forms fail to represent the data close to melting [C-001].

**Alternatives.** None.

**Standard practice.** Extrapolation should be declared (P-24).

**Strongest reading.** Temperatures below about 1300 K are inside the validated range.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: Figs. 3, 4
- **Would settle it:** State that the values above 1337 K are extrapolations.
- **Summary:** Reference data end at the 1337 K melting point; several reported values are 1365–1420 K.

### B-04: 1% volume equals about 100 K

**Claim (verbatim).** "can result in a ∼1% uncertainty in volume and an additional ∼100-K systematic uncertainty in the average temperature determination." (§II C)

**Internal evidence.** ΔT = (ΔV/V)/α_V: 0.01 / 4.18e-5 K⁻¹ = 239 K at 300 K; 0.01 / 6.13e-5 K⁻¹ = 163 K at 1335 K.

**Literature.** Both expansion coefficients are from [31] [C-001].

**Alternatives.** None.

**Standard practice.** The extra term should also be added to the plotted bars (P-4); the plotted bars of about 50–70 K evidently do not contain it.

**Strongest reading.** The lineshape term is about 160–240 K if the 1% in volume is right.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Correct one of the two numbers and include the term in the error bars of the asymmetric shots.
- **Summary:** With the volumetric expansion of Au, 1% in volume is about 160–240 K, not 100 K.

### B-05: Gradients minimal from symmetric peaks

**Claim (verbatim).** "For the majority of driven shots, the diffraction peaks remain symmetric despite measurable lattice expansion, suggesting that temperature gradients along the beam direction are minimal" (§II C)

**Internal evidence.** In Figs. S1 and S2 several profiles are visibly skewed (r46, r74) and r79 shows solid with liquid; the supplement attributes this to a hotter front. §II itself says gradients are only 'somewhat equilibrated'.

**Literature.** No outside source used.

**Alternatives.** Symmetric peaks can also come from instrumental width hiding a moderate spread. An order-of-magnitude estimate for a surface-weighted heat input: energy per area ρ c L ΔT = 19300 × 129 × 1e-6 × 1100 ≈ 2.7 kJ/m²; over 5–10 ns, q ≈ 3–5e11 W/m²; steady difference q L/(2k) with k ≈ 300 W/m/K is about 500–900 K for deposition entirely at the front face, and several times less for deposition spread over the foil.

**Standard practice.** A modelled depth profile convolved with the instrument width would test this (P-27).

**Strongest reading.** Gradients are not large enough to split the peaks in most shots, but their size is not bounded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S1, S2; paper: §II C
- **Would settle it:** Fit the profiles with a depth-dependent temperature model and quote the front-to-back difference.
- **Summary:** Visible asymmetry and coexisting solid and liquid show that gradients of some hundreds of kelvin are not excluded.

### B-06: Mixed-phase temperature as lower limit

**Claim (verbatim).** "For these shots, the determined foil temperature may be a lower limit." (§II C)

**Internal evidence.** If liquid is at the front, the fcc signal samples colder material, so the foil average is at least the solid temperature. The solid temperature quoted is, however, above 1337 K (B-02).

**Literature.** Melting point as in [C-001].

**Alternatives.** A positive bias in the thermometry would make the values upper rather than lower limits; not excluded.

**Standard practice.** See P-12.

**Strongest reading.** The hottest part of the foil is at least at melting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §II C; paper: Figs. 3, 4
- **Would settle it:** Resolve the zero offset (B-01).
- **Summary:** True of the foil average, but the crystalline reading itself already exceeds the melting point.

### B-07: Uncertainty budget captures the contributions

**Claim (verbatim).** "This approach provides an estimate of the uncertainty in the inferred temperature rise and captures both experimental and model-dependent contributions." (§II B)

**Internal evidence.** Six terms are listed but none is quantified. The further ~100 K of §II C is described as additional. Two uncoated 25-µm shots at 10 ns, 5.2 and 5.4e12 W/cm2, give 1127 and 1285 K (Figs. 4, S1), a 158 K difference against bars of about ±55 K. From 3.4e12 to 5.3e12 W/cm2 ΔT grows roughly as the cube of irradiance, so a 10% irradiance uncertainty would be about 30% in ΔT. No horizontal uncertainties are shown.

**Literature.** No outside source used.

**Alternatives.** The 158 K difference may be the irradiance step, shot-to-shot reproducibility or partial melting; the paper does not say.

**Standard practice.** A budget table and replicate shots are normally given (P-3, P-16).

**Strongest reading.** The bars represent part of the analysis uncertainty on a single shot.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §II B–C; paper: Fig. 4
- **Would settle it:** Tabulate the six terms per shot, add irradiance uncertainty, and show repeat shots.
- **Summary:** No term values are given, the lineshape term is outside the bars, and irradiance has no uncertainty although ΔT depends steeply on it.

### B-08: No stress-wave signature in VISAR

**Claim (verbatim).** "While thermally induced stress waves may, in principle, contribute to the measured response, no evidence of such effects is observed in the VISAR measurements." (§II A)

**Internal evidence.** No trace, time window or sensitivity bound is given.

**Literature.** None.

**Alternatives.** The consistency of the (111), (200) and (220) strains (B-01) is independent evidence against large anisotropic stress.

**Standard practice.** Show a representative trace (P-1).

**Strongest reading.** Not judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §II A
- **Would settle it:** Show the VISAR records up to the probe time.
- **Summary:** No VISAR record is shown.

## Group B summary

- Verdicts: 0 Supported, 5 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
