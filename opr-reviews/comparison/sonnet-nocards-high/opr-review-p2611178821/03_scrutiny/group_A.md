# Phase 3: Scrutiny, group A: Device, superconducting state and phase diagram (Fig. 1a-e, Fig. 3a)

### A-01: Zero-resistance dome and high-temperature peak

**Check.** Fig. 1a shows rho_xx at or near 0 between nu of about 1.9 and 3.1 at 60 mK, and a shoulder or weak maximum near nu = 2.5 in the curves above 2 K (about 4.0-4.1 kOhm, against about 3.2 kOhm at nu = 2 at 7.5 K; at 7.5 K the curve keeps rising above nu = 3). The feature is modest, more a shoulder than a sharp peak, but it is visible and sits where the paper says. Zero resistance is stated to instrument resolution only (no lower bound on rho_xx).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Tc against the BKT temperature

**Claim (verbatim).** "The observed Tc agrees with the Berezinskii–Kosterlitz–Thouless (BKT) transition temperature [52,53] TBKT = 1.05 K in Fig. 1(e)" (Sec. II.A, pp. 3-4; Fig. 1e)

**Internal evidence.** Fig. 1e shows V-I curves that are flat near zero current and steepen at about 50 nA at 60 mK; the inset (about 2 cm wide) shows a V ~ I^3 guide line touching one curve labelled T_BKT = 1.05 K. No extracted exponent alpha(T), no Halperin-Nelson fit of R(T) and no uncertainty on T_BKT are shown. Tc = 1.2 K (20% criterion, Fig. 1d) is 0.15 K or 14% above T_BKT = 1.05 K, so 'agrees' is loose. A T_BKT-like temperature near 1 K, with a nonlinear V-I of cubic form, is plausible from the figure; the precision is not shown.

**Literature.** [52] and [53] (BKT; Hebard-Fiory, the V ~ I^3 criterion) were not opened (record only). In a comparable device [C-001] (opened) fits R(T) with the Halperin-Nelson form and cross-checks T_BKT from the I-V power law; the present paper reports only the second step, in a small inset.

**Alternatives.** Inhomogeneity broadening and current heating can also give power-law-like V-I over a limited range; no check beyond the single inset curve is offered.

**Standard practice.** A careful BKT demonstration shows alpha(T) crossing 3 at T_BKT and a Halperin-Nelson fit of R(T) (P-2, P-9, P-11). Neither is shown; the first may be in Supplemental Material Note 1, which is not available. This is a gap in the proof of a supporting detail, not in the claim that the transition is BKT-like.

**Strongest reading.** A superconducting transition near 1 K, with a V-I of approximately cubic form at about 1 K, consistent with a BKT transition; the quantitative agreement of Tc and T_BKT within 15% is not established with an uncertainty.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, Fig. 1d; C-001
- **Would settle it:** The exponent alpha(T) from the log-log V-I curves with its uncertainty, and a Halperin-Nelson fit of R(T) near Tc.

### A-03: Fermi-liquid behaviour in the underdoped regime

**Check.** The dashed aT^2 + b line in Fig. 1b follows the nu = 1.6 curve from about 1 K to 7 K and the curve flattens below about 0.5 K. The fit range and residuals are not stated and two free parameters are used, so 'Fermi liquid' is a descriptive label for a quadratic rise, adequate for a background statement that no headline depends on.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-04: Optimal doping near half filling

**Claim (verbatim).** "Superconductivity is optimal near half-filling of the moiré flatband" (Abstract; Sec. II.A, Intro p. 3)

**Internal evidence.** The Tc dome in Fig. 1d spans nu of about 1.8 to 3.1 with its maximum near nu = 2.4-2.5, so the optimum is near nu = 2.5. The paper calls nu = 2.5 'half filling of the moiré conduction flatband' but never defines nu (its zero, whether the Dirac cone and the second flat band are counted).

**Literature.** [C-006] (abstract opened) describes alternating-twist trilayer graphene with a flat conduction band, and reports superconductivity on 'doping the half-filled moiré conduction band with electrons', so on that convention half filling of the band is at the start of the dome (nu = 2), not its centre. [C-007] (abstract opened) places the first ATTG magic angle at sqrt(2) times the bilayer value (about 1.5-1.6 deg; [C-006] gives 1.56 deg), whereas this device is at 1.30 deg; the paper does not discuss the band structure at that angle.

**Alternatives.** The optimum could be at a van Hove singularity or at a flavour-polarization boundary instead of at half filling; the paper does not distinguish these.

**Standard practice.** Define the filling factor and its origin; cite the band structure for the twist angle used (P-5, P-16).

**Strongest reading.** The Tc maximum lies at nu of about 2.5, in the middle of a dome between nu = 2 and 3. That this is half filling of the flatband is not established without the definition of nu.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-006
- **Would settle it:** A statement of the filling-factor convention and the calculated band structure at 1.30 deg.

### A-05: Intermediate coupling, U/t about 1

**Check.** U/t ~ 1 is given with no derivation, bandwidth, dielectric environment or citation. The later text does not use the value. A one-significant-figure estimate stated without a source cannot be checked.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Introduction, no derivation or citation
- **Would settle it:** The bandwidth and screened interaction used, with a source.

### A-06: Displacement field enhances superconductivity

**Check.** Fig. 1c (right) shows Tc rising from about 0.5-0.8 K near D = 0 to about 1.2-1.4 K near D = -0.6 V/nm, so enhancement at finite D is shown. Hybridization of the flat and Dirac bands is cited to band-structure work I did not open; [C-006] (abstract) reports displacement-field-tunable superconductivity in ATTG, which agrees on the enhancement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-07: Critical current of about 85 nA

**Check.** In Fig. 3a (B = 0) the dV/dI peaks sit at about +/-57 nA, and in Fig. 3d and Fig. 4b at about +/-55 nA; Fig. 1e shows the steep rise at about 50 nA. No peak near 85 nA appears. Either Ic is defined differently from the peak position (not stated) or the value is wrong. The value is not used in any later argument.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; paper: Fig. 3d; paper: Fig. 4b
- **Would settle it:** The definition of Ic used for the text value, or a corrected value.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
