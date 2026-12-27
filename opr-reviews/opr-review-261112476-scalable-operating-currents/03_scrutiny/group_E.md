# Group E: Field-free diode effect

Passages re-read: Sec. 2 (Ic criteria, field preparation), Sec. 3.3 (pp. 5–6), Fig. 5 (rendered at 250 dpi), Fig. 6 (rendered at 250 dpi), Table 1; Refs. [14], [15] (C-003, C-004), Hou et al. [6] abstract (C-008).

### E-01: Configuration I thresholds

**Claim (verbatim).** "In configuration I (θ = 90°), the positive-current branch develops voltage gradually, with Ic+ ≃ +0.25 mA at the 2 µV criterion. The negative-current branch remains nearly dissipationless until it switches abruptly at Ic− ≃ −1.8 mA." (Sec. 3.3, p. 5)

**Internal evidence.** In Fig. 5 the red curve (I) rises smoothly from ≈+0.25 mA to 0.4 mV at ≈+1.0 mA and is flat on the negative side until a vertical jump at ≈ −1.87 mA. Fig. 6(h) at 90° gives Ic^high ≈1.75 mA and Ic^low ≈0.27 mA, consistent. The 2 µV value is reached by extrapolation: the log–log data in Fig. 6(g) start at ≈5 µV, so the voltage noise floor is above the criterion (P-27, Q-1). The paper states this extrapolation procedure (Sec. 2).

**Literature.** Same phenomenology as the Mo2N/FePt devices of [14] (C-003).

**Alternatives.** Thermal drift between sweeps of opposite polarity would not produce a smooth branch on one side and an abrupt one on the other; contact heating would affect both polarities. The asymmetry is too large to be instrumental.

**Standard practice.** Pulsed four-terminal I–V with a stated criterion (P-17, P-18). Pulse repetition rate is not given; heating at the abrupt switch is not excluded, but it affects the switching current, not the existence of the asymmetry.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: Polarity reversal on magnetization reversal

**Claim (verbatim).** "Reversing the transverse remanent magnetization (configuration II, θ = 270°) interchanges the two branches and reverses the diode polarity." (Sec. 3.3, p. 5)

**Internal evidence.** In Fig. 5 the green curve (II) is the mirror of the red: gradual dissipation on the negative side from ≈ −0.25 mA and an abrupt switch at ≈ +1.9 mA. Same bridge, same geometry, only the preparation direction changed. Shown for W–N(28)/FePt only.

**Literature.** The same reversal is reported for Mo2N/FePt in [14] (C-003), and [15] gives a magnetostatic basis: the edge correction reverses with the remanent magnetization (C-004).

**Alternatives.** A geometric (edge or lead) asymmetry has a fixed sign and cannot reverse with the preparation direction. A residual applied field from the electromagnet would also follow the preparation direction; its size is not stated (P-26), but Fig. 4 shows that a 4.6 mT perpendicular field produces no rectification in the bare W–N, so a residual field alone is not a sufficient explanation.

**Standard practice.** Reversal is the key test in SDE work [2] (C-007), and it is done.

**Strongest reading.** As written, for W–N(28)/FePt.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-03: Near symmetry for M antiparallel to I

**Check.** Fig. 5 blue curve (III): small, roughly symmetric dissipation (tens of µV) on both sides and switching at ≈ −1.5 and +1.6 mA, so "nearly symmetric" holds. Fig. 6 shows the same suppression at θ = 0° for all three bilayers. Shown at θ = 180° for W–N(28)/FePt only.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-04: Magnetic origin

**Claim (verbatim).** "Together with the absence of detectable rectification in the single-layer W–N bridges (Fig. 4), these observations support a magnetic origin for the nonreciprocal response." (Sec. 3.3, p. 5)

**Internal evidence.** Three observations: sign reversal with the remanent magnetization on the same bridge (E-02), suppression when M ∥ I (E-03, Fig. 6 at 0°), and a continuous dependence on preparation angle for all three bilayers (Fig. 6). The single-layer control (D-02, D-03) adds that bare W–N of the same geometry does not rectify.

**Literature.** Consistent with [14], [15] (C-003, C-004) and with the general finding that SC/FM thin films show large field-free diode effects [6] (C-008).

**Alternatives.** (i) Geometric asymmetry, including both voltage leads on one side (Fig. 1(a)): excluded as the main source by the sign reversal. (ii) Residual field of the electromagnet: magnetic in any case, and not sufficient alone (Fig. 4 at 4.6 mT). (iii) Heating or instrumental offsets: would not reverse with θ. Nothing ordinary remains.

**Standard practice.** Control, reversal and angular dependence are all present (P-4, P-5, P-28). Quantifying the residual field is a good-to-have.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-05: Similar angular dependence in all three bilayers

**Check.** Fig. 6(c,f,i): η rises from ≈0–5% at θ = 0–10° to a plateau of ≈75–80% between 70° and 100° in all three samples, with error bars that grow at low angles where Ic^high and Ic^low are close. Fig. 6(b,e,h) show the opposite angular trends of the two thresholds. The scatter is compatible with the error bars (P-14). Angles beyond 110–120° are not measured.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-06: η ≈ 75–80%, Ic^high/Ic^low ≈ 7–9

**Claim (verbatim).** "Maximum efficiencies of approximately 75–80% are obtained near the perpendicular configuration, corresponding to critical-current ratios Ic^high/Ic^low of approximately 7–9." (Sec. 3.3, p. 6)

**Internal evidence.** From the quoted thresholds (E-07): η = (0.35 − 0.05)/0.40 = 75%, (0.95 − 0.10)/1.05 = 81%, (1.8 − 0.25)/2.05 = 76%; ratios 7.0, 9.5, 7.2. Fig. 6(c,f,i) plateaus agree (≈76%, ≈79%, ≈76%). The ratio for W–N(24) is slightly above the stated 7–9. The value rests on Ic^low, which is extrapolated to 2 µV below the plotted data (data start at ≈3–5 µV in Fig. 6(a,d,g)). Reading Fig. 6(a) for W–N(18)/FePt at θ = 90°, a 5 µV criterion inside the data would give Ic^low ≈ 0.05–0.06 mA and η ≈ 70–75%; for W–N(28) the change is a few percent. The efficiency is therefore criterion-dependent at the ±5% level, most for the thinnest bilayer (P-11, P-27).

**Literature.** Comparable to the ≈85% of Mo2N/FePt [14] (C-003), and above the 65% reported for EuS/V in [6] (C-008).

**Alternatives.** A different criterion changes the number, not its order of magnitude; the ratio of nearly an order of magnitude between thresholds is robust.

**Standard practice.** The criterion and procedure are disclosed (P-2). Stating the noise floor and showing η for more than one criterion would be good practice.

**Strongest reading.** As written, at the stated 2 µV extrapolated criterion; within the measured voltage range, η is ≈70–80%.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-07: Thresholds and windows vs thickness

**Claim (verbatim).** "At 3 K and θ = 90°, Ic^high is approximately 0.35, 0.95, and 1.8 mA ... The corresponding values of Ic^low are about 0.05, 0.10, and 0.25 mA. The corresponding current windows ... are approximately 0.30, 0.85, and 1.55 mA." (Sec. 3.3, p. 6)

**Internal evidence.** Read from Fig. 6(b,e,h) at 90°: Ic^high ≈0.34, ≈0.95, ≈1.75 mA; Ic^low ≈0.05, ≈0.11, ≈0.27 mA. Windows 0.30, 0.85, 1.55 mA follow by subtraction; 1.55/0.30 = 5.2, the "factor of about five" of Sec. 4. The abstract's "from about 0.3 to 1.55 mA" agrees (P-8). Error bars are shown in the figure, not given in the text (P-3). One bridge per sample is shown (G-06).

**Literature.** Not needed.

**Alternatives.** None for the values themselves; their interpretation is F-04.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-08: Ic^high comparable to single-layer self-field Ic

**Check.** 0.95 vs 1.12 mA (85%) and 1.8 vs 1.55 mA (116%). "Comparable" is fair. The bilayer W–N(28) exceeds its single-layer reference despite a Tc ≈ 0.5 K lower, which suggests the magnetic texture also suppresses the edge-entry limit for this polarity; the paper does not comment (Q-9).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-09: Reversal and angular control across all three thicknesses

**Claim (verbatim).** "The response is controlled by the remanent magnetic configuration of FePt: it is maximized when the magnetic preparation field is perpendicular to the transport current, strongly suppressed for parallel alignment, and reversed upon reversal of the remanent magnetization." (Sec. 4, p. 8, following "Across the three W–N thicknesses investigated"; the abstract says the same)

**Internal evidence.** Maximum near 90° and suppression at 0°: shown for all three (Fig. 6). Reversal of polarity (θ = 270°) and near symmetry at θ = 180°: shown only for W–N(28)/FePt (Fig. 5). Fig. 6 covers 0–110° or 0–120° and contains no reversed-magnetization data for W–N(18)/FePt or W–N(24)/FePt.

**Literature.** Reversal is reported in the related Mo2N/FePt and NbN/FePt systems (C-003, C-004), so it is expected, but expectation is not evidence for these two devices.

**Alternatives.** None that would stop reversal in thinner films, but the thinnest bilayer has a broadened transition (C-05), so its behaviour cannot simply be assumed.

**Standard practice.** In SDE reports, sign reversal is shown for each device for which the effect is claimed (P-28).

**Strongest reading.** All three bilayers show maximum rectification near θ = 90° and strong suppression at θ = 0°; reversal with magnetization reversal is shown for W–N(28)/FePt.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Fig. 6; Sec. 4 p. 8
- **Would settle it:** I–V curves at θ = 270° (and 180°) for W–N(18)/FePt and W–N(24)/FePt.

## Group E summary

- Verdicts: 8 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-06, E-07 (F, G groups), E-04 (G-01), E-09 (G-07)
- Registry changes made in this phase: E-09 text changed from the abstract sentence to the Sec. 4 sentence that applies it to all three thicknesses (the abstract sentence remains covered by E-02, E-03, E-05 and E-09).
