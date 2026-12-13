# Group F: Electric-field-induced transition

Re-read: p. 11–12, Experimental Section p. 14, Fig. 5a–f (viewed). References read: ref. 40 (C-006), ref. 28 (C-007).

### F-01: 5 µm channel with b along the current path

**Check.** Fig. 5b shows a ~5 µm gap between graphene contacts and a P5 polar plot consistent with b along the channel.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-02: Near-zero SHG at 0 V confirms an AFE-dominated initial state

**Claim (verbatim).** "The line-profile analysis shows a near-zero SHG intensity across the channel, confirming an initial centrosymmetric antiferroelectric-dominated state." (p. 11)

**Internal evidence.** Fig. 5c inset shows near-zero SHG across the channel. The same map shows strong SHG (up to ~10^4 a.u., log scale) in stripes of the same flake above and below the channel, so the device flake contains FE regions next to the dark channel. Near-zero SHG establishes a centrosymmetric (or SHG-inactive) channel; "antiferroelectric" rests on D-03; no Raman of the channel is shown.

**Literature.** None.

**Alternatives.** As in D-03.

**Standard practice.** Raman P1 of the channel before biasing.

**Strongest reading.** The channel region is SHG-dark at 0 V, bordered by SHG-bright regions.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Fig. 5c
- **Would settle it:** a P1 Raman map of the channel before and after biasing.

### F-03: SHG rises on sweeping to −21 V and decays on return

**Check.** Fig. 5d shows the 532 nm SHG line appearing and strengthening towards −21 V and persisting part of the way back before vanishing. The colour scale tops at 60 a.u.; the observation is as described. Sweep rate and dwell are not stated (P-23).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-04: Hysteresis consistent with a reversible field-driven AFE-to-FE transition

**Claim (verbatim).** "This pronounced hysteresis in SHG intensity, which is dependent on both Vbias magnitude and sweep direction, is consistent with a reversible, electric-field-driven AFE-to-FE phase transition in 2D NbOCl2." (p. 11)

**Internal evidence.** Fig. 5d–e show a thresholded, hysteretic, reversible SHG rise under negative bias only. The paper notes that this unipolar response "differs from the symmetric double hysteresis loop expected" (p. 12), so the data are only partly consistent with the proposed transition. No current–voltage data, leakage current, contact characterisation, sweep rate or number of cycles are given (P-23, P-33); one device is shown (P-17). The induced SHG peaks at ~45 a.u., while FE regions of the same flake reach ~10^4 a.u. in Fig. 5c (if the units are comparable, a fraction of a percent of the FE signal) (P-40).

**Literature.** Theory predicts a field-driven AFE→FE transition with a symmetric double P–E loop in a shear-strained AFE monolayer (C-006). Ion-migration switching in NbOCl2 occurs along c, with no hysteresis along b (C-007), which makes the paper's ion-migration alternative less likely for a b-axis device. Electrostatic gating alone can tune SHG in a 2D semiconductor by an order of magnitude without a structural transition (C-009, WSe2).

**Alternatives.** (1) Electric-field-induced SHG (χ(3)·E) from a built-in or contact field; simple EFISH has no threshold or hysteresis, which argues against it, but charge injection and trapping near an asymmetric contact could add both (C-008, unverified). (2) Carrier injection changing χ(2) or local symmetry (C-009). (3) Joule heating would push NbOCl2 toward its high-temperature SHG-silent phase (C-004), so it would lower, not raise, SHG; it is unlikely. (4) Ion migration (C-007, less likely along b). None is excluded by a measurement.

**Standard practice.** Simultaneous I–V; both polarities with symmetric contacts; dependence on sweep rate; Raman P1 under bias (P-23, P-33, P-37).

**Strongest reading.** A reversible, thresholded, hysteretic SHG response appears under negative bias in this device; it may arise from a field-driven AFE→FE transition, but its polarity dependence departs from that expectation and other mechanisms are untested.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c–f, p. 12; C-006; C-007
- **Would settle it:** in-situ Raman of P1 under bias showing P1L→P1H conversion, with simultaneous current measurement.

### F-05: No SHG below |Vmax| = 10 V; above it, hysteresis only for negative bias

**Check.** Fig. 5e–f show flat SHG (~3–6 a.u.) for |Vmax| ≤ 9 V and hysteretic loops from 11 V, on the negative side only; positive-bias maxima stay at background. As described.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-06: Positive correlation between Imax and Vmax when Vmax < 10 V

**Claim (verbatim).** "we find a robust positive correlation between Imax and Vmax when Vmax < 10 V." (p. 12)

**Internal evidence.** Fig. 5f is flat below 10 V (~3–6 a.u. for both polarities) and rises only above 10 V for negative bias, as the previous sentence of the paper also says ("No measurable SHG emission is observed for |Vmax| < 10 V"). The statement as written is inconsistent with the figure and with F-05; "> 10 V" (negative bias) would agree.

**Literature.** None.

**Alternatives.** A typographical error.

**Standard practice.** C-CONSISTENCY 1, 3 (P-12).

**Strongest reading.** Imax rises with |Vmax| above 10 V for negative bias.

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 5f; p. 11–12
- **Would settle it:** correcting the inequality and stating that the correlation holds for negative bias only.

### F-07: Threshold ~10 V, critical AFE-to-FE field ~20 kV/cm

**Claim (verbatim).** "These results indicate a threshold switching voltage of ~10 V, corresponding to a critical AFE-to-FE field of ~20 kV/cm" (p. 12)

**Internal evidence.** Recomputed: 10 V / 5 µm = 2 × 10^6 V/m = 20 kV/cm, as stated. The onset is between 9 and 11 V in Fig. 5f. This is a nominal average field; the paper itself proposes that the field "concentrates near one electrode" (p. 12), in which case the local field at the switching region is unknown and higher. No uncertainty is given (P-3). Calling it the critical AFE-to-FE field depends on F-04. "Ultralow" (Abstract) is relative; theory gives Ec < 0.01 V/Å (< 1 MV/cm) for the monolayer (C-006), so 20 kV/cm is not in conflict with it.

**Literature.** C-006.

**Alternatives.** Contact-dominated threshold (Schottky or tunnelling onset) unrelated to a bulk critical field.

**Standard practice.** Channel-length dependence of the threshold, which separates a bulk critical field from a contact effect.

**Strongest reading.** The SHG onset in this device is at |V| ≈ 10 V on the negative side, a nominal average field of ~20 kV/cm.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** F-04
- **Basis:** paper: Fig. 5f; p. 12
- **Would settle it:** the threshold measured in devices of several channel lengths with symmetric contacts.

### F-08: Ultralow field (~20 kV/cm) induces reversible SHG, consistent with AFE→FE switching

**Claim (verbatim).** "an ultralow electric field (~20 kV/cm) induces a reversible SHG response, consistent with switching from the centrosymmetric antiferroelectric state (SHG-silent) to the non-centrosymmetric ferroelectric state (SHG-active)" (Abstract)

**Internal evidence.** The reversible SHG response at a nominal ~20 kV/cm is shown (F-03, F-05, F-07). The abstract omits that the response appears for one polarity only and that the paper itself finds this unlike the expected AFE double loop (p. 12, and the Conclusion's "the origin of its polarity dependence remains to be clarified"). The induced SHG is small compared with that of FE regions of the same flake (F-04). The initial state is SHG-silent; that it is AFE rests on D-03.

**Literature.** C-006, C-007, C-009 as in F-04.

**Alternatives.** As in F-04.

**Standard practice.** As in F-04.

**Strongest reading.** A nominal ~20 kV/cm field induces a reversible, polarity-dependent SHG response from an SHG-silent NbOCl2 channel in one device.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-04
- **Basis:** paper: Fig. 5; p. 12
- **Would settle it:** as for F-04, in more than one device.

### F-09: Platform for "write-by-voltage, read-by-SHG" logic

**Claim (verbatim).** "These findings point to 2D antiferroelectric NbOCl2 as a promising platform for ultralow-power optoelectronic devices capable of electric-field-programmable nonlinear optical readout, which enables novel “write-by-voltage, read-by-SHG” logic operation." (p. 12)

**Internal evidence.** No power consumption, switching speed, endurance, retention or contrast ratio is reported; the response is volatile (it returns to zero at 0 V), which limits "write" operations; one device. The statement is an outlook too vague to test as written.

**Literature.** The same device concept is proposed theoretically in C-006.

**Alternatives.** Not applicable.

**Standard practice.** Device figures of merit with cycling.

**Strongest reading.** One device shows voltage-controlled SHG.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** F-08
- **Basis:** paper: Fig. 5; p. 12
- **Would settle it:** power, speed, contrast and cycling endurance measured on several devices.

## Group F summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-08 (G-06, G-08)
- Registry changes made in this phase: none
