# Group A: Band structure and methods

### A-01: Three sub-bands

**Check.** The decomposition of five-layer Bernal graphene into one monolayer-like and two bilayer-like blocks is established and is stated in Koshino and McCann [C-001]; Fig. 1a agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Established band decomposition, confirmed in the cited band theory.

### A-02: Device layout

**Check.** Consistent with Methods (D1, D2; D3 dual-gated). With one gate the paper's own formulae give D/eps0 = -en/(2 eps0), about -90 mV/nm per 10^12 cm^-2, so D changes across every SET map; see D-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Consistent across the paper; implies D varies with density in SET data.

### A-03: Zero-field peaks

**Check.** Visible in Fig. 1b (peaks near n = 0, 0.45, 0.62 x 10^12 cm^-2). Fig. S1a repeats the same trace and says so. The smallest peak (about 0.2 x 10^-11 mV cm^2) is close to the noise but distinct.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the trace shown.

### A-04: Hartree versus linear potential

**Claim (verbatim).** "We find that only the latter reproduces the salient features of the measured dµ/ dn." (p. 2; Fig. 1c)

**Internal evidence.** The Hartree curve has the large step near 0.6 and two minima near the measured ones. The linear-potential curve has a large peak near -0.4 that is not measured, so Hartree is clearly closer. But the measured peak at n = 0 (about 2.15 above a 1.5 background) appears in Fig. S1b only as a small bump near n = +0.08, and the measured 0.62 peak is rounded while the simulated one is a flat-topped step.

**Literature.** Self-consistent Hartree screening in Bernal multilayers is the method of [C-008].

**Alternatives.** Other hopping sets or a doping offset could change the comparison; no scan is shown.

**Standard practice.** No quantitative goodness of agreement is given (P-30).

**Strongest reading.** Hartree screening reproduces the large features better than a linear potential drop does.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, 1c, S1b
- **Would settle it:** Overlay of measured and both calculated curves with a residual, with the parameters used for each.
- **Summary:** Hartree trace is closer overall but misses the position and weight of the neutrality peak.

### A-05: Parameters and Dirac-point energies

**Claim (verbatim).** "the excellent agreement between the zero-field data and the self-consistent calculations allows us to constrain the hopping parameters and determine the relative Dirac-point energies of the three subbands" (p. 2)

**Internal evidence.** Methods list one parameter set that gives "good agreement". No fitting procedure, parameter ranges, uncertainties or alternative sets appear, and no Dirac-point energy is stated as a number (the band plots, Figs. 1a and S1c, show the offsets only graphically). The agreement itself misses the neutrality peak (A-04). The labelling of Fig. 1f is said to use this information.

**Literature.** The cited band paper uses a different set (gamma1 = 0.4, gamma4 = 0.04, gamma5 = 0.04, Delta' = 0.05 eV) [C-001].

**Alternatives.** Several parameter sets may fit a single zero-field trace; nothing excludes this.

**Standard practice.** Fitted band parameters are normally given with the range over which the fit holds (P-21).

**Strongest reading.** One parameter set gives a qualitative match to the zero-field trace.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2, p. 7 Methods; C-001
- **Would settle it:** A parameter scan showing which combinations the data fix, with the resulting Dirac-point offsets and uncertainties.
- **Summary:** No fit, uncertainty or sensitivity is given and no Dirac-point energy is quoted; a missing uncertainty, since the sub-band identification rests on the established decomposition and level slopes.

### A-06: Origin of the rightmost peak

**Check.** Fig. S1d panel vi shows the b contour broken up where the simulated peak sits. The statement is a model result and is worded as one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the calculation as shown.

### A-07: Source of hopping parameters

**Claim (verbatim).** "adopting the hopping parameters γ0 –γ5 and on-site energy shifts δ1 at the dimer sites and δ2 in the outermost layers used in previous work[19]" (p. 7 Methods)

**Internal evidence.** The same paragraph goes on to report gamma0 = 3.00, gamma1 = 0.37, gamma2 = -0.019, gamma4 = 0.08, gamma5 = 0.053, delta1 = 0.044 eV as the values giving agreement.

**Literature.** Ref. [19] quotes gamma1 = 0.4, gamma2 = -0.02, gamma4 = 0.04, gamma5 = 0.04, Delta' = 0.05 eV, gamma0 = 3 eV [C-001]; gamma4 differs by a factor of two.

**Alternatives.** The cited values may have been only the starting point; the text says "first calculated".

**Standard practice.** Changed parameters should be named as changed (P-30).

**Strongest reading.** The cited work supplied the model and starting values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; C-001
- **Would settle it:** State which parameters were changed from [19] and why.
- **Summary:** The values finally used differ from those in the cited work.

### A-08: Displacement-field formula

**Claim (verbatim).** "the displacement field D/ε0 = (Ct Vt − Cb Vb )/2" (p. 7 Methods)

**Internal evidence.** Units: C V has units C/m^2 for a capacitance per area, which is D. D/eps0 (V/m) needs division by eps0. The quoted mV/nm values are consistent with D/eps0, so only the formula is wrong.

**Literature.** Ref. [20] defines D with the same gate combination [C-005].

**Alternatives.** None.

**Standard practice.** Dimensional check (P-4).

**Strongest reading.** D/eps0 = (Ct Vt - Cb Vb)/(2 eps0).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** Correct the formula.
- **Summary:** As written the expression is D, not D/eps0; a factor 1/eps0 is missing.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
