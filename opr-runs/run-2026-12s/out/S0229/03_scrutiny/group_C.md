# Group C

### C-01: Sign change of dσ/dT

**Check.** Fig. 1(d): the 1.4 V curve weakly rises with T and the 1.7-1.8 V curves fall; the change is between 1.5 and 1.6 V (S2), consistent with 'near 1.6 V'. The sign change over 6-285 K also includes phonon effects.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1(d) shows the crossover between 1.5 and 1.6 V.

### C-02: Apparent activation energy falls to zero

**Claim (verbatim).** "The activation energy decreases systematically with increasing gate voltage and vanishes within experimental uncertainty at VMIT = 1.4 V."

**Internal evidence.** Fig. 4(a): Ea falls from 20 meV (0.8 V) to 0.45 ± 0.5 meV (1.4 V). Over 135-285 K, kT = 11.6-24.6 meV, so Ea is at or below kT: at 1.1 V (7 meV) ln σ changes by only Ea/k x (1/135 - 1/285) = 0.32. Fits exclude data below 135 K, where S3 reports systematic deviations. Fig. S3(a) shows a dip common to all curves near 1/T = 0.0053 K^-1.

**Literature.** [15] treats the temperature dependence near the transition as strongly affected by screening and phonons and fits the threshold from σ(n) at low T instead [C-001].

**Alternatives.** A weak power law in T, or cancellation between activated or screening behaviour and phonon scattering, gives a small apparent slope that passes through zero where dσ/dT changes sign in the chosen window.

**Standard practice.** An activation energy is normally extracted where Ea exceeds kT and compared with other forms such as variable-range hopping (P-19). Neither is done.

**Strongest reading.** The slope of ln σ against 1/T between 135 and 285 K decreases smoothly with Vg and reaches zero near 1.4 V in this window.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4(a), S3
- **Would settle it:** Fits over a lower-temperature range where Ea exceeds kT, or a window-dependence plot of the zero crossing.
- **Summary:** The fitted slope vanishes near 1.4 V, but only as an apparent quantity with Ea below kT in one chosen window.

### C-03: Ea = 0 identifies the percolation threshold

**Claim (verbatim).** "The point at which Ea vanishes therefore identifies the percolation threshold"

**Internal evidence.** The identification follows from the schematic of Fig. 3, which the paper calls conceptual. The only quantitative cross-check offered, the scaling fit, fixes its critical density from this same VMIT (D-03). The zero crossing is a property of the 135-285 K window (C-02).

**Literature.** [15] obtains the percolation threshold from σ(n) at 50 mK and notes that the sign of dσ/dT is not a good indicator [C-001]. It does not use an Arrhenius zero.

**Alternatives.** The point where the high-temperature slope vanishes can be a thermal crossover, set by competing temperature dependences, with no percolation transition. Classical percolation itself concerns the T = 0 conducting network.

**Standard practice.** Threshold identification is normally from σ(n) near onset at the lowest temperatures with a free threshold (P-17).

**Strongest reading.** 1.4 V marks where transport over 135-285 K changes from weakly rising to flat with temperature.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4(a), S3; C-001
- **Would settle it:** Low-temperature σ(n) measured near onset, fitted with threshold and exponent free, giving a threshold that agrees with the Ea zero.
- **Summary:** Nothing independent shows that the high-temperature Arrhenius zero is a percolation threshold.

### C-04: Activated conduction describes the insulating side

**Claim (verbatim).** "transport is well described by thermally activated conduction of the form"

**Internal evidence.** Fig. S3(a): between 0.80 and 1.40 V, ln σ changes by at most about 0.9 over the window, with a common non-monotonic dip that the straight lines do not follow. Ea is below about 20 meV while kT reaches 24.6 meV. Data below 135 K, where activation should be clearest, deviate and are excluded.

**Literature.** Not needed.

**Alternatives.** Power-law or variable-range-hopping temperature dependence could describe changes this small equally well; none is tested.

**Standard practice.** Model comparison over a range with Ea much larger than kT (P-19).

**Strongest reading.** Over 135-285 K σ rises weakly with T and can be parametrized by an effective slope.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S3(a)
- **Would settle it:** Residuals and fits of activated, power-law and hopping forms over the full 6-285 K range.
- **Summary:** The data do not distinguish activation from other weak temperature dependences.

### C-05: dσ/dT crossover lies above the true threshold

**Claim (verbatim).** "Consequently, the sign change of dσ/dT is generally expected to occur above the true percolation threshold."

**Internal evidence.** Statement in S2, supporting why 1.5-1.6 V exceeds 1.4 V.

**Literature.** [15] states that a critical density from the sign of dσ/dT exceeds the fitted one [C-001]. It attributes this to quantum-classical crossover and screening, not to the localized-carrier hopping that S2 describes.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** The inequality is in the cited work; the mechanism given for it here is the paper's own.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** [15] reports the same inequality between the two density estimates.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
