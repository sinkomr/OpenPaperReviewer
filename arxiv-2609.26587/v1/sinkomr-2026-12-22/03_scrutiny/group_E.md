# Group E: crystal-field analysis

All CEF numbers here were recalculated in this review from Eq. 4 with the Table II parameters (J = 5/2 Stevens operators, gJ = 6/7, mean field as in Eq. 3 with λ in mol/emu).

### E-01: point-charge model

**Claim (verbatim).** "We have analysed the magnetocrystalline anisotropy using the point charge model due to the CEF" (Sec. III E)

**Internal evidence.** No charges, distances or point-charge estimate of any Blm appear. The parameters are obtained by fitting ("The fitting of experimental data yields").

**Literature.** Fitted Stevens-operator Hamiltonians are standard; [26]-[28] not opened.

**Alternatives.** Not applicable.

**Standard practice.** Say "fitted CEF parameters" (P-5).

**Strongest reading.** A fitted tetragonal Stevens Hamiltonian with molecular field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III E
- **Would settle it:** Showing a point-charge calculation, or renaming the method.
- **Summary:** The parameters are fitted; no point-charge calculation is shown.

### E-02: level scheme 0, 491, 671 K

**Claim (verbatim).** "The analysis reveals a CEF level scheme comprising three doublets, with a ground state and two excited states at 491 and 671 K" (Abstract)

**Internal evidence.** Diagonalization reproduces 0, 491.5, 670.9 K and the Table II wave functions (ground doublet 0.931|±5/2> − 0.365|∓3/2>). No parameter has an uncertainty, and the fit also has λx, λz and an unreported χ0 per direction. The fit misses the 2 K magnetization (E-04). Recomputed 1/χ at 390 K is 348 ([001]) and 1138 ([100]); the plotted curves read about 325 and 1170, so Fig. 5 may not correspond exactly to the quoted set (P-10).

**Literature.** The paper reports agreement with neutron data [7, 17] and about 500 and 750 K from [41] (p. 8), close to its values; none of these was read here. Neutron work determined the splittings on polycrystals [C-004, abstract]; its values were not reached.

**Alternatives.** Other (B20, B40, B44, χ0, λ) sets may fit χ(T) as well; no correlation or uniqueness analysis is given.

**Standard practice.** Uncertainties and a spectroscopic comparison with numbers (P-2, P-12).

**Strongest reading.** Kramers doublets split by several hundred kelvin with a mainly |±5/2> ground state. The two energies to three digits are model output.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table II, Fig. 5; C-004
- **Would settle it:** Inelastic neutron energies and intensities with uncertainties, fitted jointly with χ and M.
- **Summary:** A large splitting is plausible, but 491 and 671 K carry no uncertainty and rest on a fit that misses the magnetization.

### E-03: susceptibility anisotropy explained

**Claim (verbatim).** "The pronounced anisotropy observed in the magnetic susceptibility … is quantitatively explained within the crystal electric field (CEF) framework" (Abstract)

**Internal evidence.** Fig. 5a: the curves follow both directions above about 50 K, with visible offsets (about 10 % at 390 K on [001], although the quoted parameters themselves give 348 against data near 358, so the plotted curve, not the parameter set, is off there). This needs λx = −460 against λz = +4.1 mol/emu and a separate χ0 subtraction whose values are not given. Comparing Fig. 2a (raw) with Fig. 5a shows χ0 for [100] is about 6 × 10^-4 emu/mol (1/685 − 1/1160), some 40 % of the measured χ at 390 K. With λx = 0 the CEF term alone gives 1/χ = 678 at 390 K, so λx and χ0 trade off.

**Literature.** Not needed.

**Alternatives.** Anisotropic exchange, conduction-electron terms or a background can produce the same offsets; no fit with λx constrained is shown.

**Standard practice.** Report χ0, θp and their sensitivity; the CW window 340-390 K lies below the first excited level (491 K), where fixing µeff = 2.54 µB does not isolate χ0 (P-5).

**Strongest reading.** CEF anisotropy plus two free exchange constants and two backgrounds describes χ above about 50 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 5a, Table II
- **Would settle it:** Fit of the unsubtracted χ with χ0 as a stated free parameter, with correlations.
- **Summary:** High-temperature susceptibility is described only with a very large fitted hard-axis exchange and unreported background terms.

### E-04: magnetization consistent with the CEF ground state

**Claim (verbatim).** "CeRu2 Ge2 exhibits magnetization, which is fully consistent with the CEF derived ground state wave function" (Abstract)

**Internal evidence.** Easy axis: the ground doublet gives gJ⟨Jz⟩ = (6/7)(0.867 × 2.5 − 0.133 × 1.5) = 1.69 µB; the self-consistent M at 2 K is 1.67-1.71 µB up to 7 T. Measured: 1.99 µB, 0.30 µB (18 % of the model value) more. The plotted curve (1.76-1.80 µB) is also short. Hard axis: model about 0.027 µB at 7 T (Fig. 5b curve about 0.02), measured 0.155 µB, five to seven times more. Mean field: 1/χ of the model along [001] minus λz vanishes near 4.4 K, against TC = 7.5 K. Adding back χ0 (estimated from Figs. 2a, 5a) changes M(7 T) by under 0.01 µB. Without λx the model would give 0.60 µB along [100] at 7 T; λx ≈ −70 mol/emu would give 0.155, against −460 from χ.

**Literature.** A moment near 1.99 µB is what the paper says earlier work found [6, 17].

**Alternatives.** Misalignment or conduction-electron polarization could add moment; neither is part of the model or tested.

**Standard practice.** A CEF set must reproduce the saturated moment (P-11). The paper says the CEF value is "slightly less" (E-08), but the abstract and conclusion state full consistency.

**Strongest reading.** The model gives the right easy axis and order of magnitude of the moment. The axis is judged separately (E-05, Supported); what remains, quantitative consistency of the magnetization, does not hold.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 2d, 5b, Table II
- **Would settle it:** A refit including M(B) that reproduces 1.99 and 0.155 µB, or an independent measurement of the extra moment.
- **Summary:** The model gives 1.69-1.80 µB against 1.99 measured, and several times too little along [100].

### E-05: easy axis [001]

**Check.** Fig. 2d shows [001] easy; B20 < 0 and a |±5/2>-dominated doublet (gzz large) give the same axis, as recalculated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d, Table II
- **Summary:** Measured and model easy axes agree.

### E-06: Schottky confirmation

**Claim (verbatim).** "that was further confirmed from the Schottky effect in the magnetic part of the heat capacity data." (Abstract)

**Internal evidence.** The curve for levels 0, 491, 671 K peaks near 6 J/(mol K) near 220 K (recomputed: 6.1) and follows the smooth Cmag of Fig. 5c from about 150 K. It uses the energies from the χ, M fit, so it is a check, not an independent fit. Fig. 5c data do not look like the difference of the Fig. 4a curves: reading both at 600 dpi (±1.5 J), Ce − La is about 13 at 186 K, 7 at 196 K, 14 at 241 K, 19 at 281 K, near zero at 290-296 K and −20 at the single outlying point at 300 K; over 180-285 K it averages about 10, while Fig. 5c gives 5-6 throughout, smooth to ±0.3. At 100 K the two agree (about 2). No smoothing, selection or other data set is described. Between 50 and 100 K the data lie well above the curve.

**Literature.** [41] reports a similar peak according to the paper; not opened.

**Alternatives.** Lattice mismatch with LaRu2Ge2 and addenda errors are comparable to the signal at high T (P-3, P-9).

**Standard practice.** Show the raw difference, or state the processing.

**Strongest reading.** The raw difference is of the order expected for a splitting of several hundred K; it cannot discriminate level energies.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a, 5c
- **Would settle it:** Publication of the raw Cp of both samples and the steps giving Fig. 5c.
- **Summary:** The Schottky curve uses the fitted gaps, and the smooth data it matches do not follow from the scattered curves of Fig. 4a.

### E-07: large negative λx is anisotropic exchange

**Claim (verbatim).** "This should be regarded as the large anisotropic exchange rather than as a direct measure of huge antiferromagnetic exchange field along the hard axis." (Sec. III E)

**Internal evidence.** No exchange model or independent determination. With λx = −460 the hard-axis M is 5-7 times too small (E-04), so the constant does not describe the low-temperature data.

**Literature.** Analogy to CeRh6Ge4 [29], not opened.

**Alternatives.** Compensation of the χ0 subtraction (E-03); CEF parameters that are wrong along [100].

**Standard practice.** Test λx against M(B) (P-4).

**Strongest reading.** λx is an effective fit parameter.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II, Fig. 5
- **Would settle it:** Exchange constants from neutron dispersion.
- **Summary:** The physical meaning of λx is asserted; it may be a fitting compensation.

### E-08: shortfall of the CEF moment explained by mixing

**Claim (verbatim).** "The CEF derived magnetization is slightly less than the observed experimental moment. This is due to the mixing of the |± 25 ⟩, |± 32 ⟩ ground state wavefunction." (Sec. III E)

**Internal evidence.** Mixing explains why the model moment (1.69) is below 2.14 µB. It cannot explain why the model is below the data (1.99): more mixing widens that gap. A pure |±5/2> doublet would give 2.14, so the data imply less mixing, about |⟨−3/2⟩|² ≈ 0.04 rather than 0.13, if the moment is CEF only.

**Literature.** Not needed.

**Alternatives.** Wrong CEF parameters; conduction-electron polarization.

**Standard practice.** P-11.

**Strongest reading.** The model moment is reduced from 2.14 by mixing. The paragraph after Eq. 7 says this (reduction "from the expected 2.14 µB /Ce"), which is correct; the excess of the data over the model is counted under E-04, so this wording error is Minor on its own.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II, Figs. 2d, 5b
- **Would settle it:** A ground-state wave function from neutrons or XAS.
- **Summary:** Mixing accounts for the model value, not for the measured excess over it.

### E-09: low-temperature deviation does not affect the parameters

**Claim (verbatim).** "The deviation of the CEF derived inverse susceptibility at low temperature for B ∥ [100] may be attributed to the magnetic ordering and domain formation. This does not affect the validity of the CEF parameters" (Sec. III E)

**Internal evidence.** In Fig. 5a the [100] data leave the curve below roughly 40 K, about five times TC.

**Literature.** Not needed.

**Alternatives.** Short-range order, or a model error along [100] as in E-04.

**Standard practice.** Show that the fit is stable to the fitted temperature range (P-5).

**Strongest reading.** The fit is a high-temperature description.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Would settle it:** Refits over several temperature ranges.
- **Summary:** Ordering and domains are not shown to explain a deviation starting far above TC.

### E-10: agreement with neutron results

**Claim (verbatim).** "the CEF energy levels align well with the values estimated by Böhm et. al. using inelastic neutron scattering [17]." (Sec. III E)

**Internal evidence.** No literature values are quoted here; p. 8 quotes about 500 and 750 K from [41].

**Literature.** [17] was not reached; its listed title is a thermodynamic study. Loidl et al. [7] did determine the splittings by neutron time of flight [C-004, abstract], but the values are not in the abstract.

**Alternatives.** Not applicable.

**Standard practice.** Tabulate literature values (P-12).

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III E; C-004
- **Would settle it:** A table of the published neutron levels.
- **Summary:** The compared values are not stated and the sources were not readable; the neutron attribution to [17] should be checked.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 3 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
