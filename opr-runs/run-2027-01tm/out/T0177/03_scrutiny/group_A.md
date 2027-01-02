# Phase 3: Group A, Samples and basic transport

### A-01: Origin of the density spread

**Claim (verbatim).** "The variation in nH likely originates from the slight difference in chemical composition, which is, however, too small to be reliably characterized by a standard chemical composition analysis" (p. 5)

**Internal evidence.** No composition, defect or structural data are shown. The density spread (2.2 to 11 x 10^16 cm^-3, Table I) is measured; its cause is not.

**Literature.** Ref. [26] speculates that charged impurities may come from Ir deficiency [C-006]; that is also a hypothesis.

**Alternatives.** Ir or O off-stoichiometry, growth-batch defect density, or contact-region inhomogeneity would all shift nH; nothing separates them.

**Standard practice.** A transport paper may state this as a hypothesis; it would need a defect-sensitive probe to assert it (P-6).

**Strongest reading.** The samples differ in Hall density; composition is a plausible, untested cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-006
- **Would settle it:** Composition or defect-density measurements on the measured crystals, or a controlled off-stoichiometry series.
- **Summary:** No composition measurement or defect analysis links the density spread to composition.

### A-02: Resistivity peak and its shift

**Check.** Fig. 1(c): peaks near 13 (LK7), 16 (LM5), 19 (LU17) and 21 K (S9), ±2 K, ordered by nH. The caption says 'three samples' but four are drawn (see 00_extraction).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1(c) shows peaks near 13, 16, 19 and 21 K ordered by density.

### A-03: Single-carrier model at low T and field

**Claim (verbatim).** "The density of thermally excited carriers is sufficiently suppressed below 20 K, validating the use of a single-carrier model within semiclassical transport theory at low temperature and low magnetic field" (p. 5)

**Internal evidence.** nH(T) of LM5 is flat below 10 K (Fig. 1c), so thermal activation is frozen out. Calculation for LK7 (inset Fig. 8a): for one carrier the peak of |sigma_xy| is n e mu/2. With peak 104 ±5 S/cm and mu = 1.18 x 10^5 cm^2/Vs, n = 2 x 104/(1.602e-19 x 1.18e5) = 1.1 x 10^16 cm^-3, half of nH = 2.2 x 10^16. The dotted curve also departs from the data above about 0.15 T (about -60 against -85 S/cm at 0.3 T, ±5).

**Literature.** Ref. [11] describes electron and hole pockets in this compound [C-005].

**Alternatives.** A second carrier species, geometric-factor error in rho_xx or rho_yx, or mixing of rho_xx into rho_yx could each give the mismatch; none is tested (P-18, P-21).

**Standard practice.** A two-carrier fit of sigma_xx and sigma_xy together is the usual test.

**Strongest reading.** Below about 0.1 T a single electron-like species reproduces the shape of sigma_xy; its amplitude is not shown to agree with nH.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(a) inset, Table I; C-005
- **Would settle it:** A simultaneous two-carrier fit of sigma_xx(B) and sigma_xy(B) for each sample.
- **Summary:** The Drude curve departs from data above about 0.15 T and its peak height implies half the quoted density for LK7.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
