# Group A: Sample, set-up and phase diagram

### A-01: T0 kink in chi_ac

**Check.** Fig. 1B shows a change of slope at T0 at 0, 1 and 6 T, marked by arrows and bracketed by linear fits; the onset temperatures fall on the specific-heat T0 line of ref. 10 (Fig. 1C; C-005). The kink is small next to the SC drop but visible in the plotted traces (P-26, P-27).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Visibility of T0 attributed to improved sample quality

**Claim (verbatim).** "Such signatures at T0 had not been detected by previous susceptibility measurements outside the SC phase (16–19, 21). Their appearance here is attributed to the improved sample quality." (p. 3)

**Internal evidence.** No characterization of the crystal is shown (no RRR, composition, specific heat or X-ray data); the only quality indicators are the T0 anomaly itself and the phase-I extent in Fig. 1C. Only one crystal is reported (P-18, P-36).

**Literature.** Ref. 10 (C-005) links a higher T0 and sharper anomalies to crystals of higher RRR grown by a modified recipe, which this crystal follows (SM p. S2). Refs 16-19 are NMR/NQR studies; whether their susceptibility traces were sensitive enough to show T0 is not stated.

**Alternatives.** A different detection method (tank-circuit chi_ac at 8.5 MHz) or measurement resolution could make the kink visible in any sample; nothing in the paper separates sample from method.

**Standard practice.** A quality claim is normally backed by RRR or specific-heat data on the same crystal (T-CRYSTAL-GROWTH 6, 8; P-36). Optional here, because the attribution carries no conclusion on its own.

**Strongest reading.** The T0 kink is resolved in this crystal's chi_ac; that this reflects better quality is plausible by analogy with ref. 10 but not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, SM p. S2; C-005
- **Would settle it:** RRR or specific heat measured on the NMR crystal.

### A-03: T0 agrees with specific heat

**Check.** Fig. 1C overlays chi_ac T0 points (squares) on ref. 10's specific-heat T0 line (triangles) between 0 and 6 T; they coincide within the symbol size. Ref. 10 (C-005) reports T0 = 0.48 K at zero field, matching Fig. 1C.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: Phase I robust up to ~7 T

**Claim (verbatim).** "Compared with early-stage samples, phase I in the present crystal is markedly more robust against the c-axis field, persisting up to μ0H0 ∼ 7 T (8, 9)." (p. 3)

**Internal evidence.** Fig. 1C shows T0 points at ~0.26 K (6 T), ~0.2 K (6.8 T) and ~0.07-0.13 K (~7.2 T), so phase I extends to about 7 T at the lowest temperatures; the field-sweep anomaly near 7 T (Fig. 3C, A-05) is consistent.

**Literature.** Ref. 10 (C-005), on new-batch crystals, says the phase-I transition "fully vanishes at 7 T", in agreement. Refs 8 and 9 (early samples) were not opened; the comparison to early-stage samples rests on ref. 10, which itself contrasts old and new batches.

**Alternatives.** The ~7 T points above 7 T may come from setup 2 with a 7.3 deg misalignment (A-06); a small tilt would shift H0 little because phase I is enhanced by in-plane fields (ref. 5, C-009). Not a concern for the claim.

**Standard practice.** Phase boundaries from one probe, cross-checked against published specific heat: adequate (P-27).

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1C; C-005

### A-05: T0 detected inside SC by field sweep

**Claim (verbatim).** "We further detected T0 inside the SC state through field-sweep measurement (see Fig. 3C)." (p. 3)

**Internal evidence.** Fig. 3C (~0.06 K) shows a kink at H* ~ 3.8 T, a broad hump around 6 T and a shallow minimum at the dashed H0 line (~7.1 T). No criterion for locating H0 is given, no up/down sweep comparison is shown, and the feature at H0 is much weaker than the one at H*. Which magnet and alignment were used for this 0-13 T sweep is not stated.

**Literature.** Ref. 10 (C-005) places the end of phase I near 7 T, so a feature there is expected.

**Alternatives.** A broad background curvature of chi_ac in field, or a change in the vortex response, could produce a shallow minimum; nothing in the paper excludes it.

**Standard practice.** A weak anomaly is usually confirmed by its derivative, sweep reversal or a temperature series (P-16, P-27).

**Strongest reading.** A weak change in slope near 7 T is visible inside the SC state, at the field where phase I is expected to end.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3C
- **Would settle it:** dchi_ac/dH sweeps at several temperatures showing the anomaly tracking the T0(H) line.

### A-06: Misalignment angles 1.6 and 7.3 deg

**Claim (verbatim).** "The misalignment θ was estimated from the normal-state NMR peak positions, yielding θ ∼ 1.6° for measurements below 7 T and θ ∼ 7.3° for those above 7 T." (p. 6)

**Internal evidence.** Fig. S2B (setup 2) has four points (~5.8, 6, 8, 10 T) that a simulation with theta = 7.3 deg follows closely. Fig. S2A (setup 1) has three points (1, 5, 6 T); the 1 T point lies off the simulated curve, which rises steeply there, so theta = 1.6 deg rests mainly on the 5 and 6 T points. No uncertainty is given for either angle. The simulations use K = 0.8% (S2A) and K = 2.1% (S2B), which look like the As(2) and As(1) shifts respectively; the site fitted in each panel is not stated (Q-11). Fig. S1A independently confirms alignment in setup 1 to within a few degrees.

**Literature.** Ref. 5 (C-009) shows SC2 is suppressed as the field tilts from c and disappears at 35 deg; 7.3 deg leaves SC2 intact but lowers H_c2 somewhat.

**Alternatives.** Not applicable beyond fit uncertainty.

**Standard practice.** Fitted angles normally carry an uncertainty and the fitted site is named (P-33, P-34). The 7.3 deg value is well constrained; the 1.6 deg value is not, but alignment in setup 1 is independently checked.

**Strongest reading.** Setup 2 is misaligned by about 7 deg; setup 1 is aligned to within a few degrees.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S1, S2; C-009
- **Would settle it:** fitted angles with uncertainties, and the site used in each Fig. S2 panel.

### A-07: RF heating checked; superconductivity preserved

**Claim (verbatim).** "All NMR measurements in this study were performed at the RF power indicated by the arrows in Fig. S3, which ensures that superconductivity is preserved even after the application of the NMR pulse." (SM p. S4)

**Internal evidence.** Fig. S3 tests 1.2, 4.5 and 8.0 T only. At 1.2 T there is no heating at any power. At 4.5 and 8 T the chosen powers (-32, -24 dB) sit at the SC-state level, but at 8 T -22 dB already gives nearly the normal-state level, a 2 dB margin. Fig. S3E shows the 8 T detection intensity flat from 0.05 to ~0.13 K, so the test bounds the electron temperature only below ~0.13-0.15 K (T_c ~ 0.18-0.20 K). No test is shown at 6 or 10 T, where Delta K points are reported.

**Literature.** The method follows ref. 35 (C-011), which found that an unchanged Knight shift in Sr2RuO4 was a heating artefact.

**Alternatives.** Heating to T/T_c ~ 0.7-0.8 would shrink but not remove an even-parity reduction; heating above T_c would remove it. At 8 T the test excludes the latter; at 10 T nothing is tested. The fall of 1/T2 below T_SC at 8 T (Fig. 4) indicates the nuclei do see the SC state, though T2 used weaker pulses.

**Standard practice.** A heat-up test at every field used for a Knight-shift conclusion (P-23, P-31); missing at 10 T, which D-08 needs.

**Strongest reading.** At 1.2, 4.5 and 8 T the pulses do not drive the sample normal; at 8 T the electron temperature is bounded only below ~0.13-0.15 K; 6 and 10 T are untested.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM p. S4, Fig. S3; C-011
- **Would settle it:** heat-up tests at 6 and 10 T, and Delta K at 8 T measured at two RF powers.

## Group A summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-04, A-06, A-07
- Registry changes made in this phase: none
