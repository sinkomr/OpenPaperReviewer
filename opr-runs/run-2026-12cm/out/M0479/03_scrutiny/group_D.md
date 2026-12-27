# Phase 3: Group D, Mid-infrared control

### D-01: MIR-induced anisotropy shows off-resonant control

**Claim (verbatim).** "An anisotropic conductivity signal Δ𝐸𝑦 induced by the MIR drive pulse was successfully observed, demonstrating the controllability of the valley polarization by off-resonant light" (p. 6, Fig. 3(c))

**Internal evidence.** Fig. 3(c) shows a clear signal induced by the MIR pulse; Fig. 3(e) a slow component with about 4 ps decay.

**Literature.** Consistent with [26] in Si and diamond [C-002].

**Alternatives.** Fast hole anisotropy contributes to the peak; coherent nonlinear terms are confined to pulse overlap; a few-ps tail matches intervalley relaxation. No MIR-only (no NIR) or hole-only geometry is shown in the main text.

**Standard practice.** Null controls (P-5, P-6).

**Strongest reading.** MIR pulses induce an anisotropic conductivity with a few-ps tail, as expected for valley polarization.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c,e); C-002
- **Summary:** The induced signal and its decay agree with the known mechanism.

### D-02: Carrier density unchanged

**Check.** The evidence is in the Supplemental Material, which was not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** The ΔEx trace across the MIR arrival.
- **Summary:** Evidence is only in missing supplementary material.

### D-03: MIR valley polarization of about 0.6 %

**Claim (verbatim).** "The resulting 𝑃𝑣 was ~0.6%, corresponding to 𝜃ani ~2×10-3" (p. 6)

**Internal evidence.** No figure shows Pv from experiment; the conversion is in the SM. The stated θani follows by scaling 0.013 × 0.6/4 ≈ 2e-3. The fluence is ambiguous (D-05). The Monte Carlo of Fig. 3(e) at 53 µJ/cm2 peaks near 0.13 %.

**Literature.** Not applicable.

**Alternatives.** Fast hole signal inside the peak value would inflate Pv.

**Standard practice.** Uncertainty and the component used should be stated (P-2, P-11).

**Strongest reading.** The angle and polarization are mutually consistent; the value itself cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 3(e)
- **Would settle it:** The conversion, fluence and fit component behind 0.6 %.
- **Summary:** The conversion is in missing supplementary material and the fluence is ambiguous.

### D-04: MIR signal large enough for electrical detection

**Check.** A ratio of angles does not set a voltage signal-to-noise; no MIR-driven transport measurement is shown, and the angle is not a spin Hall angle (C-04).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6, Fig. 4
- **Would settle it:** A DC photovoltage under MIR drive.
- **Summary:** Electrical detection of the MIR-driven polarization is not demonstrated.

### D-05: Fluence of Fig. 3(c)

**Check.** The text gives 53 µJ/cm2 for Fig. 3(c); the panel is labelled 15 µJ/cm2 (and 15 µJ/cm2 × 2 in 3(d)). 53 µJ/cm2 is the label of Fig. 3(e).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6; Fig. 3(c)
- **Would settle it:** Corrected fluence.
- **Summary:** Text and panel label disagree.

### D-06: Sub-picosecond complete reversal

**Claim (verbatim).** "We also demonstrate sub-picosecond complete reversal of valley polarization by off-resonant light pulses" (Abstract; p. 6, Fig. 3(d))

**Internal evidence.** Fig. 3(d): the signal goes from about +0.043 to −0.045 within about 0.8 ps. The review digitized Fig. 3(c) and 3(d) and compared (d) with S(t) − S(t − 0.87 ps), where S is the single-pulse trace of (c) at the same labelled fluence. Superposition predicts a negative peak of about −0.026 and a time integral near zero; the measured trace reaches −0.045 and its integral is about −60 % of the single-pulse one. From 2 to 6 ps the measured trace is several times more negative than the prediction. A least-squares fit a·S(t) − b·S(t − τ) gives a ≈ 0.8–0.9, b ≈ 1.5–1.6 (τ fixed at 0.87 ps or free): the second pulse acts 1.7–1.9 times as strongly as the first. The main text does not mention this.

**Authors' possible reply.** The positive and negative peaks are equal (+0.043, −0.045), and the negative tail from 2 to 4 ps is larger than the single-pulse signal, so reversal is seen directly; equal pulses would in linear response only cancel, so a stronger second pulse is what complete reversal needs. If the second pulse was in fact about twice as strong, the claim stands and the panel label is wrong. The paper does not say so, the peaks include hole signal, and a processing difference in panel (d) is not excluded.

**Literature.** [26] already switches the sign of valley polarization in Si and diamond with two orthogonal pulses 1.4 ps apart [C-002].

**Alternatives.** Unequal fluence or overlap of the two pulses, a different normalization or subtraction for (d), or a real nonlinearity. Which applies cannot be told from the main text. The peak values also include the fast hole component, which is not valley polarization.

**Standard practice.** Show the single response of each of the two pulses, their sum, and the two-pulse trace (P-13); state "complete" as a ratio of the slow component before and after.

**Strongest reading.** The sign of the anisotropy reverses within a picosecond and the reversed signal is large. Completeness for the electron valley polarization, under the stated pulse settings, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), Fig. 3(d)
- **Would settle it:** Each pulse measured alone with identical settings, then together, with slow-component amplitudes.
- **Summary:** The sign reverses, but the two-pulse trace cannot be reconciled with two equal 15 µJ/cm2 pulses, and its peaks include hole signal.

### D-07: Decay times of about 3 and 4 ps

**Check.** Fig. 3(f): experiment 3.6–4.0 ps at four fluences, simulation 2.5–3.6 ps at five. No uncertainties.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(f)
- **Summary:** Plotted values match the statement.

### D-08: Monte Carlo confirms the mechanism

**Claim (verbatim).** "To confirm the underlying mechanism of MIR-induced valley polarization, we conducted Monte Carlo simulations of electron scattering" (p. 6, Fig. 3(e))

**Internal evidence.** Decay times agree to within a factor of about 1.5. The simulated peak Pv at 53 µJ/cm2 is about 0.13 % (read from the log axis, factor about 1.3), some 4–5 times below the measured 0.6 % (whose fluence is ambiguous); the text does not compare amplitudes. These times also exceed what the thermal average of Fig. 2(e) suggests (B-06), so the two calculations may not share parameters.

**Literature.** Same mechanism as [26] [C-002].

**Alternatives.** Field enhancement or reflection losses, or hole signal in the experiment, could explain the amplitude gap.

**Standard practice.** Compare amplitude against fluence as well as decay time (P-3).

**Strongest reading.** A scattering simulation reproduces the order of the decay time and produces a polarization of the right sign.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(e), p. 6
- **Would settle it:** Simulated and measured Pv against fluence on one plot.
- **Summary:** Decay time is roughly reproduced; the amplitude gap of about four is not addressed.

### D-09: 100 ps delay equalizes the valleys

**Check.** 100 ps is more than ten times the longest valley time quoted and short against ns recombination.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6
- **Summary:** Time scales support it.

### D-10: MIR-driven electrons correspond to 50–100 meV photoexcited ones

**Claim (verbatim).** "the electron system driven by the MIR pulses corresponds well to the photoexcited one with the kinetic energy of 50-100 meV" (p. 7)

**Internal evidence.** The only basis is that both decay in about 4 ps (Fig. 2d, 3f). No carrier energy is computed; the drive fluence varies eightfold with no change in decay time.

**Literature.** Not applicable.

**Alternatives.** After about 0.1–1 ps both populations are near thermal, which would give the same time without any 50–100 meV equivalence.

**Standard practice.** An energy distribution from the simulation (P-15).

**Strongest reading.** The decay times coincide.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(f), Fig. 2(d)
- **Would settle it:** Mean electron energy against time from the Monte Carlo.
- **Summary:** Equal decay times do not establish equal carrier energies.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: splits or merges, or none: none
