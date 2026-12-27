# Group B: Nuclear-spin-limited coherence

Re-read: main p. 2-3, Table I, Fig. 2(b,c), SM II (Figs. 1-2), SM III.C (Eqs. 12-21, Table II, Fig. 6). Figures viewed as rendered pages.

### B-01: XY-8 saturation at ~850 ns in dilute flakes

**Check.** Table I gives L3 840 ± 30 ns and L2 870 ± 50 ns; SM Fig. 1 shows L3, L2 and M2 near 800-950 ns for τ0 ≈ 8-14 ns, falling at shorter τ0 (pulse errors) and at longer τ0. The plateau is narrow (roughly 8-16 ns) but visible. How uncertainties were derived is not stated (P-3, P-40).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: No DROID enhancement in dilute samples

**Check.** SM Fig. 2(c-e): XY-8 and DROID-12 curves overlap for M2, L3 and L2, while M3 shows a gain (683(44) vs 388(28) ns), so the diagnostic does respond where interactions are expected. The claim is worded as a suggestion ("may not"). DROID was run at τ0 = 4 ns, where SM Fig. 1 shows XY-8 itself degraded by pulse errors; the sequences are not compared at the same spacing, which would be good to state, but the null result is what the claim rests on.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: Electron-mediated nuclear interactions dominate nuclear evolution

**Check.** SM III.C.1 gives direct nuclear dipolar couplings of 70-480 Hz. A second-order mediated coupling scales as A²/D: with A±± ≈ 16 MHz (SM Table II, first shell) and D ≈ 3.5 GHz, A²/D ≈ 70 kHz, two to three orders of magnitude above the direct couplings, consistent with "orders of magnitude stronger". Hyperfine tensors come from DFT (Ref. [53]); this is a standard perturbative argument (P-25).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: Hyperfine-induced limit ~1 µs consistent with the 850 ns plateau

**Claim (verbatim).** "Both approaches predict a hyperfine-induced limit of T2XY8 ∼ 1 µs [42], consistent with the experimentally observed saturation at approximately 850 ns." (main p. 3)

**Internal evidence.** The analytic estimate gives τg ≈ 0.5 µs and hence "T2 ≈ 0.5 µs" (SM III.C.1); exact diagonalization of one V_B^− with nine nuclei gives T1/e ≈ 0.6 µs at τ = 15 ns and ≈ 0.9 µs at τ = 20 ns (SM Fig. 6), defined by an ad hoc 1/e-above-plateau criterion because the simulated decay is not exponential. Both estimates fall within a factor of two of 850 ns. The ED includes phenomenological Lorentzian offsets (Γout = 12 MHz) to mimic farther nuclei; its sensitivity to Γout is not shown.

**Literature.** Hyperfine tensors are taken from Ref. [53] [C-006] (record matches; not opened in this run, so unverified); the verdict does not rest on it beyond the tabulated values the paper reproduces in SM Table II.

**Alternatives.** Other mechanisms giving a density-independent ceiling of the same order: paramagnetic impurities common to all crystals, or residual pulse errors from off-resonant spins under static (not dynamic) broadening. The DROID null (B-02) excludes a dipolar origin but does not single out nuclear dynamics. No discriminating test is shown, such as a dependence of the plateau on Rabi frequency (the mechanism predicts one), on field, or on isotopic composition.

**Standard practice.** An order-of-magnitude agreement between a model and a plateau is the usual level of support for a "consistent with" statement (P-28, P-41). The ED's τ-dependence (0.6 to 0.9 µs between τ = 15 and 20 ns) could have been compared with the measured T2 vs τ0 (SM Fig. 1), which falls rather than rises for τ0 > 14 ns; this comparison is not made.

**Strongest reading.** Two independent model estimates of the hyperfine-mediated limit (0.5-0.9 µs) are of the same order as the observed 850 ns plateau, as the claim states.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM III.C.1, SM Fig. 6, Table I

### B-05: Hyperfine coupling invalidates the saturation diagnostic

**Claim (verbatim).** "We show that strong hyperfine coupling in V_B^− ensembles invalidates this diagnostic: electron-spin-mediated nuclear dynamics can also limit coherence" (main p. 2)

**Internal evidence.** Two observations are shown: T2XY8 saturates with decreasing τ0 in L3, L2, M2 (SM Fig. 1), and DROID gives no gain in those samples (SM Fig. 2), while M3 does gain under DROID. Together they show that saturation alone did not indicate an interaction limit in these samples. The causal attribution to hyperfine-mediated nuclear dynamics rests on B-04, which is an order-of-magnitude model agreement.

**Literature.** Ref. [51] used saturation plus DROID gain as its diagnostic [C-004]; the present paper agrees that DROID is the more discriminating test.

**Alternatives.** Any density-independent decoherence channel with a ~1 µs scale (paramagnetic impurities, pulse errors) would equally invalidate the saturation diagnostic. The paper does not exclude these by measurement.

**Standard practice.** Establishing a mechanism normally needs a parameter that the mechanism predicts the effect to depend on, varied experimentally (P-8). None is varied here.

**Strongest reading.** In these V_B^− samples, XY-8 saturation near 850 ns occurs without any DROID gain, so saturation is not a sufficient diagnostic of interaction-limited coherence; hyperfine-mediated nuclear dynamics is a quantitatively plausible cause but is not shown to be the cause.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM Fig. 1, SM Fig. 2, SM III.C
- **Would settle it:** measure the T2XY8 plateau as a function of Rabi frequency (or in a natural-abundance or differently enriched crystal) and compare with the ED prediction.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04 (C-01, D-01, D-05, F-02)
- Registry changes made in this phase: none
