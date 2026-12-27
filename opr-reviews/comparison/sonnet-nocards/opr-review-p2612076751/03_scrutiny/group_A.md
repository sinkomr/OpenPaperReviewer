# Group A: Samples, magnetization and heat capacity

### A-01: Composition close to nominal

**Claim (verbatim).** "The measured composition, Dy:Pt:Sb = 31.3:35:33.7, is close to the nominal stoichiometry." (Sec. II.A, p. 2; Fig. S1(c))

**Internal evidence.** The three numbers sum to 100.0 at.%. Relative to 33.3 each they are Dy -6 %, Pt +5 %, Sb +1 %. No uncertainty, number of spots or crystals, or standardless-versus-standard quantification is stated; EDS typically has uncertainties of order 1-2 at.% for such elements, so a 2 at.% Dy deficit and Pt excess is at the edge of what it can resolve. No x-ray diffraction (powder or single crystal), no lattice parameter and no phase-purity check is given; the Laue pattern (Fig. S1b) shows cubic-looking spots but does not identify the phase or exclude Bi-flux inclusions.

**Literature.** Not applicable; no reference is cited for this claim.

**Alternatives.** A few at.% of Dy/Pt antisite or vacancy disorder, or Bi-flux inclusions on the surface or in the bulk, would change the carrier density at the 10^18 cm^-3 level, which is small for an intermetallic. Nothing in the paper addresses this.

**Standard practice.** Standard practice for a flux-grown half-Heusler is a diffraction check of single-phase F-43m structure with a refined lattice parameter, and EDS averaged over several spots with an uncertainty (P-3, P-6).

**Strongest reading.** EDS indicates a composition within a few at.% of 1:1:1 on the examined area; single-phase half-Heusler structure and stoichiometry at the level needed for 10^18 cm^-3 carrier densities are not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A; Fig. S1(c)
- **Would settle it:** Powder or single-crystal x-ray diffraction with a refined lattice parameter, and EDS averaged over several spots on several crystals with uncertainties.

### A-02: Antiferromagnetic order at 2.2 K

**Check.** Fig. 1(a) shows a broad maximum near 2.3 K in chi(T) (data start at 2 K) and Fig. 1(d) shows a lambda anomaly at 2.2 K, so two independent probes agree on the ordering temperature. A negative Curie-Weiss temperature is consistent with antiferromagnetism. The magnetic structure is not determined.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(a), 1(d)

### A-03: Curie-Weiss moment and temperature

**Claim (verbatim).** "follows the Curie-Weiss law in the temperature range 100–300 K [Fig. 1(b)], yielding an effective magnetic moment µeff = 10.41 µB and a Curie-Weiss temperature θP = −14 K." (Sec. III.A, p. 2; Fig. 1(b))

**Internal evidence.** No uncertainties are given. Reading the red fit line in Fig. 1(b) (enlarged render): 1/chi is about 1.2 emu^-1 mol Oe at T = 0 and about 26.5 at 300 K, a slope of about 0.0843 per K, so C = 11.9 emu K mol^-1 Oe^-1 and mu_eff = sqrt(8C) = 9.7 muB, with an intercept giving theta of about -14 K (matches the stated value). A moment of 10.41 muB would give C = 13.55 and 1/chi(300 K) = (300+14)/13.55 = 23.2, about 12 % below the plotted 26.5. My reading of the plot is good to a few percent, so the figure and the quoted moment differ by about 7 % in mu_eff (9.7 against 10.41 muB). The molar normalization and any background correction are not described.

**Literature.** Not applicable.

**Alternatives.** The mismatch could come from the plotted quantity (per formula unit versus another normalization), a diamagnetic or sample-holder background, or a typo in the quoted moment. Nothing in the paper distinguishes these.

**Standard practice.** Quote the fit range, the moment and theta with fit uncertainties, and state mass and normalization (P-3, P-17).

**Strongest reading.** The Curie-Weiss temperature of about -14 K is consistent with the figure; the effective moment is about 9.7-10.4 muB, with the quoted 10.41 muB not reproduced by the plotted slope.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b), Sec. III.A
- **Would settle it:** The fitted C and mu_eff with uncertainties, sample mass and molar normalization, and the data file behind Fig. 1(b).

### A-04: Effective moment close to the free-ion value

**Check.** The free-ion Dy3+ effective moment is g_J sqrt(J(J+1)) with g_J = 4/3 and J = 15/2, which I compute as 10.65 muB, not 10.48 muB (the paper does not say where 10.48 comes from). The measured 10.41 muB is then 2 % below the free-ion value, still close. The conclusion stands; the quoted reference value does not. (Calculation: 4/3 x sqrt(7.5 x 8.5) = 1.3333 x 7.984 = 10.65.)

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. III.A; own calculation of g_J sqrt(J(J+1))

### A-05: Metamagnetic transition at 0.8 T

**Check.** The inset shows a broad maximum of dM/dB at about 0.8 T at 2 K, consistent with a metamagnetic crossover in an antiferromagnet. It is shown at one temperature only and the Hall and magnetoresistance maxima near 1 T (Fig. 2) occur at the same field, which is relevant to later claims (B-08, F-03).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c) inset

### A-06: 6 muB at 7 T and the role of CEF

**Claim (verbatim).** "reaching approximately 6 µB in 7 T. This value is considerably smaller than 10.48 µB free-ion moment of Dy3+, indicating a strong influence of CEF on the magnetic ground state." (Sec. III.A, p. 2; Fig. 1(c))

**Internal evidence.** Fig. 1(c) shows about 5.7 muB at 7 T and 2 K, still rising, so the magnetization is not saturated. The comparison value is the wrong quantity: the saturation moment of Dy3+ is g_J J = 4/3 x 7.5 = 10 muB, not the effective paramagnetic moment. The data are for B parallel [001] on a single crystal, and an unsaturated magnetization below the saturation value at 7 T is expected for an antiferromagnet with a metamagnetic field and for a crystal-field ground state with anisotropy.

**Literature.** Not applicable.

**Alternatives.** Incomplete polarization at 2 K and 7 T (not saturated), an easy axis other than [001], or CEF ground-state reduction. The CEF explanation is plausible given the Schottky hump (A-08) but is not tested, for example by a CEF fit or magnetization along other axes.

**Standard practice.** A CEF claim is normally backed by a CEF fit to chi(T), M(B) and C(T), or by neutron spectroscopy; none is shown (P-12).

**Strongest reading.** The magnetization is about 6 muB at 7 T, well below the 10 muB saturation value; this is consistent with, but does not establish, a CEF-reduced ground state.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c)
- **Would settle it:** Magnetization along [011] and [111] to high field, or a CEF fit to chi, M and C.

### A-07: Lambda anomaly confirms bulk ordering

**Check.** The inset of Fig. 1(d) shows a sharp peak of about 12 J mol^-1 K^-1 near 2 K at zero field, a thermodynamic signature of bulk order. No entropy analysis is given, but none is needed for the claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d) inset

### A-08: Schottky hump from CEF splitting

**Check.** A broad hump near 8 K in a Dy compound is the usual signature of low-lying crystal-field levels, and the claim is worded as 'can be attributed'. No lattice-subtraction or entropy estimate is shown, which would be good to have but is not required for this wording.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d)

### A-09: AFM state suppressed above about 3 T

**Check.** The inset shows the lambda peak shrinking and moving down with field and no peak at 3 and 5 T. Only 0.5-6 K and five fields are shown, so 3 T is a rough bound. This field scale (about 3 T) is important for C-07 and F-03 because it is close to the 4 T scale the paper attaches to a Fermi-surface change.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d) inset

## Group A summary

- Verdicts: 5 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
