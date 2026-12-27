# Group C: Nutation and electric field gradient

### C-01: 50 K weakest response

**Claim (verbatim).** "The 50 K data show the weakest quadrupolar response, consistent with the onset of the BLPS phase at T ∗ ∼ 50 K." (Results, p.4; Fig. 3)

**Internal evidence.** Fig. 3 has four temperatures: 5, 35, 50, 75 K. The only one above T* (75 K) used a different sequence, a free-induction decay (p.8). The 50 K curve already peaks at smaller drive (about 4.0) than the 75 K one (about 4.5).

**Alternatives.** A sequence difference, or smooth temperature dependence of the probe, explains the 50-75 K difference as well as an onset does.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Methods p.8
- **Would settle it:** Echo nutation at several temperatures above and below T*.
- **Summary:** There is no like-for-like paramagnetic measurement, so no onset can be located.

### C-02: Nutation maximum moves down on cooling

**Claim (verbatim).** "the nutation maximum shifts systematically to lower H1tp upon cooling below T ∗, with the strongest shift at 5 K." (Results, p.4; Fig. 3)

**Check.** Data maxima read about 4.5 (75 K), 4.0 (50 K), 2.4 (35 K), 1.5 (5 K) in the arbitrary units plotted, a factor of about 3 from 75 to 5 K. This supports the observation on the nominal axis only; calibration is judged under C-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** The plotted data maxima move monotonically to smaller nominal drive.

### C-03: Magnetic fields cannot shift nutation

**Claim (verbatim).** "static magnetic or hyperfine fields cannot produce this nutation shift. They modify the Larmor frequency and can cause spectral shifts, broadening, or dephasing, but do not change the RF nutation conditions" (Results, p.4)

**Internal evidence.** The paper's line broadens from 6 to 20 kHz over the same temperatures.

**Literature.** A spin detuned by delta nutates at Omega = sqrt((gamma B1)^2 + delta^2) [C-011; an ESR experiment, same Bloch dynamics]. Static fields set delta. So they change the nutation frequency and amplitude of an inhomogeneous line whenever delta is comparable to gamma B1.

**Alternatives it leaves open.** Also, in a magnetically polarized or ordered solid the RF field can be enhanced at the nucleus through the response of the electronic moments (established NMR effect, not checked against a source here).

**Size.** A threefold shift from offset alone needs delta of about 2.8 gamma B1. With delta near 20 kHz that needs gamma B1/2pi near 7 kHz. The paper gives neither tp nor H1, so whether this is so cannot be decided.

**Strongest reading.** Fields much smaller than the RF field do not change nutation.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b; C-011
- **Would settle it:** Report gamma B1/2pi; repeat nutation at two RF amplitudes and across the line.
- **Summary:** A resonance offset raises the effective nutation frequency, so static fields can change nutation.

### C-04: Nutation confirms finite EFG

**Claim (verbatim).** "The observed shift therefore confirms the development of a finite EFG at the 43Ca site." (Results, p.4; Fig. 3)

**Internal evidence.** Fig. 3 shows the maximum moving to smaller nominal drive on cooling (C-02). The axis is 'H1tp (a.u.)'. No tp, H1, RF power calibration, reference nucleus or probe tuning record is given. The 75 K reference uses another sequence. The sine fits have free offsets, so they do not vanish at zero drive as an echo must, and the 5 K curve has no data beyond 2.1. No nu_Q is extracted.

**Literature.** For I = 7/2 a fully selective central transition nutates (I + 1/2) = 4 times faster (C-06). Freude and Haase [C-009] and Fukushima and Roeder [C-010] were not opened.

**Alternatives, none excluded** (no single one is shown to give the whole factor of about 3). (1) RF-circuit: at fixed input, H1 grows as sqrt(Q), and a cold copper coil has higher Q. Assuming a skin-effect-limited coil with RRR about 100, H1 could rise by up to roughly 2 between 75 and 5 K (speculative; a damped probe would give less). (2) Resonance offset and line broadening (C-03). (3) Hyperfine enhancement of H1. (4) Temperature-dependent T2 weighting which part of the line is echoed.

**Consistency.** Selective excitation needs nu_Q well above gamma B1/2pi. If the satellites lie inside the measured spectrum, the line width limits nu_Q to about 26 kHz (B-08), which requires weak, long pulses. If nu_Q is far larger, all satellites must be unobserved. The paper reports neither pulses nor nu_Q, so which holds is unknown.

**Standard practice.** Calibrate H1 at each temperature on a cubic reference, give nu_Q from a nutation simulation, and check it against the spectrum (P-8, P-9).

**Strongest reading.** The nominal drive needed for maximum echo falls on cooling. A quadrupolar origin is one possible cause.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Fig. 2b; Methods p.8
- **Would settle it:** 43Ca or reference-nucleus nutation with a calibrated H1 at every temperature, plus tp and a simulated nu_Q consistent with the spectra.
- **Summary:** The shift is uncalibrated and has untested non-quadrupolar causes, and no EFG value is derived.

### C-05: I = 5/2 calculations consistent

**Claim (verbatim).** "Calculations for I = 5/2 [47], for example, show that the central-transition nutation period decreases with increasing quadrupolar coupling. This behavior is consistent with the systematic shift" (Methods, p.8)

**Literature.** The chapter [C-009] was confirmed as a record only. The stated trend is the textbook direction (recollection), but it is for I = 5/2 and is qualitative; it does not show that the measured shift has this cause.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-009
- **Would settle it:** Open the source, or simulate I = 7/2 powder nutation.
- **Summary:** The cited chapter was not accessible.

### C-06: Factor of four for selective excitation

**Check.** The central-transition matrix element of Ix is (I + 1/2)/2, four times that of spin 1/2 for I = 7/2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 3
- **Summary:** Standard result and arithmetic is correct.

## Group C summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
