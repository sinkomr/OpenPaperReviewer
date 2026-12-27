# Group B: Orientation dependence of the switching current and its mechanism

### B-01: The reversal is SOT-induced

**Claim (verbatim).** "These hysteresis loops provide clear evidence of SOT-induced magnetization reversal in single-orientation nanomagnet arrays" (Results, p. 7)

**Internal evidence.** Figs. 1f and 2c show current-induced loops whose sense follows the current polarity, and Fig. 2d shows a critical current that rises as θnm falls. The attribution to SOT rests on this trend, the macrospin comparison (B-05) and the Oersted estimate (B-06). The current density is high (0.98 × 10^12 A/m² at 48 mA in the 6 µm × 8.2 nm film, calculation). No torque measurement on this stack and no pulse amplitude at the device are shown (P-22, P-23).

**Literature.** C-001 and C-002 describe SOT switching of in-plane CoFeB on other stacks and pulse lengths.

**Alternatives.** (Calculations in 05_methods.md, Topic 3.) (a) Oersted field: a Stoner–Wohlfarth estimate for a field along y gives the lowest threshold near 45° and the highest at 90°, whereas the measured current is lowest at 90° and 3.0 times higher at 10° (47.2 against 16.0 mA, ±0.7 each), the opposite trend. (b) Joule heating: with an assumed 100 to 200 µΩ·cm the temperature rise at the end of a 10 ns pulse is about 340 to 690 K at 48 mA and 85 to 170 K at 24 mA; nothing in the paper measures or bounds it. Heating assists switching but gives no polarity by itself.

**Strongest reading.** Current pulses reverse the nanomagnets with a polarity set by the current and a threshold that rises as the easy axis turns toward the current, which the Oersted field alone does not give; the torque origin is the likeliest but heating is not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f, Fig. 2c, Fig. 2d, SI Fig. 4; C-001; C-002
- **Would settle it:** the current and the channel temperature during a pulse (an oscilloscope trace and resistance versus temperature) and a torque measurement on this stack.
- **Summary:** Current-induced reversal with an SOT-like orientation trend is shown; heating and the pulse amplitude are not characterized.

### B-02: Critical current more than doubles from 50° to 10°

**Claim (verbatim).** "the critical switching current exhibits a strong dependence on θnm, more than doubling from 22 mA to 50 mA when decreasing the angle from θnm = 50° down to θnm = 10°" (Results, p. 7)

**Internal evidence.** Fig. 2d (±0.7 mA on the centre values): 23.7 mA at 50° (range 20.7–27.0) and 47.2 mA at 10° (range 44.7–49.7). The ratio of the centre values is 1.99 ± 0.07 (propagating ±0.7 mA on each), so "doubling", not "more than doubling". The values 22 and 50 mA in the text are the ends of the plotted ranges (within 20.7–27.0 and at 49.7), not the mean values; the ratio of these ends is 2.3, and of the extreme ends 2.4. The dependence is strong in any case.

**Literature.** Ref. 38 (C-001) reports a decrease of the experimental critical current density by a factor of about 4 between |φEA| = 1.2° and 34° in micrometre-wide W/CoFeB bars, a stronger dependence at small angles than here, but for different dimensions and pulse lengths.

**Alternatives.** Not needed for a reading of a plot.

**Standard practice.** The definition of the error bar ("the range over which switching occurs") is stated; the number of magnets in the array is not (P-3, P-15).

**Strongest reading.** The critical current at 10° is about twice that at 50°, and about three times that at 90°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2d, p. 7
- **Would settle it:** quoting the plotted mean values (24 mA and 47 mA).
- **Summary:** The ratio of the plotted means is 1.99 ± 0.07, and the quoted 22 and 50 mA are the ends of the ranges.

### B-03: Weak orientation dependence between 50° and 90°

**Claim (verbatim).** "in the range 50°< θnm < 90°, the critical switching current shows only a weak dependence on orientation, remaining relatively constant across this regime." (Results, p. 7)

**Internal evidence.** Fig. 2d: 23.7, 20.3, 18.0, 18.3 and 16.0 mA at 50°, 60°, 70°, 80° and 90°, a fall of 7.7 mA (32%) over 40°, against 23.5 mA over the same angle in the range 10° to 50° (mean slopes 0.19 and 0.59 mA per degree, a factor of 3). The dependence is weaker, but it is not constant: a third of the value is lost. The curve bends smoothly and shows no break in slope at 50° within the ranges shown.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Not applicable.

**Strongest reading.** The dependence is about three times weaker above 50° than below.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Would settle it:** none needed; "weaker" instead of "relatively constant".
- **Summary:** The current falls by 32% between 50° and 90°, a third of the slope below 50°, so "relatively constant" is an overstatement.

### B-04: Two regimes reflect a change of switching mechanism

**Claim (verbatim).** "These two regimes reflect a fundamental change in the switching mechanism" (Results, p. 7–8; the sentence continues with precessional Type Y and non-precessional Type X switching, citing ref. 38)

**Internal evidence.** The only data are the critical currents of Fig. 2d (B-02, B-03): a monotonic fall with θnm and no resolved break. No pulse-width or time-resolved evidence of precession is shown. SI Note 3 says the data are "best reproduced in the regime where the field-like torque is negligible, that is τFL/τDL → 0"; in SI Fig. 4 the curves with a Type X to Type Y transition have it at 24°, 38° and 54° (dashed lines, ±1°) for τFL/τDL = 0.05, 0.1, 0.2, and the τFL/τDL = 0 curve has none. The boundary near 50° in the text matches the 0.2 curve, which departs from the data by 20 to 30%.

**Literature.** C-001 reports a sharp Type X to Type Y change at φ ≈ 21° in simulation without field-like torque and, in micrometre bars with ms pulses, a "more gradual trend and a larger threshold canting angle". The transition angle depends on the torque ratio and, per C-003 (abstract), on the pulse width; a boundary near 50° for these magnets at 10 ns is not reported.

**Alternatives.** A smooth rise of the easy-axis torque component (∝ sin θnm) gives a monotonic trend with no regime change.

**Strongest reading.** The critical current rises monotonically as the easy axis nears the current, as C-001 suggests; two regimes with a boundary near 50° and the precession assignment are not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, SI Note 3, SI Fig. 4; C-001; C-003
- **Would settle it:** the critical current versus pulse width (about 2 to 100 ns) for the three orientations with a macrospin fit.
- **Summary:** The monotonic trend fits the cited picture; a boundary near 50° and the precession assignment are not shown and conflict with the paper's best-fit curve.

### B-05: Macrospin reproduces the angular dependence; torques damping-like

**Claim (verbatim).** "The measured angular dependence is reproduced by macrospin simulations (see Supplementary Note 3) and is consistent with predominantly damping-like spin-orbit torques as presented in Supplementary Fig. 4." (Results, p. 8)

**Internal evidence.** SI Fig. 4 (read, ±0.04 × 10^12 A/m²): the τFL/τDL = 0 curve is within 11% of the data at 10° (1.07 against 0.96 × 10^12 A/m²) and from 70° to 90° (0.31 against 0.32 at 90°), and below the data by 11% at 20°, 16% at 30°, 24% at 40° and 12% at 50° to 60°. Other curves match parts of the range, none the whole; no fit is given. The model uses a 4 ns pulse (experiment: 10 ns), no temperature or Oersted field, and a spin Hall angle of 0.25 attributed to ref. SI-4, whose text (C-002) gives 0.32 for W(3 nm); with 0.32 the simulated currents fall by 22%, further below the data. The experimental current density, I/(6 µm × 8.2 nm) = 0.98 × 10^12 A/m² at 48 mA, exceeds the about 0.8 × 10^12 (±0.15) of the COMSOL map (SI Fig. 1a).

**Literature.** C-001: the field-like torque changes the critical current and the transition angle, so the shape alone does not fix the ratio.

**Alternatives.** Heating, the Oersted field and thermal activation are not modelled (B-01, B-06).

**Strongest reading.** The simulation rises toward θnm → 0 as the data do and lies within about 25% of them; the preference for a negligible field-like torque is qualitative.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. 4, SI Fig. 1a, SI Note 3; C-001; C-002
- **Would settle it:** the critical current of these devices versus pulse width against the macrospin model, and ξDL, ξFL measured on a Ta(6)/W(2.2)/CoFeB film.
- **Summary:** The trend is reproduced, but the simulation is 11 to 24% below the data from 20° to 60°, its spin Hall angle is not from this stack, and the torque type is inferred from the curve shape.

### B-06: The Oersted field is not responsible

**Claim (verbatim).** "Furthermore, the Oersted field at the maximum switching current remains below the nanomagnet coercive field, indicating that it is not responsible for the magnetization switching (Supplementary Fig. 1b)." (Results, p. 8)

**Internal evidence.** The FEM map at 48 mA gives at most 3.5 mT over the array (SI p. 2, SI Fig. 1b) against a coercive field "of approximately 6 mT" from Fig. 1d: a ratio of 0.58. A straight-strip estimate, μ0I/(2w) with the whole current in a strip of w = 6 µm (calculation), gives 5.0 mT at 48 mA, 3.8 mT at 36 mA and 2.5 mT at 24 mA; the FEM value is 30% lower, plausibly because current spreads in the cross and flows in the CoFeB and cap, which the paper does not say. The 6 mT was measured at 70° from the easy axis at slow sweep rates; for the −80° magnets the Oersted field is along the easy axis, where the Stoner–Wohlfarth switching field is about 1.7 times higher (calculation). Ns pulses raise the dynamic coercivity, heating lowers it (B-01). An independent argument is the orientation trend (B-01): the Oersted field alone predicts the opposite one.

**Alternatives.** Heating combined with the Oersted field is not excluded.

**Strongest reading.** The Oersted field is below the quasi-static coercive field by a factor of 1.2 to 1.7, and the orientation trend does not follow the Oersted prediction; exclusion is likely but not shown for 10 ns pulses under heating.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. 1b, SI p. 2, Fig. 1d, Fig. 2d
- **Would settle it:** the same array switched on a channel with the SOT layer replaced by a non-SOT metal at equal current, or with the Oersted field reversed relative to the SOT.
- **Summary:** The paper's FEM field (3.5 mT) is below its 6 mT coercivity; a strip estimate gives 5 mT, and the orientation trend disfavours an Oersted origin.

### B-07: Field-free, selective SOT switching of sublattices

**Claim (verbatim).** "By injecting current pulses of selected amplitude through an underlying heavy-metal layer, we achieve field-free, selective spin–orbit torque switching of the individual nanomagnet sublattices." (Introduction, p. 4)

**Internal evidence.** Selectivity is shown in Figs. 3 and 4a (C-02, D-01). "Field-free" is not demonstrated: the sequence is "write pulse, then R_H at +5 mT and −5 mT" (Methods p. 19), so −5 mT, or the remanent field of the magnet, is present at the next pulse unless the field is set to zero, which is not stated. Fig. 3 and Fig. 4a use five probing angles; the switching ranges are the same in all of them (blue about 14 to 22 mA, green about 38 to 46 mA), so the ±5 mT (a third of the anisotropy field of 14.7 mT from the stated demagnetizing factors, calculation) does not shift them within a mA or two.

**Literature.** C-001 shows field-free switching for a canted easy axis in simulation.

**Alternatives.** An assisting field of up to 5 mT during the pulse; heating (B-01).

**Strongest reading.** The selective switching does not depend, within the resolution of the windows, on the angle of the probing field; the field during the pulse is not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 19, Fig. 3, Fig. 4a
- **Would settle it:** loops with the field set to zero, or a stated small value, before every pulse.
- **Summary:** Selective switching is shown and its ranges do not move with θH; the field during the pulse is not stated, and the SOT origin is B-01.

## Group B summary

- Verdicts: 0 Supported, 7 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
