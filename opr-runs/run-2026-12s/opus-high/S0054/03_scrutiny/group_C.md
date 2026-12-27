# Group C: Response to bias (Fig. 3)

Passages re-read: pp. 4–6, p. 8; Fig. 3 (embedded image and 400 dpi render of p. 6), Fig. 2 for layer positions. Digitized values: `00_extraction.md` §3. Calculations below are the reviewer's, from the digitized curves (reading uncertainty ±0.5 at.%, ±50 × 10^15 at./cm²; curve noise ≈ ±1 at.% point to point). "Smoothed" means a 250 × 10^15 at./cm² running mean.

A reference for scatter: the three curves that should show no bias effect at the time of measurement ("0V, 1st", "0V, 2nd", "-1V") agree with each other within ≈ ±2 at.% at every depth. By the same loss metric that reproduces the paper's 9.3% (below), "0V, 2nd" differs from "0V, 1st" by 3.3% (smoothed) and "-1V" by 6.2%.

### C-01: +1 V depletes the cathode and accumulates Li deeper

**Claim (verbatim).** "The application of a potential of +1 V to the anode results in a decrease in lithium concentration within the cathode, accompanied by lithium accumulation" (pp. 4–5)

**Internal evidence.** Fig. 3: the 1 V curve sits ≈ 3–4 at.% below the other three from depth ≈ 1600 to 3300 × 10^15 at./cm² (16.3 vs 20.1 at.% at 2000; 18.6 vs 22.1 at 2500), crosses them at ≈ 3300–3450, and is ≈ 3–4 at.% above them from ≈ 3900 to 5500 (10.7 vs 7.5 at 4000; 6.8 vs 3.1 at 4500; 5.5 vs 3.0 at 5000). The deviation is about twice the spread of the three reference curves and is coherent over ≈ 2000 × 10^15 at./cm² in each direction, so it is not point noise. It is one measurement on one sample (P-20); there are no error bars (P-21).

**Literature.** Not needed for the observation.

**Alternatives.** (i) A measurement on a different spot or with a different analysis for the 1 V curve (B-03 shows that two unbiased profiles can differ by more than this); not excluded, since spots and analysis are not stated. (ii) Beam-induced change during the 1 V measurement; the recovery at "0V, 2nd" argues against a cumulative change (E-02). (iii) Polarity: with "+1 V to the anode", simple electromigration would push Li+ away from the anode, toward the cathode, the opposite of what is seen; the convention (which terminal is positive) is not defined (P-28). This bears on interpretation (E-03), not on the observation.

**Standard practice.** Repeat cycles or a second sample, the same spot for all conditions or a spot-to-spot control, and error bars (P-6, P-20, P-23).

**Strongest reading.** In one sequence on one sample, the profile recorded at +1 V has ≈ 3–4 at.% less Li in the LCO depth range and ≈ 3–4 at.% more in a deeper range than the unbiased profiles, a difference larger than the scatter among the other three curves.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Fig. 3's 1 V curve is depleted at LCO depths and enriched deeper, beyond the scatter of the other three curves.

### C-02: Accumulation at the LCO/LAGP interface

**Claim (verbatim).** "accompanied by lithium accumulation at the adjacent LCO/LAGP interface on the electrolyte side." (p. 5)

**Internal evidence.** The excess of the 1 V curve over the mean of the other three starts at ≈ 3300 and extends to ≈ 6000 × 10^15 at./cm² (≈ 6.7 × 10^16 Li/cm², smoothed; ≈ 76–79% of it deeper than 4000). It peaks at ≈ 4100 (+4.5 at.%), is above half its maximum from ≈ 3750 to 5050 (≈ 1300 × 10^15 at./cm², ≈ 140 nm at 9 × 10^22 at./cm³) and above 1.5 at.% from ≈ 3450 to 5500 (≈ 2050, ≈ 225 nm). In Fig. 2 the whole LAGP layer (P and Ge above half maximum) spans ≈ 1150 × 10^15 at./cm² (≈ 2600/2700–3750/3850), and depths beyond it are Fe2O3, the lower Cu and the substrate. So the accumulation is at least as wide as the whole electrolyte layer at half maximum and about twice as wide over its full extent, and about twice the widest layer transition in Fig. 2 (≈ 500–700 × 10^15 at./cm², A-04), which bounds how much the resolution can broaden a narrow pile-up. The conclusion does not depend on how Fig. 3's depth axis registers to Fig. 2's (uncertain, B-03): with the axes taken as equal, ≈ 84% of the excess lies deeper than the bottom of the LAGP (3850); with Fig. 3 shifted by the ≈ 750 × 10^15 at./cm² difference in Li centroid between the two figures, the LAGP would end at ≈ 4600 and ≈ 40% of the excess still lies deeper. Either way much of the accumulated Li is below the electrolyte, so it is not confined to the LCO/LAGP interface. (Corrected in Phase 7: this block first gave the excess as "several times" a LAGP width of ≈ 1000 × 10^15 at./cm².)

**Literature.** Not needed.

**Alternatives.** Poorer depth resolution in the 1 V measurement could smear a narrow accumulation; but the same smearing would broaden the leading edge, which in the 1 V curve is not broader.

**Standard practice.** Show the layer-marker elements (Co, P, Ge, Fe, Cu) on the same depth axis as the biased Li profiles (P-18).

**Strongest reading.** At +1 V Li moves from the LCO depth range into a deeper region a few hundred nm wide that spans, at least, the electrolyte and the layers below it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 (1 V excess ≈ 3300–6000 × 10^15 at./cm², half maximum ≈ 3750–5050); paper: Fig. 2 (LAGP width ≈ 1150 × 10^15 at./cm²)
- **Would settle it:** Fig. 3 replotted with Co, P, Ge, Fe and Cu profiles from the same biased measurements.
- **Summary:** The 1 V Li excess is wider than the whole LAGP layer and 40–85% of it lies below the LAGP, not at an interface.

### C-03: Not a uniform shift

**Check.** In Fig. 3 the leading edge of the 1 V curve (depth ≈ 1000–1500) stays close to the others while the plateau drops and the trailing edge extends; a rigid shift would move the leading edge too. Supported as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** The 1 V profile changes shape (lower plateau, longer tail) rather than shifting rigidly.

### C-04: Total Li conserved within uncertainty

**Claim (verbatim).** "Integration of the lithium signal across the LCO and LAGP layers shows that the total lithium content remains constant within experimental uncertainty." (p. 5)

**Internal evidence.** No integrals and no uncertainty are given (P-3, P-11). Recomputed from Fig. 3 over 0–6250 × 10^15 at./cm²: 0 V 1st 5.09, 1 V 5.23, 0 V 2nd 5.08, −1 V 4.97 × 10^17 Li/cm². The 1 V total is +2.8% vs 0 V 1st and +3.6% vs the mean of the other three; the others span ±1.2%. So over the full profile, total Li is the same to within a few per cent. Over the shallower part of the profile (0–3250) the 1 V integral is 12% lower. The result depends on where the window ends, and Fig. 3 does not show where the LCO and LAGP layers lie (B-03): 1 V / "0V, 1st" = 0.88 (window 0–3250), 0.92 (0–4000, the bottom of the LAGP if the axes of Figs. 2 and 3 are taken as equal), 0.97 (0–4600, the bottom of the LAGP if Fig. 3 is shifted by the Li-centroid difference), 0.99 (0–5000), 1.03 (0–6250). So a window over "the LCO and LAGP layers" gives a 3–8% deficit at +1 V, and agreement within ≈ 3% needs the window to reach at least ≈ 4600–5000. (Corrected in Phase 7: this block first said the stated window is not where conservation holds; that depends on the registration.) NDP was measured only before biasing (p. 4), so it does not test conservation (E-01).

**Literature.** Not needed.

**Alternatives.** A depth-dependent background (Fig. 3 has a ≈ 2 at.% floor to 6250 that Fig. 2 lacks) would add similar amounts to each curve and not change the comparison much.

**Standard practice.** Report the integrals, the window and the uncertainty (counting plus systematic) (P-3, P-22).

**Strongest reading.** Integrated to ≈ 5000 × 10^15 at./cm² or over the whole depth range shown, the ERDA Li content at +1 V equals the unbiased content within ≈ 1–4%, with no uncertainty stated; over a window ending at the bottom of the LAGP it is 3–8% lower, depending on where that layer lies on Fig. 3's axis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 integrals (reviewer's digitization); paper: p. 4 (NDP before bias only)
- **Would settle it:** The Li integrals of the four ERDA measurements with counting and systematic uncertainties, and an NDP measurement after biasing.
- **Summary:** Full-depth ERDA integrals agree within ~3–4%, uncertainty unstated; an LCO+LAGP window gives a 3–8% deficit at +1 V.

### C-05: No Li losses into collector or substrate

**Claim (verbatim).** "The applied electric field therefore does not extract lithium from the analyzed structure or induce measurable lithium losses into the current collector or substrate." (p. 5)

**Internal evidence.** The first half follows from C-04 within ≈ 3–4%. The second half does not: 40–85% of the 1 V excess, depending on how Fig. 3 registers to Fig. 2, lies deeper than the LAGP, at depths that Fig. 2 assigns to Fe2O3, the lower Cu and the top of the substrate (C-02), so Li may have moved into those layers rather than being kept out of them.

**Alternatives.** Registration of Fig. 3 against Fig. 2 is uncertain (B-03).

**Standard practice.** Element markers on the biased profiles (P-18).

**Strongest reading.** No Li left the ERDA-probed depth range within ≈ 3–4%; whether some entered the collector or substrate is not determined, and Fig. 3 suggests it may have.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: Fig. 2
- **Would settle it:** The biased profiles with Cu and Al markers on the same axis.
- **Summary:** Conservation of the total does not show that no Li entered the collector or substrate; the 1 V excess lies at those depths.

### C-06: 9.3% of total Li redistributed

**Claim (verbatim).** "Quantitatively, the redistributed lithium corresponds to approximately 9.3% of the total lithium content in the system." (p. 5)

**Internal evidence.** The method of computing 9.3% is not given (P-2, P-22). Recomputed: the Li lost where the 1 V curve lies below "0V, 1st" is 8.7% of the total (8.5% smoothed); against the mean of the three unbiased-like curves it is 9.9%, and the Li gained deeper is 11.2–13.5%. So 9.3% is reproducible as a "loss" fraction. The same metric gives 3.3% (smoothed) between the two 0 V measurements and 6.2% between −1 V and "0V, 1st". With one measurement per condition, the effect is about 1.5–3 times the scatter between nominally equivalent states, and the scatter between Fig. 2 and Fig. 3's unbiased profiles is larger still (B-03). No uncertainty is given; "approximately 9.3%" implies two-figure precision the data do not show. "Of the total lithium content in the system" is an ERDA-spot fraction; the denominator is not the NDP value (A-03).

**Literature.** Not needed.

**Alternatives.** Spot-to-spot variation and analysis differences (B-03; C-01).

**Standard practice.** Effect size with uncertainty from repeated measurements, and the computation stated (P-21, P-23).

**Strongest reading.** In one measurement, about 8–10% of the ERDA-measured Li (≈ 4–5 × 10^16 Li/cm²) left the LCO depth range at +1 V; the uncertainty is undetermined and the scatter between equivalent states is 3–6% by the same metric.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 (reviewer's digitization)
- **Would settle it:** Repeated +1 V / 0 V cycles on the same spot and on fresh spots, giving the redistributed fraction with an uncertainty.
- **Summary:** 9.3% is reproducible from Fig. 3 but rests on one curve, with no uncertainty; equivalent states differ by 3–6%.

### C-07: Removal of bias restores the profile

**Check.** "0V, 2nd" agrees with "0V, 1st" within ≈ ±2 at.% at all depths, integral −0.2%, smoothed loss metric 3.3%, so the profile returns close to its initial state, as stated. One cycle, one sample; the time at 0 V before the measurement is not given.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** "0V, 2nd" matches "0V, 1st" within the curve scatter after the +1 V step.

### C-08: −1 V restores cathode Li

**Claim (verbatim).** "Application of −1 V restores the lithium concentration within the cathode." (p. 6)

**Internal evidence.** At −1 V the cathode Li (depth 1500–3300) is at the level of "0V, 1st" (slightly higher at 1500–2000: 18.4 vs 16.0 at.% at 1750), but it was already back at that level at "0V, 2nd", recorded before −1 V was applied (Fig. 3 legend order and p. 6 sequence). Nothing was left to restore. The −1 V curve differs from "0V, 2nd" by ≈ 2–3 at.% at 3500–3750 and its integral is 2% lower; whether −1 V does anything is within the scatter.

**Strongest reading.** At −1 V, cathode Li is at its initial level, as it already was at 0 V; −1 V produces no distinct redistribution in Fig. 3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 ("Li, 0V, 2nd" vs "Li, -1V")
- **Would settle it:** −1 V applied directly after +1 V, without the intermediate 0 V step, and −1 V from the pristine state.
- **Summary:** Cathode Li at −1 V is at its initial level, but it was already restored at the preceding 0 V step.

### C-09: Polarity reversal completely reverses the redistribution

**Claim (verbatim).** "Upon polarity reversal, the lithium redistribution is completely reversed" (abstract)

**Internal evidence.** The sequence in Fig. 3 and p. 6 is 0 V → +1 V → 0 V → −1 V. The reversal is complete at the second 0 V step (C-07), i.e. on removal of the bias, not on polarity reversal; −1 V adds no visible change (C-08). "Completely" is supported only within the 3–6% scatter of the metric. The conclusion's "released upon reversal of the applied polarity" (p. 8) repeats the attribution.

**Alternatives.** If the +1 V state relaxes on its own at 0 V, the response is volatile; polarity reversal is then not needed and was not tested separately.

**Standard practice.** Conclusion matched to the result (P-14).

**Strongest reading.** After the +1 V step, the profile returns to its initial state, within the scatter, once the bias is removed; −1 V then leaves it unchanged.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3; paper: p. 6 ("Upon removal of the positive bias, the lithium distribution returns close to its original state")
- **Would settle it:** The +1 V → −1 V sequence without an intermediate 0 V measurement.
- **Summary:** The profile recovers on bias removal, before −1 V is applied; reversal by polarity was not isolated.

### C-10: ±1 V gives a reversible 9.3% redistribution in the interface region

**Claim (verbatim).** "we show that an applied bias of ±1 V results in a reversible redistribution of approximately 9.3% of lithium in the interface region" (abstract)

**Internal evidence.** Only +1 V produces a redistribution in Fig. 3; −1 V does not (C-08), so "±1 V results in" holds for +1 V only. "9.3% of lithium in the interface region" (abstract) differs from "9.3% of the total lithium content in the system" (p. 5) (P-16); the body supports the latter as an ERDA fraction (C-06), and the changed region is not an interface region (C-02). Reversible: yes, on bias removal (C-07).

**Strongest reading.** +1 V changes the position of ≈ 8–10% of the ERDA-measured Li in one measurement, and the change disappears when the bias is removed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3; paper: p. 5 ("of the total lithium content in the system")
- **Would settle it:** A redistributed fraction measured at −1 V from the pristine state, and a single stated denominator.
- **Summary:** Only +1 V redistributes Li; the abstract's denominator ("interface region") differs from the body's ("total").

## Group C summary

- Verdicts: 3 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-04, C-06, C-07 (D, E, F)
- Registry changes made in this phase: none
