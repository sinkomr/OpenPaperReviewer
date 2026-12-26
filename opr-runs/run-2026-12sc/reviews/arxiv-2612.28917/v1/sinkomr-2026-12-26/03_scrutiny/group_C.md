# Group C: Normal state

### C-01: Bilinear magnetoresistance

**Claim (verbatim).** "In the normal state, nonreciprocity takes the form of a bilinear magnetoresistance, linear in both current and magnetic field." (Abstract)

**Internal evidence.** The odd-in-B part of R2ω at 6.5 K is close to linear in B and changes with angle (Fig. 7a). Only one current, 2.5 µA, appears anywhere, so linearity in current is not shown. Fig. 17a has a zero-field R2ω of about −0.095 Ω, several times the odd signal, not discussed.

**Literature.** Bilinear magnetoresistance is established by showing linearity in j and B (Guillet et al., abstract) [C-015].

**Alternatives.** Joule heating gives a 2ω thermal gradient; a Nernst voltage is also odd in B and grows as I², and bismuth has a large Nernst response [C-008]. An out-of-plane gradient with in-plane field gives a voltage along the wire proportional to the field component across it, hence a sinusoidal angle dependence. Such thermal signals can share the symmetry of spin-orbit signals [C-009]. This simplest geometry (heat flow into the substrate) would vanish for B along the wire, whereas Fig. 8 gives γ ≈ 115 at 0°, so it cannot be the whole signal; other gradient directions, or a tilted response of the crystal, are not excluded. The approximate agreement with the diode anisotropy (Fig. 8) argues against a purely thermal signal but does not measure its share. Nothing in the paper tests it, or the current dependence.

**Standard practice.** Current dependence and thermal separation are normally shown (P-26, P-27). (P-6, P-8, P-26, P-27)

**Strongest reading.** A second-harmonic signal odd and roughly linear in B, with in-plane anisotropy, is observed at 2.5 µA.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 7a, 17; C-008; C-009
- **Would settle it:** Measure R2ω at several currents and frequencies, with phase, and separate thermoelectric (Nernst) signals.
- **Summary:** Field-odd second harmonic is shown at one current only; heating effects are untested.

### C-02: Size of γ

**Claim (verbatim).** "γ is found to vary between 0 and 200 A−1 T−1 for B in the sample plane, and depends on the angle θ between the magnetic field and the wire axis" (Sec. III.4.1, p11)

**Internal evidence.** Fig. 8 shows |γ| up to about 185. p12 quotes γexp(π/2) = 225, which neither the range nor Fig. 8 (about 155 at 90°) contains. A single 400 Ω resistor carrying 2.5 µA would give, from the 45° slope in Fig. 7a (≈0.04 Ω/T), γ = 0.04/(400 × 2.5×10⁻⁶) = 40 A⁻¹T⁻¹, or 80 with the factor 2 of a sinusoidal second harmonic; Fig. 8 gives about 170. A parallel-arm circuit could account for the difference, but it is not written down.

**Literature.** None.

**Alternatives.** Current division between the two arms and the W series resistance.

**Standard practice.** No uncertainty (P-3). (P-4, P-20, P-21)

**Reply from the paper.** p11 states that the W series and parallel resistances were taken into account, and p13 concludes only that the magnitude is of the order expected for both surface and 1D states. No headline claim rests on the absolute size, so a stated circuit model would leave the conclusions as written.

**Strongest reading.** The angle dependence of γ can be read; its absolute size cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p11, p12, Figs. 7a, 8
- **Would settle it:** Give the circuit model, resistances, current division and harmonic convention, with an uncertainty on γ.
- **Summary:** The conversion from R2ω to γ is not given and cannot be reproduced.

### C-03: Even-in-field part

**Check.** In Fig. 17a the total R2ω is between −0.12 and −0.075 Ω with about −0.095 Ω at zero field; the odd part in Fig. 17b is at most 0.023 Ω. Counted with its zero-field value the even part is several times larger than the odd part, and App. A3 itself calls it sizable. Its field-dependent part is smaller: at ±0.6 T and 45° the mean of the two ends is about −0.098 Ω against about −0.091 Ω at zero field, a change of about 0.008 Ω against an odd part of 0.023 Ω. The sentence holds for that field-dependent part only. A large zero-field second harmonic also points to a field-independent nonlinearity (contacts, thermoelectric voltage) that bears on C-01.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 17a,b
- **Would settle it:** State the origin of the zero-field second harmonic.
- **Summary:** Only the field-dependent even part is smaller; the zero-field offset is several times the odd signal.

### C-04: Out-of-plane bilinear signal

**Check.** Fig. 17b: out-of-plane slope about 0.016 Ω/T against 0.027 (0°) and 0.04 (45°) Ω/T, so about 2–2.5 times weaker than the larger in-plane values. The caveat of C-01 applies.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 17b
- **Summary:** Low-field out-of-plane slope is about half the in-plane one.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
