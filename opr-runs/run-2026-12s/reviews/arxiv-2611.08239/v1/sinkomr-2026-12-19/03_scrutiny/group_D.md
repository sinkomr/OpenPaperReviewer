# Group D: Specific heat in field (Fig. 2)

### D-01: Zero-field step at 2.1 K

**Check.** Fig. 2a and 2b, H = 0 curves: C falls to the normal-state value at about 2.11 K (Xtal1) and 2.10 K (Xtal2), reading uncertainty ±0.01 K. The ac χ midpoint is 2.085 K and [3] reports 2.13–2.14 K, so the paper's "Tc ≈ 2.1 K consistent with previous reports [3, 4]" holds. The step is only two or three points wide on its high-T side.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both zero-field curves in Fig. 2 drop to the normal state near 2.1 K, consistent with [3].

### D-02: ΔC/γTc ≈ 1.2

**Claim (verbatim).** "At H = 0, the transition is a standard second-order jump with ∆C/γTc ≈ 1.2." (Fig. 2 caption, p. 3)

**Internal evidence.** Neither γ nor ΔC is given. Reading Fig. 2 (±0.2 mJ/mol K): the H = 0 jump is about 4.5 (4.7 to 9.2) for Xtal1 and about 7.1 (4.2 to 11.3) for Xtal2. With γ = 1.90 mJ/mol K² (value for an unannealed sample in [3], C-001, an assumption here) and Tc = 2.1 K, ΔC/γTc = 1.1 for Xtal1 and 1.8 for Xtal2; with γ = 1.47 (annealed, [3]) 1.5 and 2.3. The caption's single value covers Xtal1 only, if at all. Normal-state C at 2.0 K is about 4.4 in both crystals, so the two jumps differ by 1.6 in a way the common normal-state values do not explain.

**Literature.** [3] reports 0.94 and 1.38 for two samples.

**Alternatives.** Mass or normalisation error for the 4 mg crystal; sample inhomogeneity.

**Standard practice.** State γ, the entropy-balance construction and an uncertainty (P-3, P-4).

**Strongest reading.** For Xtal1 the jump is near the weak-coupling value; for Xtal2 it is about 1.5 times larger and is not covered by the caption's value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a and 2b, Sec. II; C-001
- **Would settle it:** The γ and ΔC values for each crystal, with the construction used.
- **Summary:** Xtal1 gives 1.1–1.5 depending on γ, but Xtal2 has a jump 1.6 times larger and no γ is given.

### D-03: Field-induced peak above the zero-field value

**Check.** Fig. 2 (readings ±0.2 mJ/mol K). Xtal1: peak values 10.8 (10 Oe), 11.0 (20 Oe) and 10.6 (30 Oe) against 9.2 at H = 0, a rise of about 15–20% in C (about 1.5 times in the jump above the normal state). Xtal2: 16.6 (10, 20 Oe), 15.9 (25, 35 Oe) against 11.3, about 40–47%. The scatter between neighbouring points is about 0.1–0.2, so the excess is well resolved. The 44 and 55 Oe curves of Xtal2 show no transition above 1.77 K. "Dramatically" is strong for +20% in Xtal1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** In both crystals the in-field peak exceeds the zero-field maximum, by about 20% (Xtal1) and 45% (Xtal2).

### D-04: "Divergent first-order phase transition"

**Claim (verbatim).** "a field-induced crossover to a divergent first-order phase transition in specific heat (C/T)" (Abstract; Sec. III B; Fig. 2 caption)

**Internal evidence.** The peaks are finite (10.6–11.0 and 15.9–16.6 mJ/mol K) and the high-T edge is 2–3 points wide, so no divergence is shown, and the plotted quantity is C(T), not C/T as in the abstract. The shape is asymmetric: a gradual rise over about 0.1 K, then an abrupt fall. For H ∥ c in a thin plate (3 mm × 0.4 mm) the demagnetisation factor is large (about 0.8 for a thin disc; geometry not given), so a first-order transition spreads over a wide temperature range, as does the mean-field mixed-state jump. The paper extracts no latent heat. Order-of-magnitude check (calculation): L = T Vm Hc |dHc/dT|/(4π). With Vm ≈ 16.5 cm³/mol (from lattice parameters recalled, not opened, ±20%), Hc ≈ 31 Oe and |dHc/dT| ≈ 150 Oe/K at 1.9 K (read from Figs. 1 and 3) this gives L ≈ 1 mJ/mol (0.7–1.3). The excess area of the 20 Oe peak in Xtal1 above the zero-field-like baseline is about 0.2–0.4 mJ/mol, read from the points. The paper does not compare them, and a relaxation method may not capture latent heat (recalled, not verified).

**Literature.** For YbSb2, a field-induced change from second to first order is one of several criteria, with κ and M(H) (C-003, abstract). [3] saw the same enhanced peaks in annealed OsB2 and wrote that lower-temperature data "are required to see if this is a first order transition" (C-001).

**Alternatives.** For a Type-II superconductor near 1/√2, the Ginzburg–Landau jump at Hc2 is larger than at H = 0 by R = [2κ²/((2κ²−1)βA)](T/Tc), with βA = 1.16 (recalled textbook result, not opened). The observed ratio of the in-field jump to the H = 0 jump is about 1.5 (Xtal1) and 1.7 (Xtal2), giving κ ≈ 1.06 and 0.98; a ±20% change in the ratio gives 0.9–1.3. The absolute jump for dHc2/dT = 176–200 Oe/K (the slope of [3]) and κ = 1.0–1.08 is 5–9 mJ/mol K, against about 6.6 observed for Xtal1; with the slope of the paper's own transition lines (136–150 Oe/K) it is 3.6–5.1, and Xtal2 (12) is reproduced by neither. The in-field to zero-field ratio therefore matches a second-order jump with κ ≈ 1, the value from [3], but the absolute heights do not decide between that and a first-order transition. This is sensitive to the peak heights, which rest on 3–5 points.

**Standard practice.** Latent heat from the peak area, a relaxation analysis valid for a first-order transition, and C(T) and C(H) on one crystal with the demagnetisation factor stated (P-11, P-27).

**Strongest reading.** In both crystals the transition sharpens and its peak grows above the zero-field jump in 10–35 Oe, with the peak position following Tc(H). Divergence and first-order character are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-001; C-003
- **Would settle it:** The latent heat from C(T) peak areas compared with −(T Vm/4π) Hc dHc/dT, with a relaxation analysis for a first-order transition, or C and Hc down to low T.
- **Summary:** Field-induced peaks are shown, but divergence and latent heat are not, and a second-order jump with κ ≈ 1 gives a similar peak-to-jump ratio.

### D-05: "Confirms the latent heat absorption"

**Claim (verbatim).** "This behaviour at the normal-superconductor transition confirms the latent heat absorption characteristic of a field-induced first-order phase transition." (Sec. III B, p. 2)

**Internal evidence.** No latent heat is extracted or estimated (see D-04). No field-sweep C(H) at a fixed T is used for this purpose, and no entropy balance is shown. The peaks are what a latent heat would produce but not only that.

**Literature.** C-003 (abstract) lists a field-induced change of the transition order among its criteria for Type I.

**Alternatives.** The mean-field jump at Hc2 of a κ ≈ 1 superconductor (D-04); the distribution of fields and demagnetisation in the H ∥ c geometry.

**Standard practice.** As in D-04.

**Strongest reading.** The peaks are compatible with latent heat. They do not confirm it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III B, p. 2; Fig. 2
- **Would settle it:** The latent heat from the peak area against the thermodynamic value from Hc(T).
- **Summary:** No latent heat is extracted, and a second-order jump with κ ≈ 1 gives a similar peak-to-jump ratio.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04 (F-01, F-02), D-05 (F-03)
- Registry changes made in this phase: none
