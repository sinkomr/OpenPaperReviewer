# Group C: Supercurrent diode

### C-01: Supercurrent non-reciprocity at weak drive

**Claim (verbatim).** "At zero magnetic field, non-reciprocal Cooper-pair transport emerges with the same drive signal but at lower powers (eVac ≈ 0.03–0.13 ∆) than required for quasiparticles." (p. 6)

**Internal evidence.** Fig. 3a,b (current bias, B = 0) show switching currents that become unequal as Vac rises from 0.03 to 0.13 Δ/e, with mirrored behaviour for θ = ±π/2. The undriven junction is symmetric (Fig. 1f, Ext. Fig. 5a). The amplitude range is 15–70 times below the QP-diode drive, as stated. At f = 1.405 GHz, α1 = eV1/hf ≈ 0.13 × 189 / 5.81 ≈ 4.2 at the top of this range.

**Literature.** Unity-efficiency supercurrent diodes from a biharmonic drive were predicted for tunnel junctions [C-004] and shown in InAs and Nb/Au/Nb junctions [C-001]; this is the first such data on an SIS junction among the sources opened.

**Alternatives.** Stochastic switching in an underdamped junction (βC ≈ 200) could produce apparent asymmetry in single sweeps; the polarity reversal with θ argues against chance, but no switching distributions are shown (P-43). A remanent field would make the undriven curve asymmetric; Fig. 1f is symmetric.

**Standard practice.** Switching-current statistics over many sweeps are normal for underdamped junctions [C-003 uses 100 sweeps per point]; not shown. Sweep directions are indicated only in Fig. 4c (P-38). These lower confidence, not the verdict, given the size of the effect and its θ dependence.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: "Modulates sinusoidally" with θ

**Claim (verbatim).** "The supercurrent diode efficiency … modulates sinusoidally with phase θ" (p. 6)

**Internal evidence.** Fig. 3c (13 points from −π to π at Vac ≈ 0.12 Δ/e) shows ηS ≈ 0 at θ = 0, ±π, peaks of ±100% only at θ = ±π/2, and values of ≈ +45% and ≈ +32% at the neighbouring points (≈0.4π and ≈0.6π), with ≈ +7% at ≈0.2π. A sinusoid sin θ with amplitude 100% would give ≈95% at 0.4π and ≈59% at 0.2π. The plotted dependence is sharply peaked (closer to triangular or cusp-like), odd in θ and periodic, but not sinusoidal. The caption also says "displaying sinusoidal control".

**Literature.** [C-004] and [C-001] show that η depends on θ through the waveform extrema, which in the adiabatic picture gives a non-sinusoidal dependence once η saturates; a peaked shape is plausible physics, but not what the text says.

**Alternatives.** Saturation of η at 1 near ±π/2 would flatten a sinusoid; the data instead are narrower than a sinusoid.

**Standard practice.** Not applicable.

**Strongest reading.** ηS is odd and 2π-periodic in θ, vanishes at 0 and ±π, and peaks at ±π/2.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** a finer θ scan with repeated sweeps and a stated functional fit.

### C-03: Ideal supercurrent diode, ηS ≈ 1

**Claim (verbatim).** "reaching ηS ≈ 1 at Vac ≈ 0.13 ∆/e (Fig. 3c)." (p. 6)

**Internal evidence.** Fig. 3d (θ = π/2) shows a zero-voltage branch from 0 to ≈ +0.47 µA and, for negative current, a finite-slope branch starting at I = 0 (≈ −12 µV at −0.45 µA); Fig. 3e is its mirror. With I−sw ≈ 0, Eq. 5 gives ηS ≈ 1. Fig. 3c gives ±100% at θ = ±π/2 at Vac ≈ 0.12 Δ/e (the text says 0.13; small inconsistency). Whether the reverse branch is truly resistive from I = 0 is limited by the 20 µV-scale resolution of Fig. 3d,e; the slope there (~27 Ω) is clearly non-zero.

**Literature.** Unity efficiency was predicted for biharmonically driven tunnel junctions [C-004] ("unity efficiency is achievable") and reported for InAs Josephson junctions [C-001] ("a diode efficiency reaching the ideal 100%"). The result is therefore expected, and is consistent with established work.

**Alternatives.** (1) Premature switching by noise in one direction only: would not reverse with θ. (2) A dc offset current from the source: would shift both switching currents equally and would not produce a resistive branch from I = 0. Neither explains the data.

**Standard practice.** Switching statistics and the voltage resolution near I = 0 (P-20, P-43) would strengthen the "≈1" value; not shown. Optional for the verdict.

**Strongest reading.** As written, for one device and one phase setting.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-04: Phase reverses supercurrent polarity

**Check.** Fig. 3a vs 3b, 3d vs 3e and the sign change of ηS in Fig. 3c show the reversal from θ = π/2 to −π/2; ηS ≈ 0 at θ = 0, ±π, as the symmetry argument of [C-004] requires (P-40).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-05: Opposite polarity of supercurrent and QP diodes

**Check.** At θ = π/2, the QP diode conducts for V < 0 (Fig. 2a, Supp. Fig. 9) while the supercurrent diode is superconducting for I > 0 (Fig. 3a,d); at θ = −π/2 both flip. Both are measured on Device 1 with the same lines and generators, so a phase offset between the two experiments is unlikely, although the QP data in Fig. 2 are at B = 17 mT and the supercurrent data at B = 0; Supp. Fig. 9 at B = 0 confirms the QP polarity there. The semiclassical picture also predicts opposite polarity: the larger waveform excursion helps QP current reach the gap edge in one direction and drives the supercurrent to switch earlier in that same direction.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-06: Intermediate dissipative branch R ≈ 0.15 RN

**Check.** Fig. 3d,e show a finite-slope branch in the suppressed direction before switching to the subgap state; recomputed slope ≈ 12 µV / 0.45 µA ≈ 27 Ω ≈ 0.17 RN, consistent with ≈ 0.15 RN given plot-reading accuracy.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-07: Branch originates from photon-assisted phase-slip dynamics, validated by RSJ

**Claim (verbatim).** "This feature originates from photon-assisted phase-slip dynamics, as validated by RSJ circuit simulations (Fig. 3f, Extended Data Fig. 6, and Supplementary Information Section 7)." (p. 7)

**Internal evidence.** Fig. 3f and Supp. Fig. 14 show that an RSJ model with a series source resistance and a slow biharmonic drive produces a finite-slope branch in one direction only, qualitatively like Fig. 3d. Limitations: (i) the model is overdamped (no capacitance), while the junction has βC ≈ 200 (A-04); (ii) parameters differ between captions (Fig. 3f: "V1 = 2V2 = RS Ic/3 … RS = 0.05"; Supp. Fig. 14: "V1 = 2V2 = Ic/3 … Rs = 2"), and Fig. 3f's axes (current to ±10 in units of IcRN/RS) do not map onto the measured 0.45 µA and 12 µV; (iii) the drive frequency in the model is ω = 0.001 (adiabatic), so the mechanism in the model is quasi-static modulation of the bias, not a photon-assisted process; (iv) Ext. Fig. 6 shows single-tone data and does not address the branch.

**Literature.** [C-004] explains the biharmonic diode in the slow-drive limit as "an adiabatic modulation of the bias current", consistent with the model here being classical.

**Alternatives.** Phase diffusion in an underdamped junction with a low-impedance environment also produces finite-slope low-voltage branches; not discussed.

**Standard practice.** A model validation would use the measured junction and circuit parameters and compare slope and extent quantitatively (P-28, P-30).

**Strongest reading.** A classical RSJ model with a source resistance and slow biharmonic drive qualitatively reproduces a one-sided intermediate-resistance branch; the "photon-assisted" attribution and quantitative validation are not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f caption; Supp. Fig. 14 caption; SI Sec. 7; C-004
- **Would settle it:** an RCSJ simulation with the measured Ic, RN, C and circuit impedance at the actual drive frequency, compared quantitatively with Fig. 3d,e.

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03 (D-03, F-02, F-03), C-05 (E-04)
- Registry changes made in this phase: none
