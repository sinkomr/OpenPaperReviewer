# Phase 3: Group B, Gate control

### B-01: Gate suppression window of NW1

**Claim (verbatim).** "The switching current begins to be suppressed from Vsg,onset ≈ 30 V and diminishes at Vsg,offset ≈ 40 V (indicated by arrows)." (Sec. 3A, p. 3, Fig. 2b)

**Internal evidence.** Onset 29.8-30 V agrees with Table 3. Table 3 puts saturation at 37.8 V, and the Zenodo sweep has Isw = 40 uA already at 39.1 V [C-005]. 'Diminishes' also suggests Isw goes to zero; it stops at 37.5 uA.

**Literature.** Gate suppression of this kind is widely reported [C-002].

**Alternatives.** Saturation at the retrapping current (B-04).

**Standard practice.** Threshold criterion stated (0.05 V); adequate.

**Strongest reading.** Suppression from about 30 V to a floor of 37.5 uA reached at about 38 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b, SI Table 3; C-005
- **Would settle it:** Quote the Table 3 value in the main text.
- **Summary:** Onset agrees; offset is 37.8 V to a finite floor, not 40 V to zero.

### B-02: Leakage rises where Isw is suppressed

**Check.** All three gates show leakage rising to the nA range where Isw falls; the pattern matches the leakage correlation reported in [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b, SFig. 2
- **Summary:** Seen on all three gates.

### B-03: Plateau scatter attributed to thermal fluctuations

**Claim (verbatim).** "Since the temperature is only approximately 1/3 of the critical temperature, thermal fluctuations can be observed [40] and explain small scattering on the Isw − Vsg plateau, whereas imperfect electrical isolation of the setup could also play a role." (Sec. 3A, p. 3)

**Internal evidence.** The plateau has isolated downward events of up to about 100 uA (about 30% of Isw on NW1, about 40% on NW2), not only small jitter. No switching statistics are shown.

**Literature.** Thermally activated switching of nanowires is established in general; [40] is a textbook and was not opened.

**Alternatives.** Electrical transients on the gate or bias lines (which the sentence itself mentions), phonons from leakage, trapped flux.

**Standard practice.** Switching-current histograms at fixed gate voltage (P-11).

**Strongest reading.** The plateau has stochastic premature switching of unidentified cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, SFig. 2b-d
- **Would settle it:** Repeated Isw histograms at Vg = 0 with filtered and unfiltered lines.
- **Summary:** Large isolated dips are not shown to be thermal; no statistics.

### B-04: Suppression floor attributed to He cooling

**Claim (verbatim).** "the relatively large value is associated to the strong cooling power of the liquid helium." (SI p. 2)

**Internal evidence.** The floor Is,sup = 37.5 uA on two wires equals the retrapping currents (35 and 37 uA, Table 2). Below the retrapping current a self-heated normal state cannot persist, so a voltage-threshold 'Isw' cannot read lower than Ir whatever the gate does.

**Literature.** Self-heating retrapping is standard.

**Alternatives.** The floor is the retrapping (measurement) floor. He cooling sets Ir, so the two readings are related, but the floor says nothing separate about residual superconductivity under the gate.

**Standard practice.** Compare with Ir explicitly; measure with pulsed bias.

**Strongest reading.** Measured Isw saturates at the retrapping current.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Tables 2 and 3
- **Would settle it:** Pulsed-bias or low-bias resistance measurement above Vg,offset.
- **Summary:** The floor coincides with the retrapping current, which the paper does not say.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
