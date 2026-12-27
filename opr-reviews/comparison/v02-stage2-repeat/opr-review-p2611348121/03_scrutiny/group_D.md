# Group D: Localization of the TLF

### D-01: A triangulation method combining lever arms and sensor shift is demonstrated

**Claim (verbatim).** "Here, we demonstrate a spatial triangulation method that combines the gate dependence of a TLF's detuning with the chemical potential shifts it induces in a sensing dot." (Abstract s2)

**Internal evidence.** The method is a grid search: for each candidate position, orientation (x, y, z) and displacement (1 to 10 Å), simulate the sensor shift and five detuning lever arms and keep the candidates whose simulation interval overlaps each measured interval (p.3). Fig. 8 shows the sets shrinking as datasets are added, and Figs. 3 and 7 apply the procedure to synthetic data. The method is shown working on one real TLF and on five synthetic ones.

**Literature.** [14] (C-004) gives a benchmark for electrostatic triangulation: a probability density with 68% and 95% regions, and an independent check of the predicted position against separate data. This paper gives neither a stated joint confidence nor an independent check. [3] (C-003) confirms that absolute localization is sensitive to model assumptions, which the synthetic tests here do not probe (see E-01).

**Alternatives.** The surviving set could reflect model error (geometry, material parameters, the Teff scale of the lever arms, the monopole approximation) rather than the TLF's position. Nothing in the paper tests this: all synthetic data come from the same simulator as the inversion.

**Standard practice.** A localization method is normally demonstrated by recovering a known answer under realistic errors, including systematic ones, and by giving the coverage of its stated region (P-6, P-22, P-23). Here recovery is shown for five synthetic cases with assumed random uncertainties, and no coverage statistics.

**Strongest reading.** A model-based inversion that returns the axis-aligned configurations consistent with six measured numbers, and that recovers the true configuration inside its surviving set in the synthetic cases shown, under the stated uncertainties and with the same model on both sides.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.3, Fig. 3, Fig. 7, Fig. 8; C-004; C-003
- **Would settle it:** a test on synthetic data generated with a different geometry or material parameters from those used in the inversion, over many random synthetic TLFs with the experimental error structure, reporting how often the true position lies in the surviving region.
- **Summary:** The procedure runs and recovers synthetic truths under identical models; no systematic-error test, coverage or independent check.

### D-02: The sensor shift alone leaves the problem underconstrained

**Claim (verbatim).** "We demonstrate that just using the chemical potential shift leads to an underconstrained problem and that multiple TLF locations, orientations and dipole moments are consistent with the same chemical potential shift."

**Check.** Fig. 2(a) shows a large region (a dome through the oxide, cap, spacer and part of the SiGe below, with dipoles 1 to 10 eÅ) and the "Sensor" row of Fig. 8 shows all orientations and dipoles surviving. One number against seven unknowns (three positions, orientation, magnitude) must leave a large set, so this is a consequence of counting that the figures confirm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a), Fig. 8
- **Summary:** One observable cannot fix the position; Fig. 2(a) and Fig. 8 show it.

### D-03: The lever arms were critical to localizing the TLF

**Check.** Fig. 8: the sensor shift alone and P alone leave everything; adding P and T2 to the sensor removes the horizontal orientations; adding S and SS2 reduces the dipole set to 3 and 4 eÅ. Fig. 2(b) shows the lever arms alone place the TLF in the oxide and the top of the SiGe spacer. The statement holds within the model. Note that T1 changes nothing visible in Fig. 8, and that the dipole discrimination comes from S and SS2, whose measured bounds are wide ([−0.46, 0.72]) and near zero ([−0.047, 0.053]).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), Fig. 8
- **Summary:** Fig. 8 and Fig. 2(b) show lever arms are what restrict orientation, dipole and depth, within the model.

### D-04: The TLF is localized to 1 nm by 31 nm by 4 nm

**Claim (verbatim).** "The TLF was localized to a region bounded by x = -157 nm and x = -156 nm, y = 230 nm and y = 261 nm, and z = 6 nm and z = 10 nm, as shown in Fig. 2(c)." (Results, p.4)

**Internal evidence.** Fig. 2(c)/(d) and the text agree with each other and with the abstract and Conclusion (1, 31, 4 nm). The region is the intersection of six overlap tests on a 1 nm xyz grid and 1 Å dipole steps, so "1 nm in x" is two grid points and the continuous extent of the allowed set is not determined. The tolerance used for the sensor shift is not stated (C-02). The numerical-uncertainty intervals come from one linecut through the sensing-dot centre (Appendix B) and are applied to the whole volume; interpolation error is not quantified (B-06). Only the oxide permittivity (8 versus 10) and electron count (16 to 20) were varied; geometry, other materials and the Teff scale of the lever arms (C-01) were not.

**Literature.** [14] (C-004) reports a confidence region at stated levels; here the "95 %" applies to each dataset separately (p.4), and a pass in all six intervals does not carry a stated joint level: if the six tests were independent and the model exact, the true configuration would fail at least one about 26% of the time (1 − 0.95^6), before any widening by numerical uncertainty. The tests are correlated (the lever arms share one fit), so this is only an order of magnitude. [3] (C-003): "absolute localization thus remains elusive" without well-justified assumptions.

**Alternatives.** The 1 nm width in x is near the gate edge of P (about 3 nm inside it, Fig. 2(d) zoom; reading ±5 nm), so it depends on how accurately the model's gate edge matches the real one, which is not stated. A model error that moves the lever-arm ratios would move the region.

**Standard practice.** Tier 3: a localization at this scale needs the evidence to exclude ordinary explanations, namely a stated confidence level, systematic-error propagation and an independent check (P-11, P-22, P-23, P-26). The synthetic cases (Fig. 3) bracket neither the experimental error structure nor model error: assumed uncertainties of 50 µV and 1 µeV/mV give a volume from z = 5 to 79 nm, and 20 µV and 0.1 µeV/mV give 22 nm in z; the real data (lever-arm half-widths from 0.05 to 0.7 µeV/mV) lie between these and yield 4 nm, which may be because the TLF sits close to a strongly coupled gate, but the paper does not show it.

**Strongest reading.** Within the paper's model and the stated inputs, only configurations in a small cluster at x ≈ −157 to −156 nm, y ≈ 230 to 261 nm, z ≈ 6 to 10 nm (grid resolution 1 nm) pass all six overlap tests. The quoted dimensions are the extent of that set, not a positional uncertainty with a stated confidence.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c)(d), p.3 criterion, p.4, Appendix B p.7, Fig. 3; C-004; C-003
- **Would settle it:** the localization repeated over variations in geometry, material parameters, Teff scale and sensor tolerance, with the resulting region reported as a probability region, and a check against a defect of known position.
- **Summary:** A grid-resolved consistency set under one model, presented as a precise localization without a confidence level or systematic error.

### D-05: The TLF lies in the bulk of the ALD oxide

**Claim (verbatim).** "within the bulk of the atomic layer deposited aluminum oxide, identifying the material hosting this individual charge-noise source." (Abstract s4)

**Internal evidence.** In the model, the surviving region is z = 6 to 10 nm and the oxide is 0 to 15 nm (Fig. 1(a)), 5 to 6 nm from either edge. Fig. 2(b) shows lever arms alone give the oxide and the top of the SiGe spacer; the sensor shift removes the spacer. Candidate positions on the layer interfaces and in the quantum well were excluded (p.2), so an interface TLF could not be returned, though points 1 nm either side were tested.

**Literature.** [15] (C-001) states a 15 nm ALD Al2O3 dielectric and that Device 1 has four overlapping aluminum gate layers with a thermally formed oxide between layers. The thermally formed inter-gate oxide lies between the stacked gate layers, above the ALD surface (the z = 0 plane of the model, Fig. 1(a)), so it is not a candidate host for a TLF at z = 6 to 10 nm; gate heights affect the electrostatics (B-01), not which material lies at that depth.

**Alternatives.** Model error in the gate stack or the oxide thickness would shift the z coordinate; the ε_r (8 versus 10) and electron-number (16 to 20) variations of Appendix B, taken from one linecut (Fig. 6), are carried into the simulation intervals of the overlap test (p.3, p.7), so they are in the region; geometry and the other material parameters are not varied. Appendix A rejects charge traps but that rejection is itself doubtful (F-01).

**Standard practice.** Identifying a host material from a modelled depth needs the depth's error budget, including geometry (P-7, P-26); only part is given.

**Strongest reading.** In the model, the allowed positions lie in the oxide layer, not in the SiGe spacer or at the well. The region is 5 to 6 nm from the nearest interface; whether systematic errors of that size (gate stack, oxide thickness, the lever-arm scale of C-01, the sensor tolerance of C-02) are excluded is not shown, and the depth discrimination between oxide and spacer rests on the sensor-shift constraint (Fig. 2(b) versus 2(c)).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a), Fig. 2(b)(c), p.2 search domain; C-001
- **Would settle it:** the localization repeated with the real multi-layer gate stack and with oxide thickness and permittivity varied, reporting the depth range relative to each interface and each gate.
- **Summary:** In the paper's model the region is in the oxide; the host-material claim inherits the unquantified model error.

### D-06: The TLF is vertically oriented

**Claim (verbatim).** "The TLF was determined to be vertically oriented"

**Check.** Fig. 8: after adding P and T2 to the sensor shift only z survives, and further datasets do not change this, so the orientation is robust to the loss of T1, S and SS2 within the model. Only the x, y, z axes were tested (three orientations, p.2); a tilted dipole was not. [3] (C-003) assumes gate screening makes a TLF in the oxide a dipole perpendicular to the 2DEG, which agrees with the result but is not a test of it. The signs of the lever arms and of the sensor shift relative to the labelled states (P-27) are not described, so whether ±z was handled is not visible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, p.2; C-003
- **Would settle it:** the search repeated with arbitrary orientations (a polar angle grid) and with the sign convention stated.
- **Summary:** Vertical is the only axis-aligned orientation that fits; tilted dipoles were not tested.

### D-07: The dipole magnitude is 3 to 4 eÅ

**Claim (verbatim).** "The measurements are consistent with a vertically oriented TLF with a magnitude of 3 to 4 eÅ." (Abstract s5)

**Internal evidence.** Fig. 8: the last row leaves z at 3 and 4 eÅ only. Without the sensor shift 6 eÅ also survives (row "P, T2, T1, S and SS2"), so the sensor shift rejects 6, and the move from 3 to 9 eÅ to 3 and 4 eÅ comes from adding S and SS2. Dipole magnitudes were tried in 1 Å steps only, so "3 to 4" means the integer steps 3 and 4 passed and 2 and 5 failed: the allowed continuous range is probably wider than 3 to 4 (about 2.5 to 4.5) and 3.5 was not asked. Order of magnitude: a vertical dipole of 3.5 eÅ in the oxide about 63 nm above the sensor dot, unscreened with ε = 10, shifts the dot by 1.44 eV·nm × 0.35 nm / (10 × (63 nm)²) ≈ 13 µeV, against 10.6 µeV measured: the same order, so the value is plausible.

**Literature.** [18] (C-002): measured alumina TLS dipoles span 0.1 to 3.3 eÅ (mean 0.96 eÅ in amorphous films); 3 to 4 eÅ is at or above the top of that range and the paper does not say so (B-07). [15] (C-001): the S and T1 values in its own rate fit (1.2 and −0.8 µeV/mV) are outside the Table I bounds the paper uses, and the S and SS2 constraints are what pick 3 and 4 eÅ, so the magnitude depends on lever arms that [15] itself treats loosely. The lever-arm scale also depends on the Teff model (C-01).

**Alternatives.** Model error in the monopole approximation, Teff scale, or sensor tolerance would move the dipole value, for the same reasons as in D-04.

**Standard practice.** A quantity at the edge of the known range for the material needs a check of its plausibility and its sensitivity (P-14, P-24, P-25).

**Strongest reading.** Within the model, with lever arms taken from Table I of [15] and axis-aligned orientations, displacements of 3 and 4 Å pass and 1, 2, 5 to 10 Å do not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, p.4; C-001; C-002
- **Would settle it:** the search repeated with fine dipole steps, with the lever arms rescaled for the Teff uncertainty, and with the paper's inferred value compared with microscopic candidates for oxide defects.
- **Summary:** 3 and 4 Å pass on a 1 Å grid under one model; the real range is wider and model-dependent, and sits at the top of measured alumina dipoles.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04, D-05 (G-01, G-02)
- Registry changes made in this phase: none
