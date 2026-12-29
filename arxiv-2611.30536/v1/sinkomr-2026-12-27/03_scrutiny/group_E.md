# Scrutiny: group E

### E-01: Sigmoidal response for Cavity 1

**Claim (verbatim).** "For Cavity 1 the shape of the concentration-response curve agrees with a sigmoidal shape as it has been reported for substrates with a population of plasmonic hot spots." (p. 14, Fig. 6)

**Internal evidence.** Fig. 6a, c have four points (1e-18, 1e-15, 1e-12, 1e-9 M), joined by straight segments, rising to the last point with no upper plateau. No fit or uncertainty.

**Literature.** Liu et al. (ref. [40]) describe Langmuir-type adsorption and hot-spot saturation, not a sigmoid [C-006]; ref. [39]'s abstract gives no curve shape [C-007].

**Alternatives.** Four points without error bars are compatible with many shapes.

**Standard practice.** A fit with replicates over more concentrations (P-2, P-5).

**Strongest reading.** Signal grows slowly and monotonically with nominal concentration.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6a, c; C-006
- **Would settle it:** Replicated points and a model fit.
- **Summary:** Four unfitted points without a plateau do not define a sigmoid.

### E-02: Langmuir-like coverage

**Claim (verbatim).** "substrate coverage could follow a Langmuir-like behavior." (p. 14)

**Internal evidence.** At 1 nM, the highest point, the SI method gives about 2e9 molecules per mm^2 = 2e-3 per nm^2. For a footprint of order 1 nm^2 that is well under 1 % of a monolayer (assumed footprint), where Langmuir adsorption is linear in dose. The observed signal changes 7-25 times over a factor of up to 1e9 in dose.

**Literature.** Liu et al. see Langmuir behaviour at µM concentrations [C-006], far above these.

**Alternatives.** A dose-independent background that dominates the low points would give the flat response.

**Standard practice.** Coverage estimate and blank level (P-7).

**Strongest reading.** None beyond a possibility the data do not test; dilute-limit saturation is not expected.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Table 1; C-006
- **Would settle it:** Blank level and measured surface loading.
- **Summary:** At these loadings coverage is too low for Langmuir saturation.

### E-03: Sub-linear rise for Cavity 2 linked to weaker near field

**Claim (verbatim).** "for Cavity 2 the signal increase is strongly sub-linear, which is in line with the weaker nearfield enhancement, as evidenced in Figure 2c." (p. 14)

**Internal evidence.** Fig. 6d rises 25 times over 1e9 in dose and Fig. 6b 5 times over 1e6: strongly sub-linear, as stated. Cavity 1 (6a, c) is equally so (7 and 17 times). Fig. 2c shows one cross section, at which Cavity 2 at 633 nm looks much like Cavity 1.

**Literature.** No source.

**Alternatives.** Near-field strength scales the signal; it does not by itself change how signal depends on dose. A dose-independent background would.

**Standard practice.** P-2, P-5.

**Strongest reading.** The response of Cavity 2, like that of Cavity 1, is far below proportional to dose.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6, 2
- **Would settle it:** Dose response with blanks and loading measurement.
- **Summary:** Sub-linearity is real but common to all four cases, and the near-field explanation does not follow.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
