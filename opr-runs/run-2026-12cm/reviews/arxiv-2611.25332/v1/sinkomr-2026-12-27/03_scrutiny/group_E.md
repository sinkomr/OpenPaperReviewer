# Group E: Interpretation

### E-01: depleted gate couples near its edge only

**Check.** With the 2DEG removed under the gate, the nearest electrons are along the depletion boundary, so a much smaller capacitance is expected. As an order of magnitude, 58 fF over a boundary of 50 + 20 + 50 = 120 µm corresponds to a strip C d/(εL) ≈ 0.7 µm wide, which is plausible; the 58 fF itself rests on D-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ordinary electrostatics, at a plausible scale.

### E-02: above pinch-off the whole gate area couples

**Claim (verbatim).** "In contrast, for Voff > Vpinch-off , the 2DEG remains beneath the gate, allowing capacitive coupling to the 2DEG beneath the entire gate area, resulting in a larger effective capacitance." (p. 4)

**Internal evidence.** The paper cites the agreement of D-02. Its data also show a low-frequency A C_g of about 630 fF, eleven times the depleted value and far above what a sub-micrometre edge strip would give (about 15 fF for 1 µm), if A is near 1.

**Literature.** In the cited edge-plasmon treatment the relevant width is that of the edge channel [C-001], and in a gated sample it is set by the innermost incompressible strip (ref 9, abstract) [C-002].

**Alternatives.** Coupling to a strip at the edge only; coupling to a bulk that is partly compressible, which would depend on filling factor and frequency. C_g in Fig. 3(c) scatters between 420 and 870 fF with no clear filling-factor pattern.

**Standard practice.** Explain how charge reaches the interior of a gated quantum Hall region at these frequencies (P-10).

**Strongest reading.** With the 2DEG present the coupling is much larger and involves far more than an edge strip; that the whole gate area takes part is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 3(a), (c); C-001; C-002
- **Would settle it:** gates of different widths toward the bulk, or imaging of the charge response under the gate.
- **Summary:** A large coupling beyond an edge strip is measured; uniform whole-area coupling in a quantum Hall state is not shown.

### E-03: the capacitance difference explains both observations

**Claim (verbatim).** "This difference of Cg explains the change in the frequency dependence as Voff crosses the pinch-off voltage [Fig. 3(a)] and the transition between first-derivative-like and proportional responses observed in the time-domain measurements [Fig. 2(d)]." (p. 4)

**Internal evidence.** A smaller coupling time constant below pinch-off does give a linear spectrum and a shorter differentiating response, and a larger one a saturating spectrum. No time-domain calculation is shown.

**Literature.** The two limits are those of a capacitive coupling [C-001].

**Alternatives.** At the fitted τ ≈ 8.7 ns a 5 ns pulse is not in the proportional limit (B-07). The size of the difference rests on D-06.

**Standard practice.** Compute the predicted waveforms and overlay them (P-12).

**Strongest reading.** A change in the coupling time constant A C_gZ0 can account qualitatively for the change from a saturating to a linear spectrum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(d), 3; p. 2 settings
- **Would settle it:** model waveforms for the measured input pulse compared with both traces.
- **Summary:** The spectral change follows qualitatively; the time-domain transition is not calculated.

### E-04: −0.1 V anomaly from drive-dependent capacitance

**Claim (verbatim).** "This behavior is considered to be because Cg changes significantly with the excitation voltage applied to the gate." (p. 4)

**Internal evidence.** The stated drive is 20 mV into 50 Ω and 40 mV open circuit. From −0.1 V, a 40 mV amplitude reaches −0.14 V, short of the stated pinch-off of about −0.15 V. C(V) may well vary before pinch-off, but no drive-power dependence is shown.

**Literature.** None cited.

**Alternatives.** The normalisation: T_ohmic at −0.1 V has a different shape from the other above-pinch-off curves (Fig. 2(a)), and T_gate there is larger (Fig. 2(b)); or a coupling not described by a single pole at any bias.

**Standard practice.** Repeat at lower power and show linearity (P-13).

**Strongest reading.** The −0.1 V data are not described by Eq. (3); the cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 2, 4
- **Would settle it:** the −0.1 V spectrum at several input powers.
- **Summary:** A mechanism proposed without a power-dependence test.

### E-05: a single equivalent circuit describes both regimes

**Claim (verbatim).** "We show that these changes can be described by a single equivalent circuit model with different effective gate-2DEG capacitances on either side of the pinch-off voltage." (abstract)

**Internal evidence.** At +0.4 V, Eq. (4) with two free parameters per field follows T_r closely at 1–4 T and departs at 5 T (Fig. 3(b)). At −0.4 V a straight line fits, which fixes only A C_g (Fig. 3(d)). −0.1 V, above the stated pinch-off, is not described (Fig. 3(a)). Other above-pinch-off offsets are not fitted by field.

**Literature.** The form is the lumped limit of ref 20 [C-001].

**Alternatives.** A two-parameter saturating curve can follow a saturating ratio without the circuit being right: the normalisation does not follow from the circuit (C-04), the lumped form is used beyond small phase (C-06), and the split below pinch-off is assumed (D-06). The distributed form fits worse, which speaks for the single pole as a description.

**Standard practice.** One model applied to the raw transmissions at all biases, including phase and time domain (P-9, P-11, P-12).

**Strongest reading.** The ratio T_gate/T_ohmic follows a single-pole high-pass form at +0.4 V (best at 1–4 T) and its linear limit at −0.4 V, with a coupling time constant about eleven times smaller in the second.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04, C-06
- **Basis:** paper: Eqs. (2)–(4), Fig. 3; C-001
- **Would settle it:** a joint fit of one circuit, gate and ohmic paths included, to complex transmission at all biases.
- **Summary:** An empirical single-pole description holds at the two fitted biases; the circuit interpretation is not established.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
