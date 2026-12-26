# Group A

### A-01: Dual-gate tuning

**Check.** Fig. 1 shows two gates with clearly different actions on the phase map. The Supplemental Material (p. 8) states that the semiconductor under the frame gate stays sensitive to V_TG through fringing fields, the text says both gates weaken the Josephson coupling, and the phase boundaries in Fig. 1(c) are curved. The two knobs are distinct but not independent. Registry note: marked not headline, because no conclusion depends on strict independence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(b,c); p. 2; p. 8
- **Would settle it:** Lever arms of each gate on each region, for example from gate-capacitance simulation.
- **Summary:** Two distinct gate actions are shown; independence is limited by cross-coupling the paper itself mentions.

### A-02: Two-terminal validation

**Claim (verbatim).** "We have validated this approach against four-terminal measurements on the same device platform, showing consistent resistivities after correcting for residual contact and line resistances" (SM Sample preparation, p. 7)

**Internal evidence.** Eq. (S1) subtracts a residual resistance fixed in the superconducting state; the device 2 value is 911 Ω. No comparison is shown in this paper. Array size from the stated lattice is 498×0.65 µm by 68×0.65 µm = 324 µm by 44 µm (7.3 squares), against 350/50 = 7.0 squares used, a difference of about 5% if the Hall bar is the array.

**Literature.** The cited work [C-001] shows the two-terminal/four-terminal comparison at V_FG = 0 and V_TG = 0 only, on another array (255×31 islands).

**Alternatives.** Contact resistance that changes with gate voltage would shift ρ_C; near ρ ≈ ρ_Q the array resistance is about 45 kΩ, so only kΩ-scale changes would matter.

**Standard practice.** P-3: a comparison in the depleted regime is not shown.

**Strongest reading.** Two-terminal and four-terminal values agree at zero gate voltage on the platform.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (S1); C-001
- **Would settle it:** A two-terminal versus four-terminal comparison at gate settings near the crossings.
- **Summary:** Validation is at one gate setting, not where the data are taken.

### A-03: Excitation for SIT data

**Claim (verbatim).** "For SIT measurements, we therefore select VAC = 100 mV, below which the traces show no appreciable changes, even at resistivities considerably exceeding ρQ" (SM Setup optimization, p. 8)

**Internal evidence.** Fig. S1(c), values taken from the vector paths of the figure. At the eight plotted points from V_FG = −0.928 to −0.907 V (ρ about 4 to 370), the 100 mV trace lies 8 to 28% below the 50 mV trace at every point. Higher excitations lower it further. The test is at V_TG = 0 only (P-4).

**Literature.** No outside source is needed.

**Alternatives.** A weak heating shift that already acts at 100 mV, or slow drift between sweeps.

**Standard practice.** P-4.

**Strongest reading.** On a logarithmic scale the two lowest excitations are close; on the insulating side they differ systematically by up to about 30%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S1(c); p. 8
- **Would settle it:** An excitation below 50 mV, or repeated sweeps, on the insulating side.
- **Summary:** The 100 mV trace lies 8 to 28% below the 50 mV trace on the insulating side.

### A-04: Excitation for SMT data

**Claim (verbatim).** "For SMT measurements, where the resistivity remains substantially lower, the traces are largely unaffected by higher excitations, allowing us to increase VAC to 500 mV" (SM Setup optimization, p. 8)

**Internal evidence.** The only excitation test is Fig. S1(c), a frame-gate sweep at V_TG = 0. Values taken from the vector paths of the figure, at plotted points: at V_FG = −0.901 V, ρ = 1.35, 1.20 and 1.45 at 50, 100 and 500 mV; at −0.898 V, 0.67, 0.59 and 0.90; at −0.895 V, 0.51, 0.40 and 0.52; at −0.892 V, 0.32, 0.28 and 0.32. So 500 mV lies 14 to 52% above 100 mV but 0 to 35% above 50 mV, and the two lowest excitations differ by up to about 20% here. The clearest departure is at one point (−0.898 V). No SMT excitation test is shown.

**Literature.** No outside source is needed.

**Alternatives.** Joule heating at 500 mV (nominal current about 0.5 nA) would flatten the low-temperature isotherms and lower the fitted slopes, biasing α downward and shifting ρ_C. Nothing shown excludes this on an SMT trajectory. That metallic isotherms depend weakly on T does not by itself show insensitivity, because the superconducting side of the same crossing depends strongly on T.

**Standard practice.** P-4, P-5: a control at the excitation and in the regime used is needed.

**Strongest reading.** At V_TG = 0 the frame-gate traces at 500 mV agree with 50 mV within about 7% at three of the four points at ρ ≈ 0.3 to 1.3 and differ by 35% at the fourth; the test does not cover an SMT trajectory.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S1(c); p. 8
- **Would settle it:** Repeat one SMT trajectory (for example V_FG = −0.6 V) at 100 and 500 mV and overlay ρ(V_TG) at the lowest temperatures; refit α and ρ_C.
- **Summary:** No SMT test is shown, and the SIT test has a shift of up to about 50% between 100 and 500 mV.

## Group A summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-03
- Registry changes made in this phase: A-01 marked not headline
