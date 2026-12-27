# Group F: Double dot D2

### F-01: Two line families in D2

**Claim (verbatim).** "nearly horizontal lines with dVBG/dVSG ≈ −0.036 V/mV, which we assign to the larger QDR, and steep lines with slopes between −0.50 and −0.65 V/mV" (p. 7)

**Internal evidence.** Read from Fig. 4d: horizontal slopes about -0.035, -0.037, -0.054; steep about -0.66, -0.50, -0.46 V/mV (reading uncertainty about 0.01 and 0.03). Overlaying the points on panel c, most follow visible ridges, but the upper points of the leftmost steep line above 39.2 V have no clear ridge under them. Further horizontal lines near 41-43 V are not analysed. No point-picking rule is given.

**Literature.** Not applicable.

**Alternatives.** Lines from other objects (disorder states).

**Standard practice.** Fit uncertainties (P-3).

**Strongest reading.** One weakly and one strongly side-gate-coupled family exist, with slopes differing by about an order of magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d
- **Would settle it:** Per-line slopes with uncertainties and the picking rule.
- **Summary:** Two families exist; the third horizontal line and one steep line fall outside the quoted values.

### F-02: Assignment of families to the two islands

**Claim (verbatim).** "nearly horizontal lines with dVBG/dVSG ≈ −0.036 V/mV, which we assign to the larger QDR, and steep lines with slopes between −0.50 and −0.65 V/mV, which we assign to the smaller QDL." (p. 7)

**Internal evidence.** Periods read from Fig. 4d: steep lines 3.3 mV in Vsg, so Csg(L) = e/dV = 1.6e-19 C / 3.3e-3 V = 49 aF. Horizontal lines 0.87 V in Vbg, i.e. 24 mV in Vsg at 0.036 V/mV, so Csg(R) = 6.7 aF; ratio about 7 (period includes level spacing). Fig. 4b (scale bar) puts the side gate about 430 nm from two islands about 100 nm apart, which by distance alone would give nearly equal coupling. The paper calls QDL "smaller" and QDR "larger" although no unequal design is stated.

**Literature.** Gate capacitances from line periods follow [C-002].

**Alternatives.** The steep family comes from an unintended dot nearer the side gate, or one family is from a disorder state; screening by QDL of the gate field could also contribute.

**Standard practice.** A layout to scale and a check of series coupling (P-15).

**Strongest reading.** Two charge centres with very different side-gate couplings are seen.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,d
- **Would settle it:** Anticrossings or triple-point conductance between the two families, or a second side gate on the far side.
- **Summary:** Side-gate coupling differs about sevenfold although the drawn islands are nearly equidistant from the gate.

### F-03: Independent control of occupations

**Check.** Slopes differing by about 10-18 times make the lever-arm matrix well conditioned, so two voltages set the two occupancies, whatever the absolute offsets and whichever objects the families belong to.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Two very different slopes give two independent combinations of gate voltages.

### F-04: Empty double dot and filling from zero

**Claim (verbatim).** "so we assign the lower-left region to (NL, NR) = (0, 0); the two dots are therefore filled with one electron at a time starting from empty." (p. 7)

**Internal evidence.** The conductance falls steadily from upper right to lower left (Fig. 4c) and the empty region is at the noise floor. The window stops at Vsg = 3 mV and Vbg = 36 V. No charge sensor, bias spectroscopy, addition-energy jump or wider sweep is shown; D2 was measured at 12 T only.

**Literature.** Hanson et al. [C-001] state that lowering the electron number with gates lowers the tunnel coupling, and the current can become unmeasurable before the few-electron regime; charge sensors are used to fix the number.

**Alternatives.** Transitions continue at lower voltages with barriers too opaque to give measurable conductance.

**Standard practice.** Charge sensing, or evidence that tunnel coupling stays finite beyond the last line, for example several line periods of clear signal with no transition (P-14). The paper has some support here: horizontal lines stay visible to Vsg = 3 mV with no steep line crossing them left of the first one (about 1 to 2 steep-line periods of 3.3 mV), and steep lines stay visible below 38 V with no horizontal line (about 3 periods of 0.87 V). This is suggestive. It does not exclude a barrier of the other island closing, because the signal there is weak and a series device needs both islands to conduct.

**Strongest reading.** Narrower form: gates step the device through successive transitions of two charge centres, and no further transition is detected over the measured window, consistent with (0,0). The labels are occupancies relative to the lowest transitions seen.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d; C-001
- **Would settle it:** A charge sensor, or the same map over a much wider negative range with compensating barrier tuning.
- **Summary:** The empty state is consistent with the data but not established without charge sensing or a tunnel-coupling check.

### F-05: (1,1), (2,0), (0,2) for singlet-triplet qubits

**Claim (verbatim).** "Gating is able to tune through electron occupancies (NL,NR) that include (1,1), (2,0), and (0,2) in a second double quantum dot device which is relevant for singlet-triplet qubits." (abstract; p. 8)

**Internal evidence.** The regions are drawn between straight-line fits and their extensions. p. 8 states the interdot segments are not resolved, so no (1,1)-(0,2) or (2,0)-(1,1) transition is observed. The data are at 12 T, where the two-electron ground state (singlet or triplet) is not discussed; the abstract omits the field.

**Literature.** Singlet-triplet operation relies on the interdot (1,1)-(0,2) transition and Pauli blockade [C-001].

**Alternatives.** Offsets N0 in either dot shift every label.

**Standard practice.** Charge sensing and finite interdot tunneling (P-14, P-15).

**Strongest reading.** Narrower form: gates reach three charge configurations that differ by one electron transfer between the two centres, with absolute offsets consistent with but not shown to be zero.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-04
- **Basis:** paper: Fig. 4d, p. 8; C-001
- **Would settle it:** Absolute charge calibration and a measured (1,1)-(0,2) interdot transition.
- **Summary:** Labels depend on the unestablished (0,0), and no interdot transition or spin blockade links the states.

### F-06: Weakly coupled limit

**Check.** The two families cross without resolved displacement, which is the weak mutual-capacitance limit [C-002]. It does not show that the two centres are in series; the paper does not say how long single-dot lines arise in a series device (cotunneling would be needed).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Straight lines cross with no resolved anticrossing.

## Group F summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-04
- Registry changes made in this phase: none
