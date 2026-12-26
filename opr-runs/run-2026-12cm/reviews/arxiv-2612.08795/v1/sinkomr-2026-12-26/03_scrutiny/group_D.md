# Scrutiny, group D: THz spectroscopy

### D-01: Visible in all four traces

**Check.** All four traces rise to 8–16 S/m and fall to the ±2 S/m noise floor within about 1–1.5 ps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Visible in all four traces.

### D-02: A small positive offset is visible in noisy traces; it is not a unique mark of a gap

**Claim (verbatim).** "a smaller long-lived component is apparent for all the samples, which is a signature of gapped materials" (p. 7, Fig. 3)

**Internal evidence.** The offset is about 0.5–1 S/m against ±2 S/m scatter; no average, fit or substrate trace.

**Literature.** [7] reports a similar component [C-002, abstract does not mention it].

**Alternatives.** Lattice heating of thermally activated or hopping carriers; capping layer or substrate response; baseline offset.

**Standard practice.** P-4, P-14.

**Strongest reading.** A weak positive signal persists to 10 ps on average.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Averaged long-delay traces with uncertainty and a bare substrate plus polystyrene control.
- **Summary:** A small positive offset is visible in noisy traces; it is not a unique mark of a gap.

### D-03: Positive Δσ fits semiconductors but does not by itself exclude a disordered or gapless conductor

**Claim (verbatim).** "A positive signal like the one resolved for the samples corresponds to the generation of conductive species after the absorption of the light pulse, which is typical of semiconductors." (pp. 7–8)

**Internal evidence.** Signs are positive in all four. The fits give c ≈ −1, meaning strongly localised carriers (Table 1).

**Literature.** [22] shows negative photoconductivity in Au and Ti films [C-010]; [23] shows that in graphene the sign changes with hydrogenation, through disorder and gap together [C-011]. The two opened (abstracts only) do not show that a positive Δσ requires a band gap; [24] [C-016] and [25] [C-017] were not opened.

**Alternatives.** A poorly conducting disordered or hopping solid whose conductivity rises with carrier temperature gives positive Δσ without a band gap. Nothing shown excludes it for these films.

**Standard practice.** P-14 is not met: no fluence or pump-wavelength dependence.

**Strongest reading.** Photoexcitation raises the THz conductivity in all four films, unlike a simple good metal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-010; C-011
- **Would settle it:** Δσ against pump fluence and photon energy, including a pump below 2Ea, and THz-TDS of the dark conductivity.
- **Summary:** Positive Δσ fits semiconductors but does not by itself exclude a disordered or gapless conductor.

### D-04: Matches the plot; absolute scale carries the ±40–60 % thickness uncertainty and an assumed excitation depth

**Claim (verbatim).** "all the samples have a THz photoconductivity between 7 and 17 S/m under our illumination conditions" (p. 8, Fig. 3)

**Internal evidence.** Peaks read 7.7–16.5 S/m. Eq. M1 divides by the whole film thickness d (6–11 µm, ± 2.6–4.5 µm); no absorption depth is given, and if the pump is absorbed in a thinner layer Δσ there is larger.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** P-2, P-15.

**Strongest reading.** Effective film-averaged Δσ of order 10 S/m, not comparable between metals to better than about a factor of two.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3; paper: Methods, thickness
- **Would settle it:** Absorbance at 800 nm and use of the excited depth in Eq. M1, with error propagation.
- **Summary:** Matches the plot; absolute scale carries the ±40–60 % thickness uncertainty and an assumed excitation depth.

### D-05: Methods give 260 µJ on a 1.1 mm spot, 274 µJ/mm2 (27 mJ/cm2), not 68

**Claim (verbatim).** "under our illumination conditions (68 mJ/cm2)" (p. 8)

**Internal evidence.** 260 µJ / [π (0.55 mm)^2] = 274 µJ/mm2 = 27 mJ/cm2; the Gaussian peak value for 1.1 mm FWHM is 19 mJ/cm2. Neither equals 68 mJ/cm2.

**Literature.** Not applicable.

**Alternatives.** A different run or a typo.

**Standard practice.** P-8, P-15.

**Strongest reading.** One of the stated fluences is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8; paper: Methods, p. 16
- **Would settle it:** The fluence actually used for Fig. 3.
- **Summary:** Methods give 260 µJ on a 1.1 mm spot, 274 µJ/mm2 (27 mJ/cm2), not 68.

### D-06: Carrier mobility is omitted, and the paper's own scattering times differ twofold

**Claim (verbatim).** "the photoconductivity is proportional to the product of the MOF absorption coefficient and the photon-to-electron conversion quantum yield." (p. 8)

**Internal evidence.** Δσ = e·n·μ, with n set by absorbed photons and yield and μ by scattering and localisation. Table 1 gives τ from 69 to 139 fs.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** P-8.

**Strongest reading.** Δσ scales with absorbed fraction, yield and mobility together.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1 and Table 1
- **Would settle it:** Restate with the mobility factor.
- **Summary:** Carrier mobility is omitted, and the paper's own scattering times differ twofold.

### D-07: Time traces are alike within noise; the wording is tentative

**Check.** Rise and decay agree within the noise for all four, although Cu's amplitude is about twice the others. The claim is phrased as a possibility and concerns dynamics.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Time traces are alike within noise; the wording is tentative.

### D-08: Re Δσ rising from near zero and negative low-frequency Im Δσ indicate localised carriers

**Check.** In all four, Re Δσ rises from near zero and Im Δσ is negative at low frequency, the usual localised-carrier form (for Cu, Im Δσ turns positive above about 1.2 THz). The fit quality is a separate matter (D-09).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Re Δσ rising from near zero and negative low-frequency Im Δσ indicate localised carriers.

### D-09: c sits at the model boundary in fits that miss the data by several S/m

**Claim (verbatim).** "Every sample shows a c parameter either very close to or equal to -1" (p. 9, Table 1)

**Internal evidence.** Cu: the fitted curves miss the data by up to about 7 S/m and have the wrong shape above 1.3 THz; Fe: the imaginary part misses by up to about 6 S/m. The quoted uncertainties (±0.01 to ±0.03; τ ± 1–4 fs) do not reflect this. No data uncertainties are plotted.

**Literature.** Drude-Smith reviews the model is taken from [26] were not opened.

**Alternatives.** A localised-oscillator or Drude-plus-Lorentzian model; a second resonance above 2 THz.

**Standard practice.** P-6.

**Strongest reading.** Within Drude-Smith, strong backscattering (c near −1) is required.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3; paper: Table 1
- **Would settle it:** Residuals, data error bars and a comparison with at least one other model.
- **Summary:** c sits at the model boundary in fits that miss the data by several S/m.

### D-10: Tabulated plasma frequencies are about 2500–3200 times too large for the plotted fits

**Claim (verbatim).** "(1.54 ± 0.02)·104 92 ± 2" (Table 1, p. 10 (ωp column, Co row; likewise Cu, Fe, Ni))

**Internal evidence.** Eq. 1 with the Table 1 values gives peak Re σ of 5×10^7 to 1.3×10^8 S/m; Fig. 3 shows 9–17 S/m. Reproducing the plotted peaks with the tabulated τ and c needs ωp = 4.8, 5.3, 7.1 and 4.6 ×10^12 rad/s (Co, Cu, Fe, Ni), not 1.1–1.9 ×10^16 rad/s. The ratios are not a single constant (3200, 2700, 2700, 2500), so a unit change alone does not fix all four. τ and c reproduce the plotted peak positions.

**Literature.** Not applicable.

**Alternatives.** A unit label error, or values from a different parameterisation.

**Standard practice.** P-8.

**Strongest reading.** τ and c are consistent with the curves; ωp is not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1; paper: Eq. 1; paper: Fig. 3
- **Would settle it:** Corrected ωp values with units, and the fit script.
- **Summary:** Tabulated plasma frequencies are about 2500–3200 times too large for the plotted fits.

### D-11: Follows from c ≈ −1 for the photoexcited carriers

**Check.** With c = −1, Eq. 1 gives zero DC conductivity. The statement is limited to the model; it refers to photocarriers at 0.5 ps, not to the measured dark DC conductivity of p. 6.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. 1
- **Summary:** Follows from c ≈ −1 for the photoexcited carriers.

### D-12: The abstract of [7] gives no scattering time and the full text was not reachable

**Claim (verbatim).** "The values for the scattering time listed in Table 1 are comparable, even if not in a strict quantitative way, to the ones that were reported for Fe3(THT)2(NH4).[7]" (p. 10)

**Internal evidence.** No value from [7] is quoted.

**Literature.** [7] abstract: Drude-type band-like transport, mobility up to about 220 cm2/Vs; no τ [C-002].

**Alternatives.** Not applicable.

**Standard practice.** None.

**Strongest reading.** Not judgeable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** The τ values of [7] side by side with Table 1.
- **Summary:** The abstract of [7] gives no scattering time and the full text was not reachable.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-08, D-09
- Registry changes made in this phase: none
