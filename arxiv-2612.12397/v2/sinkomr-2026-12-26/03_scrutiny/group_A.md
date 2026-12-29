# Group A: Samples and instrument

### A-01: native oxide overlayer

**Claim (verbatim).** "natural surface oxidation formed a thin, conformal native Bi2O3 overlayer over the underlying metallic Bi lattice while preserving the macroscopic hopper morphology." (Sec. II)

**Internal evidence.** No diffraction, spectroscopy, microscopy or thickness measurement is reported.

**Literature.** [5] concerns nanocomposite particles, not these crystals [C-013, not read].

**Alternatives.** The film may be of another stoichiometry or phase, or non-uniform.

**Standard practice.** XRD or Raman for the phase; XPS or ellipsometry for thickness (P-9).

**Strongest reading.** A bismuth crystal pulled hot into air can be expected to carry a thin oxide; its composition, thickness and conformality are not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Would settle it:** XPS depth profile and XRD or Raman on the measured crystal.
- **Summary:** An oxide is plausible, but its phase, thickness and conformality are not measured.

### A-02: lock-in lag estimate

**Check.** V τ = 200 G/s × 1×10^-5 s = 0.002 G, and 10 G / 0.002 G = 5×10^3, so the arithmetic holds. It covers only the lock-in output filter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The product V τ is correct for the lock-in filter lag.

### A-03: instrumental artifacts excluded

**Claim (verbatim).** "definitively decoupling the low-field dynamics from instrumental artifacts and confirming intrinsic nonequilibrium spin relaxation." (Sec. II)

**Internal evidence.** Only the lock-in time constant is considered. Fig. 2, digitized here, has the backward trace above the forward one by 0.09-0.11 gridline units from 200 to 700 G, against a slope of 0.0066 units/G. That equals a horizontal offset of about 14 G, the size of the dip field itself. A field axis that trails the set value by about 7 G in each direction would give this sign and roughly this size. A constant lag alone would not give a local minimum in a monotonic signal. Only the forward sweep starts from rest at 0 G, and Fig. 4 puts the minimum about 0.16-0.57 s after that start (B_min/V), so a start-up transient of the field controller or acquisition is also possible; both are hypotheses.

**Literature.** No standard-sample measurement is reported.

**Alternatives.** Magnet and field-controller lag, pole-piece remanence, the magnet history before each scan, data-acquisition timing, and baseline drift are not excluded.

**Standard practice.** A standard such as DPPH or an empty resonator measured at the same rates in both directions, and an independent field reading (P-6, P-18, unverified judgement).

**Strongest reading.** The lock-in time constant is too short to produce a shift of several gauss.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** none
- **Basis:** paper: Sec. II; Fig. 2
- **Would settle it:** Repeat the rate and direction series on a standard sample and on the empty rod.
- **Summary:** Only lock-in filtering is excluded; field-axis lag, remanence and background are untested, and Fig. 2 shows a persistent direction offset.

### A-04: sweep-rate range

**Claim (verbatim).** "Sweep-rate kinetic measurements across N = 15 distinct linear magnetic-field sweep rates V = dB/dt spanning 1–200 G/s" (Sec. II)

**Internal evidence.** Fig. 4 has 15 points with ln V from 0 to 4.24, that is V = 1 to about 70 G/s. ln 200 = 5.30 would lie off the plotted axis, which ends at 4.5. The rates read are about 1, 2, 2.5, 4, 5, 6.3, 8, 10, 12.5, 14, 20, 25, 50, 63 and 70 G/s.

**Literature.** Not applicable.

**Alternatives.** Rates up to 200 G/s may have been run and left out; the paper says N = 15 and shows 15.

**Standard practice.** A table of rates and B_min (P-2, P-11).

**Strongest reading.** 15 rates from 1 to about 70 G/s.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** A table of the 15 rates.
- **Summary:** The 15 points of Fig. 4 end near 70 G/s, not 200 G/s.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
