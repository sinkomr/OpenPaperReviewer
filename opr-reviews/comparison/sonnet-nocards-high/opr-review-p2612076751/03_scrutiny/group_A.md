# Group A: Sample, magnetization and heat capacity

### A-01: Crystal composition close to nominal

**Claim (verbatim).** "The measured composition, Dy:Pt:Sb = 31.3:35:33.7, is close to the nominal stoichiometry." (Sec. II.A, p. 2; Fig. S1(c))

**Internal evidence.** The EDS values are 31.3, 35 and 33.7 at.% against 33.3 each for stoichiometric DyPtSb: Dy is 2.0 at.% low (6% of its share), Pt 1.7 at.% high (5%), Sb 0.4 at.% high. No uncertainty, number of spots or standards is given. Laue (Fig. S1b) checks orientation and crystallinity of the surface region only. No powder or single-crystal XRD, lattice parameter or phase-purity check is described, and no Bi quantification is stated for crystals grown from a 15:1 Bi flux (the EDS peaks in Fig. S1c are not annotated for Bi).

**Literature.** A closely related Pt-Sb half-Heusler, HoPtSb, was studied with powder XRD, EDS and HRTEM and showed significant atomic disorder that affected electrical transport [C-008, abstract only]. That is a reason to ask for structural data on DyPtSb, not evidence that DyPtSb is disordered.

**Alternatives.** The deviation is within typical standardless EDS accuracy, so near-stoichiometry is plausible. Antisite disorder or Dy deficiency would not show in EDS at this precision, and at carrier densities near 1e18 cm^-3 small defect densities can set the carrier density.

**Standard practice.** Crystal growth papers normally add powder XRD with a refined lattice parameter and several EDS spots with an uncertainty. These are not optional here because carrier density and multiband interpretation depend on defect content.

**Strongest reading.** The crystals are stoichiometric to within about 2 at.% by EDS (uncertainty unstated); phase purity and defect content are not established.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A; Fig. S1(c); C-008
- **Would settle it:** Powder XRD with Rietveld refinement, and EDS on several spots with standards and a Bi search.

### A-02: Susceptibility anomaly at TN

**Check.** Fig. 1(a) shows chi rising on cooling to a maximum near 2.3 K and falling to the lowest measured point at 2.0 K; the arrow marks 2.2 K. Only a few points lie below the maximum, but the lambda anomaly in the heat capacity (A-07) confirms bulk ordering. The magnetic structure is not determined (no neutron data).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: Effective moment from the Curie-Weiss fit

**Claim (verbatim).** "The inverse magnetic-susceptibility (χ−1(T)) follows the Curie-Weiss law in the temperature range 100–300 K [Fig. 1(b)], yielding an effective magnetic moment µeff = 10.41 µB" (Sec. III.A, p. 2; Fig. 1(b))

**Internal evidence.** A Curie constant C = mu_eff^2/8 follows from mu_eff = 10.41 muB: C = 13.55 emu K mol^-1 Oe^-1. With theta_P = -14 K the fit line should then reach chi^-1 = (300 + 14)/13.55 = 23.2 mol Oe emu^-1 at 300 K. In Fig. 1(b) the red fit line reaches 26.8 at 300 K, with an intercept near 1.0 at 0 K (read by pixel position from a 250 dpi render; axis ticks 0 to 25). That slope, 0.0858 per K, corresponds to C = 11.7 and mu_eff = 9.7 muB, 7% below the stated value (15% in C). The line is drawn through the data, so the figure and the number disagree. No fit uncertainty or fit parameters are tabulated.

**Literature.** Not applicable; no external source is needed to recompute C = mu_eff^2/8. For reference the Hund's-rule value for Dy3+ is g sqrt(J(J+1)) = 10.65 muB (own calculation, J = 15/2, g = 4/3); the paper quotes 10.48 muB for it (see A-05).

**Alternatives.** Possible reasons for a mismatch: a different molar mass or unit in the plotted axis, a temperature-independent term included in the fit but not stated, or a typo in the quoted moment. None is stated in the paper.

**Standard practice.** A Curie-Weiss fit is reported with the fitted range, parameters and uncertainties, and the plotted line is the fit with those parameters.

**Strongest reading.** chi^-1 is linear above 100 K with a negative intercept, consistent with Dy3+ paramagnetism, but the stated 10.41 muB is not what the plotted line implies (about 9.7 muB).

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b) fit line versus Sec. III.A value
- **Would settle it:** The fit parameters with uncertainties, or the raw chi(T) data, to refit.

### A-04: Negative Curie-Weiss temperature

**Check.** The plotted line intercepts chi^-1 near 1.0 at 0 K; with its own slope that gives theta of about -12 K, consistent with -14 K within the read-off accuracy. A negative theta with TN = 2.2 K indicates antiferromagnetic correlations. The fit range 100-300 K is also where crystal-field depopulation shifts theta for rare-earth ions, so the inference is for the exchange sign, not a quantitative exchange constant, and 'in the ground state' is looser than the fit supports.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-05: M(7 T) below the free-ion moment, attributed to CEF

**Claim (verbatim).** "With increasing magnetic field, the magnetization gradually approaches saturation, reaching approximately 6 µB in 7 T. This value is considerably smaller than 10.48 µB free-ion moment of Dy3+, indicating a strong influence of CEF on the magnetic ground state." (Sec. III.A, p. 3; Fig. 1(c))

**Internal evidence.** Fig. 1(c) shows M at 2 K reaching about 5.7 muB at 7 T, still rising, so the magnetization is not saturated. The comparison value is mismatched: the saturation moment of free Dy3+ is g J = 10 muB, whereas 10.48 muB is a paramagnetic effective moment (Hund's value g sqrt(J(J+1)) = 10.65 muB; own calculation). No crystal-field scheme, fit or single-ion anisotropy analysis is given.

**Literature.** Not needed for the arithmetic.

**Alternatives.** A reduced M at 7 T can come from crystal-field ground-state anisotropy, from incomplete polarization of an antiferromagnet at 2 K, or from the field direction [001] being a hard axis. The paper shows none of these.

**Standard practice.** Attribution to CEF would normally rest on a CEF fit to M(B), chi(T) and C(T), or on M along several directions.

**Strongest reading.** M(7 T) is about 5.7 muB, well below the 10 muB free-ion saturation value; CEF or anisotropy is a plausible cause but is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c)
- **Would settle it:** M(B) for several crystal directions to higher field, with a CEF fit.

### A-06: Metamagnetic anomaly near 0.8 T

**Check.** The inset shows a broad maximum in dM/dB (arbitrary units) at 0.8 T on a 0-2 T scale. That is a crossover-type metamagnetic feature in an antiferromagnet; its sharpness and hysteresis are not shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-07: Lambda anomaly confirms bulk order

**Check.** The zero-field heat capacity in the inset peaks at about 12 J mol^-1 K^-1 near 2.0-2.1 K, a sharp lambda-shaped peak. The peak sits a little below the 2.2 K quoted from chi (cusp near 2.3 K), a difference of 0.1-0.2 K that is within the usual spread between the two methods.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-08: Hump near 8 K attributed to Schottky anomaly

**Check.** Fig. 1(d) shows a broad shoulder in C(T) near 8 K (arrow Tm). Dy3+ with J = 15/2 in a cubic site has a crystal-field-split 16-fold multiplet, so a Schottky contribution of this kind is expected. The cited work on HoPdBi also reports a crystal-field Schottky shoulder [C-005, full text: 'the shoulder of C(T) around 15 K seems to be the Schottky anomaly']. No lattice subtraction or Schottky fit is done, so the level scheme is not extracted; the claim only says 'can be attributed'.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-09: Field suppression of antiferromagnetic order

**Check.** In the inset the 0 T peak (about 12 J mol^-1 K^-1) is at about 2.0 K, the 1 T and 2 T peaks are lower and a little lower in temperature, the 3 T curve has only a broad hump (about 6) near 2.2 K, and the 5 T curve has no anomaly. So order is strongly suppressed by 3-5 T. Because the transitions at 1-3 T lie within about 0.2-0.4 K of the 2 K base temperature used for MR and AMR, the paper does not make clear at which field the 2 K isotherm leaves the AFM state; this matters for C-07.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group A summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05, A-06, A-09 (used by B-09, B-11, C-07)
- Registry changes made in this phase: none

