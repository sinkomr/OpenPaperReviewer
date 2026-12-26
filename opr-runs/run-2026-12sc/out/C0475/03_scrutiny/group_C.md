# Group C: Operating-state maps and measured enhancement

### C-01: region of raised responsivity and time constant

**Claim (verbatim).** "there is a region in which the resonator responsivity and time constant are significantly increased from their undriven values." (Sec. II F)

**Internal evidence.** Shown in the calculated maps (Figs. 6, 7) and in the measured row of Fig. 7, where the largest values sit near Qr x ≈ -0.3, Qr xr ≈ -0.55, close to the calculated critical point (-0.29, -0.58). Fig. 8 gives a second, independent view.

**Literature.** Augmented response for negative detuning was measured before [C-001].

**Alternatives.** Heating feedback [C-003] also raises responsivity; the location of the measured maximum at the reactive critical point favours the reactive account.

**Standard practice.** A residual map of measurement against model would make the agreement quantitative (P-12).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 7, 8; C-001
- **Summary:** Seen in calculation and in two kinds of data.

### C-02: measured 16 ± 4 and 17 ± 4

**Claim (verbatim).** "The largest measured mean responsivity increase for which at least 80% of the detectors in the sub-array were operably stable was Rx/Rx,0 = 16 ± 4, associated with a time constant increase of τr/τr,0 = 17 ± 4." (Fig. 7 caption)

**Internal evidence.** These are the paper's headline numbers and appear only in a caption. The paper does not say how Rx or τr is measured, how S21 is converted to x in the driven state, what the low-power reference is, what "operably stable" means, how the five detectors were chosen, or what ± 4 is (spread, standard error of the weighted mean, fit error). The value is the largest over the grid cells that pass a stability cut, so it is selected high by an amount that depends on the cell-to-cell noise; neighbouring cells in the measured panel are much lower, as the steep model surface would also give. The caption does state upward sweeps and an inverse-variance weighted mean over five resonators. The values are consistent with each other: from the eigenvalues, τ/τ0 is about 1.2 to 1.5 × gain for Qr x from -0.4 to -0.29, i.e. about 20 to 24 for a gain of 16, within 2σ of 17 ± 4. τr,0 is the further problem: the paper says the low-power roll-off is set by the quasiparticle lifetime (D-03), in which case the ring time τr,0 is not observable and the quoted ratio must be a ratio of observed roll-off times.

**Literature.** Order-10 gains from reactive feedback are what the Kerr model allows close to the fold [C-005]; size is not a concern.

**Alternatives.** Selection of an upward noise fluctuation in one cell; calibration that changes with operating point. The Fig. 8 LED line (amplitude ratio about 15 between two states of one detector) shows an order-of-magnitude effect independently, but not the value 16 ± 4.

**Standard practice.** Method, uncertainty budget, exclusion rule and per-detector values (P-2 to P-5, P-19 to P-21).

**Strongest reading.** In a five-detector subset, the mean response ratio reaches order 10 in a few cells near the critical point, with a comparable slowing. The specific values and their ± are not traceable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7 and caption; Sec. III
- **Would settle it:** A methods paragraph for Fig. 7 and the five per-detector Rx and τ values at the quoted cell, with the reference state.
- **Summary:** Measurement method, uncertainty meaning and selection rule are not given.

### C-03: conventional bias point is unchanged

**Check.** Eq. 19 gives 0.92 at x = 0, a = a_c with the placeholder β = 20, and exactly 1 only for β → ∞; the eigenvalues there give τ/τ0 = 1. The measured panel shows values near 1 for τ along x = 0. "Unchanged" holds for a purely reactive response, which the sentence's context states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. 19, Eq. 21, Fig. 7
- **Summary:** True in the reactive limit the paper assumes.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
