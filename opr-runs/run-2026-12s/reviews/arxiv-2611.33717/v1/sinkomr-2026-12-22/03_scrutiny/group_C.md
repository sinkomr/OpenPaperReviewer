# Group C

### C-01: Transition temperature

**Check.** Fig. 1f shows the midpoint near 7.65 K with a narrow step.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly by R(T).

### C-02: Zero-applied-field asymmetry at 0°

**Claim (verbatim).** "A clear asymmetry is observed, ... demonstrating a pronounced SDE." (p. 5, Fig. 1g)

**Internal evidence.** Fig. 1g: Ic+ ≈ 11.2 mA, |Ic-| ≈ 9.8 mA; Fig. 2i: ΔIc = 1.2 mA, η = 5.7 %. The two figures agree within reading error and one sweep's scatter.

**Literature.** Zero-field diode effects in superconductor/ferromagnet hybrids are reported [C-010].

**Alternatives.** A residual magnet field would also give an asymmetry (P-8); that bears on the word field-free (G-01), not on the measured asymmetry at zero set field.

**Standard practice.** No Ic criterion, sweep rate or repeated sweeps are given (P-10).

**Strongest reading.** At zero applied (set) field the 0° device has unequal critical currents.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1g, 2a, 2i
- **Summary:** The asymmetry at zero set field is visible in two figures.

### C-03: Origin in switching, not retrapping

**Check.** Fig. 1g: retrapping currents (about 1.4 mA) coincide for both polarities while switching currents differ by about 1.4 mA. With Ir about 12 % of Ic the retrapping branch is set by self-heating, so this is the expected reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Equal retrapping and unequal switching currents are shown.

### C-04: Antisymmetry in applied field

**Claim (verbatim).** "∆�� is approximately antisymmetric with respect to the applied magnetic field, which is a characteristic signature of SDE" (p. 6, Fig. 2h)

**Internal evidence.** Fig. 2h does not show ΔIc antisymmetric about H = 0: an odd function would vanish at H = 0, yet the 0° and 180° traces are near their extremes there (+1.2 and -1.5 mA). The traces cross zero near H ≈ -4 Oe and are roughly odd about that point. In Fig. 2a-g both Ic(H) peaks centre at negative field for all seven devices, mirror-axis devices included (read ±1 Oe).

**Literature.** In the edge-barrier picture ΔIc is odd in the local edge field and zero when it vanishes [C-001]. Remanent magnet fields are a known source of error at nominal zero [C-007].

**Alternatives.** A common offset of about -4 Oe can come from the magnet remanence after the +1 T initialization, trapped flux, or the CoPt stray field itself. Nothing shown separates them.

**Standard practice.** Field history and a zero-field calibration are needed (P-8).

**Authors' reply.** At fixed magnetization a field-free diode cannot be odd in H; the exact relation is ΔIc(+H,+M) = -ΔIc(-H,-M), which the paper states (p. 13). Correct, and it shows that the sentence on p. 6 needs rewording. The field-free result does not rest on it: Fig. 5c,e give opposite ΔIc after current writing with no applied field.

**Strongest reading.** ΔIc(H) is approximately antisymmetric about H ≈ -4 Oe, not about zero applied field.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2a-h; C-001
- **Would settle it:** The same sweeps with a calibrated field axis (for example a Nb reference or Hall sensor in the same field history).
- **Summary:** The plotted ΔIc is large at H = 0 and odd about -4 Oe instead.

### C-05: Angular selection and 60° reversal

**Claim (verbatim).** "The signed diode response is allowed along low-symmetry directions, nearly quenched along mirror-symmetric axes and sign-reversed by a 60° crystal rotation." (p. 3, Fig. 2)

**Internal evidence.** Fig. 2a-h and 2i: separated branches at 0, 60, 120, 180°; near coincidence at 30, 90, 150° (|ΔIc| ≤ 0.3 mA at H = 0, compared with 0.85-1.5 mA). Signs alternate between 0/120° and 60/180°. Mirror-axis traces still reach about ±0.6 mA at some fields.

**Literature.** The pattern follows the mirror geometry reported for this material [C-002].

**Alternatives.** A uniform polar vector (stray field, gradient) gives cos θ and cannot produce these signs. Random edge defects could give any single sign, but are unlikely to give this whole pattern. 180° is the 0° axis with current reversed, so it is a weaker independent test.

**Standard practice.** Number of devices per angle is not stated (P-7).

**Strongest reading.** The measured devices show the allowed, quenched and sign-reversed directions stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-i
- **Summary:** Seven orientations follow the expected sign and zero pattern.

### C-06: Threefold dependence of ΔIc and η

**Claim (verbatim).** "both quantities display a pronounced threefold angular dependence" (p. 6, Fig. 2i,j)

**Internal evidence.** Fig. 2i,j values: ΔIc +1.2, -0.05, -0.9, -0.3, +0.85, +0.15, -1.5 mA; η recomputed from Fig. 2 currents agrees (0°: 1.2/21.0 = 5.7 %). The red curves run from about +1.0 to -1.23 mA (+5.0 to -5.7 %): they carry a constant offset and are not exactly 120° periodic, which ΔIc ∝ cos 3θ (p. 14) does not allow. Fit function and uncertainties are not given (P-2, P-4).

**Literature.** No outside source needed.

**Alternatives.** Magnitude spread (0.85 to 1.5 mA) can be device-to-device variation; Ic itself varies from about 10 to 13 mA between devices.

**Standard practice.** Error bars and the stated fit function would be expected.

**Strongest reading.** An alternating, threefold sign pattern; the amplitudes are not measured to better than a few tenths of a mA.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2i,j
- **Summary:** The alternating pattern is evident; the fitted curve is only a guide.

### C-07: Symmetry of CoPt governs the SDE

**Claim (verbatim).** "it demonstrates that the emergence and polarity of the SDE are governed by the intrinsic C3v symmetry of CoPt" (p. 8)

**Internal evidence.** The threefold sign pattern (C-05) and its match to the SOT pattern of CoPt films (Fig. 1e) support a crystallographic origin. The 8 nm replicate is not available.

**Literature.** The 3m interface symmetry of Co platelet/Pt is reported [C-002].

**Alternatives.** Edge damage from milling or substrate steps varies with orientation but would not be expected to reverse regularly every 60°.

**Standard practice.** Replicate devices at some angles would make the word demonstrates secure (P-7).

**Strongest reading.** The diode's presence and sign correlate with crystal orientation in the manner C3v requires.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1e, 2i; C-002
- **Summary:** The sign pattern is hard to explain without crystal symmetry.

### C-08: 8 nm CoPt replicate

**Check.** Supplement not supplied and not found (no arXiv ancillary files, no published version).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Figs. S8, S9.
- **Summary:** Replicate data are only in the unavailable supplement.

### C-09: Nb control

**Check.** Supplement not supplied and not found (no arXiv ancillary files, no published version). The text also places this control on a Si substrate, not on MgO.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Fig. S12 with Ic(H) traces.
- **Summary:** Control data are only in the unavailable supplement.

### C-10: Geometry excluded by the control

**Check.** Supplement not supplied and not found (no arXiv ancillary files, no published version). A Nb/Si film does not reproduce the MgO/CoPt patterning, so even with the figure it would exclude geometry only partly. The angular alternation in Fig. 2 argues separately against random fabrication asymmetry.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Fig. S12, and ideally a Nb/MgO(111) control patterned at the same angles.
- **Summary:** Rests on the unavailable Fig. S12.

## Group C summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: see registry
- Registry changes made in this phase: none
