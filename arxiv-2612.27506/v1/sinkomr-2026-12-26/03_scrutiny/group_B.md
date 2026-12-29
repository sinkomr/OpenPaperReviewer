# Group B: Transmon spectroscopy

### B-01: Transmon dataset

**Check.** A direct statement of the dataset; 54 TLS over 56 GHz gives 1.93 GHz⁻¹µm⁻² with A = 0.5 µm², which matches the end of the measured curve in Fig. 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II; Fig. 1
- **Summary:** Dataset counts agree with the plotted curve.

### B-02: Fitted ρ = 0.35 GHz⁻¹

**Claim (verbatim).** "We fit the CDF to extract ρ ≡ σA = 0.35 ± 0.07 GHz−1 ." (Sec. II, p.2)

**Internal evidence.** 54 TLS over 56 GHz is 0.96 GHz⁻¹ above the detection limit. Integrating Eq. 1 gives about ρ[ln(2Smax/Smin) − 1]; with Smax ≈ 163 MHz and Smin ≈ 6.7 MHz this is 2.9ρ, so ρ ≈ 0.33 to 0.37, consistent. The fitted curve in Fig. 1 reaches zero near 6.7 MHz although the stated limit is 5 MHz.

**Literature.** Eq. 1 is the form of [11] [C-008].

**Alternatives.** Missed splittings at small S would raise ρ; the fit offset suggests some sensitivity loss near 5 MHz.

**Standard practice.** P-3: uncertainty given; its derivation is not.

**Strongest reading.** ρ ≈ 0.35 GHz⁻¹ for these transmons.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II; Fig. 1; C-008
- **Summary:** Recomputation from the counts gives the quoted value.

### B-03: Band labelled 95%

**Claim (verbatim).** "The black solid lines are the 95% confidence interval based on a Poisson point process." (Fig. 1 caption, p.2)

**Internal evidence.** With N = 54, a 1σ Poisson band on the final value 1.93 is 1.93 × (1 ± 1/√54) = 1.67 to 2.19. The black lines in Fig. 1, enlarged, end at 1.67 and 2.19 (±0.02). A 95% band would be about ±27%, roughly 1.4 to 2.45.

**Literature.** Not needed: arithmetic.

**Alternatives.** A different interval construction would still not give a 95% Poisson interval half this wide for 54 counts.

**Standard practice.** P-17, P-18.

**Strongest reading.** The plotted band is a one-standard-deviation (about 68%) counting interval.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1 and its caption
- **Would settle it:** Relabel the band or replot it at 95%.
- **Summary:** The plotted band has the width of 1σ, not 95%.

### B-04: 20% standard error

**Check.** 0.07/0.35 = 20%. The pure counting error for 54 TLS is 14%, so the figure includes something more, not described. The Fig. 1 caption rounds σ = 0.70 ± 0.14 to ± 0.2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II; Fig. 1
- **Summary:** The ratio follows from the quoted fit.

### B-05: Transmon density in line with reports

**Claim (verbatim).** "we use TLS spectroscopy [14] on transmons to estimate the TLS density in the junctions, and show the estimated defect density is in line with reported values." (Sec. I, p.1; Fig. 1)

**Internal evidence.** σ = ρ/A = 0.70 (±0.14 to 0.2), against 0.5 quoted for phase qubits. The fabrication recipe of these transmons is not given.

**Literature.** Agrees within a factor of 1.4 with [11] [C-008]. The reference [10], by the same team, gives σ = 0.22 ± 0.02 GHz⁻¹µm⁻² for its junctions [C-007]; [15] reports 0.20 ± 0.10 for standard Al junctions from resonator measurements [C-011]. [6] quotes densities for surfaces and leads, not the barrier [C-004].

**Alternatives.** Differences in detection threshold, process or analysis may explain the spread; the paper does not discuss them.

**Standard practice.** P-15: lower published values should be stated.

**Strongest reading.** The transmon value is close to the historical phase-qubit value; published values span at least 0.2 to 0.7.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; C-008; C-011
- **Would settle it:** State the recipe and reconcile with Ref. [10].
- **Summary:** Agrees with [11] but not with lower values, including the team's own.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
