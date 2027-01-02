# Group D: Magnetometry

### D-01: Self-crossing loops at room temperature

**Claim (verbatim).** "the heterostructures exhibit unconventional self-crossing magnetic hysteresis loops at room temperature, characterized by a reversal of the net magnetization at low applied fields." (Abstract; Fig. 5a)

**Internal evidence.** Fig. 5a shows the recorded loops crossing a few tens of Oe from zero, with an inverted centre: the rising branch switches at about −10 to −5 Oe and the falling branch at about 0 to +5 Oe. That is what was recorded against set field. No flux-gate, Pd standard, magnet reset or field correction is described, and loops run to ±0.5 T first.

Superconducting magnets keep trapped flux, directed opposite to the last strong field, which gives an apparent clockwise loop in soft ferromagnets when the field is taken from the current [C-001]; the same source reports up to 30 Oe for a 7 T MPMS, several Oe after sweeps of ±5 kOe on a 5 T MPMS (its Fig. 7a), and effects that depend strongly on temperature. The 300 K thick-sample loops were taken on a PPMS-VSM, which the source does not cover, so this is transfer by analogy between superconducting magnets. An offset of order 10 Oe would invert a loop with true coercivity of a few Oe, and stop doing so once coercivity grows on cooling: at 110 K the coercive fields are about 40 and 20 Oe and the crossing vanishes. The artifact could account for the sign, the size and the temperature dependence.

The authors' strongest reply is Fig. 5c: the bare LSMO film at 110 K, on the MPMS, switches in the ordinary sense near ±10 Oe, while the thin-LSMO heterostructure on the same instrument is inverted. A common offset could still give both only if it exceeded about 10–15 Oe and the bare film's true coercivity were correspondingly larger (some 25 Oe); the paper gives neither the bare film's thickness nor a 300 K loop, and the MPMS control says nothing directly about the PPMS loops.

**Literature.** Genuine inverted loops exist in antiferromagnetically coupled two-phase systems [C-006], [C-005] and with competing anisotropies [C-007], including one LSMO film [C-004], so the effect is possible, not shown here.

**Alternatives.** Magnet remanence (not excluded); field lag during sweeping (not described); background subtraction; real antiferromagnetic coupling.

**Standard practice.** Remanence measurement or Pd reference under the same field history; ultra-low-field or electromagnet/fluxgate repeat (P-16, P-3, P-4).

**Strongest reading.** Loops recorded against nominal field self-cross.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; C-001
- **Would settle it:** Repeat the loops with a Pd standard under the identical field sequence, or on an electromagnet VSM with a Hall probe at the sample.
- **Summary:** The loops are plotted against nominal magnet field and remanent magnet flux, which can produce this shape, was not excluded.

### D-02: Saturation magnetization values

**Claim (verbatim).** "The normalized saturation magnetization at T = 300 K is 1.34 µB /Mn for the direct growth sample. For the seed-layer sample, the saturation magnetization is enhanced and equals 1.85 µB /Mn." (p. 7)

**Internal evidence.** SI plots saturate near 1.38 and 1.9 µB/Mn. Converting Table I (1×10⁻⁴ nm⁻² = 350 emu cm⁻³; 1 µB/Mn = 160 emu cm⁻³), the direct stack holds (72.9×0.69 + 10.2×0.85 + 15.4×0.06)/72.9 ≈ 0.82×10⁻⁴ per LSMO thickness, ≈ 1.8 µB/Mn; seed ≈ 2.3 µB/Mn (PNR at 0.7 T). Both exceed magnetometry (by about 35 % and 22 %); the difference is not discussed.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Area or thickness error after cutting; diamagnetic correction; PNR model.

**Standard practice.** Uncertainty and normalization stated (P-2, P-7, P-17).

**Strongest reading.** Seed exceeds direct at 300 K in these two pieces.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Figs. 2, 3; Table I
- **Would settle it:** State area, thickness and background subtraction with errors.
- **Summary:** Values match the SI curves, but lack uncertainty, volume and background details, and PNR implies about 20–35 % more.

### D-03: Seed layer enhances saturation

**Claim (verbatim).** "enhancing the saturation magnetization" (Abstract)

**Internal evidence.** At 300 K: 1.85 vs 1.34 µB/Mn. PNR gives a higher seed LSMO ρM at both temperatures, but the total moment per LSMO thickness at 110 K is not higher in the seed sample (about 3.5 against 3.7 µB/Mn from Table I). Read from SI Figs. 2 and 3 (± 0.05): at 110 K, direct ≈ 3.15, seed ≈ 2.85–3.0; at 2 K ≈ 3.25 and ≈ 3.2. The abstract gives no temperature. A gap that closes on cooling is what a difference in LSMO Curie temperature (oxygen content, thickness) would give at 300 K, close to TC.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Different TC of the two LSMO films; normalization error. Neither excluded; no M(T) shown.

**Standard practice.** M(T) for both and replicate growths (P-11, P-5).

**Strongest reading.** The seed-layer sample has a higher 300 K moment than the direct sample.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Figs. 2, 3
- **Would settle it:** M(T) of both pieces and of the bare films.
- **Summary:** True at 300 K only; at 110 K and 2 K the seed sample is equal or lower.

### D-04: Anomaly preserved with seed layer

**Claim (verbatim).** "while preserving the anomalous hysteresis behavior" (Abstract)

**Internal evidence.** Fig. 5a (seed, 300 K) shows an inverted centre like the direct sample. Both were measured the same way, so similarity across very different interfaces is also what an instrumental offset gives.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Magnet remanence (D-01).

**Standard practice.** As D-01 (P-16).

**Strongest reading.** The recorded seed loop also self-crosses.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 5a; C-001
- **Would settle it:** As D-01.
- **Summary:** The seed loop shows the same shape, which the same magnet artifact would produce.

### D-05: Horizontal loop shifts

**Claim (verbatim).** "the hysteresis loops are shifted along the applied field axis by approximately −1.7 Oe and −1.9 Oe for the direct growth and seed-layer samples, respectively. No detectable shift is observed along the magnetization axis." (p. 7)

**Internal evidence.** No uncertainty or method for the shift is given. Points in Fig. 5a are several to about 20 Oe apart, and remanent fields of order 10 Oe or more are reported for such magnets [C-001].

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Residual field; interpolation between sparse points; drift.

**Standard practice.** Calibrated field, fine steps, shift with uncertainty, field-cooling test (P-2, P-16).

**Strongest reading.** No shift is resolved.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a; C-001
- **Would settle it:** Fine-step minor loops with Pd reference, field-cooled with both signs.
- **Summary:** Shifts of under 2 Oe are below the unmeasured magnet offset and the spacing of the field points.

### D-06: Coupling persists at 110 K

**Claim (verbatim).** "the horizontal shift of the loops remains, indicating that the underlying interfacial coupling persists at lower temperature" (p. 7)

**Internal evidence.** No 110 K value is quoted. The 110 K direct loop spans about ±40 Oe with coarse points. A shift does not by itself identify an interfacial coupling without a field-cooling test.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Instrument offset.

**Standard practice.** Exchange-bias test with ±field cooling (P-5).

**Strongest reading.** None beyond the recorded loop.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Fig. 5a
- **Would settle it:** ±field-cooled loops.
- **Summary:** The 110 K shift is not quantified and is not distinguishable from field offset.

### D-07: No crossing at 110 K

**Check.** Fig. 5a and SI Figs. 2, 3 show no inversion at 110 K for either thick sample.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both 110 K loops are of ordinary sense.

### D-08: Thin-LSMO sample crosses at 110 K

**Claim (verbatim).** "Measurements performed on the heterostructure at 110 K (Figure 5(b)) confirm the presence of self-crossing loops." (p. 8, Fig. 5b)

**Internal evidence.** Fig. 5b shows an inverted centre; SI Fig. 4 shows the same at 200 and 10 K. Whether it is a sample property is D-01's question; the sentence reports the measurement.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** None that would change the verdict.

**Standard practice.** Nothing further needed for the verdict.

**Strongest reading.** Measurements performed on the heterostructure at 110 K (Figure 5(b)) confirm the presence of self-crossing loops.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Summary:** The recorded SQUID loops cross as described.

### D-09: Persistence down to 2 K

**Claim (verbatim).** "the behavior persists at the investigated temperature, as well as lower temperatures down to 2 K" (p. 8)

**Internal evidence.** SI Fig. 4 has 200, 110 and 10 K. No 2 K loop of the thin-LSMO sample is shown.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** None that would change the verdict.

**Standard practice.** Show the data (P-6).

**Strongest reading.** Recorded down to 10 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Fig. 4
- **Would settle it:** Add the 2 K loop or correct the text.
- **Summary:** SI Fig. 4 for this sample stops at 10 K.

### D-10: Bare LSMO is conventional

**Check.** Fig. 5c switches near ±10 Oe in the ordinary sense. One film, one temperature, thickness not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The one 110 K loop shown is of ordinary sense and roughly symmetric.

### D-11: Anomaly only in heterostructures

**Claim (verbatim).** "the self-crossing behavior is observed exclusively in heterostructures and not in standalone LSMO films" (Discussion, p. 9)

**Internal evidence.** The control is one film at 110 K on the SQUID. The thick heterostructures cross at 300 K on a different instrument mode and do not cross at 110 K, where the control was taken, so the control cannot discriminate for them. Inverted loops have been reported in a single LSMO film on STO at 300 K [C-004].

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Instrument offset; bare film with larger coercivity than the offset.

**Standard practice.** Control at identical temperature, instrument and field history (P-4).

**Strongest reading.** One bare film at 110 K did not cross.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5c; C-004
- **Would settle it:** Bare LSMO of matched thickness at 300 K in the same sequence.
- **Summary:** One bare film at 110 K, never at 300 K where the thick samples show the effect.

### D-12: Reproduced across platforms

**Claim (verbatim).** "the measurements are reproducible across multiple magnetometry platforms, including SQUID and VSM systems" (Discussion, p. 9)

**Internal evidence.** Methods (p. 3): thick heterostructures on PPMS-VSM; the bare film and thin-LSMO sample on MPMS SQUID. No overlay of one sample on both is shown. Both are superconducting-magnet instruments and share the remanence mechanism.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** None that would change the verdict.

**Standard practice.** Same piece on two instruments, one with a measured field (P-6, P-16).

**Strongest reading.** Crossing was seen on both instruments, on different samples.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3; Fig. 5
- **Would settle it:** Show one sample on both.
- **Summary:** Methods assign different samples to different instruments; no sample is shown on both.

### D-13: Field range limits remanence

**Claim (verbatim).** "the applied field range is limited, minimizing remanent field effects" (Discussion, p. 9)

**Internal evidence.** Loops sweep ±0.5 T (p. 3), and no remanence value is reported. In a 5 T MPMS, trapped fields of several Oe remain after sweeps of ±5 kOe ([C-001], Fig. 7a), and such an offset inverts loops whose true coercivity is a few Oe [C-001]; that is comparable to the switching fields here. The thick samples' PPMS magnet is not covered by that source.

**Literature.** Residual magnet fields need quantification and correction at low fields [C-001], [C-003].

**Alternatives.** None that would change the verdict.

**Standard practice.** Measured remanence for the exact sequence (P-16).

**Strongest reading.** A 0.5 T range gives a smaller offset than a 7 T range, but not a negligible one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-001
- **Would settle it:** Pd-standard measurement of the offset after ±0.5 T.
- **Summary:** No remanence was measured, and ±0.5 T (5 kOe) can leave several Oe of trapped flux, comparable to the switching fields.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 7 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-08, D-11, D-12, D-13
- Registry changes made in this phase: none
