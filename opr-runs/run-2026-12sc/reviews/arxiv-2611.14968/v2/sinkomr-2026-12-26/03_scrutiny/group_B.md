# Group B: Quasiparticle transport and junction quality

### B-01: SIS-like quasiparticle characteristic

**Claim (verbatim).** "We observe the characteristic strongly nonlinear behavior desired in a SIS junction, with suppressed current in the subgap regime followed by a pronounced increase in quasiparticle current near the sum-gap voltage." (p.3; Fig. 2(c))

**Internal evidence.** Fig. 2(c) shows a clear step near ±3.7 mV and low current below about 1 mV. Figs. 4(a), 5 and 6(a) show the same step in several measurements. Subgap current at 2 mV is about 0.2 µA against about 1.4 µA just above the step (leaky, not ideal).

**Literature.** Comparable NbN/AlN/NbN junctions have far lower subgap leakage [C-005, C-003].

**Alternatives.** A constriction would not give a sharp step at 2Δ.

**Standard practice.** Met for the existence of the feature.

**Strongest reading.** The junctions show a quasiparticle gap step with appreciable subgap current.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2(c), 4(a), 5
- **Summary:** A gap step and suppressed low-bias current are plainly seen, though leakage is large.

### B-02: Gap voltage about 3.7 mV, independent of size

**Claim (verbatim).** "we find the gap voltage to remain nearly independent of junction size, with an average value of Vg = 3.71 ± 0.06 mV, indicating good reproducibility." (p.6; Table S1; abstract)

**Internal evidence.** Table S1 positive-branch values average 3.716 mV; five junctions. dI/dV peaks in Fig. 5(b) sit at ±3.7 mV.

**Literature.** NbN/AlN/NbN junctions on MgO reach about 5.6 mV [C-005, C-003], so 3.7 mV is low for NbN.

**Alternatives.** None for the value.

**Standard practice.** Five junctions on one chip.

**Strongest reading.** Vg ≈ 3.7 mV for five junctions of one chip.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1, Fig. 5(b)
- **Summary:** Table and spectra agree.

### B-03: Coupling ratio

**Claim (verbatim).** "Using the measured Tc = 10.82 K (see Fig. S3 (a)) gives 2∆/kB Tc ≈ 3.96, consistent with the enhanced coupling previously observed in NbN [40]." (p.3)

**Internal evidence.** Recomputed: 3.70 meV / (0.08617 meV/K × 10.82 K) = 3.97. With the bottom electrode's 10.48 K it is 4.10. The Fig. 5(b) inset implies the junction gap closes near 8 K (D-10), which this ratio does not take into account.

**Literature.** Ref. [40] reports 2Δ/kBTc = 4.25 for sputtered NbN [C-007]; 3.96 is above the BCS 3.53 but below that.

**Alternatives.** A gap reduced at the interface would lower Δ and Tc together.

**Standard practice.** Met for the arithmetic.

**Strongest reading.** The ratio computed from the film Tc is above the weak-coupling value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.3, Fig. S3(a); C-007
- **Summary:** Arithmetic is right and the direction agrees with [40].

### B-04: Subgap resistance of the 3 µm junction

**Claim (verbatim).** "The smallest junction is far superior: the 3 µm diameter junction shows Rsg /RN ≈ 245, indicating reduced subgap leakage." (p.6; Table S1)

**Internal evidence.** Table S1 gives Rsg = 634 kΩ for 3 µm against 0.45–3.1 kΩ for the others; no bias is stated. Below about 1 mV the 3 µm curve is nearly flat while the other four have a finite slope (Fig. 4(a)), and Fig. 2(d) shows ≲0.003 µA at ±0.5 mV (V/I ≳ 170 kΩ), so a value of this order is possible at low bias. p.3 says the subgap current is small at low voltages and substantial nearer the sum gap: at +2 mV Fig. 2(c) carries about 0.2 µA (±0.05), V/I ≈ 10 kΩ, about 4×RN.

**Literature.** Rsg is often quoted at a stated bias such as 3 mV [C-003, C-004].

**Alternatives.** A different evaluation bias for one junction would enlarge the contrast.

**Standard practice.** A single stated subgap bias for all junctions (P-14).

**Strongest reading.** At low bias the 3 µm junction leaks much less than the larger ones; the ratio depends strongly on bias, and 245 cannot be compared with values quoted at 2–3 mV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(c,d), 4(a), Table S1, p.3
- **Would settle it:** State the bias and recompute Rsg at it for all five junctions.
- **Summary:** Low-bias leakage is much smaller for 3 µm, but the bias behind 245 is unstated and at 2 mV the ratio is about 4.

### B-05: Subgap feature from multiple Andreev reflections

**Claim (verbatim).** "We find that this subgap feature is not because of unequal superconducting gap of the JJ electrodes, but likely due to multiple Andreev reflections with non-uniform tunnel transparency" (p.6–7; SI S3)

**Internal evidence.** Features near 1.85 mV (and, per SI, 1.23 mV) sit at Δ/e and about 2Δ/3e. The difference-gap argument is sound: it needs Δ1/Δ2 = 3 while the electrode Tc differ by 3 %. But SI S3 states Jn/Jn−1 ∝ T (so < 1) and then reports J2/J1 = 5.33 and J3/J2 = 3.3; as defined, these are impossible for T < 1. How the steps J1–J3 were extracted is not described.

**Literature.** Excess subgap current and subharmonic structure from high-transparency defects are established [C-008].

**Alternatives.** Proximity-reduced gap layers at the interfaces or parallel metallic shorts could also give structure near Δ/e; not tested.

**Standard practice.** The extraction of the step heights and its area or temperature dependence would be expected (P-8).

**Strongest reading.** Subgap structure consistent in position with MAR is present.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI S3; C-008
- **Would settle it:** Define J1–J3, show the steps and redo the ratios.
- **Summary:** Peak positions fit MAR; the quantitative ratios contradict the SI's own scaling law.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
