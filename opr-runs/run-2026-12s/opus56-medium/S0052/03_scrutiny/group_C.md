# Phase 3: Group C, Field dependence of the transmission

### C-01: Bare substrate shows no field dependence

**Check.** The 11th-harmonic ridge in Fig. 3(b) is straight across the full field range. This control was needed and it was done.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(b), p. 7
- **Summary:** The ridge for bare LiNbO3 in Fig. 3(b) is flat in field.

### C-02: How the differential map was made

**Claim (verbatim).** "the differential transmission map shown in Fig. 3(c) was obtained by subtracting the linear transmission coefficients measured for the reference substrate from those measured for the Co/LiNbO₃ bilayer" (p. 7)

**Internal evidence.** The paper says the linear difference was then shown in log units (p. 6). Off resonance the two devices agree, so the difference is near zero and its logarithm goes to −∞. Figs. 3(c) and 4 show 0 dB there. The plotted peak of 3.8 dB equals the rise in dB seen in Fig. 3(a), 3.4 ± 0.6 dB, so the plot is consistent with S21(Co) − S21(LiNbO3) in dB, that is a ratio.

**Literature.** None needed.

**Alternatives.** An offset of one could have been added before the logarithm; if so it is not stated.

**Standard practice.** State the formula (P-8).

**Strongest reading.** Fig. 4 shows a transmission ratio in dB. The peak position is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(c), p. 7; paper: Fig. 4, p. 9; paper: p. 6
- **Would settle it:** The formula used and the two linear data sets.
- **Summary:** A linear difference that vanishes off resonance is minus infinity in dB, not the plotted 0 dB; the data look like a difference of dB values.

### C-03: Localized enhancement at resonance

**Claim (verbatim).** "A highly localized enhancement of the transmitted acoustic signal appears only within a narrow magnetic-field and frequency window centered at the ferromagnetic resonance condition." (p. 7; Fig. 3(c), p. 7; Fig. 4, p. 9)

**Internal evidence.** Both figures show the 11th harmonic of the same device. In Fig. 3(a) the ridge is above its baseline from the low-field edge (about 110 Oe) to about 270 Oe, with a full width at half height of 72 ± 15 Oe. In Fig. 4 the peak has a full width of 9.6 ± 1 Oe and ΔS21 is zero within 0.1 dB below 211 and above 228 Oe. At 175 Oe Fig. 3(a) is still at about half its rise, while Fig. 4 shows nothing. Subtracting a field-independent reference (C-01) cannot narrow a peak, and the hump in Fig. 3(c), which is already the differential map, also extends over more than 50 Oe. The difference is far beyond reading error.

**Literature.** In Ni/LiNbO3 the SAW linewidth was about 1.7 times the waveguide FMR linewidth [C-001]. The FMR line of this film is 120 ± 15 Oe wide (Fig. 2(a)): Fig. 4 is about 12 times narrower.

**Alternatives.** A different device, a threshold applied before plotting, or a mislabelled axis would each explain it; none is mentioned. The peak in Fig. 4 has no tails: a Lorentzian of that width would still be at 0.35 dB 15 Oe from the centre.

**Standard practice.** The raw field sweeps at fixed frequency, with repeats and error bars (P-9, P-19). One device is shown.

**Strongest reading.** In one Co device the gated transmission at 3.52 GHz rises by about 4 dB near 220 Oe. The width, and so "highly localized", is not established, and A-03 leaves open whether the gated signal is the SAW.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a) and 3(c), p. 7; paper: Fig. 4, p. 9; paper: Fig. 2(a), p. 5
- **Would settle it:** Raw S21 against field at 3.52 GHz for the Co device, both sweep directions, overlaid on Fig. 4.
- **Summary:** A rise of about 4 dB centred near 220 Oe is shown, but it is about 72 Oe wide in Fig. 3(a) and 10 Oe wide in Fig. 4, and may not be acoustic.

### C-04: Peak field equals the FMR field

**Claim (verbatim).** "The excellent agreement between the experimentally observed transmission maximum and the independently determined resonance field" (p. 8; Fig. 4, p. 9)

**Internal evidence.** From the fit, H = [−6900 + √(6900² + 4(3.52/2.8 × 1000)²)]/2 = 222 Oe. The maximum is at 220 ± 1 Oe in Fig. 4 and 222 ± 10 Oe in Fig. 3(a). The FMR point at 3.52 GHz is at 220 Oe.

**Literature.** In [12] peaks and dips in SAW transmission also follow the Kittel field [C-001].

**Alternatives.** The agreement is at one frequency only, so it cannot show that the maximum follows the dispersion; other harmonics would be needed.

**Standard practice.** The same comparison at two or more frequencies. That is a gap for C-07, not for this statement.

**Strongest reading.** At 3.52 GHz the two fields agree within about 2 Oe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), p. 5; paper: Fig. 4, p. 9
- **Summary:** The 11th-harmonic maximum at 220 Oe matches the 222 Oe the Kittel fit gives for 3.52 GHz.

### C-05: No enhancement at the 7th harmonic

**Check.** Fig. 4 shows the 7th-harmonic trace flat within ± 0.1 dB from 30 to 120 Oe; the 9th is equally flat from 120 to 200 Oe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4, p. 9
- **Summary:** The 7th-harmonic trace is flat within about 0.1 dB from 30 to 120 Oe.

### C-06: Only the harmonic at FMR is enhanced

**Claim (verbatim).** "measurements performed at different SAW harmonics reveal that only the harmonic satisfying the FMR condition produces a measurable enhancement" (Abstract, p. 1; pp. 8-9; Fig. 4, p. 9)

**Internal evidence.** The Kittel fit (γ = 2.8 GHz/kOe, 6900 G) gives H = [−6900 + √(6900² + 4(f/γ)²)]/2. For the 7th harmonic at 2.25 GHz, H = 92 Oe; for the 9th at 2.88 GHz, H = 150 Oe; for the 11th at 3.52 GHz, H = 222 Oe. The Fig. 4 sweeps cover 30 to 120 Oe (7th) and 120 to 200 Oe (9th). Both cross resonance near their middle, where the arrows of Fig. 4 stand, at 92 and 150 Oe. All three harmonics therefore satisfy the FMR condition in their sweeps, and only one shows a peak.

**Literature.** In Ni/LiNbO3 field-dependent transmission near FMR was seen at the 7th harmonic (2.24 GHz) as well as at the 11th [C-001].

**Alternatives.** Weaker coupling at lower frequency could reduce the effect. The frequency falls only from 3.52 to 2.88 GHz, while the signal falls from 3.8 dB to under 0.1 dB, at least 38-fold in dB; the paper offers no such argument.

**Standard practice.** A true off-resonance harmonic would have its Kittel field outside the sweep (P-6). None was measured.

**Strongest reading.** Of three harmonics that each cross the Kittel field, one shows a transmission maximum. This is evidence against FMR being the sufficient condition, not for it.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2(b) and Kittel parameters, p. 5; paper: Fig. 1(b), p. 4; paper: Fig. 4, p. 9
- **Would settle it:** The 7th and 9th harmonic sweeps over 0 to 300 Oe with the Kittel field of each marked.
- **Summary:** By the paper's own Kittel fit the 7th and 9th harmonics meet the FMR condition at 92 and 150 Oe, inside their sweeps, and show no enhancement.

### C-07: Enhancement occurs exclusively at FMR

**Claim (verbatim).** "The enhancement of the transmitted acoustic signal occurs exclusively when the SAW frequency satisfies the ferromagnetic resonance (FMR) condition predicted by the Kittel dispersion" (Abstract, p. 1; pp. 5, 8)

**Internal evidence.** For the 11th harmonic the maximum is at the Kittel field (C-04), and in Fig. 4 the enhancement is gone 10 Oe away from it. At the 7th and 9th the Kittel field is crossed with no enhancement (C-06). No enhancement was seen away from a Kittel field in Fig. 4, but in Fig. 3(a) the rise extends to fields 50 Oe and more below resonance.

**Literature.** [12] reports transmission peaks near, and in annealed devices above, the FMR field, with dips at it [C-001].

**Alternatives.** An effect at 220 Oe from another origin, such as a change of domain state or anisotropy field, would coincide with FMR at one frequency by chance. Following the maximum with frequency is what excludes this.

**Standard practice.** The peak field at several frequencies against the Kittel curve, as [12] shows [C-001].

**Strongest reading.** At 3.52 GHz the enhancement appears around the FMR field and is largest at it. This one frequency is the only case of enhancement, so exclusivity as a general rule is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4, p. 9; paper: Fig. 3(a), p. 7; paper: Fig. 2(b), p. 5
- **Would settle it:** The field of maximum transmission at three or more frequencies where a maximum exists.
- **Summary:** At one harmonic the enhancement peaks at the Kittel field; at the two others the condition is met without enhancement, so the rule rests on one frequency.

### C-08: Lower harmonics lie outside resonance

**Claim (verbatim).** "Within the experimentally accessible magnetic-field window, only the eleventh harmonic intersects the resonance curve, whereas the lower-order harmonics remain outside the resonance condition." (p. 9)

**Internal evidence.** The numbers of C-06 apply: 92 Oe lies in the 7th-harmonic sweep of 30 to 120 Oe, and 150 Oe in the 9th-harmonic sweep of 120 to 200 Oe. The Kittel curve in Fig. 2(b) runs continuously to zero field, so any frequency below 3.52 GHz has a resonance field between 0 and 220 Oe. Changing 4πMeff between 6 and 8 kG moves the two fields by less than 25 Oe and leaves both in range.

**Literature.** None needed.

**Alternatives.** At low field an unsaturated film may not follow the Kittel curve. The paper does not argue this; its explanation is that the condition is not met.

**Standard practice.** Marking the predicted fields on Fig. 4 (P-17).

**Strongest reading.** The null results at the 7th and 9th harmonics are at resonance and are unexplained.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Kittel fit, p. 5; paper: Fig. 4, p. 9
- **Would settle it:** The predicted resonance field for each harmonic, stated in the paper.
- **Summary:** The Kittel fields of the 7th and 9th harmonics, 92 and 150 Oe, lie inside the fields shown for them.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-06, C-08
- Registry changes made in this phase: none
