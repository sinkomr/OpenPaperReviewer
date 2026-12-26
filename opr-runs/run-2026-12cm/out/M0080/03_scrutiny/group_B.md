# Phase 3: Group B

### B-01: dissipation and heating suppressed

**Check.** γ/|χ| = κ/|Δc| = 1.3/160 = 0.0081, as stated. The paper's short-time expansion (M13) then gives a small unpaired term. The standard 1/Δc² suppression of cavity-loss processes is consistent with this; refs. [32], [33] were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The paper's parameters give a dissipative rate under 1 % of the coherent one.

### B-02: self-organization suppressed

**Claim (verbatim).** "self-organization [34] are suppressed by the large cavity detuning" (p.2)

**Internal evidence.** No number is offered. From the paper's own values: |χ| = N_BEC η²/|Δc| = 2.0×10⁴ × (2π×35.6 kHz)² / (2π×160 MHz) = 2π×158 kHz (the paper states |χ|/|Δc| ≃ 1.0×10⁻³), and ω = 2ω_R = 2π×7.5 kHz. The two-mode Hamiltonian M14 is dynamically unstable when λ² = −ω(ω+2χ) > 0, that is |χ| > ω/2 = 2π×3.8 kHz. The experiment is above this by a factor of about 40, and the exponential growth of Fig. 4a is that instability.

**Literature.** [C-003] identifies self-organization of a transversely pumped condensate as a transition driven by cavity-mediated long-range interactions, with a threshold in pump strength. That work uses a standing-wave pump; here the pump is a running wave, and the threshold quoted above is the one implied by the paper's own Hamiltonian.

**Alternatives.** A reading in which only the saturated, ordered steady state is meant: within 8 µs the gas does not reach it, because at most a few thousand of 2×10⁴ atoms are transferred. That is a statement about pulse length, not about detuning.

**Standard practice.** P-11: compare the coupling with the instability threshold.

**Strongest reading.** Large detuning lowers |χ| and the short pulse stops the instability before macroscopic order forms. Detuning does not put the system below the instability threshold.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2; Sec. I D, Eqs. M13–M15; C-003
- **Would settle it:** State the threshold and the ratio |χ|/(ω/2), and say that order is avoided by the short pulse.
- **Summary:** By the paper's own numbers the coupling is about 40 times above the instability threshold; only the short pulse limits the ordering.

### B-03: order of magnitude

**Claim (verbatim).** "the large cavity detuning, which exceeds that of our previous experiment [35] by an order of magnitude" (p.2)

**Internal evidence.** Δc = 2π×160 MHz.

**Literature.** Table S1 of the arXiv version of [35] lists two-photon detunings of −18.7 to −25.7 MHz [C-001], a ratio of 6 to 9.

**Alternatives.** The comparison may use a different detuning definition; the source's Fig. 4 scans other values.

**Standard practice.** P-6.

**Strongest reading.** The source defines its two-photon detunings as δ± = δc ± ωz; comparing the drive–cavity detuning δc instead gives about 5–8. The detuning is about 5–9 times that of the tabulated runs of [35], which the phrase 'an order of magnitude' covers in ordinary usage.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.2; C-001
- **Summary:** About 5 to 9 times the tabulated detunings of [35], an order of magnitude in the loose sense.

### B-04: unexplored coherent regime

**Claim (verbatim).** "this places us in an unexplored coherent regime" (p.2)

**Internal evidence.** Large Δc and short pulses are documented.

**Literature.** [C-001] already reports pair production in the same geometry (transverse running-wave drive, cavity standing wave, momentum ±ℏk along the drive) in a dispersive, vacuum-seeded regime, with spin labels, at tens of µs. [C-004] reports cavity-mediated squeezing between momentum states in a different system.

**Alternatives.** None.

**Standard practice.** A novelty claim should say what parameter range is new.

**Strongest reading.** Larger detuning, shorter pulses and direct number-difference squeezing without spin change are new relative to [35] as read; the pair mechanism itself is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2; C-001; C-004
- **Would settle it:** A short comparison with [35] stating the parameter ratios and what is measured for the first time.
- **Summary:** The mechanism was realised before; the new element is the parameter range and the squeezing measurement.

### B-05: phase-imprinting regime

**Claim (verbatim).** "the quantum grating acts predominantly through operator-valued phase imprinting before appreciable atomic motion occurs" (p.2)

**Internal evidence.** Atoms do move little: at √2 ħk/m ≈ 8 mm/s they travel about 70 nm in 8 µs, and ωt ≈ 0.38. But phase imprinting (no kinetic term, ω → 0) applied to the paper's own solution gives λ → 0 and N = 2χ²t²: quadratic growth, about 130 atoms at 8 µs for |η| = 2π×35.6 kHz and 170 for 38.3 kHz. The full solution with ω gives about 680 and 1,150, and the data show 1,060 (Fig. 4a) to 1,406 (Table M1). The unseeded growth is exponential with rate 2λ ≈ 0.6 µs⁻¹ and λt ≈ 2.4–2.6 at 8 µs, which exists only because ω ≠ 0.

**Literature.** [C-005] treats the Raman–Nath regime as that in which atomic motion during the pulse is neglected, and shows that it depends on pulse strength as well as duration.

**Alternatives.** 'Phase imprinting' could be meant only for the early part of the pulse (λt ≪ 1, t ≲ 2 µs); the squeezing data are taken near 8 µs, outside it. For strong seeds, with pulses of 1–2 µs, the description is close to right.

**Standard practice.** P-11: the relevant small parameter for a collectively amplified process is λt, not ωt.

**Strongest reading.** Single-atom displacement during the pulse is small. The unseeded process that carries the squeezing results depends strongly on the recoil phase accumulated during the pulse.

**Weight.** The paper's analysis does not use the phase-imprinting picture: its solutions keep ω (Sec. I D–E, Eqs. M14, M17), the theory curves of Fig. 4 come from them, and p.4 describes the unseeded growth as exponential parametric amplification. Correcting the sentence leaves every conclusion standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. I D–E, Eqs. M13, M14, M17; Fig. 4a; Table M1; C-005
- **Would settle it:** Plot the ω = 0 prediction next to the data in Fig. 4a.
- **Summary:** Phase imprinting alone predicts quadratic growth and 6–11 times fewer atoms at 8 µs than measured.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Contradicted
- Claims that other groups depend on: none
- Registry changes made in this phase: none
