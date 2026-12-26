# Group A: Samples and thermodynamics

### A-01: Composition and crystal quality

**Claim (verbatim).** "The measured composition, Dy:Pt:Sb = 31.3:35:33.7, is close to the nominal stoichiometry." (Sec. II A; Fig. S1)

**Internal evidence.** The three quoted numbers sum to 100 % and carry no uncertainty. Pt is 1.7 at.% above 33.3 and Dy 2.0 at.% below, a Pt:Dy ratio of 1.12. The crystals were grown from a 15-fold Bi flux, yet Bi is neither reported nor bounded. Fig. S1c labels only Dy, Pt and Sb lines.

**Literature.** No citation is involved.

**Alternatives.** Bi substitution on the Sb site, flux inclusions, or off-stoichiometry within EDS accuracy. A Laue pattern shows orientation and crystallinity, not composition.

**Standard practice.** A stated EDS uncertainty, a Bi detection limit and a measured lattice parameter (P-8).

**Strongest reading.** The main phase contains Dy, Pt and Sb in roughly 1:1:1 proportion and the measured face is a single crystal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II A; paper: Fig. S1
- **Would settle it:** Wavelength-dispersive analysis with a Bi limit, plus powder X-ray diffraction with refined lattice parameter and occupancies.
- **Summary:** Roughly 1:1:1, but no uncertainty, no Bi limit despite a Bi-flux growth, and no lattice parameter.

### A-02: Antiferromagnetic order at 2.2 K

**Claim (verbatim).** "a half-Heusler antiferromagnet that orders at 2.2 K." (Abstract; Fig. 1(a,d))

**Internal evidence.** chi(T) has a rounded maximum near 2.3 K and the zero-field C(T) has a lambda-like peak at 2.0 +/- 0.1 K (inset of Fig. 1d). The peak height falls and shifts down under field, as expected for an antiferromagnet. The 0.2-0.3 K spread between probes is small and does not affect the statement.

**Literature.** No citation needed.

**Alternatives.** A ferromagnetic or spin-glass transition: the decrease of chi below the maximum and the negative Curie-Weiss temperature argue against ferromagnetism; a sharp C peak argues against a glass.

**Standard practice.** Two independent bulk probes agree (P-6).

**Strongest reading.** Magnetic order of antiferromagnetic character sets in near 2.0-2.3 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(a); paper: Fig. 1(d)
- **Summary:** Susceptibility and specific heat both show antiferromagnetic ordering near 2 K.

### A-03: Effective moment against the free ion

**Claim (verbatim).** "The obtained effective moment is close to the free-ion value of Dy3+ (10.48 μB )" (Sec. III A; Fig. 1(b))

**Internal evidence.** The plotted Curie-Weiss line runs from 1.15 +/- 0.3 at 0 K to 26.7 +/- 0.2 emu^-1 mol Oe at 300 K. Slope = (26.7 - 1.15)/300 K = 0.0852 per K, so C = 11.74 emu K/mol and mu_eff = sqrt(8C) = 9.69 muB (reading uncertainty about +/- 0.1). The intercept gives theta = -13.5 K, matching the quoted -14 K. A moment of 10.41 muB would require 1/chi(300 K) = 23.2, well below the plotted 26.7. Separately, the free-ion value for Dy3+ (J = 15/2, gJ = 4/3) is gJ sqrt(J(J+1)) = 10.65 muB, not 10.48.

**Literature.** The free-ion value is a Hund's-rule calculation given above.

**Alternatives.** A mislabelled axis, a sample-mass or unit error, a non-magnetic impurity fraction, or a fit range other than the plotted line. None is addressed.

**Standard practice.** Fit parameters with uncertainties and a diamagnetic-correction statement (P-2).

**Strongest reading.** The high-temperature susceptibility is Curie-Weiss-like with theta near -14 K and, as plotted, an effective moment near 9.7 muB, about 9 % below the free-ion value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(b)
- **Would settle it:** The tabulated chi(T), sample mass and fit; a corrected Fig. 1(b) or moment.
- **Summary:** The plotted fit gives 9.7 muB, not 10.41; the free-ion value is 10.65 muB, not 10.48.

### A-04: Antiferromagnetic exchange

**Check.** theta comes from a fit at 100-300 K, where crystal-field splitting (which the paper invokes below 100 K and in the Schottky anomaly) also shifts theta. The sign alone therefore does not fix the exchange; the ordering at 2.2 K does support antiferromagnetic coupling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III A; paper: Fig. 1(b,d)
- **Would settle it:** A crystal-field analysis separating the single-ion contribution to theta.
- **Summary:** AFM order supports the conclusion; theta also carries crystal-field effects.

### A-05: Metamagnetic transition at 0.8 T

**Claim (verbatim).** "At 2 K, the field derivative, dM/dB, reveals a weak anomaly around 0.8 T, indicating the occurrence of a metamagnetic transition" (Sec. III A; Fig. 1(c) inset)

**Internal evidence.** The inset shows a broad maximum spanning about 0.5-1.5 T with a shoulder near 1.2 T; M(B) itself has no visible step or hysteresis. No uncertainty on dM/dB is given.

**Literature.** None cited.

**Alternatives.** Gradual spin canting or domain reorientation in an antiferromagnet, or crystal-field level mixing, gives a broad dM/dB maximum without a transition.

**Standard practice.** Hysteresis, several temperatures across T_N, or a specific-heat feature in field (P-6).

**Strongest reading.** The magnetization is slightly S-shaped, with dM/dB largest near 0.8 T at 2 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c) inset
- **Would settle it:** dM/dB at several temperatures below and above T_N, or neutron diffraction in field.
- **Summary:** A broad dM/dB maximum does not by itself establish a metamagnetic transition.

### A-06: Reduced moment at 7 T

**Claim (verbatim).** "This value is considerably smaller than 10.48 μB free-ion moment of Dy3+ , indicating a strong influence of CEF on the magnetic ground state." (Sec. III A)

**Internal evidence.** M at 7 T and 2 K reads 5.7 muB/f.u. ('approximately 6'). The saturation moment to compare with is gJ J = 10.0 muB, not an effective moment. The curve is still rising at 7 T.

**Literature.** Arithmetic only.

**Alternatives.** Incomplete polarization against antiferromagnetic exchange (theta -14 K) also lowers M at 7 T; crystal-field anisotropy along [001] is the other contributor.

**Standard practice.** Higher field or other field directions would separate the two (P-6).

**Strongest reading.** M(7 T, 2 K) is well below 10 muB and still rising; crystal-field effects are a likely contributor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c)
- **Would settle it:** Magnetization to saturation along [001], [110] and [111].
- **Summary:** CEF is plausible, but the comparison value is wrong and exchange also limits M at 7 T.

### A-07: Schottky anomaly

**Check.** A broad hump above T_N is visible and a crystal-field origin is the ordinary reading for Dy3+. No level scheme is fitted; the wording 'can be attributed' matches that.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d)
- **Summary:** Hedged, ordinary attribution of the low-temperature hump.

### A-08: Field suppression of the AFM state

**Check.** The peak shrinks from 0 to 2 T, is a broad hump near 2.2 K at 3 T and is absent at 5 T, so long-range order is lost somewhere near 3 T. The 3 T hump sits above the 2 T maximum, so 'shifts to lower temperatures' holds only up to about 2 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d) inset
- **Summary:** Specific heat shows loss of the ordering peak by 3-5 T.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
