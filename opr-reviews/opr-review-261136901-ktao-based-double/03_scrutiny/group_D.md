# Group D: Single-dot to double-dot crossover, Device D1

Passages re-read: pp. 5–6, p. 8; Fig. 3 (page rendered at 300 dpi with a pixel grid, and the embedded 570 × 310 data image).

Reviewer's slope readings from Fig. 3a. Axis calibration from the 300-dpi rendering: Vsg2 0.05 → 0.25 V spans 663 px (3315 px/V); Vsg6 0.0 → 0.4 V spans 427 px (1067.5 px/V); a pixel slope s converts to dVsg6/dVsg2 = −3.105 s. Steep family (e.g. dark line near Vsg2 ≈ 0.01–0.04 V, Vsg6 ≈ 0.20–0.34 V): s ≈ 1.1, slope ≈ −3.4. Shallow family (bright line near Vsg2 ≈ 0.19–0.32 V, Vsg6 ≈ 0.0–0.1 V): s ≈ 0.32, slope ≈ −1.0. Region I lines (upper right, Vsg2 ≈ 0.22–0.29 V, Vsg6 ≈ 0.3–0.4 V): s ≈ 0.27–0.29, slope ≈ −0.85 to −0.9. Readings are by eye and uncertain by roughly ±15 %.

### D-01: two line families with median slopes −3.25 and −0.99

**Check.** The reviewer's readings (≈ −3.4 and ≈ −1.0) agree with the stated medians. The fits, the number of lines fitted and the spread of slopes are not shown (P-2, P-14, P-20).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: assignment of the steep family to the left dot and the shallow family to the right dot

**Claim (verbatim).** "The left dot couples to SG2 about three times more strongly than to SG6. The shallower lines, with a lever-arm ratio close to one, are assigned to the right dot." (pp. 5–6)

**Internal evidence.** The assignment follows from geometry: SG2 is ~200 nm from the left dot, SG6 ~900 nm away and centred on the interdot barrier (p. 5). Two families with distinct slopes show two charge islands with different gate couplings. Nothing in the paper shows that these islands are the two intended dots in series in the current path: there is no bias spectroscopy, no charging energy for either island, no device image of D1, and no triple-point structure.

**Literature.** In a series double dot, current flows at triple points; full charge-transition lines become visible only through cotunneling, which is suppressed as barriers become opaque [C-009]. Full-length lines of both families (Fig. 3a) therefore imply appreciable cotunneling or a non-series geometry.

**Alternatives.** (i) One family from an unintended island (the paper itself invokes an accidental dot in S1, B-07), for example in a lead or barrier; (ii) two islands in parallel rather than in series; (iii) one island acting as a charge sensor for the other. None is excluded.

**Standard practice.** Bias spectroscopy at triple points and a device image showing gate positions relative to the dots (P-7, P-25).

**Strongest reading.** Two charge islands with gate-coupling ratios of about −3.3 and −1.0 are present; the steeper one couples more strongly to SG2. That they are the intended left and right dots in series is plausible but not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; pp. 5–6; C-009
- **Would settle it:** finite-bias spectroscopy at a crossing of the two families, showing bias triangles of a series double dot.

### D-03: one family in region I, two crossing families in region II

**Check.** Fig. 3a shows, in the upper right (region I), a set of roughly parallel lines, and elsewhere (region II) two crossing families that form parallelogram-shaped cells. The description matches the figure. Where region I begins is not defined, and its line slope is not reported; the reviewer reads ≈ −0.85 to −0.9.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: gate-tuned crossover from single-dot to double-dot behaviour

**Claim (verbatim).** "In a double quantum dot, a combination of side-gate and back-gate tuning reveals a crossover from single-dot to double-dot behavior." (Abstract; also pp. 6, 8)

**Internal evidence.** Fig. 3a is a map versus two side gates (Vsg2, Vsg6); the back gate is not varied in any D1 data shown, and the Results and Discussion describe the crossover as produced by "two side gates" (pp. 7–8). The abstract's "side-gate and back-gate tuning" therefore does not match the body (P-3). The crossover rests on the change from two crossing families (region II) to one family (region I). If the two dots merge, the merged dot's transitions should have a slope between those of the two families, −(αL2 + αR2)/(αL6 + αR6), i.e. between −0.99 and −3.25. The region-I lines read ≈ −0.85 to −0.9, close to, or slightly shallower than, the right-dot family. This does not exclude merging (lever arms change as the gates and the barrier change, and the readings are rough), but it also fits a simpler reading: the steep (left-dot) lines fade out in region I while the right-dot family continues. No charging energy, line spacing analysis or bias spectroscopy compares regions I and II (a merged dot should show a smaller addition energy).

**Literature.** van der Wiel et al. show the evolution from one large dot to a honeycomb as the central barrier is raised, with the honeycomb edges visible through cotunneling [C-009]; that is the standard demonstration, with the interdot coupling quantified from the triple-point splitting.

**Alternatives.** Loss of visibility of the left-dot transitions (e.g. its outer barrier opening so its lines broaden, or its transitions ceasing to affect the current) would also leave a single family. Not excluded.

**Standard practice.** A series of stability diagrams at stepped barrier-gate voltage, the triple-point splitting or interdot capacitance versus gate, and addition energies in both regimes (P-25).

**Strongest reading.** Raising Vsg2 and Vsg6 changes the D1 map from two crossing line families to a single family, consistent with a gate-tunable interdot barrier. That the single family belongs to a merged dot is not demonstrated, and the tuning shown uses two side gates, not the back gate.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; Fig. 3a; pp. 6–8; C-009
- **Would settle it:** the region-I line slope and spacing compared with the merged-dot expectation, plus bias spectroscopy in regions I and II.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04 (E-06), D-02 (C-02 indirectly)
- Registry changes made in this phase: none
