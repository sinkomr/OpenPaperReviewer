# Group C: Field (frequency) dependence, flake-1

Values from Figs. S4 (9.59 mT) and S5 (27.86 mT). The two fields put the probed f− transition at ≈ 2.60 and ≈ 2.09 GHz (A-02).

### C-01: Longer T1 at higher field above 160 K

**Check.** Pairs at similar temperatures (27.86 mT vs 9.59 mT, ms): 173 vs 170 K 7.71 vs 6.61; 180 K 6.65 vs 5.93; 200 vs 199 K 6.25 vs 5.15; 210 vs 207 K 5.92 vs 5.25; 254.5 vs 250 K 4.03 vs 3.93. The higher-field values are longer by 0.1–1.1 ms, beyond the ±0.2–0.3 ms fit errors in most pairs.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Bifurcation below ~100 K

**Claim (verbatim).** "below ~100 K, the T1 curves bifurcate, with T1 decreasing more rapidly at the higher field upon cooling and remaining below the values measured at the lower field." (p.5)

**Internal evidence.** 27.86 mT vs 9.59 mT (ms): 100 K 7.02 vs 6.66; 90 K 6.70 vs 7.02; 80 K 6.00 vs 6.86; 70 K 5.42 vs 6.53; 60 K 5.41 vs 5.81; 50 K 3.93 vs 5.45; 40 K 1.64 vs 5.84; 30 K 1.8 vs 4.75; 20 K 3.27 vs 4.63; 10 K 2.42 vs 4.71; 4.3 K 1.71 vs 3.29. From 80 K down the higher-field T1 is consistently shorter, by 1–4 ms below 50 K; at 100 K the order is reversed within errors. One sweep per field.

**Literature.** Not needed.

**Alternatives.** The PL contrast at 27.86 mT collapses at low temperature (signal amplitude ~0.006 vs ~0.04 at ≥ 80 K, Fig. S5), so the low-T values at this field rest on noisier curves (errors up to ±0.74 ms); the separation below 50 K is still larger than the errors.

**Standard practice.** P-16, P-17: repeat sweeps would quantify reproducibility; optional for an observation of this size.

**Strongest reading.** Below ~80 K the on-flake T1 at 27.86 mT is shorter than at 9.59 mT, increasingly so on cooling.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Figs. S4, S5

### C-03: Enhanced spectral weight at lower frequency

**Claim (verbatim).** "this behavior suggests that the magnetic noise in α−RuCl3 acquires enhanced spectral weight at lower frequencies at low temperatures." (p.5)

**Internal evidence.** Two frequencies (≈2.60 and ≈2.09 GHz) on one flake. No off-flake reference at 27.86 mT is reported, so the field dependence of the background is unknown at low temperature; above 160 K, where background dominates, the higher field gives longer T1 (C-01), which argues that the low-T reversal comes from the flake. The field also changes the f+ transition and the off-resonant NV orientations, and the strong PL-contrast loss at 27.86 mT and low T (Fig. S5) is unexplained (Q-14).

**Literature.** For paramagnetic spin noise with correlation times set by meV exchange, the spectral density is expected to be flat across GHz frequencies; a measurable difference between 2.1 and 2.6 GHz implies slow (GHz-scale) dynamics or a field-dependent coupling [C-009 discusses frequency as a tuning parameter]. The paper does not model it.

**Alternatives.** (i) Field-dependent background (cross-relaxation with surface or P1 spins) at low T; untested without an off-flake 27.86 mT curve. (ii) A small field effect on the flake's magnetic state at 4–14 K near the AFM transitions; minor at these fields.

**Standard practice.** P-6: an off-flake control at each field; P-36.

**Strongest reading.** Below ~80 K, the relaxation under flake-1 is faster when the NV transition is at ≈2.09 GHz than at ≈2.60 GHz; attribution of this to the flake's spectrum is plausible but lacks an off-flake control at the higher field.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Figs. S4, S5
- **Would settle it:** Off-flake T1 at 27.86 mT over 4–100 K, and on-flake T1 at a third field.

### C-04: Non-monotonic T1 at the higher field

**Claim (verbatim).** "At the higher field, T1 exhibits an upturn (a dip-like) below ~40 K, reaching a maximum near 20 K before decreasing again upon further cooling." (p.5)

**Internal evidence.** Fig. S5: 40 K 1.64±0.63, 30 K 1.8±0.74, 20 K 3.27±0.38, 15 K 3.00±0.42, 12 K 2.52±0.62, 10 K 2.42±0.37, 7 K 1.95±0.24, 4.3 K 1.71±0.45. The rise from 30–40 K to 20 K is ~1.5 ms against a combined error of ~0.8 ms (~2σ), resting on two noisy low-contrast points; the decline below 20 K is within ~2σ.

**Literature.** Not needed.

**Alternatives.** Scatter of single low-contrast measurements.

**Standard practice.** P-16, P-17.

**Strongest reading.** A possible minimum in T1 near 30–50 K and a recovery near 20 K at 27.86 mT, at the ~2σ level in one sweep.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Fig. S5
- **Would settle it:** Repeat sweeps at 27.86 mT between 10 and 60 K.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03 (G-03)
- Registry changes made in this phase: none
