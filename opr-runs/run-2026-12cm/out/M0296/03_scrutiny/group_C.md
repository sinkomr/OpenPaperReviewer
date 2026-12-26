# Phase 3: Group C, RF response and antenna gain

### C-01: Representative S11 depth

**Check.** The NEB dip in Fig. 5a reaches −19 ± 0.5 dB on the labelled axis, at about 2.587 GHz (text: 2.605 GHz). The |Z11| peak in Fig. 5c is about 70 Ω (text: about 58 Ω). The text appears to describe other data than those plotted (P-15, P-17).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a, c
- **Summary:** Fig. 5a shows a minimum near −19 dB.

### C-02: Representative transmission advantage

**Check.** Peaks read from Fig. 5: NEB −38.0 ± 0.7 dB, EB −35 ± 0.7 dB, a difference of 3 ± 1 dB. This matches the ensemble in Fig. 6b (at most 3.6 dB at 60 µm), not 7 dB.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a, b; Fig. 6b
- **Summary:** The plotted peaks differ by about 3 dB.

### C-03: Operation near FMR

**Claim (verbatim).** "the EB device operates in an intrinsically more favorable transduction regime than the NEB device" (§2.4, p. 10; also abstract "next to the 2.57 GHz acoustic resonance")

**Internal evidence.** §2.4 calls 1.85 and 2.7 GHz the FMR frequencies "of the NEB and EB devices", but §2.1 and §3 say they were measured on unpatterned stacks and device FMR is still to be done. The paper's stress anisotropy (H_σ ≈ 380 and 530 Oe) dwarfs the 29–61 Oe that set those frequencies.
Estimate (hypothesis; assumes uniform uniaxial stress equal to the bilayer average and magnetization along the anchor): f ≈ γ·sqrt((H_σ − H_u)(H_σ − H_u + 4πMs)). NEB: 2.81 × sqrt(354 × 15180) ≈ 6.5 GHz; EB: 2.73 × sqrt(500 × 16500) ≈ 7.9 GHz. It scales roughly as sqrt(H_σ − H_u): a net anisotropy field ten times smaller gives about 2 and 2.5 GHz. The net anisotropic stress is not given.

**Literature.** Not needed.

**Alternatives.** Either film may be nearer to or farther from 2.57 GHz after release.

**Standard practice.** FMR of released devices (P-27).

**Strongest reading.** The unpatterned EB film has its zero-field FMR near the acoustic frequency.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.1, §3, S4
- **Would settle it:** Micro-focused or device-level FMR on released resonators.
- **Summary:** The FMR values are for unstressed films; released films carry hundreds of Oe of stress anisotropy.

### C-04: Reliability of MBVD parameters

**Claim (verbatim).** "the MBVD fitting exhibits excellent agreement with the measured impedance spectra, confirming the reliability of the fitted MBVD parameters" (§2.4, p. 11)

**Internal evidence.** Fit curves follow |Z11|. But the median C0 is 26.9–35.0 pF for EB against 1.3–5.1 pF for NEB, with the same 500 nm AlN and 200 µm disc. A parallel plate gives C = ε0·εr·A/t = 8.85e-12 × 9–10.5 × π(1e-4 m)²/5e-7 m ≈ 5.0–5.8 pF (εr assumed). C0 also rises fourfold with anchor width for NEB, although an anchor adds little area. Only |Z| was fitted; phase comparisons are stated but not shown.

**Literature.** Not needed.

**Alternatives.** A parasitic specific to the EB devices that the circuit lacks, absorbed into C0 and Rs. §2.7 reports that impedances rebuilt from the fitted elements reproduce the minimum |S11| within about 1 dB; this does not test C0, since a circuit with C0 = 5.3 pF and series inductance gives the same minimum (both −8.9 dB in my reconstruction).

**Standard practice.** De-embedding (open/short), complex fit, C0 checked against geometry (P-23, P-10).

**Strongest reading.** The circuit reproduces |Z| near the peak; peak frequency and width are reliable.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Tables S1, S2; §4.1
- **Would settle it:** Complex-impedance fits with de-embedded pads and a released-device capacitance measurement far from resonance.
- **Summary:** A good magnitude fit does not fix C0; the EB values are 5–7 times the geometric capacitance.

### C-05: Downshift of resonance

**Check.** 626 vs 610 nm, with heavier MnIr in the EB stack; the shift is 2.605 → 2.575 GHz (1.2 %). Sign and size are plausible; no acoustic model is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** A thicker and different stack is an ordinary cause of a ~1% shift.

### C-06: Gain increase of EB antennas

**Claim (verbatim).** "the radiation gain increases by 2–4 dB" (Abstract; §2.5, p. 13; Fig. 6e)

**Internal evidence.** Fig. 6e: differences 2.1, 3.3, 2.5, 3.1, 4.0 dB (±0.3); means −17.6 and −20.6 dBi. One stack per wafer type as far as stated. No control device, pad or feed measurement. Separation 24.1 cm is 2.1 wavelengths; the horn's aperture is not given.
Chu check (calculation): with k = 54.5 m⁻¹ and a = 100 µm, ka = 5.45e-3, Q_Chu = 1/(ka)³ + 1/(ka) = 6.2e6. Efficiency ≤ Q/Q_Chu = 944/6.2e6 = 1.5e-4, gain ≤ 1.5 × that = −36 dBi. −17.6 dBi needs a radiating radius of at least about 0.4 mm, so the disc alone cannot be the radiator; pads, ground loop or probe must take part.

**Literature.** Ref. 11 [C-001] reported a non-magnetic control FBAR with almost no transmission peak and computed the Chu bound for the whole structure. This paper does not repeat either.

**Alternatives.** Electric radiation from feed currents, which differ between stacks (Rs 14–33 vs 21–46 Ω; EB stack contains more metal); near-field coupling.

**Standard practice.** Non-magnetic control, rotation of horn polarization, far-field check (P-24–P-26).

**Strongest reading.** In this set-up EB devices give 2–4 dB more transmission to the horn than NEB devices.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6e, §4.5; C-001
- **Would settle it:** A non-magnetic resonator with the same metal sheet resistance, and field-dependent S21.
- **Summary:** The received signal is 2–4 dB higher; that it is magnetoelectric radiation gain is not established.

### C-07: Less magnetostrictive material

**Check.** 7 × 60 = 420 nm; 12 × 45 = 540 nm; 1 − 420/540 = 22 %.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Thicknesses follow from the stated stacks.

### C-08: Gain originates in the magnetic stack

**Claim (verbatim).** "The higher gain of the EB antennas therefore originates in the radiating magnetic stack rather than in impedance matching." (§2.7, p. 17; mechanism in §2.5)

**Internal evidence.** The mismatch correction (C-09) removes one alternative. No measurement isolates magnetic radiation. The §2.5 mechanism (antiparallel NEB layers cancel, parallel EB layers add) rests on the unmeasured configuration of B-07.

**Literature.** Ref. 11 [C-001] used a non-magnetic control for this purpose.

**Alternatives.** Different feed and series resistance; electric radiation from the more metallic EB stack and pads; different C0 or parasitics (C-04), which change the voltage and current distribution.

**Standard practice.** Control and field-dependence tests (P-7, P-24).

**Strongest reading.** Mismatch loss does not explain the difference.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.5, §2.7; C-001
- **Would settle it:** S21 versus applied saturating field, and a non-magnetic control.
- **Summary:** Ruling out mismatch does not show the magnetic stack is the source.

### C-09: Mismatch loss at f_p

**Check.** For a resistive 106 Ω load, |Γ| = 56/156 = 0.36 and mismatch loss −10·log10(1 − 0.129) = 0.6 dB; for 70 Ω, 0.1 dB. Consistent for the two devices shown; per-device data are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Consistent with the peak impedances in Fig. 5.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-06
- Registry changes made in this phase: none
