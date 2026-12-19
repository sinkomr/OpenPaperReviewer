# Group B: Transport observations

### B-01: 200 K, 11 T above the spin-flop field

**Check.** Ref. [21] (opened, C-001) reports a spin-flop field of 7.5–9 T at 150 K and angular scans at 200 K, 11 T that show a sinusoid below the spin-flop field and hysteresis above it; 11 T is above that range. The cited [29] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 11 T exceeds the spin-flop field of 7.5–9 T that the authors' earlier work reports.

### B-02: Current-polarity difference removes thermal contributions

**Check.** Joule heating produces temperature gradients that are even in current; a difference between opposite polarities removes terms even in I, which includes the spin Seebeck voltage (derivation, no source needed).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Antisymmetrisation in current removes Joule-heating terms, as standard.

### B-03: CoO/Pt signal in line with earlier work

**Check.** Fig. 2(b) shows a sinusoid of about ±10 mΩ with weak hysteresis; this matches the CoO/Pt behaviour described in [21] (SMR about 0.002 % hysteretic and a sinusoid at 200 K, Supplementary S5). The works [29, 33] were not opened (C-012, C-013 unverified).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2(b) is consistent with the CoO/Pt reference data of [21].

### B-04: Hysteresis around hard axes shows fourfold in-plane anisotropy

**Check.** Ref. [21] S5 states that hysteresis loops "emerge, centered around the hard-axis directions" above the spin-flop field and attributes them to field-induced anisotropy of the unquenched orbital moment [33]. The reading in Fig. 2(b) is consistent with this although the hysteresis in CoO/Pt is small (≲ 3 mΩ).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The hard-axis hysteresis is the same as in [21] and is read as fourfold in-plane anisotropy.

### B-05: The sinusoidal signal reverses sign with Cu thickness

**Strongest reading.** The raw angle scans change from a maximum to a minimum at α = 45° between 0 and 6 nm Cu.

**Internal evidence.** Fig. 2(b): maximum ≈ +10 mΩ at 45°. Fig. 2(c), 3 nm: flat plateau ≈ +23 mΩ, no sinusoid at 45°. Fig. 2(d), 6 nm: minimum ≈ −10 mΩ at 45°. Fig. S1 gives the intermediate samples, and Fig. 3 gives +0.13, +0.12, +0.05, −0.02, −0.28 and −7.1 (10⁻³) for 0, 1, 2, 3, 4 and 6 nm. These are raw data, in Fig. 2 and S1.

**Alternatives.** The sign could in principle come from a change of Néel-vector orientation; the hysteretic shapes in Fig. 2(c) and (d) show Néel-vector switching, so the unaffected observation is the sign of the sinusoid, which the text correctly describes.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The raw scans in Figs. 2 and S1 show the sinusoid changing from a maximum to a minimum at 45° between 0 and 6 nm Cu.

### B-06: Monotonic decrease, zero near 3 nm, then progressively stronger negative amplitude

**Claim (verbatim).** "the positive sinusoidal amplitude decreases monotonically with increasing tCu , vanishes near tCu ≈ 3 nm, and transitions to a progressively stronger negative amplitude for tCu > 3 nm." (p. 6)

**Internal evidence.** Fig. 3 (read at 400 dpi, ±0.03 × 10⁻³): +0.13, +0.12, +0.05, −0.02 at 0–3 nm (monotonic, zero crossing at ≈ 2.8 nm), −0.28 at 4 nm, then −7.1 at 6 nm and −5.26 at 25 nm. "Progressively" does not describe 4 → 6 nm (a factor 25 in two steps), and the 5 nm sample, which is measured (Fig. S1(f)), is not plotted (Q-1). From 6 to 25 nm the amplitude weakens by 26 %.

**Literature.** None needed.

**Alternatives.** The amplitude depends on how "A × sin²" is extracted (Q-2); in Ref. [21] S5 it is a fit to the minima and maxima of the branches, which can extrapolate beyond the data.

**Standard practice.** Show every sample measured, and describe the fit (P-9, P-22).

**Strongest reading.** The sinusoidal amplitude decreases monotonically from 0 to 3 nm, crosses zero near 3 nm, and is large and negative by 6 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. S1(f)
- **Would settle it:** plot all eight samples and state the extraction procedure.
- **Summary:** Monotonic decrease and zero near 3 nm hold; the growth beyond 4 nm is abrupt and the 5 nm point is missing.

### B-07: Hysteretic component reverses sign with Cu and grows

**Check.** Fig. 2(c) and (d) and S1 show large hysteresis once Cu is inserted; Fig. 3 gives 0.33, 0.46, 0.92, 1.00 and 2.58 (10⁻³) for 1, 2, 3, 4 and 6 nm, against ≈ 0.00 at 0 nm. The sign reversal relative to CoO/Pt (SMR hysteresis ≈ 2 × 10⁻⁵ at 200 K, [21] S5) is below the resolution of the 0 nm point in Fig. 3, but [21] reports the same sign reversal for CoO/Cu* vs CoO/Pt. At 25 nm the amplitude is 1.88, so "further increases" holds to 6 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The hysteretic amplitude rises monotonically from ≈ 0 to 2.6 × 10⁻³ between 0 and 6 nm and has the sign of the CoO/Cu* effect of [21].

### B-08: Both amplitudes increase with Cu thickness up to 6 nm

**Claim (verbatim).** "The results, shown in Fig. 3, reveal that both signal amplitudes increase with Cu thickness up to 6 nm." (p. 8)

**Internal evidence.** The hysteretic amplitude: yes, monotonic. The sinusoidal amplitude: its magnitude is ≤ 0.3 × 10⁻³ up to 4 nm, passes through zero, and reaches −7.1 × 10⁻³ at 6 nm. Recomputation of the 6 nm point: the paper's own sheet resistances give R_xx ≈ 9.05 Ω (one square, S.I. 3); −7.1 × 10⁻³ × 9.05 Ω ≈ 64 mΩ, whereas the visible swing of the sinusoid in Fig. 2(d) and S1(g) is about 22 mΩ peak to peak (+12 to −10 mΩ). The same check gives a ratio 1.3 at 25 nm (implied 5.6 mΩ against a swing of ≈ 4 mΩ), and agrees at 0 nm (0.13 × 10⁻³ × 152 Ω ≈ 20 mΩ against 21 mΩ) and is of the right size for the hysteretic amplitudes at 3 and 6 nm (24.9 and 23.4 mΩ implied; the switching steps in Fig. 2(c) and (d) are about 15–30 mΩ). The 6 nm sinusoidal value is about three times larger than the raw swing implies. R_xx is not tabulated, so the factor carries the uncertainty of the one-square assumption and of the thin-film resistivity (about 15–20 %), which does not cover a factor of three.

**Alternatives.** The extraction fits an A sin² to windows of the data and can extrapolate; the paper does not say (Q-2, Q-3).

**Strongest reading.** The hysteretic (Néel-vector) amplitude increases monotonically to 6 nm; the sinusoidal amplitude changes sign and is largest in magnitude at 6 nm, with its size not reproduced from the shown raw data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 2(d), Fig. S1(g), S.I. 3
- **Would settle it:** the extraction procedure and a table of R_xx, ΔR_xy and both amplitudes for every sample.
- **Summary:** Hysteretic increase is reproduced from raw data; the 6 nm sinusoidal value is about 3 times larger than the raw swing implies.

### B-09: Longitudinal changes

**Claim (verbatim).** "reveal systematic changes in both longitudinal and transverse resistance components, including a sign inversion of the signal." (Abstract)

**Internal evidence.** Every angle scan shown (Figs. 2, S1) is the transverse R_xy. The text mentions the longitudinal resistance only as a number that is "slightly lower" with Pt (p. 8) and as the normalisation in Fig. 3. No longitudinal MR (R_xx versus α or field) is shown, and none is discussed.

**Strongest reading.** Systematic changes of the transverse signal, including a sign inversion, are shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2, S1 (transverse only)
- **Would settle it:** R_xx(α) at 11 T for each Cu thickness, or removal of the word "longitudinal".
- **Summary:** No longitudinal magnetoresistance data are shown; the transverse part holds.

## Group B summary

- Verdicts: 5 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-06, B-07, B-08
- Registry changes made in this phase: none
