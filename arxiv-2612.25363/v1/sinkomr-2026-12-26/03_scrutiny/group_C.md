# Group C: power dependence

Point values are from the PDF's vector graphics. Exponents are unweighted least-squares fits in log-log; the quoted errors are standard errors of those fits.

### C-01: PL linear in power, so exciton density linear in power

**Claim (verbatim).** "Under the linear excitation conditions of our experiments, the integrated PL intensity and hence the exciton density scales as nx ∝ Plaser ." (Sec. V)

**Internal evidence.** Fig. 5, linear regime: slope 1.05 ± 0.01 from 0.8 to 149 mW (19 points, 2.3 decades), but 2.4 ± 0.1 from 0.3 to 0.8 mW and 2.0 ± 0.1 from 0.1 to 1 mW. The text says linearity holds over "approximately three decades", with "some deviation" at the lowest values; at 0.4 mW the points lie several times below the slope-1 line. Six of the 24 powers in Fig. 4 (0.34-0.79 mW) are in this superlinear part.

**Literature.** Lieten et al. report integrated PL ∝ P^2.02 in intrinsic bulk Ge at 9 K [C-006]. Schmidt et al. model exciton PL exponents between 1 and 2 [C-009].

**Alternatives.** PL counts excitons in the collected volume, not their density. If diffusion, phonon wind or droplets make the emitting volume grow with power, I ∝ P is compatible with a density that rises more slowly than P. Neither volume nor density was measured.

**Standard practice.** Measure or bound the emitting volume (P-12).

**Strongest reading.** Above about 0.8 mW the collected exciton number is proportional to power.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5; C-006
- **Would settle it:** PL imaging of the emitting volume against power.
- **Summary:** Linear only above about 0.8 mW, and intensity is not density without the emitting volume.

### C-02: square-root-like power law

**Check.** Refit of the 24 points of Fig. 4 gives 0.534 ± 0.008, over 2.65 decades. There is some curvature: 0.585 ± 0.020 below 3.3 mW and 0.491 ± 0.019 above. The electronic temperature along the series is not reported; that bears on the interpretation (C-03), not on the measured law.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** The exponent recomputes; mild curvature.

### C-03: exciton-exciton collisions ruled out

**Claim (verbatim).** "ΓL ∝ ne + nh ∝ Plaser , ruling out exciton–exciton collisions as the dominant mechanism." (Sec. V)

**Internal evidence.** The argument is: exciton density ∝ P, mass action gives free carriers ∝ P^(1/2), ΓL ∝ collider density. Above 0.8 mW, ΓL ∝ I^(0.5) is a real observation. The argument needs (i) density ∝ PL (C-01); (ii) a constant mass-action constant, but K(T) ∝ T^(3/2) exp(−Ex/kBT) changes by orders of magnitude between 6 and 27 K, and T along the series is not given. Between 0.34 and 0.8 mW, where I ∝ P^2.4, free carriers from mass action would give ΓL ∝ P^1.2 at fixed T; Fig. 4 shows about 0.4-0.6 there.

**Literature.** Thomas et al. found density-dependent broadening consistent with exciton-exciton collisions, radius 220 ± 80 Å [C-001]. The power-exponent framework [C-009] concerns PL intensities, not linewidths.

**Alternatives.** (a) Exciton-exciton collisions with an exciton density ∝ P^(1/2) in a volume growing as P^(1/2): gives the same exponent and the same IPL ∝ ΓL². Nothing excludes it. (b) Both colliders with comparable efficiency (A-04). (c) Heating: excitons dissociating as T rises with power. (d) Fit correlation between ΓL and T.

**Standard practice.** Report T and density along the sweep (P-12); test with an independent carrier probe or resonant injection (P-7).

**Strongest reading.** ΓL grows roughly as the square root of the collected exciton PL; if the exciton density follows the PL, excitons alone do not explain it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5, Secs. V, VI; C-001
- **Would settle it:** exciton density (from the calibrated emission volume) and T at each point of the sweep.
- **Summary:** The exclusion holds only if exciton density follows total PL at constant temperature, which is not shown.

### C-04: quadratic law independent of regime

**Claim (verbatim).** "this quadratic relation should hold regardless of the mechanism that sets the carrier density." / "Equation (11) is therefore a general relation, independent of excitation regime" (Sec. V)

**Internal evidence.** The Fig. 4 powers coincide, within 1.5%, with 24 linear-regime powers of Fig. 5, so IPL can be plotted against ΓL for that regime. Above 0.8 mW the exponent is 2.0-2.1. Below 0.8 mW (6 points) it is about 5: ΓL rises from 0.46 to 0.64 meV (×1.4) while ILA rises from 0.84 to 6.0 (×7). In the nonlinear regime (Fig. 6) the local exponent is 1.33 ± 0.12 below 1.25 meV and 2.25 ± 0.03 above 3 meV. Mass action also gives IPL ∝ ne nh only at fixed T.

**Alternatives.** An inhomogeneous or acoustic-phonon floor in ΓL at low power would flatten ΓL and could explain the departures; the paper states no floor is seen.

A change of radiative yield at low power could explain the departure, but then IPL does not measure ne nh there and the relation is not independent of regime.

**Standard practice.** Test on all regimes with data in hand (P-5).

**Strongest reading.** IPL ∝ ΓL² holds approximately for ΓL between about 0.7 and 12 meV in the linear regime and 1-7 meV in the nonlinear one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5, 6
- **Would settle it:** IPL and ΓL taken from the same spectra, plotted over the full range of both regimes.
- **Summary:** The paper's own low-power data depart strongly from IPL ∝ ΓL².

### C-05: exponent 1.9 in the nonlinear regime

**Claim (verbatim).** "the data follow a near-quadratic relation and the best fit yields IPL ∝ Γ1.9±0.1" (Sec. V, Fig. 6)

**Internal evidence.** Refit of all 37 plotted points: 1.70 ± 0.04 (ILA on ΓL; the inverse regression gives 1.73). For ΓL ≥ 1 meV (31 points): 1.87 ± 0.04; 2-8 meV: 2.03 ± 0.03; below 1.25 meV: 1.33 ± 0.12. The fit range and weighting are not stated, and they matter: least squares on ILA in linear units gives 2.16 and with weights 1/ILA 1.99. The 37 points are the Fig. 5 nonlinear points from about 0.047 to 54 mW; 12 of 49, including the steep threshold below about 0.045 mW, are absent without comment.

**Alternatives.** A restricted or weighted fit gives 1.9 or more. Curvature rather than a single power law fits the plot better.

**Standard practice.** State the range and show all points (P-8, P-9).

**Strongest reading.** Roughly quadratic above about 1 meV; over the whole plotted set the fit gives 1.7 to 2.2 depending on weighting, always well above 1.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5, 6
- **Would settle it:** the fit range, weights and the omitted widths.
- **Summary:** The exponent depends on fit range (1.3 to 2.25) and weighting (1.7 to 2.2), so 1.9 ± 0.1 understates its uncertainty.

### C-06: not merely common dependence on power

**Check.** In the nonlinear regime PL is strongly non-proportional to power (exponent about 0.4 from 0.1 to 3 mW), and ΓL follows the PL more nearly than the power: at about 0.05 mW ΓL is 0.44 meV, against about 0.16 meV from extrapolating the Fig. 4 law. This is a good test and supports a link between ΓL and the emitting population, not which species collides.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4-6
- **Summary:** ΓL tracks PL rather than laser power in the nonlinear regime.

### C-07: enhanced yield

**Check.** At 0.15-0.2 mW the nonlinear-regime intensity is about 100 times the linear-regime intensity (Fig. 5). Relative to the extrapolated slope-1 line it is about 20 times.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** About two orders of magnitude against the measured linear-regime points.

### C-08: threshold sensitivity and unchanged spectra

**Claim (verbatim).** "a change of 0.2 K in temperature is sufficient to suppress it entirely. The emission lineshapes are unaffected, no additional spectral features appear" (Sec. V)

**Internal evidence.** No temperature series or spectra from this regime are shown, and the temperature of the regime is not given.

**Alternatives.** Droplet formation, a change of surface state or of sample mounting cannot be assessed.

**Standard practice.** Show the spectra and temperatures (P-9).

**Strongest reading.** A report of an observation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V, no data shown
- **Would settle it:** spectra just above and below the threshold temperature.
- **Summary:** Asserted without data.

### C-09: optical measure of carrier density

**Claim (verbatim).** "establishes ΓL as a direct optical measure of the free carrier density." (Sec. V)

**Internal evidence.** No independent carrier-density measurement is made. The conversion rests on a model collision rate (A-04, E-05) and on C-03 and C-04.

**Alternatives.** As for C-03: ΓL could measure exciton density, total pair density or temperature.

**Standard practice.** Calibrate against an independent probe, such as free-carrier absorption or THz conductivity (P-10).

**Strongest reading.** ΓL is a candidate density monitor, uncalibrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Secs. V, VII
- **Would settle it:** simultaneous ΓL and an independent free-carrier measurement.
- **Summary:** No independent density measurement calibrates the proposed probe.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
