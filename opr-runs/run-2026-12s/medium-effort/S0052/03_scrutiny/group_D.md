# Group D: Harmonic dependence (Fig. 4)

### D-01: Seventh harmonic flat

**Check.** The orange trace in Fig. 4 is flat at 0 dB within noise of about ±0.05 dB over ≈30–120 Oe. Only that window was scanned, not the same field range as the 11th (≈175–290 Oe). The observation is supported (P-21, P-22).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4 shows a flat 7th-harmonic trace in a 30–120 Oe window.

### D-02: 11th harmonic peak at the Kittel field

**Check.** Fig. 4 shows one peak of height 3.8 ± 0.1 dB at 220 ± 2 Oe, full width at half height about 12 ± 3 Oe. The Kittel field at 3.52 GHz is 221.9 Oe (B-03), and the dip in Fig. 2a is at about 220 Oe. The coincidence is supported. Caveats: single device and one sweep, no repeat or error bar (P-19, P-20); sweep direction not stated; and the width is about one tenth of the FMR line (E-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** One localized peak at 220 Oe matches the Kittel field for 3.52 GHz.

### D-03: Only the 11th harmonic intersects the resonance curve

**Claim (verbatim).** "Within the experimentally accessible magnetic-field window, only the eleventh harmonic intersects the resonance curve, whereas the lower-order harmonics remain outside the resonance condition."

**Internal evidence.** Solving the paper's Kittel equation (γ = 2.8 GHz/kOe, 4πMeff = 6.9 kOe) for the harmonic frequencies of Fig. 1b: H = [−6.9 + √(6.9² + 4(f/γ)²)]/2 kOe. For the 7th, f = 2.25 ± 0.05 GHz: f/γ = 0.804, (f/γ)² = 0.646, √(47.61 + 2.58) = 7.085, H = 0.092 kOe = 92 ± 4 Oe. For the 9th, f = 2.90 ± 0.05 GHz: (f/γ)² = 1.073, √(47.61 + 4.29) = 7.204, H = 0.152 kOe = 152 ± 5 Oe. These fields are inside the windows plotted in Fig. 4 (30–120 and 120–175 Oe), and the figure's own dashed arrows for the 7th and 9th sit at about 92 and 150 Oe, i.e. at those resonance fields. So the 7th and 9th harmonics do intersect the Kittel curve inside the scanned range, and show nothing there. The text and caption statement that they "remain outside" is contradicted by the paper's own parameters and figure. (The windows are narrow, ±30 to ±50 Oe around each resonance.)

**Literature.** None needed.

**Alternatives.** The Kittel parameters used for Fig. 4's arrows differ from those in Fig. 2b (not stated); or the lower fields are not saturated (not discussed; the 7th window reaches down to 30 Oe).

**Standard practice.** Show every harmonic over the same field range, with its predicted resonance marked and a statement of the expected coupling strength.

**Strongest reading.** The 7th and 9th harmonics' Kittel fields are in the scanned windows and show no feature; the paper gives no reason.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5 (Kittel parameters), Fig. 1b, Fig. 4 arrows and caption, p. 9
- **Would settle it:** the 7th and 9th harmonics scanned over ±100 Oe around 92 and 152 Oe at several field angles, with raw S21.
- **Summary:** By the paper's own Kittel fit the 7th and 9th resonate at about 92 and 152 Oe, inside the plotted windows.

### D-04: Frequency selectivity set by the FMR condition

**Claim (verbatim).** "only the harmonic satisfying the FMR condition produces a measurable enhancement, confirming the frequency-selective nature of the phenomenon."

**Internal evidence.** The data are that the 11th harmonic shows a peak and the 7th and 9th do not (D-01, D-02, Fig. 4). The paper's explanation is that only the 11th satisfies the Kittel condition. D-03 shows that all three satisfy it within their windows. The observation is therefore not explained by the FMR condition, and the paper has no other test of "selectivity" (no harmonic other than these three, no 3rd, 5th, 13th, no frequency sweep through the line). Only a single contrast exists: 11th peak, 7th and 9th null.

**Literature.** [C-001] and [C-002] report SAW-FMR coupling (attenuation, and in [C-002] also peaks) at several frequencies of the same device ([C-002] at 2.24 and 3.56 GHz), i.e. resonant coupling at more than one harmonic, which is what the Kittel dispersion would predict.

**Alternatives.** Harmonic-dependent transducer efficiency, gate position and signal-to-noise (the 7th and 9th also lie in a different part of the gate window if the acoustic pulse is not centred on it, A-05); harmonic-dependent electromagnetic feedthrough at 3.52 GHz; different magnetization state at 92 and 152 Oe than at 220 Oe. None excluded.

**Standard practice.** Show equal-range sweeps at each harmonic, at the same angle, with the Kittel field marked and the expected coupling computed (P-21, P-13).

**Strongest reading.** (Hence the narrower verdict.) In this device, a localized feature is seen at the Kittel field of the 11th harmonic and not at those of the 7th and 9th; the paper does not establish that the FMR condition is what distinguishes them.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Abstract, Fig. 4, p. 9; D-03 calculation; C-001; C-002
- **Would settle it:** the full harmonic sweeps of D-03 plus a swept-frequency measurement through the 11th harmonic.
- **Summary:** Only the 11th shows a peak, but the 7th and 9th also satisfy the paper's Kittel condition (D-03).

### D-05: Selectivity excludes a trivial field dependence

**Claim (verbatim).** "This selective behavior demonstrates that the observed phenomenon cannot be attributed to a trivial magnetic-field dependence of the acoustic transmission."

**Internal evidence.** Selectivity between harmonics excludes a field dependence common to all harmonics, which is a weak alternative anyway because the bare device has none (C-02). It does not exclude harmonic-specific artifacts (above, D-04). Since D-04 does not stand, the demonstration does not follow as written.

**Literature.** None needed.

**Alternatives.** As in D-04.

**Standard practice.** An angle dependence would be the stronger test (P-23).

**Phase 7 re-rating.** Lowered from Major to Minor: the paper's own bare reference device (Fig. 3b, p. 6) is flat in field, so a trivial field dependence of the acoustic transmission is excluded without the harmonic comparison, and the conclusion D-05 states survives; what fails is only that the selectivity is not the demonstration.

**Strongest reading.** A feature that appears for the 11th harmonic and not for the 7th and 9th is not a harmonic-independent background.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: p. 8, Fig. 4
- **Would settle it:** angle dependence and the equal-range harmonic sweeps.
- **Summary:** Selectivity between three harmonics rules out only a harmonic-independent background.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04
- Registry changes made in this phase: none
