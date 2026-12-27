# Group C: Probe energy and power dependence

### C-01: Areas grow with probe energy, electron faster

**Check.** Fig. 4(b): all three areas rise by one to two decades from 1.611 to 1.624 eV on a log scale, and the electron/(h1+h2) ratio (right axis) rises from about 0.02 to about 0.3. The observation is shown directly; uncertainties are not drawn.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Negative trion lies below positive trion

**Claim (verbatim).** "We suggest that this is related to the relative positions of the corresponding trion resonances: the resonance of the negatively charged exciton lies below that of the positively charged exciton." (Sec. IV, p. 5; restated in Sec. IX)

**Internal evidence.** The only evidence is the faster growth of the electron area (C-01). No trion resonance is measured (no reflectance, absorption or resonant SN through the resonances); the SN area also depends on oscillator strength, density, linewidth and, per the paper's Sec. VII, depth distribution relative to absorption.

**Literature.** None cited for trion energies in MAPbI3.

**Alternatives.** (i) Different inhomogeneous widths of the two resonances: a broader electron-related resonance gives a faster-rising tail at the same centre energy; (ii) a growing electron density near the surface probed preferentially as absorption increases (forward geometry weights depth uniformly, so this is weak); (iii) different homodyne phase per carrier as detuning changes (C-003 Eq. 16 shows the detected Kerr signal of each spin ∝ Re[e^{iϕ}/(dj + iΓ0)]). None is excluded.

**Standard practice.** P-8: a resonance order is normally shown by spectroscopy of the resonances or by SN measured through them.

**Strongest reading.** Electron SN grows faster than hole SN as the probe approaches the gap; the trion ordering is one possible cause.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Fig. 4(b); C-003
- **Would settle it:** SN (or magneto-reflectance) scanned through and above both trion resonances, showing the electron SN maximum at lower energy.

### C-03: T2* decreases with probe energy

**Claim (verbatim).** "One can see that spin relaxation times decrease with increase of energy." (Sec. IV, p. 5)

**Internal evidence.** Fig. 4(c): h1 falls from about 15.5 to 8.5 ns and electrons from about 10.7 to 5.7 ns between 1.611 and 1.624 eV; h2 stays at about 2.8–3.8 ns with no clear trend. No error bars.

**Literature.** Ref. [5] abstract (C-007) reports electron T2* rising from 4.4 to about 7 ns as energy decreases in films and nearly constant hole times, which matches the electron trend and the flat h2, not h1.

**Alternatives.** Fit trade-offs between overlapping lines at low signal (lowest energies have the weakest SN, Fig. 4a) could bias widths.

**Standard practice.** P-17: error bars on T2*.

**Strongest reading.** Electron and h1 T2* decrease with energy; h2 is about constant.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c); C-007
- **Would settle it:** T2* with fit uncertainties at each energy.

### C-04: Free-parameter fits do not change T2*

**Claim (verbatim).** "We have checked that, leaving in the fitting procedure all the parameters free to vary does not affect significantly the resulting values of T2∗." (Sec. IV, p. 5)

**Internal evidence.** Asserted; no values from the free fits are shown.

**Literature.** Not applicable.

**Alternatives.** With σ free, Gaussian and Lorentzian widths trade against each other; FWHM may be stable even when σ and γ separately are not, so the statement may be true for T2* but would not support fixing σ = σ0 for the later σ comparisons.

**Standard practice.** P-12, P-24: show results with the constraint released.

**Strongest reading.** The authors report a check that is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** a table of T2* (and σ, γ) from the constrained and free fits.

### C-05: Hole T2* decreases with power

**Check.** Fig. 6(a): h1 13.5 → 9 ns from 7 to 350 W/cm2; h2 5.2 → 3.6 ns. Shown directly; consistent with the heating/photocarrier picture in Ref. [3] (C-006), which reports dephasing times falling with pump power.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-06: Electron T2* increases from 3 to 7 ns with power (headline)

**Claim (verbatim).** "For electron the situation is different and rather unusual: increasing the excitation power density leads to increase T2∗ from 3 to 7 ns." (Sec. V, p. 5)

**Internal evidence.** Fig. 6(a), read from the plot: 3.1 (7 W/cm2), 4.3 (18), 4.6 (35), 5.7 (70), 7.4 ± 1.4 (210), 5.5 (350) ns. The rise from 3 to 7 ns between 7 and 210 W/cm2 is visible; at 350 W/cm2 T2* falls back to about 5.5 ns, and this highest-power point is the one used for the whole temperature series (Sec. VI). Only one point has an error bar. The lowest-power spectrum (Fig. 5a) is multiplied by 20 and noisy; the electron area there has a large error bar (Fig. 6b), so its width is the least certain. Fig. 4(c) at 350 W/cm2 and 1.622 eV gives about 6 ns, and Table I (210 W/cm2) gives 7 ± 2 ns, consistent with Fig. 6(a).

**Literature.** Unusual; the paper cites no comparison for an increase.

**Alternatives.** A fit artefact at low signal: if the weak electron line at 7 W/cm2 sits on the zero-frequency Lorentzians' tail, its width may be overestimated (T2* underestimated). Fit uncertainties would test this.

**Standard practice.** P-16, P-17: error bars on all points of a trend called unusual.

**Strongest reading.** Electron T2* rises from about 3 to about 7 ns between 7 and 210 W/cm2, then falls to about 5.5 ns at 350 W/cm2; the size of the rise relative to fit uncertainty is shown for one point only.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a), Fig. 5(a), Table I
- **Would settle it:** fit uncertainties for every point and repeat measurements at the lowest powers.

### C-07: Areas vary linearly, not quadratically, with power

**Claim (verbatim).** "Identification of these carriers as intrinsic, rather than photocreated, is made on the basis of linear (rather than quadratic) power dependence of the spectral area associated with each of the components." (Sec. VIII)

**Internal evidence.** Fig. 6(b), read from the plot, 18 → 350 W/cm2 (×19.4): electron 0.013 → 0.17 (local log slope ≈ 0.87), h1 0.0055 → 0.14 (≈ 1.09), h2 0.028 → 0.45 (≈ 0.93). A quadratic law would give ×380. The dashed lines are fixed-slope-one lines, not fitted power laws; no exponent with uncertainty is given, and the electron points scatter around the line by up to a factor 2 (e.g. 210 W/cm2).

**Literature.** In homodyne detection normalized to shot noise, the area scales as probe power × number of spins (C-003, Eq. 18 and the linear relation it derives), so resident spins give slope one.

**Alternatives.** None that gives slope two; the observation itself is robust.

**Standard practice.** P-16: fitted exponent with uncertainty would be usual; optional here given the large gap between 1 and 2.

**Strongest reading.** All three areas grow roughly linearly (log slope about 0.9–1.1), clearly not quadratically.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(b); C-003

### C-08: Intrinsic electrons and holes (headline)

**Claim (verbatim).** "In summary, spin noise spectroscopy of a MAPbI3 single crystal reveals intrinsic electrons and holes" (Sec. IX)

**Internal evidence.** C-07 shows the number of spins contributing does not grow in proportion to power. For holes, T2* changes only modestly with power, consistent with resident carriers. For electrons, the paper itself states their dynamics are "affected by the probe light" even at the lowest powers (Abstract; Sec. V) and the lowest power is 7 W/cm2: whether the electron population exists without illumination is not tested.

**Literature.** Ref. [7] (C-002) found that the probe weakly perturbs hole dynamics in its crystal.

**Alternatives.** Photo-charging of traps that saturates below 7 W/cm2 would give a linear SN area (fixed number of charged traps) while still being light-induced; the electron T2* power dependence (C-06) is at least compatible with light-induced effects. No dark or zero-power extrapolation, and no measurement with the probe far below the gap, excludes this.

**Standard practice.** P-40: standard SN practice establishes non-perturbative conditions by showing area ∝ P and power-independent widths at low P. Widths are power-independent for h1 (within 10% up to 70 W/cm2) but not for electrons.

**Strongest reading.** The hole signals come from resident holes, as far as the power series tests it; the electron signal is from a population whose number does not scale with probe power, but whose dynamics are probe-dependent, so "intrinsic" is not established for electrons.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a, b); Abstract; Sec. V
- **Would settle it:** SN at much lower power (or with a lower duty cycle) showing electron area and width independent of power, or an independent dark measure of the electron density.

### C-09: Hole T2* close to intrinsic because constant at lowest powers

**Claim (verbatim).** "The measured spin relaxation times are close to intrinsic ones, because at lowest powers they remain almost constant." (Sec. VIII)

**Internal evidence.** Fig. 6(a): h1 13.5, 13.1, 12.6, 12.2 ns at 7–70 W/cm2 (about −10%); h2 5.2 → 4.1 ns from 7 to 18 W/cm2 (about −20%), then flat. No error bars.

**Alternatives.** If heating sets in already at 7 W/cm2, a plateau may not be the intrinsic value; no extrapolation to zero power is made.

**Standard practice.** P-40.

**Strongest reading.** h1 T2* is near-constant at low power; h2 drops by about 20% between the two lowest powers.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a)
- **Would settle it:** error bars and an extrapolation of each hole width to zero power.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06 (D-09), C-07 (C-08)
- Registry changes made in this phase: none
