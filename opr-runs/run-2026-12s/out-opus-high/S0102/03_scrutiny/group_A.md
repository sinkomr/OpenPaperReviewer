# Group A: Samples, data reduction and calculation set-up

### A-01: Synthesis of the two samples

**Claim (verbatim).** "A polycrystalline sample of Ba3HoRu2O9 was synthesized using a solid-state reaction method ... as described in Ref. [21]." (Sec. II, p. 2)

**Internal evidence.** A statement of method. No X-ray or neutron diffraction pattern, lattice parameters, phase-purity statement, impurity content or sample mass is given for the samples measured. Whether the Ho sample is the one used in [18] or [20] is not stated.

**Literature.** [21] could not be opened (metadata only, C-008). The route is the standard one for this family (as in [18], C-002, which describes a solid-state preparation for Ba3HoRu2O9).

**Alternatives.** Not applicable to a method statement; the lack of characterization matters for later claims (an impurity phase such as Ho2O3 or a Ru-based secondary phase could contribute a relaxation component, see B-02, B-03).

**Standard practice.** A µSR paper normally shows or cites phase-purity data for the samples measured (P-8, P-20). Optional here for the statement itself.

**Strongest reading.** Both samples were made by the standard solid-state route.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p. 2
- **Summary:** Standard synthesis route stated; no characterization of the measured samples is shown, which matters for later claims, not this one.

### A-02: Background asymmetry for the Ho fits

**Check.** Abg = 0.907 % is consistent with the long-time level of the 2 K curve in Fig. 2a (≈ 1 %). No uncertainty is given and it is not said whether Abg was fixed or free (P-3, P-9); for a value this small this does not affect any conclusion. The LF fits use 1.5 % and 2.4 % (pp. 5, 7) without comment; different backgrounds for the same sample and instrument are worth a sentence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A ≈ 1 % background agrees with the long-time asymmetry in Fig. 2a; uncertainty and fixed/free status not stated.

### A-03: The 11 % background for Ba3GdRu2O9 "will not affect much"

**Claim (verbatim).** "The fitting gives Abg = 11 %, which is relatively large ... This background will not affect much, as we are getting all the features reasonably well." (p. 4)

**Internal evidence.** Below TN the sample signal is A1 + A2 ≈ 5.0–5.5 % (Fig. 3c, read ± 0.3 %), on top of 11 % background: about two thirds of the measured asymmetry at 5–10 K is background. The Gaussian component (σ ≈ 0.13 µs⁻¹, Fig. 3d) decays only to ≈ 30 % of its initial value by 12 µs (exp(−σ²t²/2) with t = 12 µs, calculation), so over the fitted window a slowly decaying Gaussian and a constant background are strongly correlated. No fit with Abg fixed at other values, and no comparison with a measurement of the empty holder, is shown. "Getting all the features reasonably well" is a statement about fit quality, not about parameter stability.

**Literature.** None cited.

**Alternatives.** A different Abg would move weight between the constant and the slowly relaxing Gaussian, changing A2, σ and the A1/A2 ratio that E-02 and D-03 rely on. Nothing in the paper excludes this.

**Standard practice.** Fix the background from a separate measurement (silver-plate or high-field calibration) or show that the conclusions survive a range of Abg (P-9, P-11, P-28). Needed here because D-03 and E-02 use the Gaussian amplitude and its ratio.

**Strongest reading.** The fits describe the spectra with an 11 % background; whether the Gaussian/exponential split survives other backgrounds is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 2b; Fig. 3c,d
- **Would settle it:** refit the Gd spectra with Abg fixed from a silver-holder calibration and with Abg varied by ±2 %, reporting A2, σ and A1/A2.
- **Summary:** Background is twice the sample signal below TN and degenerate with a slow Gaussian; no sensitivity test supports "will not affect much".

### A-04: MEOWN grid "to accurately map" the potential

**Claim (verbatim).** "The calculations were performed on an 80 × 80 × 80 voxel grid resolution to accurately map the electrostatic potential landscape of the unit cell." (p. 9)

**Internal evidence.** Settings are given (grid, 5000 training iterations, 500 L-BFGS-B and 500 Newton-Raphson steps). No convergence test against grid size, no uncertainty on site coordinates, and no statement of the crystal structure (space group, lattice parameters, atomic positions, source) used as input. The MEOWN code is not available ([35]: "protected by a copyright agreement").

**Literature.** [35] (C-004, full text) describes the method; its benchmark for these two compounds cites the paper under review rather than an independent calculation.

**Alternatives.** Not applicable.

**Standard practice.** Report the input structure and a convergence check; validate sites against DFT+µ for this structure type (P-2, P-29). The convergence check is optional for the statement; the validation matters for E-03 to E-10.

**Strongest reading.** The calculation used the stated grid; its accuracy is not demonstrated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; C-004
- **Would settle it:** a grid-convergence test and a DFT+µ comparison for Ba3HoRu2O9, with the input structure stated.
- **Summary:** Settings stated, but "accurately" is not backed by a convergence test, the input structure, or available code.

### A-05: TN1 = 46 K and TN2 = 10 K

**Claim (verbatim).** "Ba3HoRu2O9 shows two successive magnetic orderings, TN1 = 46 K and TN2 = 10 K and a complex magnetic ground state" (Abstract)

**Internal evidence.** The text itself cites "the previously reported transition below 50 K [18]" (p. 3). 46 K is where Fig. 3b shows a one-point bump in λ1 and λ2; Fig. 3a shows no loss of asymmetry at 46 K.

**Literature.** [18] (C-002, full text) reports TN1 ≈ 50 K (K1 order) and TN2 ≈ 10 K; [20] (C-003) gives TN1 = 50 K and TN2 = 10.2 K.

**Alternatives.** None needed.

**Standard practice.** Quote the established ordering temperature and the µSR feature separately (P-16).

**Strongest reading.** Two orderings near 50 K and 10 K are established by neutron diffraction; 46 K is the temperature of the µSR anomaly reported here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; Fig. 3b; C-002; C-003
- **Would settle it:** state TN1 ≈ 50 K from [18] and give the µSR anomaly temperature separately, with its uncertainty.
- **Summary:** Two orderings are established by the cited neutron work, but at TN1 ≈ 50 K; 46 K is this paper's µSR anomaly, presented as the ordering temperature.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (D-03, E-02), A-04 (E-03, E-05)
- Registry changes made in this phase: none
