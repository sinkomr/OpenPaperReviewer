# Group C: AC susceptibility and the differential paramagnetic effect

Figure re-read at 300 dpi before writing (Fig. 1, p. 2). Readings: zero-field χ′ falls from ≈0 to ≈ −6.2 × 10⁻³ cm³/g between ≈2.08 and ≈2.09 K. Transitions (steepest point of the drop) at ≈2.045 K (14 Oe), ≈2.01 K (18 Oe), ≈1.975 K (23 Oe), ≈1.895 K (33 Oe), ≈1.82 K (44 Oe); 50 Oe starts to drop only at 1.80 K; 55 Oe shows no transition above 1.80 K. Positive peaks: ≈ +1.2 (14 Oe), +1.3 (18 Oe), +1.2 (23 Oe), +0.8 (33 Oe), +0.7 (44 Oe), in 10⁻³ cm³/g, each just above the temperature of the diamagnetic drop and ≈0.01–0.02 K wide.

### C-01: Sharp diamagnetic drop at about 2.1 K

**Check.** The 0 Oe curve in Fig. 1 drops sharply (width ≈ 0.01 K) at ≈2.09 K to a plateau of ≈ −6.2 × 10⁻³ cm³/g. That plateau equals full shielding with a small demagnetization factor (A-04). The sharpness agrees with [4] (Tc = 2.10(5) K) [C-004].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Positive χ′ peak in small dc fields

**Check.** Fig. 1 shows a positive χ′ peak above the normal-state baseline for every field from 14 to 44 Oe, at the upper edge of the diamagnetic drop, moving down in temperature with field. "Just below the critical temperature" should read just below the field-dependent transition temperature, which is what the figure shows. The observation is clear and above the noise (peak ≈ 1 × 10⁻³ cm³/g against baseline scatter well below 0.1 × 10⁻³ cm³/g).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: Field range 0–100 Oe in the caption

**Claim (verbatim).** "Real component of the AC susceptibility χ′ (T) measured at 111 Hz under fixed DC magnetic fields (0 ≤ Hdc ≤ 100 Oe)." (Fig. 1 caption)

**Internal evidence.** The legend labels are 0, 14, 18, 23, 33, 44, 50 and 55 Oe. No curve above 55 Oe is shown, and the text does not mention fields above 55 Oe.

**Literature.** Not applicable.

**Alternatives.** Data up to 100 Oe may have been taken and not plotted, in which case the caption describes the measurement and not the figure; nothing says so.

**Standard practice.** P-3, P-17: captions should describe what is plotted, and a data selection should be stated.

**Strongest reading.** χ′(T) is shown for 0–55 Oe.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1 legend and caption
- **Would settle it:** correct the caption or show the 55–100 Oe data.

### C-04: The positive peak is a signature of the Type-I intermediate state

**Claim (verbatim).** "This positive Differential Paramagnetic Effect (DPE) peak is a signature of Type-I superconductors entering the intermediate state." (Sec. III.A, p. 2)

**Internal evidence.** The evidence is the existence of the peaks (C-02). The paper gives no measure of their size relative to the shielding signal, no demagnetization factor, no χ″, no dependence on ac amplitude or frequency, no statement of whether the data were taken on warming or cooling, and no M(H) curves. From Fig. 1 the peak is ≈ +0.7 to +1.3 × 10⁻³ cm³/g, i.e. 11–21 % of the full diamagnetic magnitude (6.2 × 10⁻³ cm³/g). For an ideal Type-I sample the intermediate-state slope is dM/dHa = 1/(4πN), which exceeds the Meissner magnitude 1/(4π(1−N)) by (1−N)/N; for an in-plane plate with N ≈ 0.1 that would be a peak several times larger than the shielding signal, not a fifth of it. A smaller peak is possible for a real sample (irreversibility, the finite ac amplitude), but the paper does not show that the measured peak is the intermediate-state slope.

**Literature.** [14] (abstract only) reports the DPE in Sn and Ta and notes that it appears in ac measurements only when the sample shows a good Meissner effect [C-013]. Zhao et al. (YbSb2) state that the DPE "can be observed in either type I or type II superconductors", and that a Type-II DPE peak cannot exceed the absolute value of the diamagnetic susceptibility; they used a peak larger than that to argue for Type-I [C-014]. The OsB2 peak, at about a fifth of the diamagnetic value, does not pass that test. (The bound follows from the Abrikosov mixed-state slope 1/(4πβ(2κ²−1)) and holds for κ ≳ 1; closer to κ = 1/√2 even a larger peak would not discriminate on its own, so the field window below is the better test.) [12] notes that for PdTe2 the DPE was one of several lines of evidence, and itself used μSR to show the intermediate state directly [C-011].

**Alternatives.** (1) Reversible magnetization of a low-κ Type-II superconductor: in the mixed state between Hc1 and Hc2, dM/dH > 0, which gives a positive χ′ peak just below Tc2(H) when pinning is weak; [4] reports that magnetization of its OsB2 crystals has a large reversible part and very weak pinning [C-004]. Nothing in the paper excludes this. (2) Surface superconductivity in an in-plane field. Not excluded. (3) The intermediate state of a Type-I superconductor, as the paper says. The data are compatible with all three.

**Standard practice.** P-31 (peak size against the diamagnetic bound), P-32 (direct evidence of the intermediate state over (1−N)Hc < Ha < Hc with a stated N), P-37 (normalization and N). None is done. A demonstration that would discriminate: peak height and width compared with 1/(4πN) and with (1−N)Hc < Ha < Hc for the measured N, in two orientations; or M(H) loops; or μSR or imaging.

**Strongest reading.** In fields of 14–44 Oe a reversible positive dM/dH region appears just below the transition; this is consistent with an intermediate state but does not distinguish it from the mixed state of a weakly pinned low-κ Type-II superconductor.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1 (peak height vs. shielding plateau); C-014; C-004
- **Would settle it:** DPE peak height and field width measured against the demagnetization factor in two orientations (or M(H) isotherms), showing a peak above the full diamagnetic magnitude or the (1−N)Hc–Hc field window.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04 (F-01, F-02)
- Registry changes made in this phase: none
