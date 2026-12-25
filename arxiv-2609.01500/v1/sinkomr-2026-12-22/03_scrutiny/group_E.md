# Group E: Switching and volatility

### E-01: Switching magnitude definition

**Check.** A clear definition, repeated in Eq. S4. The GUI example uses a different local window (window_n=15).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. S4
- **Summary:** Clear and repeatable.

### E-02: Switching rate definition

**Claim (verbatim).** "The switching rate is then calculated by normalizing this resistance change by the corresponding pulse width, providing an operational measure of resistance change per unit programming time." (S4.4, p. 25)

**Internal evidence.** The change is taken over a local window of pulses (window_n=15 in Fig. 6h) but divided by one pulse width (Fig. S8c). Change per unit programming time would divide by the number of pulses in the window times the width.

**Literature.** [27] not opened; it may define the rate this way.

**Alternatives.** The window could be one pulse, or the code may rescale; the text does not say.

**Standard practice.** Units that match the definition (P-8).

**Strongest reading.** A stored feature equal to dR over a window divided by one pulse width.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S4.4; Figs. 6(h), S8(c)
- **Would settle it:** The formula as implemented, with the window length.
- **Summary:** As described, not a per-unit-time rate; could be off by the window length.

### E-03: Recipe ordering of switching

**Check.** Values agree with Figs. S17, S18 and support the ordering of absolute changes. They are not normalised to the starting resistance and pool areas; experiments with all segments under 10 Ohm were removed (P-9).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S17, S18
- **Summary:** Stated as absolute medians of the filtered set.

### E-04: Switching vs voltage

**Claim (verbatim).** "In all three recipe groups, the median |∆Rsw | is smallest at low |V | and tends to increase as the voltage magnitude becomes larger" (S5.4, p. 35; Fig. 4(f))

**Internal evidence.** Figs. 4(f), S18: minima at 0.5 V and rises of one to two orders of magnitude toward 3 V; the TiOx positive side is non-monotonic, as stated. N = 86,148, 13,056, 21,060 segments.

**Literature.** Expected for voltage-driven switching.

**Alternatives.** Noise alone would not give this voltage trend at a fixed read.

**Standard practice.** Median and IQR shown; absolute units (P-18).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4(f), S18
- **Summary:** Clear trend in all three stacks.

### E-05: Volatility depends on voltage and recipe

**Claim (verbatim).** "volatility magnitude in the present dataset is both recipe-dependent and dependent on the preceding switching voltage" (S5.5, p. 37; Fig. 4(g))

**Internal evidence.** Figs. S19, S20: recipe medians 107.5, 10.64, 647.7 Ohm. |dRvol| is an unsigned difference of two 10-point means, so noise alone gives a non-zero value that grows with resistance. No noise floor, signed distribution or zero-pulse control is shown. HfOxNy varies only 79-209 Ohm; TiOx/AlOy medians run from 3.8 to 77 Ohm.

**Literature.** [28] not opened.

**Alternatives.** Read noise, drift, and resistance-level differences between recipes and voltages; not excluded.

**Standard practice.** Relative change against a noise floor (P-6, P-18).

**Defence (Phase 7).** Page 27 calls volatility an operational measure that readout noise can affect. Pages 7 and 37 still draw recipe and voltage dependence of volatility without applying that caveat.

**Strongest reading.** The absolute end-to-start read differences differ by stack and by preceding voltage (strongly for both TiOx stacks, weakly for HfOxNy).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. S19, S20; Eq. S5
- **Would settle it:** Signed dR/R with the same statistic from reads with no preceding pulses or on reference resistors.
- **Summary:** Differences in |dR| are shown; that they are relaxation is not separated from noise and resistance level.

### E-06: Volatility smaller than switching

**Check.** Overall median ratios 0.26, 0.25, 0.33 (p. 39) are below 1, with binned medians up to 1.215 as stated. Unsigned, so it includes noise (P-18).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S21
- **Summary:** Follows from the reported medians.

### E-07: Filter for volatility set

**Claim (verbatim).** "The dataset was further restricted to cases for which the device was assigned to one of the electroformed classes NeEF, PoEF, or EF" (S5.5, p. 37)

**Internal evidence.** S5.4 instead filters on "the nearest previous CT". Both give exactly 86,148, 13,056 and 21,060 segments.

**Literature.** Not applicable.

**Alternatives.** The two rules could select identical sets, but the text does not say they are the same.

**Standard practice.** One accurate description (P-3).

**Strongest reading.** One filtered set was used for both analyses.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S5.4, S5.5
- **Would settle it:** The query used to build each set.
- **Summary:** Two different rules are given for what appears to be one dataset.

### E-08: Stored relaxation fits

**Claim (verbatim).** "The volatility and relaxation fitting results are included in the database to support the Verilog-A compact-model" (Methods, p. 4)

**Internal evidence.** One example fit is drawn (Fig. S9c). No fit-quality distribution for Eq. S3 and no compact-model run are shown, and the database is not accessible.

**Literature.** [28] not opened.

**Alternatives.** Many segments may have no resolvable relaxation to fit.

**Standard practice.** Fit statistics (P-9, P-12).

**Strongest reading.** Fits are said to be stored.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; Fig. S9(c)
- **Would settle it:** Open database with fit residuals and convergence flags.
- **Summary:** Stored fits and their quality cannot be seen.

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02, E-05
- Registry changes made in this phase: none