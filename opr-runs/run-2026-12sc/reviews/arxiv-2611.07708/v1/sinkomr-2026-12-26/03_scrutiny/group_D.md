# Group D: Annealing, diode effect, fractions, simulation

### D-01: Diode effect after annealing

**Check.** Fig. 4b and ED Fig. 4a-c show asymmetric I-V after -1 mA; consistent with current-pulse diodes in [27] (C-006).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Asymmetry is directly shown.

### D-02: Quantized half-wave output

**Check.** Fig. 4c shows output switching between 0 and 1 or 2 units of hf/3e and vanishing with the microwave off. The ED Fig. 4d,e histograms sit at 1.02 units (see A-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown in Fig. 4c, at a level 2% above nominal in the histograms.

### D-03: Input waveform of the rectification test

**Claim (verbatim).** "Noise (ΔI) is introduced to the input: ±10%Is, where Is stays in the QSD regime." (ED Fig. 4)

**Internal evidence.** The input axes of ED Fig. 4d,e read mA, with the square wave at about +0.16/-0.14 mA. Device A1 has Ic ≈ 60 µA (ED Table 1), its diode window in Fig. 4b lies within ±40 µA, and Fig. 4c drives a similar test with about ±15 µA, a tenth of the plotted value. A 150 µA drive would be far into the resistive state, not on the n = 1 or 2 plateau. The figure is shown as `figures/ed_fig4de.png`.

**Strongest reading.** The traces probably carry a unit or scale error (for example µA with a different factor); the paper does not allow this to be decided.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ED Fig. 4d,e; Fig. 4b,c; ED Table 1
- **Would settle it:** the source data for ED Fig. 4d,e with the current scale.
- **Summary:** The plotted input current lies outside the regime the same paper shows.

### D-04: Half-integer features after annealing

**Check.** Fig. 4d shows a short, sloped plateau at 1/2 (hf/3e); ED Fig. 5 shows ±1/2 at 1.6 and 10 K. The 3/2 and 5/2 features in Fig. 4e,f are faint and the maps have many jumps; the paper calls them signatures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The 1/2 feature is visible; 3/2 and 5/2 are faint.

### D-05: Half-integers show the earlier steps were integer

**Claim (verbatim).** "The observation of annealing induced half-integer steps reaffirms that the Shapiro steps before annealing … belong to the integral category." (p. 11)

**Internal evidence.** In units of hf/2e, the annealed set 1/2, 1, 3/2, 2, 5/2 (hf/3e) is 1/3, 2/3, 1, 4/3, 5/3. That is also the next level of an ordinary ladder of thirds. Derivation: (m/2)(hf/3e) = (m/3)(hf/2e) for integer m.

**Literature.** [25] reports current-induced steps at ±1/3 and ±2/3 of hf/2e in the same kind of junction (C-001). Appearance of ±1/3 (= half of hf/3e) after a large current is therefore expected in that picture too.

**Alternatives.** Both readings predict the same voltages; the observation cannot choose between them. One difference in favour of the paper: the 3/2 feature (= the ordinary hf/2e step) is faint, whereas an ordinary junction usually shows it strongly. The authors can also reply that a thirds reading must explain why the steps at 1/3, 1 and 5/3 of hf/2e are absent before annealing (Figs. 2g, 4). That bears on the interpretation of the earlier data (F-01), but the annealed voltages themselves are predicted by both readings, so they do not reaffirm either.

**Strongest reading.** Annealing adds rungs midway between the existing ones.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d-f; C-001
- **Would settle it:** a quantitative model of relative rung widths under both readings, compared with the annealed data.
- **Summary:** The added steps are also the odd thirds of hf/2e, so they do not discriminate.

### D-06: All dependences point to hf/3e as the unit

**Claim (verbatim).** "The microwave frequency/power, temperature, and current annealing dependences of this exotic sequence consistently point to hf/3e as the unit for Shapiro steps" (Abstract)

**Internal evidence.** Frequency and power (B-04, B-06) and temperature (C-01) establish an observed spacing of hf/3e. After annealing at -1 mA the asymmetric steps stay on the hf/3e grid (Fig. 4b, c; p. 11), so the spacing survives that treatment. The rungs added at 1.5 mA halve the spacing and do not decide the unit (D-05).

**Literature.** See C-001 for current-induced fractions.

**Alternatives.** "Unit" as observed spacing: nothing competes. "Unit" as the fundamental Josephson frequency (not a fraction of 2e): not fixed by the annealing data.

**Strongest reading.** Frequency, power and temperature data consistently show a ladder spaced by hf/3e.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-4; C-001
- **Would settle it:** as in D-05.
- **Summary:** The dependences show an hf/3e ladder; the half rungs added by annealing do not decide the unit.

### D-07: Simulation captures diode effect with half steps

**Internal evidence.** Fig. 4g shows half steps and asymmetry. No values of Ic1, Ic2, Im, damping, capacitance or frequency are given, and "parameters … are adjusted to simulate the experiment". No equation of motion is written (P-17). The axes differ from the data.

**Strongest reading.** A three-term model can qualitatively produce asymmetric half-integer steps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g, p. 13
- **Would settle it:** the model equation and parameters, with a quantitative overlay.
- **Summary:** Qualitative only and not reproducible from the text.

### D-08: ED Fig. 6 reaffirms absence of the sin(2eVt/ħ) term

**Internal evidence.** ED Fig. 6 simulates Ic1 sin 1.5φ + Ic2 sin 2φ - Im cos φ with equal amplitudes. It contains no sin φ term, so it cannot test whether one is absent. It shows that one mixed model disagrees with the data. The absence of an hf/2e step is shown directly by Fig. 2g, not by this simulation.

**Strongest reading.** This particular mixed model does not reproduce the data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ED Fig. 6 caption, p. 13
- **Would settle it:** simulations adding Ic0 sin φ to the sin 1.5φ model and giving the largest Ic0 the data allow.
- **Summary:** The simulation omits the term it is said to exclude.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: none
