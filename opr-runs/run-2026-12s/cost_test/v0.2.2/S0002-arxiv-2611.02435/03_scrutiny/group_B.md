# Group B: Hermitian reference circuit (lambda = 0.1)

### B-01: lambda = 0.1 lies in the quadrupole phase

**Check.** lambda = 0.1 < sqrt(2); nominal f_c = 0.7766 MHz recomputed from C1 = 100 nF, C2 = 10 nF, L1 = 200 nH (printed 0.777). Fig. 1b point A is in the quadrupole region. The statement rests on A-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** lambda = 0.1 is below the stated critical ratio.

### B-02: Corner-dominated map in the Hermitian reference

**Claim (verbatim).** "concentrated at the corners with unequal amplitudes, consistent with the predicted Hermitian corner modes." (p. 3; Fig. 2f)

**Internal evidence.** Fig. 2f (300 dpi crop, scale 0-900 ohm): three corners at ~850-900 ohm, one corner (bottom-left) ~150 ohm, all other nodes below ~10 ohm. The spectrum (Fig. 2c) shows the measured feature at omega/omega_c = 1.080 (ln Z ~ 8.0), while theory has its sharp resonance near 1; the paper states this and attributes shifts to tolerances and parasitics (p. 3, S6). Fig. 4a, measured at omega_c itself, shows a corner pattern too, with one corner ~150 ohm and another ~100 ohm.

**Literature.** Corner modes in topolectrical circuits are the standard demonstration (the paper cites [30]; opened in Phase 7, C-006: corner modes "appear as topological boundary resonances in the corner impedance profile of the circuit").

**Alternatives.** Component tolerance (4%) can make corner amplitudes unequal and shift frequencies; a corner node has fewer admittance paths and so a larger baseline |Z|. Fig. 2f shows the other nodes ~ 0 on this scale, so a purely coordination-number effect is not what is plotted. The paper itself calls the amplitudes unequal.

**Standard practice.** One measurement of one board; no repeat. A reference of this kind needs only to show that the corner response exists (P-20 is noted, not required here).

**Strongest reading.** The Hermitian lambda = 0.1 board shows a corner-dominated impedance response, with unequal corner amplitudes (factor ~6 between the largest and smallest), at a frequency ~8% above the theoretical resonance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, 2f; Fig. 4a
- **Summary:** The map shows corner-dominated response as stated, with the unequal amplitudes and frequency offset the paper itself notes.

### B-03: Edge- and bulk-dominated maps

**Check.** Fig. 2d, 2e (edge-dominated) and 2g (bulk-dominated) show the stated patterns on independent colour scales (0-100, 0-25, 0-18 ohm); the amplitude differences with Fig. 2f (up to 900 ohm) are consistent with the corner mode being the strongest feature. The assignments "edge" and "bulk" are by eye; no criterion is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The maps show the described edge and bulk responses.

## Group B summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
