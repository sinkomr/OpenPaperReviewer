# Group B: Second-harmonic transport

### B-01: odd-in-field second harmonic, enhanced near the transition

**Claim (verbatim).** "Harmonic transport measurements reveal pronounced second-harmonic resistance signals under in-plane magnetic fields, showing odd magnetic-field symmetry and a strong enhancement near the superconducting transition." (abstract)

**Internal evidence.** Fig. 2c shows R^2ω(T) for both field signs, mirrored, peaking between about 5 K (9 T, 128 mΩ) and 8.3 K (1 T, 22 mΩ) and vanishing above about 12 K. Fig. 2e shows the same oddness in B. Whether R^2ω was antisymmetrized is not stated for these panels (the statement on p. 6 is in the RF section), so the exactness of the mirroring is not itself evidence.

**Literature.** Consistent with second-harmonic signals reported in infinite-layer nickelate superlattices [C-002].

**Alternatives.** These concern origin, treated in B-02.

**Standard practice.** Excitation current and frequency should be stated (P-9).

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, e; C-002
- **Summary:** Figs. 2c and 2e show the field-odd, transition-enhanced signal.

### B-02: observation of nonreciprocal superconducting transport

**Claim (verbatim).** "Here, we report the observation of nonreciprocal superconducting transport" (abstract)

**Internal evidence.** The odd-in-B R^2ω that turns on below the transition is the usual signature (B-01). The paper shows no current dependence, so R^2ω ∝ I (V^2ω ∝ I²) is not demonstrated; it states neither I, f nor the lock-in phase, and shows no DC I–V for the two polarities.

**Literature.** Itahashi et al. show linearity of the second-harmonic voltage in current before interpreting it [C-001]; Nishida et al. show the current dependence and angular dependence in nickelate superlattices [C-002].

**Alternatives.** A thermoelectric voltage from Joule heating appears at 2ω. A vortex Nernst signal from a temperature gradient normal to the film (into the substrate), with B in-plane and perpendicular to the current, is odd in B, lies along the current, is large near the transition and vanishes above it: the same symmetries as I·(P×B). Asymmetric contact heating and wire bonds placed directly on the film add to this. Nothing in the paper excludes it (P-4). This is a hypothesis about an unexcluded source, not evidence that the signal is thermal. The narrow spikes of Fig. 3c are not what a voltage proportional to the in-plane field component would give, but neither does I·(P×B) predict them (D-03), so they do not decide the origin.

**Standard practice.** Current and frequency dependence, phase check, and a second device or geometry (P-8, P-9).

**Strongest reading.** A field-odd second-harmonic voltage tied to the superconducting transition, compatible with nonreciprocal transport.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, §4.2; C-001; C-002
- **Would settle it:** R^2ω against current amplitude and frequency at fixed T and B, with the phase, on a patterned bar; its falsifier is a signal not proportional to I or one that depends on the thermal anchoring.
- **Summary:** The signature is seen, but current scaling and thermal origins are not tested.

### B-03: linear resistance even in field

**Check.** Fig. 2b and 2d show R^ω(B) and R^ω(−B) overlapping (P-7). Routine.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b, d
- **Summary:** The curves overlap as stated.

### B-04: quantification by γ

**Claim (verbatim).** "The nonreciprocal transport in the Nd0.8Sr0.2NiO2 thin film can be further quantified by calculating the nonreciprocal coefficient γ" (§2.1)

**Internal evidence.** γ = √2 R^2ω/(B R^ω I) is consistent with the expansion R = R0(1 + γBI) with rms current. I is never stated, so γ cannot be reproduced. Inverting the formula with values from Figs. 2c, 2d and 2f gives I ≈ 0.14 mA (1 T, 8 K) and 0.16 mA (9 T, 5 K), so the panels are mutually consistent within reading error (calculation). γ has units T⁻¹A⁻¹ and depends on sample width, which is not given, so it cannot be compared between devices. At 1 T below about 3 K both R^ω and R^2ω approach zero, and γ is a ratio of two small noisy numbers.

**Literature.** Same definition as used in the field [C-001].

**Alternatives.** As in B-02.

**Strongest reading.** γ can be and was computed with an unreported current.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2.1, §4.2, Fig. 2f; C-001
- **Would settle it:** the excitation current, channel width and noise floor of R^2ω.
- **Summary:** The definition is sound but the current needed to reproduce γ is not given.

### B-05: field dependence of the shape of γ(T)

**Claim (verbatim).** "Under high magnetic fields, |γ| decreases monotonically with increasing temperature, whereas under low magnetic fields, two distinct descending segments can be resolved." (§2.1)

**Internal evidence.** In Fig. 2f the 1 T and 2 T curves do show two falling stretches, and the 7–9 T curves fall monotonically. The intermediate fields, about 3–5 T, rise from roughly 2–3 at 2 K to a broad maximum near 5–6 K before falling. That is neither of the two behaviours described, and the division into "high" and "low" fields is not defined.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Strongest reading.** Monotonic decrease at the highest fields, two falling stretches at 1–2 T, and a non-monotonic hump in between.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2f
- **Would settle it:** separate panels for each field.
- **Summary:** Intermediate-field curves are non-monotonic with a broad maximum, which the text omits.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-04
- Registry changes made in this phase: none
