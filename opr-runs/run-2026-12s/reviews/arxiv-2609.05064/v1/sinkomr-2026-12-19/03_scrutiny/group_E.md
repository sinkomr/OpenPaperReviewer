# Group E: Variation among substrates and the LO-TO splitting

### E-01: Maximum efficiency does not scale with peak absorption

**Claim (verbatim).** "Across the relevant TO modes, the maximum switching efficiency does not appear to scale directly with the substrate absorption coefficient, as summarized in Table II." (p. 6)

**Check.** From Table II (11 mode entries with both values): Spearman rank correlation of peak absorption coefficient with maximum efficiency ρ = 0.41, which is not significant for n = 11 (|ρ| > 0.62 needed at 5%); the largest coefficient (MgO 11.4 µm⁻¹) gives 98% and a 4.2 µm⁻¹ coefficient (TiO2) gives 95%, while α-SiO2 at 4.6 gives 30% (calculation from Table II, in this review). The conclusion is cautiously worded ("does not appear"). Table II mixes conditions (10 µm/s, quarter-waveplate, 10 nm interlayer) and a "peak" coefficient that is not the pulse-averaged absorption for narrow lines (C-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The rank correlation of Table II values is ρ = 0.41 (n = 11), not a direct scaling.

### E-02: LO-TO splitting tendency

**Claim (verbatim).** "For several of the investigated substrates, Table II shows a corresponding tendency for modes with a large LO-TO splitting to be accompanied by a high maximum switching efficiency, although this trend is not universal across all samples." (p. 6)

**Internal evidence.** Pairs (normalised LO-TO splitting %, maximum efficiency %) from Table II: TiO2 (100, 95); α-SiO2 (12.6, 30); LiNbO3 (73.7, 82), (21.0, 91), (4.0, 68); KTaO3 (88.8, 51), (32.0, 92); ZnO (41.7, 76); MgO (84.9, 98); Al2O3 (98.4, 59), (16.8, 63), (9.0, 95). Spearman ρ = 0.12 for the 12 pairs; ρ = 0.11 without the KTaO3 value that comes from the ≈ 29 µm recovery (n = 11); ρ = −0.03 also without α-SiO2 (n = 10). For n = 12 a 5% significance level needs |ρ| > 0.58 (calculation from Table II). Substrates that follow the trend: TiO2, MgO, α-SiO2 and ZnO; those that do not: Al2O3 (the largest splitting, 98.4, gives 59%, the smallest, 9.0, gives 95%), KTaO3, LiNbO3 (4.0 gives 68%). The efficiencies also depend on conditions that differ by sample (A-05) and are single values without uncertainty. The authors' wording ("several", "not universal") is hedged, but Table II does not show a tendency beyond what four of seven substrates would give by chance.

**Literature.** Not applicable.

**Alternatives.** Excitation conditions, film differences and the unequal definition of the maximum (E-06, A-05).

**Standard practice.** Correlation with uncertainties across independent samples (P-21). Absent.

**Strongest reading.** Four substrates follow a positive trend and three do not; the 12 pairs show no rank correlation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II, Fig. 3
- **Would settle it:** Maximum efficiency versus LO-TO splitting with uncertainties for samples measured under identical conditions.
- **Summary:** Table II gives ρ = 0.12 between LO-TO splitting and maximum efficiency (n = 12), so the stated tendency is not shown.

### E-03: LO-TO splitting and the phonon magnetic moment

**Claim (verbatim).** "Because the Born effective charges and ionic masses enter both the LO–TO splitting and the phonon magnetic moment, the LO–TO splitting inherently contains features relevant to the phonon’s magnetic response." (p. 6)

**Check.** Eq. (1) is the single-oscillator result: with ε(0) − ε∞ = n e² Z*²/(ε0 μ ω_TO²) and ω_LO²/ω_TO² = ε(0)/ε∞ (Lyddane-Sachs-Teller), ω_LO² − ω_TO² = n e² Z*²/(ε0 ε∞ μ) (derivation); its units reduce to s⁻² (m⁻³ C² / (F m⁻¹ kg) = J m⁻² kg⁻¹ = s⁻²). For the multi-mode substrates of Table I the LO frequencies come from the zeros of the full ε(ω) and depend on all modes, so a per-mode splitting is a pairing of neighbouring TO and LO values, not a per-mode Z*. Eq. (2) gives M = Σ γ_i L_i with γ_i = eZ*_i/2M_i and an angular momentum that scales with the squared displacement times the frequency; the splitting depends on Z*²/μ and not on these. Both depend on Z* and masses, so "features relevant" is true in a qualitative sense; "inherently" and any quantitative link are not shown. Refs. [2], [38], [39] were not opened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. (1)-(2), Table I
- **Would settle it:** A mode-resolved calculation of the phonon magnetic moment (as in Ref. [2]) for each substrate compared with the measured maximum efficiency.
- **Summary:** Both quantities depend on Z* and mass, which is qualitatively true; no mode-resolved link to the moment is given.

### E-04: LiNbO3 versus KTaO3

**Claim (verbatim).** "Despite having comparable peak absorption coefficients, switching in LiNbO3 is substantially stronger than in KTaO3." (p. 4)

**Check.** Table II: peak absorption 4.8 µm⁻¹ (LiNbO3, 91%) against 4 µm⁻¹ (KTaO3, 51%). KTaO3 also reaches 92% near 29 µm (Table II, Fig. 3), so the statement concerns the TO window only. The two samples were measured differently: LiNbO3 with a quarter-waveplate and fluence "tuned for each wavelength measurement", KTaO3 by transient grating at 20 µm/s (p. 4; the paper notes this may raise LiNbO3's apparent efficiency). LiNbO3 values are single points without error bars, with one value below zero. The paper's own caveat applies, and the comparison is of two samples.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-05
- **Basis:** paper: Table II, Fig. 3, p. 2, p. 4
- **Would settle it:** Both samples measured with the same excitation scheme and fluence.
- **Summary:** In the TO windows 91% exceeds 51%, but under different measurement schemes, so the substrate cannot be credited.

### E-05: ZnO versus MgO

**Check.** MgO reaches ≈ 98% and ZnO ≈ 76-79% (Table II, Figs. 2a, 3), both by transient grating at 20 µm/s with 5 nm interlayers. The efficiency of MgO exceeds 50% from ≈ 16.1 to 24.8 µm (≈ 8.7 µm) and of ZnO from ≈ 20.5 to 23.8 µm (≈ 3.3 µm; ≈ 5.5 µm if the single 51% point at 18.5 µm is counted); the Reststrahlen bands are 13.8-25.2 µm (11.4 µm) and 16.9-24.3 µm (7.4 µm) (Table I), so "spectrally narrower" follows the narrower band.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** ZnO is lower (≈ 76-79% against ≈ 98%) and narrower than MgO, in line with its narrower Reststrahlen band.

### E-06: Variation across substrates indicates substrate-dependent properties

**Claim (verbatim).** "the substantial variation in switching efficiency across substrates indicates that additional substrate-dependent properties influence the magnitude of the response." (p. 7)

**Internal evidence.** Maximum efficiencies range from ≈ 30% (α-SiO2) to ≈ 98% (MgO) (Table II). The samples differ in more than the substrate: one sample each, sweep speed (α-SiO2 10 µm/s), excitation scheme (LiNbO3), interlayer (Al2O3 10 nm), and the same Al2O3 sample changed by ≈ 45-50 points at 17 µm between two datasets (A-06). The GdFeCo layers on the different surfaces were not characterised, so the film's contribution to the variation is not separated. Of the five samples measured by transient grating at 20 µm/s (TiO2, KTaO3, ZnO, MgO and the 10 nm-interlayer Al2O3), four reach 76-98% and KTaO3 reaches ≈ 51% in its TO window; the lowest value of all (α-SiO2) was taken under a different condition.

**Alternatives.** Film differences between depositions, run-to-run changes in the setup, fluence.

**Strongest reading.** The efficiencies of the seven samples differ widely (≈ 30-98%); among the five measured by transient grating at 20 µm/s the range is ≈ 51-98%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-05
- **Basis:** paper: Table II, p. 2, p. 7
- **Would settle it:** Replicate samples per substrate and common excitation conditions.
- **Summary:** The spread is real in the data, but it cannot be separated from sample and condition differences.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03 (E-02)
- Registry changes made in this phase: none
