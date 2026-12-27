# Group D: Harmonic dependence (Fig. 4)

### D-01: Seventh harmonic flat

**Check.** The orange trace in Fig. 4 runs from 30 to 121 Oe and stays within about ± 0.1 dB of zero. The statement is what the figure shows. The trace covers only that field range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The 7th-harmonic trace in Fig. 4 is flat within about 0.1 dB between 30 and 121 Oe.

### D-02: Ninth harmonic flat

**Check.** The blue trace in Fig. 4 runs from 121 to 201 Oe and stays within about ± 0.1 dB of zero, with no peak. The statement is what the figure shows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The 9th-harmonic trace in Fig. 4 is flat within about 0.1 dB between 121 and 201 Oe.

### D-03: Eleventh-harmonic peak at the Kittel field

**Claim (verbatim).** "In contrast, the eleventh harmonic displays a pronounced and highly localized transmission enhancement centered at the magnetic field predicted by the Kittel dispersion." (p. 8, Fig. 4)

**Internal evidence.** The red trace has one peak of 3.8 ± 0.1 dB at 221 ± 2 Oe; the Kittel field at 3.52 GHz from the paper's parameters is 222 Oe. The position agrees. The peak has feet at 212 and 228 Oe and a full width at half maximum of about 10 Oe, and the trace returns to a flat baseline immediately outside it. The FMR line of the same film at the same frequency is about 130 Oe wide (Fig. 2a), and the hump in Fig. 3(a) spans several tens of Oe. A resonance of that linewidth would give tails well beyond 212 to 228 Oe; none are visible above ± 0.05 dB. The noise on the 11th trace (about ± 0.05 dB) is lower than on the 7th and 9th (about ± 0.1 dB). One sweep is shown; sweep direction and repeats are not given.

**Literature.** SAW-driven FMR features are as wide as the conventional FMR line or wider [C-001, C-004].

**Alternatives.** Not applicable to the observation itself.

**Standard practice.** Noise level, repeat sweeps, and a lineshape fit (P-20, P-21, P-26).

**Strongest reading.** In one field sweep at the 11th harmonic there is a 3.8 dB peak at 221 Oe, at the Kittel field for that frequency.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. 2(a); Fig. 3(a)
- **Would settle it:** Repeated up and down sweeps, and the FMR line of Fig. 2(a) drawn on the same field axis.
- **Summary:** A 3.8 dB peak at 221 Oe is shown at the Kittel field, but it is about 10 Oe wide against a 130 Oe FMR line and a broader hump in Fig. 3(a).

### D-04: Only the harmonic satisfying the FMR condition is enhanced

**Claim (verbatim).** "Furthermore, measurements performed at different SAW harmonics reveal that only the harmonic satisfying the FMR condition produces a measurable enhancement, confirming the frequency-selective nature of the phenomenon." (Abstract, sentence 5)

**Internal evidence.** The claim needs the 7th and 9th harmonics not to satisfy the FMR condition in the fields where they were measured. By the paper's own Kittel fit they do. The harmonics sit at 2.24 and 2.88 GHz (Fig. 1b, ± 0.03 GHz). Solving f = γ√(H(H + 4πMeff)) with γ = 2.8 GHz/kOe and 4πMeff = 6.9 kG gives H = 92 Oe for 2.24 GHz and 150 Oe for 2.88 GHz (± 3 Oe from the frequency reading). The 7th trace in Fig. 4 covers 30 to 121 Oe and the 9th covers 121 to 201 Oe, so each sweep contains its own resonance field. The dashed arrows labelled "7th" and "9th" in Fig. 4 stand at 92 ± 3 and 150 ± 3 Oe, the same fields. The Kittel curve of Fig. 2(b) is drawn continuously from the origin, so every frequency below about 8.7 GHz has a resonance field under 1200 Oe; the text itself says the harmonics "span the frequency range over which the conventional FMR dispersion shown in Fig. 2(b) predicts distinct resonance conditions" (p. 8). All three harmonics therefore satisfy the FMR condition inside their sweeps, and one of the three shows a feature (D-01, D-02, D-03). On the paper's own terms, Fig. 4 is two cases where the resonance condition is met and nothing happens, and one where something does.

**Literature.** In Ni/LiNbO3 the resonance features appear at each harmonic studied, at fields that follow the Kittel formula [C-001, C-004]. That is the tracking test (P-27); here it fails at two of three frequencies.

**Alternatives.** The Kittel fit has no data below 3.5 GHz (Fig. 2b), so the film's resonance at 92 and 150 Oe is an extrapolation; if the film were unsaturated or anisotropic there, the fields would shift. The paper does not argue this, and the sweeps of 90 and 80 Oe around the predicted fields leave room for shifts of tens of Oe.

**Standard practice.** Each harmonic swept through its own predicted field, with the prediction marked (P-6, P-16, P-27).

**Strongest reading.** Of three harmonics, only the 11th shows a transmission feature. That is an observation about harmonic number, and the FMR condition does not explain it.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 1(b) (harmonic frequencies); p. 5 and Fig. 2(b) (Kittel parameters); Fig. 4 (sweep ranges and arrows); p. 8
- **Would settle it:** Conventional FMR at 2.24 and 2.88 GHz on this film, and SAW sweeps of each harmonic over 0 to 300 Oe.
- **Summary:** The paper's Kittel fit puts the 7th and 9th harmonics on resonance at 92 and 150 Oe, inside their plotted sweeps, yet they show no enhancement.

### D-05: Enhancement exclusively at the FMR condition

**Claim (verbatim).** "The enhancement of the transmitted acoustic signal occurs exclusively when the SAW frequency satisfies the ferromagnetic resonance (FMR) condition predicted by the Kittel dispersion, providing a direct experimental fingerprint of resonant magnon–phonon coupling." (Abstract, sentence 3)

**Internal evidence.** The one feature observed lies at the Kittel field for its frequency (221 against 222 Oe; C-04, D-03). In that sense the enhancement is seen only where the condition holds. As a fingerprint the evidence is weaker than the sentence says, for four reasons taken from the paper. The condition is met at two other harmonics with no enhancement (D-04), so meeting it is not sufficient. The feature is about 13 times narrower than the FMR line (D-03). The coincidence is shown at a single frequency. And the signal has not been shown to be acoustic (A-06).

**Literature.** The accepted fingerprint of magnon–phonon coupling in this geometry is the combination of Kittel tracking over frequency and the characteristic angle dependence [C-001, C-002, C-004]. Neither is shown.

**Alternatives.** Electromagnetic coupling to the film's FMR gives a feature at the same field (C-07). A coincidence at one point cannot separate the two.

**Standard practice.** P-8, P-11, P-26, P-27.

**Strongest reading.** The single transmission feature observed, at 3.52 GHz, lies at the Co film's FMR field for that frequency within a few Oe.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(a), 2(b), 4; p. 3; C-004
- **Would settle it:** The feature followed along the Kittel curve at three or more frequencies, with its angular dependence.
- **Summary:** One feature coincides with the Kittel field at one frequency; the condition is also met at two harmonics that show nothing, so no fingerprint is established.

### D-06: Only the eleventh harmonic intersects the resonance curve

**Claim (verbatim).** "Within the experimentally accessible magnetic-field window, only the eleventh harmonic intersects the resonance curve, whereas the lower-order harmonics remain outside the resonance condition." (p. 8)

**Internal evidence.** The comparison the sentence reports is not plotted. Done with the paper's numbers it gives the opposite (D-04): the 7th harmonic (2.24 GHz) meets the Kittel curve at 92 Oe and the 9th (2.88 GHz) at 150 Oe, and Fig. 4 shows data for them from 30 to 121 Oe and from 121 to 201 Oe. The window in which data are shown runs from 30 to 290 Oe, and all three intersections fall inside it. The caption of Fig. 4 repeats the statement ("do not satisfy the ferromagnetic resonance condition within the investigated magnetic-field range").

**Literature.** None needed; this is arithmetic on the paper's own fit.

**Alternatives.** As D-04: the fit is extrapolated below 3.5 GHz.

**Standard practice.** P-16.

**Strongest reading.** None narrower: the statement is about where the curve of Fig. 2(b) lies, and it lies through all three sweeps.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 5 (Kittel parameters); Fig. 1(b); Fig. 2(b); Fig. 4 and its caption
- **Would settle it:** The plot the text describes: the three harmonic frequencies drawn on Fig. 2(b), with the swept field range of each.
- **Summary:** With γ = 2.8 GHz/kOe and 4πMeff = 6.9 kG, the 7th and 9th harmonics intersect the Kittel curve at 92 and 150 Oe, inside the plotted field ranges.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04, D-05 (E-01, E-02)
- Registry changes made in this phase: none
