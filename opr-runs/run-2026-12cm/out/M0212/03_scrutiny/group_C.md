# Group C: coverage and source calibration

### C-01: S Auger peak at 152 eV

**Check.** Fig. 2b shows a large feature near 152 eV that is absent from clean Ir and grows from √3 to c(4×2). The assignment follows the handbook [58], which was not opened; the dose dependence in the paper supports it on its own.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A dose-dependent feature near 152 eV appears only with sulfur.

### C-02: coverage from domain-wall spacing

**Claim (verbatim).** Registry C-02 (p. 6).

**Internal evidence.** I checked the formula against Fig. 1f. Between the two highlighted columns the model has five column spacings, a, 1.5a, 1.5a, 1.5a, a (total 6.5a), so Θ = 5a/(2·6.5a) = 0.385 ML, equal to (1/3)(a/dDW + 1) with dDW = 6.5a. At the c(4×2) end dDW = 2a gives 0.50 ML, which matches the measured splitting in Fig. 1d (B-05).

**Literature.** [9] could not be opened [C-008]; the check above does not need it.

**Alternatives.** Other wall types would change the coefficient (P-12).

**Standard practice.** P-3: recomputed.

**Strongest reading.** As written, for the striped heavy-wall model of Fig. 1f. The sentence defines dDW as the wall spacing; each highlighted "wall" contains two short spacings.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: equations p. 6, Fig. 1d,f
- **Summary:** The formula agrees with the drawn model and with both end structures.

### C-03: AES calibration applied to all preparations

**Claim (verbatim).** Registry C-03 (p. 6).

**Internal evidence.** Fig. 2c has six points, S/Ir = 13.4 to 15.6, coverage 0.42 to 0.49 ML. The line is forced through the origin and then used down to about 0.08 ML, a ratio near 2.6. My unweighted fits to values read from the panel: through the origin, slope 0.0311 ± 0.0004 ML per unit ratio; free intercept, slope 0.024 ± 0.007 and intercept 0.10 ± 0.10 ML. The data alone therefore do not fix the low end: at a true-line ratio of 4.8 (0.15 ML through the origin) the free fit gives 0.22 ML. Two checks favour the origin fit: the √3 to domain-wall boundary falls at 0.33 ML, as the model requires, and saturation falls at 0.50 ML.
Fig. 2d also omits preparations shown in Fig. 2a (pS·t = 8, 10.5, 12, 13.5, 14, 16.5, 17.5 and 70e-7 mbar s), so "all preparation conditions" is not what is plotted, and the selection of the six calibration points is not stated.

**Literature.** None cited for the linear AES response.

**Alternatives.** Attenuation of the Ir 171 eV line by the S layer makes S/Ir rise faster than coverage; with 20 % attenuation at 0.5 ML a linear scale would read a true 0.15 ML as about 0.13 ML. A nonzero S-window background on clean Ir would shift values the other way. Neither is tested (P-13).

**Standard practice.** A free-intercept comparison, the clean-surface ratio, and an uncertainty that includes them (P-11). The equal ±0.025 ML bars at all coverages are unexplained (P-10).

**Strongest reading.** A scale that reproduces the two ideal endpoints to within a few hundredths of a ML; absolute values at low coverage are model-dependent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2c, 2d
- **Would settle it:** S/Ir of clean Ir and of a completed √3 layer (an independent 1/3 ML anchor), and a table of all preparations.
- **Summary:** Calibration points cover only 0.42 to 0.49 ML; lower coverages rest on a through-origin line, and some preparations are not plotted.

### C-04: fit constants

**Claim (verbatim).** Registry C-04 (p. 6).

**Internal evidence.** The quoted constants reproduce the plotted curve: at pS·t = 5e-7, 0.50·(1 − exp(−1.11)) = 0.335 ML, as drawn, and 1 MLE on the top axis falls at 9e-7 mbar s = 1/α. The model assumes sticking (1 − Θ/Θsat).

**Literature.** Not applicable.

**Alternatives.** α is the product of initial sticking and flux per gauge pressure; the fit cannot separate them.

**Standard practice.** The ±0.005 is evidently a fit error; calibration-scale uncertainty (C-03) is not included (P-11).

**Strongest reading.** Setup-specific constants that describe Fig. 2d; their uncertainties are lower limits.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Fig. 2d
- **Would settle it:** α refitted with the calibration slope and intercept uncertainties propagated.
- **Summary:** The constants describe the curve, but their quoted errors omit the calibration uncertainty.

### C-05: unit sticking justified by DFT

**Claim (verbatim).** Registry C-05 (p. 6).

**Internal evidence.** None beyond the reference.

**Literature.** [60] computes adsorption sites, energies and diffusion barriers at 0.25 ML by DFT; a search of its full text finds no mention of sticking or kinetics [C-004]. A strong binding energy does not fix a sticking probability, which depends on dissociation and energy loss during the collision.

**Alternatives.** Initial sticking below one would rescale the MLE axis by 1/s0.

**Standard practice.** A measured or independently calibrated flux (P-14).

**Strongest reading.** High initial sticking is plausible; the cited work does not show it equals one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; paper: p. 6
- **Would settle it:** a quartz-microbalance or Rutherford-backscattering flux measurement at the sample position.
- **Summary:** DFT adsorption energies do not determine the sticking coefficient.

### C-06: MLE fluence as a transferable scale

**Claim (verbatim).** Registry C-06 (p. 6).

**Internal evidence.** The MLE axis is α·pS·t, with α from the fit. It equals delivered sulfur only if initial sticking is one (C-05) and the coverage scale is right (C-04).

**Literature.** Not applicable.

**Alternatives.** Sticking below one makes the true fluence larger than quoted.

**Standard practice.** P-11, P-14.

**Strongest reading.** MLE here is "initial uptake equivalent": the dose that would give 1 ML at the initial uptake rate. It can be compared between setups in that sense.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: p. 6, Fig. 2d
- **Would settle it:** an independent flux calibration.
- **Summary:** The MLE axis is an uptake-based scale that equals incident fluence only under an unshown unit sticking coefficient.

### C-07: calibration enables controlled preparation

**Claim (verbatim).** Registry C-07 (Abstract).

**Internal evidence.** Fig. 2a gives non-overlapping pS·t windows for the three phases (B-06). Fig. 2d shows coverage rising smoothly with pS·t and reaching the ideal values at the phase limits.

**Literature.** None needed.

**Alternatives.** Errors in the absolute coverage scale (C-03) do not move the phase windows in pS·t, which come from LEED.

**Standard practice.** Repeats on separate days are not stated (P-9); the calibration holds for this source geometry and gauge only.

**Strongest reading.** A working recipe in pS·t for this apparatus, with approximate coverages.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2d
- **Summary:** The LEED phase windows in pS·t support preparation control on this apparatus, independently of the absolute coverage scale.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-07
- Registry changes made in this phase: none
