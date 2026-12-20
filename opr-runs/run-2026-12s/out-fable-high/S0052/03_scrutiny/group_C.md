# Group C: Transmission maps and the bilayer-to-substrate comparison (Fig. 3)

Fig. 3 is drawn as three perspective surfaces. Values read from it carry ± 1 dB and ± 20 Oe; values from Fig. 4 and Fig. 2(a) carry the smaller uncertainties given in `00_extraction.md`.

### C-01: A field-dependent modulation in the bilayer

**Check.** In Fig. 3(a) the crest of the ridge at about 3.5 GHz changes with field: about 8 dB at the low-field end, about 11 dB at its maximum near 220 Oe, and about 8 dB again at the high-field end (heights measured against the flat ridge of Fig. 3(b), which allows for the perspective). In Fig. 3(b), the bare line, the crest stays at about 8 dB. A field dependence of about 3 dB in the bilayer trace is shown. What the gated signal is remains open (A-05), which is why the confidence is not High.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3(a) shows the bilayer ridge varying between about 8 and 11 dB with field, while the bare line in Fig. 3(b) stays flat.

### C-02: Agreement with the Kittel curve shows resonant magnetization dynamics

**Claim (verbatim).** "The close agreement between the experimental transmission maximum and the calculated resonance curve demonstrates that the observed modulation is directly associated with resonant magnetization dynamics." (p. 6; Fig. 3(a))

**Internal evidence.** The position agrees: the Kittel field at 3.52 GHz is 221.9 Oe (± 5 Oe from the spread in 4πMeff, B-04), and the maximum is at about 220 ± 20 Oe in Fig. 3(a) and at 220.5 ± 1 Oe in Fig. 4. The width is not settled, because the paper's figures give two. The film's FMR line at this frequency is 120 ± 15 Oe wide (Fig. 2(a)). In Fig. 3(a), the figure this claim cites, the rise above the bare line's level is about 75 Oe wide at half maximum (50 to 100 Oe), of the order of the FMR line. In Fig. 4 the same enhancement is 10 ± 1.5 Oe wide at half maximum and 17 Oe at its base, twelve times narrower than the FMR line. At 8.5 Oe from its centre a 120 Oe wide Lorentzian is still at 1 ÷ (1 + (8.5/60)²) = 98% of its maximum: the film's resonance is essentially unchanged across the interval in which ΔS21 of Fig. 4 rises to 3.7 dB and falls back (C-06).

**Literature.** In SAW-driven FMR the acoustic line is as wide as the FMR line or wider: 325 and 500 Oe against 185.3 and 290.6 Oe from waveguide FMR, "approximately 1.7 times larger" [C-003]; in a Co/Pt film, "the resonance field and linewidth" of the SAW absorption and the spin-pumping voltage "coincide" [C-004].

**Alternatives.** A feature tied to that field value (D-07), or an electromagnetic response of the film at its FMR (C-07), gives the same coincidence. Nothing shown separates these.

**Standard practice.** The feature should follow the resonance as the frequency changes, with a width set by the magnetic line (P-4, P-26, P-27). The claim needs at least one of these.

**Strongest reading.** At 3.52 GHz the transmission maximum lies at the film's Kittel field, and in Fig. 3(a) its width is of the order of the FMR linewidth. That is one coincidence at one frequency, and Fig. 4 gives the same feature a width twelve times smaller. That it reflects the film's resonant dynamics is not demonstrated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), Fig. 3(a), Fig. 4; C-003; C-004
- **Would settle it:** Field sweeps at several frequencies showing the feature moving along the Kittel curve with a width comparable to the FMR linewidth.
- **Summary:** The maximum sits at the Kittel field at one frequency; its width is about 75 Oe in Fig. 3(a) but 10 Oe in Fig. 4, against a 120 Oe FMR line, so the link is not demonstrated.

### C-03: No field dependence in the bare delay line

**Check.** Fig. 3(b) shows a ridge of constant height, about 8 dB, across the whole field range. At the precision of a perspective plot (± 1 dB) there is no field dependence. A dependence below about 1 dB would not be visible in this presentation; the subtraction in Fig. 4, whose baselines are flat to ± 0.1 dB, suggests there is none, but the reference trace itself is not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The bare-line ridge in Fig. 3(b) is flat at about 8 dB over the field range, within the ± 1 dB a perspective plot allows.

### C-04: The effect requires the ferromagnetic layer

**Check.** The field-dependent feature appears with the Co film (Fig. 3(a)) and not without it (Fig. 3(b)). That supports the statement as written: the substrate alone does not produce the feature, and the film's presence is what brings it. The comparison rests on one device of each kind, and the paper does not say whether the reference is a separate delay line or how closely it matches (P-6); the statement says nothing about which property of the film is responsible, which is taken up under C-07 and E-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The feature appears with the Co film and not on the bare line, which is what the statement says; it does not identify a mechanism.

### C-05: ΔS21 as a difference of linear transmission coefficients

**Claim (verbatim).** "the differential transmission map shown in Fig. 3(c) was obtained by subtracting the linear transmission coefficients measured for the reference substrate from those measured for the Co/LiNbO₃ bilayer." (p. 7; also p. 6)

**Internal evidence.** The paper adds that the difference "was subsequently represented in logarithmic units exclusively for visualization purposes" (p. 6). Away from the peak the two devices transmit equally (both ridges at about 8 dB in Figs. 3(a) and 3(b)), so a difference of linear coefficients is close to zero there, and its logarithm is large and negative or undefined. Fig. 4 instead shows baselines at 0.00 ± 0.09 dB with symmetric noise, on an axis that extends below zero. A baseline of 0 dB is what a ratio gives, that is, a difference of the two traces in dB: about 11 dB − 8 dB = 3 dB (± 1 dB) at the maximum of Fig. 3(a), against 3.7 ± 0.1 dB in Fig. 4. The plotted quantity therefore behaves as a ratio, not as the difference described.

**Literature.** For comparison, the cited work normalizes to an off-resonance field, "S21(µ0H)/S21(µ0Hoff)" [C-002].

**Alternatives.** An unstated offset or normalization applied after the subtraction would also give a 0 dB baseline; the paper describes none.

**Standard practice.** The formula for a derived quantity, and raw traces beside the processed ones (P-2, P-8, P-9).

**Strongest reading.** A differential quantity comparing the two devices was formed. Its definition is not the one stated; read as a ratio, 3.7 dB is a factor of 10^0.37 = 2.3 in power.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 6-7; Fig. 4 (baselines at 0 dB); Figs. 3(a), 3(b)
- **Would settle it:** The explicit formula for ΔS21, with the two S21 traces it was computed from.
- **Summary:** A linear difference of two equal transmissions cannot sit at 0 dB; the flat 0 dB baselines in Fig. 4 show the plotted ΔS21 is a ratio or carries an unstated normalization.

### C-06: A highly localized enhancement at the FMR condition

**Claim (verbatim).** "A highly localized enhancement of the transmitted acoustic signal appears only within a narrow magnetic-field and frequency window centered at the ferromagnetic resonance condition." (p. 7; Fig. 3(c))

**Internal evidence.** An increase near the Kittel field at about 3.5 GHz appears in all three presentations, and not in the bare line. Its extent in field differs between them by more than the reading uncertainty:

- Fig. 4: zero up to 211.7 Oe, 3.7 dB at 220.5 Oe, zero again from 228.5 Oe to the end of the trace at 291 Oe.
- Fig. 3(a): measured against the flat ridge of Fig. 3(b), the crest is at the bare line's level at both ends of the field axis and rises between them to about 3 dB above it near 220 Oe, with a full width at half maximum of about 75 Oe (50 to 100 Oe). It is about 1.5 dB up at 173 Oe and about 2.2 dB up at 195 Oe, where Fig. 4 shows 0.0 dB.
- Fig. 3(c): a bright region elongated along the field axis on a low pedestal that covers most of the map; its height reads as 1 to 3 dB, below the 3.7 dB of Fig. 4.

The localization in frequency carries no information about the magnetic resonance: the ridge of the bare line has the same frequency width, set by the transducer pass band, and across the map's 3.4 to 3.7 GHz the Kittel field moves only from 207.5 to 244.4 Oe. The data come from one device of each kind, with no repeated sweep, no error bars and no line cuts of the raw traces (P-9, P-19).

**Literature.** The paper's reference [12] also reports transmission peaks near the FMR field in some Ni/LiNbO3 devices [C-003].

**Alternatives.** See C-07.

**Standard practice.** Line cuts in dB at fixed frequency for both devices, with repeat sweeps, so that the three presentations can be compared (P-17, P-18, P-21). The claim's "only within a narrow … window" needs them.

**Strongest reading.** The bilayer's gated transmission at about 3.5 GHz is higher near the Kittel field than at low or high field, by 3 to 4 dB, and the bare line shows no such change. How localized the increase is cannot be established: it is 10 Oe wide in Fig. 4 and about 75 Oe wide in Fig. 3(a).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), Fig. 3(b), Fig. 3(c), Fig. 4
- **Would settle it:** S21 against field in dB at 3.52 GHz for both devices on one axis, from repeated up and down sweeps over the full field range.
- **Summary:** An increase near the Kittel field is shown, but it is about 75 Oe wide in Fig. 3(a) and 10 Oe wide in Fig. 4, so "highly localized" is not established.

### C-07: Artefacts, crosstalk and substrate properties excluded

**Claim (verbatim).** "The comparison between Figs. 3(a) and 3(b) therefore demonstrates that the observed transmission enhancement cannot be attributed to instrumental artifacts, electromagnetic crosstalk, or intrinsic properties of the LiNbO₃ substrate." (p. 7)

**Internal evidence.** The comparison shows that the set-up and the substrate, without a film, give no field dependence within ± 1 dB. That excludes intrinsic properties of the substrate and any artefact that does not involve the film. It does not test anything that involves the film, because the reference has none:

- Electromagnetic crosstalk through the film. A conducting ferromagnetic film 4 mm across lies between the transducers, and its own resonance at 3.52 GHz is at the same Kittel field, so an electromagnetic path that couples to the film would change at that field too. Only time gating separates this from an acoustic signal, and the stated gate closes before the acoustic signal arrives (A-05).
- Interference. A resonant change of acoustic phase, added to a second path of fixed phase (feedthrough, bulk waves, triple transit), can raise |S21| without any gain.
- Device differences, with one device of each kind.

**Literature.** The cited experiments report "a resonant attenuation and phase shift of the SAW transmission when the condition for ferromagnetic resonance is met" [C-001], and separate acoustic from electromagnetic contributions by arrival time [C-004].

**Alternatives.** The three above; none is tested by a measurement (P-7).

**Standard practice.** Time-domain data showing that the gated signal is the acoustic transit, and the phase of S21 (P-10, P-23). A non-magnetic metal film as a second reference is optional.

**Strongest reading.** The enhancement is not a property of the substrate or of the set-up without the film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3 (gate), p. 7, Figs. 3(a) and 3(b); C-001; C-004
- **Would settle it:** The time-domain response of both devices on and off resonance, showing in which arrival the field-dependent change sits, with magnitude and phase.
- **Summary:** The bare-line control excludes substrate effects, but not crosstalk or interference involving the film, and the stated time gate cannot do so.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-05, C-06, C-07
- Registry changes made in this phase: none
