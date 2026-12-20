# Group D: Comparison of harmonics (Fig. 4)

Kittel fields from the paper's own relation and parameters (γ = 2.8 GHz/kOe, 4πMeff = 6.9 kG), H = [−6.9 + √(6.9² + 4(f/2.8)²)] ÷ 2 in kOe:

| Harmonic | Frequency (Fig. 1(b)) | (f/γ)² (kOe²) | Kittel field | Field range plotted in Fig. 4 |
|---|---|---|---|---|
| 7th | 2.24 GHz | 0.640 | 91.5 Oe | 30 to 122 Oe |
| 9th | 2.88 GHz | 1.058 | 150.1 Oe | 120 to 200 Oe |
| 11th | 3.52 GHz | 1.580 | 221.9 Oe | 171 to 291 Oe |

### D-01: No change at the seventh harmonic

**Check.** The 7th-harmonic trace in Fig. 4 is flat at 0.01 ± 0.06 dB over the range plotted, 30 to 122 Oe. The statement describes the figure. The range plotted stops at 122 Oe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The 7th-harmonic trace in Fig. 4 is flat at 0.01 ± 0.06 dB between 30 and 122 Oe.

### D-02: No peak at the ninth harmonic

**Check.** The 9th-harmonic trace in Fig. 4 is flat at 0.00 ± 0.09 dB over the range plotted, 120 to 200 Oe, with no peak. The statement describes the figure. The range plotted stops at 200 Oe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The 9th-harmonic trace in Fig. 4 is flat at 0.00 ± 0.09 dB between 120 and 200 Oe.

### D-03: A localized enhancement at the eleventh harmonic

**Claim (verbatim).** "In contrast, the eleventh harmonic displays a pronounced and highly localized transmission enhancement centered at the magnetic field predicted by the Kittel dispersion." (p. 8; Fig. 4)

**Internal evidence.** The 11th-harmonic trace in Fig. 4 has one peak: 3.7 ± 0.1 dB at 220.5 ± 1 Oe, leaving the baseline at 211.7 Oe and returning to it at 228.5 Oe, with nearly straight sides; elsewhere between 171 and 291 Oe it is at 0 dB. The Kittel field at 3.52 GHz is 221.9 Oe (± 5 Oe from the spread in 4πMeff), so the centre agrees. Three things limit what the trace establishes:

- It is one trace from one device: no repeated sweep, no sweep direction, no uncertainty, and the frequency or band of the cut is not stated (P-3, P-19).
- Fig. 3(a), which shows the bilayer transmission before subtraction, shows the increase as a peak about 75 Oe wide at half maximum, not 10 Oe: it is about 1.5 to 2.2 dB above the bare line's level between 173 and 195 Oe, where Fig. 4 is at zero (C-06).
- The peak is 10 ± 1.5 Oe wide at half maximum; the film's FMR line at the same frequency is 120 ± 15 Oe wide (Fig. 2(a)). Across the 17 Oe base of the peak the FMR absorption changes by about 2% (C-02).

**Literature.** Acoustic resonances in the cited work are as wide as the FMR line or wider [C-003], [C-004].

**Alternatives.** A feature fixed to one field value (D-07); an electromagnetic or interference effect involving the film (C-07).

**Standard practice.** Raw traces for both devices, repeated, with the baseline noise that the subtraction of two separately measured traces should carry (P-18, P-21, P-26). The claim's "highly localized" needs the raw traces, since the paper's two presentations disagree.

**Strongest reading.** One plotted trace shows ΔS21 at the 11th harmonic rising by 3.7 dB in a 17 Oe interval centred within 2 Oe of the Kittel field. Its localization is not reproduced by Fig. 3(a) and is an order of magnitude narrower than the film's resonance.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. 3(a); Fig. 2(a)
- **Would settle it:** The raw S21 traces in dB against field at 3.52 GHz for both devices, from repeated sweeps over 0 to 300 Oe.
- **Summary:** Fig. 4 shows a 3.7 dB peak at 220.5 Oe, at the Kittel field, but as a single unrepeated trace whose 10 Oe width matches neither Fig. 3(a) nor the 120 Oe FMR line.

### D-04: Only the eleventh harmonic meets the resonance curve

**Claim (verbatim).** "Within the experimentally accessible magnetic-field window, only the eleventh harmonic intersects the resonance curve, whereas the lower-order harmonics remain outside the resonance condition." (p. 9)

**Internal evidence.** Asserted. The paper's own relation gives a resonance field for every frequency, because f goes to zero as H goes to zero. For the 7th and 9th harmonics it gives 91.5 Oe and 150.1 Oe (table above). Both lie inside the field ranges plotted for those harmonics in Fig. 4, 30 to 122 Oe and 120 to 200 Oe. Fig. 4 also carries dashed arrows on those two traces at 92.5 ± 1.5 Oe and 150 ± 1.5 Oe, which coincide with these fields. The paper itself says the harmonics were chosen because "they span the frequency range over which the conventional FMR dispersion shown in Fig. 2(b) predicts distinct resonance conditions" (p. 8). So the lower harmonics do cross the resonance curve inside the measured window, and the caption's reason for their null result ("their frequencies do not satisfy the ferromagnetic resonance condition within the investigated magnetic-field range") does not hold.

**Literature.** In the cited experiments the acoustic resonance appears at each harmonic at its own field: absorption at 0.86, 1.55 and 2.24 GHz that "simultaneously shifts to larger H" [C-001]; features at the 5th, 7th and 11th harmonics whose positions "are in good agreement with the Kittel formula" [C-003].

**Alternatives.** The Kittel relation may fail below 220 Oe (Fig. 2(b) has no point there), for example in an unsaturated film. The paper does not say this; the lower harmonics' resonance fields would then be unknown, not outside the window.

**Standard practice.** FMR measured at the frequencies of the harmonics compared (P-16, P-27). The claim needs it.

**Strongest reading.** None narrower.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5 (Kittel relation, γ and 4πMeff); Fig. 1(b) (harmonic frequencies); Fig. 4 (field ranges and arrows)
- **Would settle it:** Conventional FMR at 2.24 and 2.88 GHz, and a magnetization loop showing where the film saturates.
- **Summary:** The paper's Kittel relation puts the 7th and 9th harmonics in resonance at 91.5 and 150.1 Oe, inside the ranges plotted for them in Fig. 4.

### D-05: Only the harmonic satisfying the FMR condition is enhanced

**Claim (verbatim).** "measurements performed at different SAW harmonics reveal that only the harmonic satisfying the FMR condition produces a measurable enhancement, confirming the frequency-selective nature of the phenomenon." (abstract, p. 1)

**Internal evidence.** The observation holds: of the three harmonics in Fig. 4, only the 11th shows an enhancement (D-01, D-02, D-03). The reason given does not: all three harmonics satisfy the FMR condition at a field inside the range plotted for them (D-04). What Fig. 4 then shows is that meeting the Kittel condition did not produce an enhancement at 2.24 GHz or at 2.88 GHz. Within the paper's own framework this counts against the resonance condition as the cause, not for it. The traces also cover different fields: the 7th and 9th are never shown at 220 Oe and the 11th is not shown below 171 Oe, so selectivity in frequency and selectivity in field are not separated (D-07).

**Literature.** In the cited work the resonant effect is present at every harmonic studied and grows with frequency, from "less than 0.1 dB at 0.17 GHz to approximately 16 dB at 2.24 GHz" [C-001]; it does not switch on at one harmonic.

**Alternatives.** A smaller effect at lower harmonics, below the 0.1 dB noise, is possible; the paper does not argue this and gives no estimate. A feature tied to the field value near 220 Oe would also appear only in the trace that covers that field.

**Standard practice.** Each harmonic measured over the same field range, with the expected resonance fields marked (P-20, P-27). The claim needs this.

**Strongest reading.** Of the three harmonics shown, only the 11th shows an enhancement. That it is the only one satisfying the FMR condition is contradicted by the paper's Kittel relation, and the selectivity is unexplained.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; p. 5 (Kittel relation); C-001
- **Would settle it:** All three harmonics measured over 0 to 300 Oe, with FMR data at each harmonic frequency.
- **Summary:** Only the 11th harmonic shows an enhancement, but the 7th and 9th also meet the Kittel condition within their plotted ranges, so the stated reason fails.

### D-06: Enhancement exclusively at the Kittel condition

**Claim (verbatim).** "The enhancement of the transmitted acoustic signal occurs exclusively when the SAW frequency satisfies the ferromagnetic resonance (FMR) condition predicted by the Kittel dispersion" (abstract, p. 1)

**Internal evidence.** The one enhancement shown lies on the Kittel curve: 220.5 ± 1 Oe against 221.9 Oe at 3.52 GHz. That is a single point of coincidence. The feature is not followed along the curve: within the pass band of the 11th harmonic the Kittel field moves by only a few Oe (8.2 MHz/Oe), and at the two other frequencies where the condition was met inside the measured range, nothing is seen (D-04). So the data show one enhancement at the Kittel condition and two cases of the Kittel condition without an enhancement. "Exclusively when" is compatible with that, but it is established only as one coincidence; the condition is shown not to be sufficient.

**Literature.** The cited work identifies acoustic FMR by the shift of the resonance field with frequency across harmonics and by its dependence on field angle [C-001].

**Alternatives.** As for D-05 and C-07.

**Standard practice.** The feature tracked across at least two frequencies (P-13, P-27). The word "exclusively" needs this.

**Strongest reading.** At the one frequency where an enhancement is seen, it lies at the Kittel field.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. 3; p. 5 (Kittel relation); C-001
- **Would settle it:** The enhancement observed at a second and third frequency, each at its own Kittel field.
- **Summary:** One enhancement coincides with the Kittel field at 3.52 GHz; at 2.24 and 2.88 GHz the condition is met in the plotted range and nothing appears.

### D-07: Not a trivial field dependence

**Claim (verbatim).** "This selective behavior demonstrates that the observed phenomenon cannot be attributed to a trivial magnetic-field dependence of the acoustic transmission." (p. 9)

**Internal evidence.** The argument needs the other harmonics to be measured at the field where the peak occurs. They are not: in Fig. 4 the 7th-harmonic trace ends at 122 Oe and the 9th at 200 Oe, while the peak is at 220.5 Oe. No harmonic other than the 11th is shown at that field, and the 11th is not shown below 171 Oe. Fig. 4 therefore cannot distinguish a feature that depends on frequency from one that depends only on the field value. The paper does not say why each harmonic has its own range, or whether wider sweeps exist (P-20).

**Literature.** The paper cites none for this. Field features of the film that do not depend on frequency are known in such devices: the paper's reference [12] reports "large dips near the zero field region due to the magnetization switching" [C-003].

**Alternatives.** Any change of the device or set-up at a particular field near 220 Oe. The bare-line control (C-03) covers such changes only if they do not involve the film.

**Standard practice.** The comparison traces taken over the same field range (P-6, P-7). The claim needs this.

**Strongest reading.** The 7th and 9th harmonics show no field dependence below 122 and 200 Oe. Nothing is shown about them at the field of the peak.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4 (plotted ranges 30 to 122, 120 to 200 and 171 to 291 Oe)
- **Would settle it:** The 7th- and 9th-harmonic traces extended through 220 Oe, and the 11th down to zero field.
- **Summary:** The 7th and 9th traces stop at 122 and 200 Oe, so no other harmonic is shown at the 220.5 Oe where the peak occurs.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04, D-05, D-06
- Registry changes made in this phase: none
