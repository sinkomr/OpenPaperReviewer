# Group A: Samples, setup and measurement

### A-01: Pb tip with 1.4 meV gap forms a vacuum Josephson junction

**Check.** Fig. 1(c) shows a hard gap with edges near ±1.4 mV in the Pb-tip spectra, consistent with the bulk Pb gap; the tip preparation (indentation into Pb films) is standard. The tip spectra on Pb films that the text says verified the tip are not shown, and no gap fit is given (P-15, P-18), which is a note only: the Pb-tip gap edge is visible in the data shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Pb substitution suppresses the supermodulation

**Check.** The cited ARPES/TEM study [42] states in its abstract that the superstructure "can be effectively suppressed by Pb substitution and it nearly disappears with a Pb substitution of x=0.8" [C-005], the composition used here. Fig. 1(b) (~10 nm field) shows no one-dimensional supermodulation stripe, consistent with this.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: g0(r) recorded as the local Josephson response

**Claim (verbatim).** "the junction was stabilized at the specified set point before disabling the feedback, and the zero-bias differential conductance, g0(r), was recorded as the local Josephson response." (p2 L)

**Internal evidence.** The procedure is stated: setpoint 30 mV/85 nA, feedback open, zero-bias dI/dV recorded. What is recorded is the total zero-bias conductance. Fig. 1(c) inset shows that at the highest junction conductance the conductance at ±0.3 mV is still ~15–20 nS against a ~38 nS peak, so a sizeable part of g0 is background. Fig. 2(b–d) shows values of ~2 nS at Cu sites and on the diagonals, which the paper itself attributes to quasiparticle background (C-05). The paper does not subtract it or estimate it. The modulation amplitude for the maps is not stated (P-18).

**Literature.** [31] and Randeria et al. both treat the zero-bias conductance as ∝ Ic² only after establishing the pair-tunnelling origin and with the quasiparticle background acknowledged [C-002, C-006]. JSTM imaging of Bi2212 with a nano-flake tip ([34], [C-008]) discusses normalizing the Josephson signal by the normal-state junction resistance (the IJRN product) so that tunnelling matrix-element variations cancel; the present paper maps raw g0 at constant setpoint.

**Alternatives.** (i) Part of the map contrast could come from the quasiparticle background. Fig. 3(a,b) argues against this: wide-bias spectra in Fig. 3(e) look uniform along path A, and Cu-site spectra lack the zero-bias bump. (ii) Setpoint normalization: at constant current set at 30 mV, the tip height adjusts to the local integrated LDOS, so g0 is effectively normalized by a quasiparticle conductance. That is the right normalization in principle (it is close to the IJRN logic) but it is not shown to be neutral for sub-unit-cell contrast, and no second setpoint is shown (P-17).

**Standard practice.** Careful JSTM imaging states the modulation, separates or bounds the background, and shows that the map does not change with setpoint (P-17, P-27, P-28). None of this is shown. Reading g0(r) as a Josephson map is still reasonable as a first approximation where the background is uniform.

**Strongest reading.** g0(r) is the zero-bias conductance at a fixed 30 mV/85 nA setpoint; its spatially varying part is plausibly dominated by pair tunnelling, but the paper does not separate pair and quasiparticle contributions or test setpoint dependence.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p2 L, Fig. 1(c) inset, Fig. 2(d) caption; C-002; C-006; C-008
- **Would settle it:** the same g0(r) map recorded at a second setpoint (different bias or current), and the map of the background conductance at ±0.3–0.5 mV in the same field of view.

### A-04: coherence peaks at about ±20 meV

**Check.** Fig. 3(e) shows sharp, spatially uniform coherence peaks near ±20 mV along path A. With a Pb tip the peaks sit at Δs + ΔPb, so the sample gap is about 18.6 meV; the paper does not subtract the tip gap in the text, but its model uses Δ0 = 19 meV, consistent with that. No uncertainty or extraction method is given (P-19), which matters little here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: superconducting region, not pseudogap-dominated

**Check.** Sharp coherence peaks at ~±19 meV sample gap in Fig. 3(e) are the standard STS signature of well-developed superconductivity in near-optimal or overdoped Bi2212. The sample doping and Tc are not given (Q-11), so the claim rests on the spectra alone, which suffice for the region shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (for C-10)
- Registry changes made in this phase: none
