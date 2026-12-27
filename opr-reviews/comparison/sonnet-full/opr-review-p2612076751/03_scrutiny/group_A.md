# Phase 3: Group A, Samples and thermodynamic properties

### A-01: Bi-flux growth

**Check.** The route (arc-melted precursor, Bi flux 1:1:1:15, slow cool from 1100 C, centrifuge) is described and Fig. S1(d) shows mm-sized cubic crystals. Starting-material purities are not given, and phase purity is treated under A-03.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: EDS composition

**Check.** The values deviate from 33.3 at.% each by -2.0 (Dy), +1.7 (Pt) and +0.4 (Sb). That is within the usual 1-2 at.% accuracy of standardless EDS, so 'close' is fair. No uncertainty, number of spots, standards or second crystal is given; for a carrier density of about 1e18 cm^-3 a percent-level off-stoichiometry cannot be excluded.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: Laue characterization

**Claim (verbatim).** "The crystal quality and orientation were checked by Laue x-ray diffraction using a Proto COS diffractometer" (Sec. II.A, p. 2; Fig. S1(b))

**Internal evidence.** Fig. S1(b) is a single Laue pattern with four-fold symmetry along [001]; it shows orientation and, for the probed spot, a single crystalline domain. No powder or single-crystal diffraction, no lattice parameter and no search for Bi-flux inclusions or second phases is reported. Which crystal gave the Laue pattern, the EDS and the transport data is not stated.

**Literature.** No source is needed beyond the checklist card on flux-grown crystals (P-40).

**Alternatives.** Bi flux inclusions or surface flux films would add a high-mobility, low-density semimetal in parallel (nonlinear Hall, large MR); the negative MR argues against a large Bi fraction, but nothing in the paper measures it. Twinning or misoriented grains would blur angular data; the Laue spot sharpness is not discussed.

**Standard practice.** A careful flux-growth report shows phase purity (powder XRD or equivalent), residual-flux checks and which specimen was used for each measurement (P-40, P-44). None of these is present. Only the missing flux check is needed for the transport conclusions.

**Strongest reading.** The crystals are oriented, cubic-looking single crystals at the spot probed by Laue; phase purity and flux-free surfaces are not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A; Fig. S1(b)
- **Would settle it:** Powder or single-crystal X-ray diffraction with lattice parameter on crystals from the same batch, and a check for Bi (for example EDS maps) on the measured crystals.

### A-04: AFM order at 2.2 K

**Check.** chi(T) at 5 mT shows a broad maximum near 2.3 K with a decrease below; C(T) shows a lambda anomaly at 2.2 K (Fig. 1d) and theta_P is negative. Together these are the usual signs of AFM order. The magnetic structure is not determined (no neutron data), and the susceptibility feature is a rounded maximum rather than a sharp cusp.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-05: Bulk nature of the transition

**Check.** A lambda anomaly in C(T) with a peak of about 13 J/mol K (Fig. 1d inset) is a bulk signature, and it moves to lower T in field. No entropy balance is shown (R ln 2 expected for a doublet ground state), and sample mass and addenda are not described, but the claim is only that the transition is bulk.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-06: Curie-Weiss fit

**Claim (verbatim).** "The inverse magnetic-susceptibility (χ−1(T)) follows the Curie-Weiss law in the temperature range 100–300 K [Fig. 1(b)], yielding an effective magnetic moment µeff = 10.41 µB and a Curie-Weiss temperature θP = −14 K." (Sec. III.A, p. 2; Fig. 1(b))

**Internal evidence.** Fig. 1(b) is linear over 100-300 K. Reading the plotted line at 100 K (about 9.5) and 300 K (about 26.7 emu^-1 mol Oe) gives a slope of 0.086, a Curie constant of about 11.6 emu K/mol Oe and mu_eff = sqrt(8C) of about 9.6 muB (+-0.3 muB for the reading), not 10.41 muB. For 10.41 muB and theta_P = -14 K the curve would reach 23.2 at 300 K, not 26.7. The Curie-Weiss temperature read from the intercept (about -10 to -13 K) is compatible with -14 K. No uncertainty, fit range statement beyond '100-300 K', sample mass or demagnetization is given.

**Literature.** No source needed; the free-ion value is addressed in A-07.

**Alternatives.** A mass or molar-mass normalization error, or a fitted range different from 100-300 K, would shift mu_eff; neither is documented.

**Standard practice.** Card T-MAGNETOMETRY asks for the normalization and the fit definition (P-34, P-35); mass and fit uncertainty are absent.

**Strongest reading.** chi^-1(T) is linear above 100 K with a negative Weiss temperature of order -10 to -14 K and an effective moment of about 9.6 to 10.4 muB, close to the Dy3+ value within 10 %.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b)
- **Would settle it:** The fitted Curie constant and range with their uncertainty, and the sample mass used for normalization.

### A-07: Free-ion comparison

**Check.** The Hund's-rule free-ion value for Dy3+ (J = 15/2, g = 4/3) is g sqrt(J(J+1)) = 10.65 muB, not 10.48 muB. The stated 10.41 muB is within 2 % of the correct value, so 'close' holds, but the number quoted for the free ion is not the standard one.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. III.A

### A-08: Schottky hump

**Check.** A rounded maximum at 8 K with the 4f9 ion in a cubic crystal field is a standard crystal-field Schottky feature, and the reduced M(7 T) and the departure of 1/chi from linear below 100 K agree. No lattice subtraction or CEF level scheme is fitted, so the attribution is qualitative; the wording 'can be attributed' is accordingly modest.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-09: Metamagnetic anomaly

**Check.** The inset shows a broad maximum of dM/dB at 0.8 T at 2 K, which is the usual form of a metamagnetic crossover in an antiferromagnet with a small easy-plane or spin-flop scale. It is broad, so 'transition' is better read as a crossover; the sweep direction and rate are not stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-10: Reduced magnetization and CEF

**Claim (verbatim).** "reaching approximately 6 µB in 7 T. This value is considerably smaller than 10.48 µB free-ion moment of Dy3+, indicating a strong influence of CEF on the magnetic ground state." (Sec. III.A, p. 3; Fig. 1(c))

**Internal evidence.** Fig. 1(c) shows M(7 T) of about 5.5 to 5.8 muB at 2 K and still rising, so the curve is not saturated. The comparison quantity for a saturation moment is gJ = 10 muB, not the effective paramagnetic moment 10.48 (or 10.65) muB. A smaller value is expected for a single crystal with a cubic-CEF ground state and for an antiferromagnet at 7 T.

**Literature.** No source needed.

**Alternatives.** Incomplete polarization of an antiferromagnet at 7 T (A-11 puts AFM suppression near 3 T, so partial); the field direction [001] may be a hard direction for the CEF ground state; both give a reduced moment without needing a 'strong' effect.

**Standard practice.** A CEF claim would normally be tested by fitting M(B), chi(T) and C(T) with a CEF Hamiltonian; only qualitative statements are made.

**Strongest reading.** The 2 K magnetization at 7 T is about 60 % of the Dy3+ saturation moment gJ = 10 muB, which is compatible with a crystal-field-influenced, not yet saturated state.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-07
- **Basis:** paper: Fig. 1(c)
- **Would settle it:** A CEF fit to M(B), chi(T) and C(T), or magnetization measured to higher field.

### A-11: AFM suppression with field

**Check.** The inset shows the lambda peak moving to lower T and shrinking from 0 to 3 T, and no anomaly at 5 T. The 4 T point is not measured, so 'approximately 3 T' is a coarse bound (suppressed somewhere between 3 and 5 T). It matters for the later '4 T crossover' claims (C-08).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group A summary

- Verdicts: 7 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
