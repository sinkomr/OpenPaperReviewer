# Scrutiny, group C: The high-field insulating state

### C-01: Insulator resistance near R_Q, saturating in field

**Claim (verbatim).** "the observed bosonic insulator shows a nearly quantized resistivity of 𝑅𝑄 that saturates at low temperatures and high magnetic fields" (Abstract, p1)

**Internal evidence.** Extracted Fig. 2b inset: 6.88-6.98 kOhm from 1 to 1.5 T; Fig. 1f: about 7.1 and 6.7 kOhm at 2 and 4 T. h/4e^2 = 6.453 kOhm. "Bosonic" in this sentence is judged in B-11.

**Literature.** Not needed.

**Alternatives.** The agreement with h/4e^2 may be coincidental (A-14).

**Standard practice.** An uncertainty from contact geometry would say whether 5% is significant (P-3).

**Strongest reading.** The field-saturated resistance is close to h/4e^2: "nearly" covers 5-10%. No quantized plateau in a topological sense is implied or shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f, 2b inset
- **Summary:** The high-field value is 6.7-7.1 kOhm up to 4 T, about 5% above h/4e^2; low-temperature saturation is judged in C-02.

### C-02: Saturation at low temperature

**Claim (verbatim).** "the zero-bias resistivity of the insulator is saturated at around 6.8 kΩ" (Sec. II C, p6; abstract)

**Internal evidence.** Extracted Fig. 2a at 1 T: 6.87, 6.46, 6.59, 6.61 kOhm at 0.10, 0.15, 0.25, 0.30 K, against 6.04 at 0.4 K. Fig. 3e: 1.73 Rc at 60 mK against 1.64 Rc at 0.2-0.3 K, well below the dashed ln T line (about 2.0). So the logarithm stops, with scatter of a few percent. No statement is made about filtering, excitation current or electron temperature.

**Literature.** Low-temperature resistance plateaus are commonly traced first to electron overheating [C-004].

**Alternatives.** Electrons stuck near 0.2-0.3 K (heating by noise or excitation).

**Standard practice.** P-25: excitation-current dependence or an in-situ electron thermometer.

**Strongest reading.** The resistance rises much more slowly below 0.3 K than ln T.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 3e; C-004
- **Would settle it:** R(T) at 1 T for several excitation amplitudes with an in-situ electron-temperature calibration.
- **Summary:** R flattens below about 0.3 K relative to ln T but still varies by about 6%, and electron overheating is not excluded.

### C-03: Zero-bias peak in the high-field state

**Claim (verbatim).** "together with a zero-bias peak" (Abstract, p1)

**Internal evidence.** R(0) at 60 mK: 4.81, 5.83, 6.54, 6.72 kOhm at 0.4, 0.6, 0.8, 1 T against 3.9 kOhm at 200 nA (extracted Fig. 3a). Fig. 4b agrees with Fig. 3a at shared fields.

**Literature.** Not needed.

**Alternatives.** Joule heating of an insulator with dR/dT < 0 gives a zero-bias peak without any tunnelling anomaly; this bears on its interpretation (C-11), not its existence.

**Standard practice.** Excitation amplitude should be stated.

**Strongest reading.** The peak exists.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3c, 4b
- **Summary:** Peaks at zero bias are plainly shown at 0.4-1 T and fade on warming.

### C-04: Nearly zero Hall resistance

**Claim (verbatim).** "a nearly zero Hall resistance" (Abstract, p1; Fig. 2b inset)

**Internal evidence.** Extracted: slope about 0.04 kOhm/T, extremes +/-0.12 kOhm. Antisymmetrization is not described; the axis is shared with Rxx, which hides structure at the 100 Ohm level.

**Literature.** Not needed.

**Alternatives.** What the small value means is judged in C-06.

**Standard practice.** P-9.

**Strongest reading.** The Hall resistance is small, not identically zero.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b inset
- **Summary:** |Rxy| stays within about 0.12 kOhm up to 1.5 T at 60 mK, small against Rxx of 7 kOhm.

### C-05: Logarithmic temperature dependence

**Claim (verbatim).** "and a logarithmic dependence at higher temperatures" (Abstract, p1; Fig. 2a inset, 3e)

**Internal evidence.** Reviewer fit of extracted data at 1 T, 0.3-3 K: dR/dlnT = -1.03 kOhm (rms 0.069 kOhm). The range is one decade.

**Literature.** Not needed.

**Alternatives.** Over one decade other slow laws may also fit; none is compared.

**Standard practice.** P-17.

**Strongest reading.** Approximately logarithmic over about a decade.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 3e
- **Summary:** At 0.8-1 T, R is linear in ln T from 0.3 to 3 K with rms 0.07 kOhm.

### C-06: Zero Hall supports localized bosons

**Claim (verbatim).** "the Hall resistance is around zero during the magnetic field-induced phase transition [inset of Fig. 2(b)], which further supports the scenario of localized bosons" (Sec. II B, p5)

**Internal evidence.** Extracted slope about 40 Ohm/T. For comparison, a single band would give 254 Ohm/T for all 2.5e12 cm^-2 carriers above neutrality and 1.27 kOhm/T for the 4.9e11 cm^-2 above nu = 2 (theta = 1.30 deg). So the signal is smaller than either, including at fields where no transition is in progress; near a van Hove point or with two carrier types this happens in normal metals.

**Literature.** No source relied on.

**Alternatives.** Compensation between electron-like and hole-like carriers, or a van Hove region of the reconstructed band.

**Standard practice.** P-6: Hall resistance above T* and above the upper critical field at the same nu and D.

**Strongest reading.** The data do not show a finite Hall response of the expected single-band size.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b inset
- **Would settle it:** Rxy(B) at 6-10 K at nu = 2.5, D = -0.6 V/nm, and at neighbouring fillings.
- **Summary:** No normal-state Hall control is shown, so a small Hall signal may simply be a property of this filling.

### C-07: Persistence of ln T at 1 T excludes weak localization

**Claim (verbatim).** "the persistence of logarithmic dependence at B⊥ = 1 T therefore rules out WL as the origin of the insulating state" (Sec. II B, p5)

**Internal evidence.** The claim is limited to weak localization. The interaction (Altshuler-Aronov) correction is also logarithmic in 2D and is not removed by such a field [C-005]; the paper does not mention it (see B-11, C-08). Its single-channel size, about e^2/(2 pi^2 hbar) per ln T, is about a third of the extracted dG/dlnT of 3.8e-5 S at 1 T, so it is not by itself an explanation.

**Literature.** Beenakker and van Houten describe how a perpendicular field separates the two corrections [C-005].

**Alternatives.** Interaction correction; Coulomb blockade in a granular normal metal [C-001].

**Standard practice.** P-26.

**Strongest reading.** Ordinary weak localization is not the cause.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-005
- **Summary:** A 1 T perpendicular field suppresses ordinary weak localization; the interaction correction, a different effect, is not excluded.

### C-08: Phase fluctuations renormalize inter-puddle conductance logarithmically

**Claim (verbatim).** "phase fluctuations can logarithmically renormalize the inter-puddle tunneling conductance [67]" (Sec. II B, p5)

**Internal evidence.** The paper uses the logarithm to support a bosonic scenario.

**Literature.** Efetov and Tschersich study "a granular normal metal"; conductivity is logarithmic for large tunnelling conductance, independent of magnetic field [C-001].

**Alternatives.** That same theory is the ordinary fermionic alternative: it gives ln T in a field with no Cooper pairs.

**Standard practice.** P-8.

**Strongest reading.** Coulomb phase fluctuations can log-renormalize tunnelling between grains, superconducting or not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; paper: p5
- **Would settle it:** A theory of pair (charge 2e) transport with a stated logarithmic regime, or a measurement separating it from the normal-grain result.
- **Summary:** [67] treats a normal-metal grain array; its phase is the Coulomb phase and its result is fermionic, not evidence for localized pairs.

### C-09: ln T persisting to 6 K indicates same origin as T*

**Claim (verbatim).** "the logarithmic dependence can persist up to T = T∆ ~ 6 K, above which metallic behavior is observed, which matches well with T* ~6 K under zero magnetic fields, indicative of the same origin" (Sec. II B, p5)

**Internal evidence.** All fields 0-1 T merge above about 3 K (Fig. 2a), so the minimum near 5-6 K is field independent normal-state behaviour. A common origin is plausible, but then it need not involve pairs, which is how the paper later uses it.

**Literature.** None.

**Alternatives.** A field-independent normal-state upturn.

**Standard practice.** P-8.

**Strongest reading.** Both states share the high-temperature minimum.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 3e
- **Would settle it:** As A-10.
- **Summary:** The match shows that both curves turn up at the same normal-state minimum, not that pairing is its origin.

### C-11: Zero-bias peak is a phase-fluctuation anomaly of localized pairs

**Claim (verbatim).** "this feature is naturally interpreted as a zero-bias anomaly (ZBA) produced by phase fluctuations in a phase-disordered localized-pair state [67]" (Sec. II C, p6; p9)

**Internal evidence.** The peak height follows R(T) qualitatively, as heating would.

**Literature.** [67] computes the Coulomb anomaly of a normal granular metal [C-001].

**Alternatives.** Joule heating (at 200 nA and 3.9 kOhm the dissipated power is about 0.16 nW, large for an electron system at 60 mK); single-electron interaction anomaly.

**Standard practice.** P-25.

**Strongest reading.** A low-bias tunnelling suppression exists.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; paper: Fig. 3a, 3c
- **Would settle it:** dV/dI against current and temperature compared quantitatively with a heating model, plus noise thermometry.
- **Summary:** The cited theory contains no pairs, and heating and ordinary interaction anomalies are not tested.

### C-12: Zero-bias anomaly strongest where Tc is highest

**Claim (verbatim).** "the zero-bias anomaly is strongest near the displacement field with the highest Tc and Ic and the shortest coherence length" (Sec. II C, p6)

**Internal evidence.** Not shown.

**Literature.** Not applicable.

**Alternatives.** Not assessable.

**Standard practice.** P-1.

**Strongest reading.** Unknown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p6
- **Would settle it:** Supplementary Note 5.
- **Summary:** Evidence is only in Supplementary Note 5.

### C-13: Insulator near a quantum-critical localized-pair regime

**Claim (verbatim).** "indicates that the insulating branch remains close to a quantum-critical localized-pair regime with finite inter-puddle tunneling" (Sec. II C, p6)

**Internal evidence.** Depends on the saturation being intrinsic (C-02) and on pairs (B-11).

**Literature.** [67] has no pairs [C-001].

**Alternatives.** Electron overheating; metallic normal state.

**Standard practice.** P-25.

**Strongest reading.** Conduction stays finite at the lowest temperatures.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-11
- **Basis:** paper: p6
- **Would settle it:** As C-02 and B-11.
- **Summary:** It reads an unverified saturation as a property of localized pairs.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
