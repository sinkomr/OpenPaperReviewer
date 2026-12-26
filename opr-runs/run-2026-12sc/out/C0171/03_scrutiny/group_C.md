# Phase 3: Group C

### C-01: Differential method for capped conducting films

**Check.** A differential 3ω measurement with an insulating layer between heater and a conducting film is standard practice [C-003]; the abstract of [17] confirms differential 3ω on thin films but does not mention capping [C-007]. A cap present in both stacks removes the cap and substrate terms, not the extra interfaces (see C-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003, C-007
- **Summary:** Standard geometry.

### C-02: Offset gives the film conductivity

**Claim (verbatim).** "A measurement of this offset gives access to Z f and therefore to the thermal conductivity of the thin film." (Sec. I, p. 2)

**Internal evidence.** Eq. 3 assigns the whole film–reference difference to df/κf. The film stack has SiO2/MoSi and MoSi/Al2O3 interfaces where the reference has SiO2/Al2O3. One film thickness cannot separate these.

**Literature.** A review of 3ω practice gives typical contact resistances of 10⁻⁸–10⁻⁷ m²K/W [C-003]. It states this for the heater–film contact and calls such values very small, usually neglected. That contact cancels in a differential measurement; the figure is used here only as a scale for the buried interfaces, which do not cancel.

**Alternatives.** A net interface term of either sign. The film's own resistance df/κ is 2.2×10⁻⁸ m²K/W at 295 K and 5.7×10⁻⁹ at 90 K (Fig. 3 values), so it is comparable with or below that range.

**Standard practice.** A thickness series, or an independent interface estimate (P-15). Neither is given.

**Authors’ best reply.** The cap is included in the reference stack, on the same chip (Sec. I–II). That removes cap and substrate terms, not the change from one interface to two.

**Strongest reading.** The offset gives an apparent resistance of film plus the change in interfaces; it gives κf only if that change is negligible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 3, Fig. 3; C-003
- **Would settle it:** 3ω on three or more MoSi thicknesses; the slope of R against thickness gives 1/κ and the intercept the interface term.
- **Summary:** One thickness cannot separate film from interface resistance.

### C-03: Film stack lies above reference

**Check.** Fig. 2b shows the MoSi-stack ΔT above the reference at all 41 frequencies, by 0.017–0.026 K (vector data).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Visible in Fig. 2b.

### C-04: κ ≃ 4.8 W/mK from the offset

**Claim (verbatim).** "The offset between the two lines corresponds to a thermal conductivity of MoSi κ ≃ 4.8 W/mK" (Fig. 2b caption, p. 3)

**Internal evidence.** Eq. 3 requires a frequency-independent offset. Extracted from the vector drawing, the offset is 0.0180 K at 126 rad/s, 0.0261 K near 10³ rad/s and 0.0167 K at 1.26×10⁴ rad/s. The local slopes dΔT/dln ω below 500 rad/s are −0.0130 (reference) and −0.0086 K (MoSi); above 3000 rad/s −0.0063 and −0.0126 K. The curves are not two parallel lines. Since κ ∝ 1/offset, the choice of frequency moves κ by a factor 1.56. The fit range and the way the offset is taken are not stated. The fit is made on Z, not ΔT, and Z is said to correct small wire differences (Sec. III). If that correction is a constant factor per wire, it cannot remove the hump: with the reference rescaled by the factor that flattens the difference best (0.954), the offset still varies 1.36-fold, and its size, and so κ, then depends on that factor. A frequency-dependent correction in the unavailable supplement could change this.

**Literature.** Parallel responses in ln ω are the basis of reading a film resistance by the differential method [C-003].

**Alternatives.** Frequency-dependent electronics or PCB subtraction, penetration depth approaching the 525 µm substrate at low ω (√(D/2ω) ≈ 630 µm at 126 rad/s for an assumed Si diffusivity of 1×10⁻⁴ m²/s), or unmatched wires. None is excluded.

**Standard practice.** P-14: departs. P-16: the stated limit √(D/2ω) ≪ ds is not met at the low end. P-10: fit range not stated.

**Strongest reading.** The film stack is warmer than the reference by 0.017–0.026 K at 260 K, so the apparent film resistance is positive and of order 2×10⁻⁸ m²K/W; its value is not fixed better than the spread of the offset.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Eq. 3
- **Would settle it:** The raw in-phase and out-of-phase V3ω of both wires, with the fit window stated and κ shown against that window.
- **Summary:** The plotted offset varies 1.6-fold with frequency, although the model needs it constant.

### C-05: Cubic scaling check of V3ω

**Check.** The check is described but no data are shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** A plot of V3ω against V1ω for the two wires.
- **Summary:** No data for the check.

### C-06: PCB subtraction across temperature

**Check.** The circuit is said to be in supplemental information that was not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** The supplemental description and a test on a known sample.
- **Summary:** Supplement not available.

### C-07: Z corrects wire differences

**Check.** The procedure is in the unavailable supplement. Its effect matters: a small wire mismatch is comparable with the signal where κ is high.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** The correction formula with the two wires’ R(T), dR/dT and geometry.
- **Summary:** Correction not described in available material.

### C-08: Parasitic effects are avoided

**Claim (verbatim).** "Parasitic effects are avoided by employing a four-point-probe measurement configuration, using an active 1ω subtraction PCB, and taking advantage of the differential nature of the method." (Sec. V, p. 4)

**Internal evidence.** Four-probe wiring, PCB subtraction and a reference stack are described. None of them removes the added interfaces, and Fig. 2b shows a residual frequency dependence of the difference.

**Literature.** Contact resistances of 10⁻⁸–10⁻⁷ m²K/W are typical [C-003].

**Alternatives.** Interface resistance, wire mismatch, frequency-dependent electronics.

**Standard practice.** A null test (two nominally identical stacks) would show the floor of the differential method (P-5). None is shown.

**Strongest reading.** Lead and contact voltages are removed and the cap and substrate terms largely cancel.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Eq. 3; C-003
- **Would settle it:** A reference-versus-reference differential measurement on one chip.
- **Summary:** Electrical parasitics are addressed; thermal interface and wire-matching ones are not shown to be.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04
- Registry changes made in this phase: none
