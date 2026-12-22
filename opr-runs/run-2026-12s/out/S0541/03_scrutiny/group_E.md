# Phase 3: Group E, Inverted-arc device

### E-01: IS and IMVS arcs of the third device

**Check.** Fig. 4b,c: both show a large arc and a small inverted one (251 Hz, 398 Hz). The IMVS dip is about 0.25 Ω cm², 6 % of the arc, with visible structure above the scatter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both features are visible in the direct measurements.

### E-02: The low-frequency process acts on recombination

**Claim (verbatim).** "the presence of this arc excludes it and indicates that the low-frequency process acts on recombination."

**Internal evidence.** IS falls by ≈0.45 Ω cm² and IMVS by ≈0.25 Ω cm²; aη × ΔZ = 0.73 × 0.45 ≈ 0.33, the same size (recomputed). The independent reconstruction from IS and IMPS does not show the inversion (B-05).

**Literature.** Ref. 19 [C-002] interprets an inductive branch as an added recombination path.

**Alternatives.** A series-path change would leave IMVS flat. Drift during the IMVS sweep could mimic a small loop; no repeat is shown.

**Standard practice.** Repeat sweeps in both directions would help (P-10).

**Strongest reading.** The process changes the internal (parallel) response, not only the series path.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c
- **Summary:** The inverted IMVS arc excludes a purely series-path process.

### E-03: The process is ionic

**Claim (verbatim).** "the low-frequency process was also associated with ionic migration in the perovskite"

**Internal evidence.** The only evidence is the 0.6 ms time scale. The Results say the time scale "does not exclude ionic involvement" and "Whether ionic or not" (p. 18); the abstract and conclusions state it as ion-related. The other two devices have ionic-attributed times of 36-216 ms.

**Literature.** Ref. 19 [C-002], read in preprint form, attributes inductive behaviour to ions with time constants of about 0.1-100 s, not sub-millisecond. The abstracts of refs 10 and 37 [C-011, C-012] state no millisecond value. The paper itself says (p. 21) the ion-related assignment rests on characteristic times and previous work; the abstract and §4 drop the "Whether ionic or not" caveat.

**Alternatives.** Electronic trapping or charge-transfer delays can give inductive features at these times; no measurement tests this.

**Standard practice.** A temperature or bias series (P-5).

**Strongest reading.** Ionic involvement is possible and not excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.4 p. 18; §4 p. 22; C-002
- **Would settle it:** Measure the arc against temperature to obtain an activation energy.
- **Summary:** Body text leaves it open; abstract and conclusions assert it.

### E-04: An additional recombination pathway

**Claim (verbatim).** "here it generated an additional recombination pathway, increasing total recombination"

**Internal evidence.** Circuit 4e adds RionL in parallel with Rrec; the recombination resistance falls from 5.7 to 5.36 Ω cm² (6 %). At DC open circuit the total recombination rate equals photogeneration, so what increases is the small-signal recombination conductance.

**Literature.** Ref. 19 [C-002] uses the same branch for a surface recombination path.

**Alternatives.** An ion-induced change of the existing pathway gives the same circuit; the paper notes in §2.1 that a recombination-type response need not change recombination coefficients.

**Standard practice.** Circuit uniqueness not tested (P-11).

**Strongest reading.** The low-frequency response behaves as a lowered recombination resistance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e; C-002
- **Would settle it:** Luminescence yield against frequency (IMPLS).
- **Summary:** A lowered small-signal resistance, not a demonstrated new pathway.

### E-05: Photocurrent also falls

**Claim (verbatim).** "IMVS shows a lower photovoltage, and IMPS is consistent with a lower photocurrent once the low-frequency process is activated"

**Internal evidence.** The photovoltage part is visible in Fig. 4c. For IMPS, the fitted circuit predicts Q′ falling from 37.4 to 36.3 %. The Fig. 4d inset scatters by about ±1 %, moves to larger Q′ (≈38-39) and ends near 36.7 %. The paper says the inverted arc is "too small to be resolved from the noise" (p. 20), and that the fit predicts it. §4 (p. 22) states reduced "photocurrent" without that caveat.

**Literature.** Not applicable.

**Alternatives.** Drift, noise, or the artefact the paper invokes.

**Standard practice.** Repeated IMPS with averaging (P-10).

**Strongest reading.** Given the recombination assignment (E-02) and a series resistance, the circuit requires a small photocurrent drop; IMPS is compatible with it but does not measure it. The conclusion stands as a model consequence and needs that caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d; p. 20; §4 p. 22
- **Would settle it:** Average repeated IMPS sweeps to a noise well below 0.5 %.
- **Summary:** Photovoltage drop shown; photocurrent drop is predicted by the circuit, not resolved by IMPS.

### E-06: Lower resistance and lower Voc

**Claim (verbatim).** "The associated decrease in effective recombination resistance is consistent with increased losses and the lower VOC of this device compared with the devices in Figure 2 and Figure 3."

**Internal evidence.** Rrec = 5.7 Ω cm² at 37.22 mW cm⁻² against 14.0 at 14.18: Rrec×Φ is 80 against 74.5, essentially equal. The "associated decrease" due to the low-frequency process is 6 %. Devices also differ in composition, transport layer and metal.

**Literature.** Pockett et al. [C-007] for intensity dependence.

**Alternatives.** The difference is explained by intensity.

**Standard practice.** Matched-flux comparison (P-12).

**Strongest reading.** This device has the lowest Voc; the resistances do not show why. The claim that the process increases recombination rests on IMVS (E-02), and §4 (p. 22) makes no cross-device comparison, so no conclusion changes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1; p. 23; C-007
- **Would settle it:** Compare at matched absorbed flux.
- **Summary:** The cross-device comparison is confounded by intensity.

### E-07: IMPS shift as artefact

**Check.** No repeat or stability test is shown; the stated cause is a supposition. It also affects the only Eq. (1) disagreement (B-05).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.4, p. 20
- **Would settle it:** Repeat the IMPS sweep in reverse order.
- **Summary:** Attribution asserted without a test.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: none
