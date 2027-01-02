# Group D: temperature dependence and prior work

### D-01: rise and plateau

**Check.** Fig. 7: 0.58, 0.70, 0.78 meV at 6.9, 7.9, 10.9 K, then 0.81-0.82 meV at 16-31 K with ± 0.04 meV bars. There is no point below 6.9 K, so the steep part of the drawn curve is the model, not data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Summary:** The plotted widths rise and then saturate.

### D-02: Ex as the only other parameter

**Claim (verbatim).** "Eq. (12) determines ΓL (T ) up to a scale factor, with Ex as the only other parameter." (Sec. VI)

**Internal evidence.** With nFC = ne = nh and nFC + nX = N, Eq. (12) reads nFC²/(N − nFC) = K(T), so nFC/N = [−K + √(K² + 4KN)]/(2N). This depends on K(T)/N. N enters the exponent's prefactor and does not factor out as a scale. K also carries Nc Nv/Nx, which must be stated.

**Alternatives.** The statement would hold if N were absorbed into an assumed K0; no such value is given.

**Standard practice.** State all fit parameters (P-15).

The paper does say the total density is constant, but gives no value for it, and it cannot be absorbed into the scale factor.

**Strongest reading.** Given N and the densities of states, Ex is the only remaining shape parameter.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (12), Sec. VI
- **Would settle it:** the values of N and of the density-of-states prefactor used.
- **Summary:** The total pair density is a second shape parameter.

### D-03: compensating temperature dependences

**Claim (verbatim).** "The temperature dependences of v̄ and of the carrier lifetime are assumed to compensate approximately over this range[34]." (Sec. VI)

**Internal evidence.** An assumption with no estimate. By Eq. (5) the velocity enters only as T^(1/6).

**Literature.** Ref. [34] is, by its title and record, a model of Shockley-Read-Hall lifetimes in silicon [C-015]. It was not opened.

**Alternatives.** The plateau could also come from a temperature-independent width source, or from the excitation conditions of this series.

**Standard practice.** Measure the lifetime or cite a Ge value.

**Strongest reading.** A working assumption.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI; C-015
- **Would settle it:** Ge carrier lifetime against temperature in these samples.
- **Summary:** The compensation is assumed; the cited work concerns silicon.

### D-04: activation energy

**Claim (verbatim).** "Between 5 and 30 K, ΓL increases with an effective activation energy of (3.4 ± 0.3) meV, consistent with thermal dissociation of excitons into free carriers." (Abstract)

**Internal evidence.** Six points from 6.9 to 31 K (none at 5 K), of which the last four are constant within errors (χ² = 0.4). I refitted them with the model of D-02, taking Nc Nv/Nx = 8×10^13 T^(3/2) cm^-3 (my estimate from mde = 0.56 m0, mdh = 0.37 m0, exciton mass 0.5 m0, degeneracy 32; uncertain by perhaps 10 times). The best Ex depends on N: N = 10^12 cm^-3 gives 4.0 meV, 3×10^12 gives 3.3, 10^13 gives 2.6, 10^14 gives 1.2, all with χ² below 2. Ex = 3.4 meV needs N ≈ 3×10^12 cm^-3 (3×10^11 to 3×10^13 for the prefactor range). With the paper's own N ≈ 10^15 cm^-3 (Sec. VII), Ex = 3.4 meV predicts an ionised fraction of 0.07 at 6.9 K and 0.83 at 31 K, whereas the data go from 0.71 to 1.0 of the plateau; the best Ex then falls to the edge of the search range, near 0 (χ² = 6). Ten times the prefactor moves this to Ex ≈ 1.2 meV, still not 3.4. The excitation power of Fig. 7 is not given. The paper's own drawn curve (read from the vector graphics) is reproduced to 0.002 meV rms by this model with Ex = 3.43 meV and N = 2.5×10^12 cm^-3, so the published fit corresponds to that density on my prefactor. The missing power does not rescue it: by the Sec. VII conversion the plateau width of 0.82 meV, where dissociation is said to be nearly complete, means about 3×10^15 cm^-3, and at that N the best Ex is near 0 (below 0.6 meV with ten times the prefactor).

**Literature.** 4.15 and 3.38 meV are stated without source.

**Alternatives.** A temperature-independent floor plus any activated or saturating term fits six points; with a floor allowed, Ex spans about 0.6 to 5 meV. Heating-independent broadening, impurity ionisation and fit correlation between ΓL and T are not excluded.

**Standard practice.** State N, prefactor and power; show the parameter correlation; include points below the knee (P-2, P-15).

**Strongest reading.** ΓL rises by about 40% between 7 and 11 K and then saturates. The data do not determine an activation energy.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 7, Eq. (12), Sec. VII
- **Would settle it:** ΓL(T) down to 3 K at a stated power, fitted with N fixed by an independent density.
- **Summary:** Ex trades off against an unstated total density, and 3.4 meV needs a density far below the paper's own estimate.

### D-05: Thomas attribution not tested

**Claim (verbatim).** "Their attribution was however not tested: the excitation power was kept fixed, so that the two mechanisms, which scale differently with excitation density, could not be unambiguously distinguished" (Introduction)

**Internal evidence.** A reading of Ref. [9].

**Literature.** The abstract of [9] states that the broadening "is found to be density dependent consistent with an exciton-exciton collision process" [C-001]. A fixed laser power could not be checked from the abstract. With droplets present the gas density is set by temperature, so density can be varied without varying power.

**Alternatives.** Not applicable.

**Standard practice.** Describe how the earlier work varied density.

**Strongest reading.** Thomas et al. may not have varied power; they did report a density dependence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** the methods section of [9].
- **Summary:** Ref. [9] reports a density dependence, so "not tested" overstates.

### D-06: Thomas data fitted by dissociation

**Claim (verbatim).** "the temperature dependence of their linewidth is equally well described by the exciton dissociation model of Eq. (12), which yields Ex = (3±1) meV using their lattice temperatures" (Sec. VI)

**Internal evidence.** No data, curve or goodness of fit is shown.

**Literature.** The full text of [9] was not reached [C-001].

**Alternatives.** The degeneracy of D-04 applies. In a droplet-saturated gas the exciton density is itself thermally activated (the abstract gives a binding energy φ = 1.8 meV), so an activation fit cannot tell the two apart without that term.

**Standard practice.** Show both fits (P-9).

**Effect on conclusions.** Sec. VI does not rule out the earlier interpretation and Sec. VIII accepts the exciton-exciton regime at 3-5 K, so no conclusion rests on this re-fit.

**Strongest reading.** Asserted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI, no fit shown; C-001
- **Would settle it:** the digitised data of [9] with both models.
- **Summary:** The re-analysis of the earlier data is not shown and shares the D-04 degeneracy.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
