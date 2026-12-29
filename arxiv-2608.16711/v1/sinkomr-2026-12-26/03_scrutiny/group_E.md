# Group E: Excess current

### E-01: Integrated curve returns to I = V/R

**Claim (verbatim).** "superconductivity in the contact and thereby also the excess current Iexc is lost. Beyond this point, the integrated curve follows I = V /R, indicated by the green dashed line, with R being the normal state resistance." (p. 5)

**Internal evidence.** The top panel of Fig. 4a gives G = 26.3 e²/h above the dip (the normal value). The green line has slope about 27.7 e²/h: it rises to 618 nA at 577 µV. Calculation: integrating the digitized trace and subtracting 26.3 e²/h × V gives

| V_sd (µV) | 120 | 200 | 300 | 400 | 450 | 500 | 575 |
|---|---|---|---|---|---|---|---|
| I − V/R (nA) | 33 | 54 | 63 | 59 | 53 | 45 | 37 |

To return to zero, the region between 500 and 540 µV would have to remove 45 nA, a mean conductance deficit of about 29 e²/h, more than G itself (26 e²/h). The dip bottoms at 17.8. Digitization uncertainty is a few nA; the 37 nA residual is far outside it.

**Alternatives.** A correction applied to G but not to V, or a current jump not resolved in the sampled dI/dV, could reconcile the figure with the text. Then the plotted curve is not the I–V of the device.

**Standard practice.** Compare with a normal-state I–V parallel to the high-bias branch [C-002] (P-20).

**Strongest reading.** Above the dip the differential conductance returns to a constant value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** the numerical I(V) and the value of R.
- **Summary:** The integral of the plotted G(V) keeps a 37 nA offset above the dip.

### E-02: Extraction from two dashed lines

**Claim (verbatim).** "To avoid large extrapolation errors, we extract the excess current from the difference between the two dashed lines." (p. 5)

**Internal evidence.** The lines are parallel with slope about 27.7 e²/h, not the 26.3 e²/h measured above the dip; their offset is about 47 nA. The offset of the data itself runs from 63 nA (300 µV) to 37 nA (above the dip) with that 26.3 e²/h, so the result depends on where and against what it is evaluated. No rule for choosing the tangent point is given. The 40 mT trace (Fig. 2d) varies between 22.5 and 30 e²/h, so a constant normal conductance is itself approximate.

**Literature.** The standard procedure compares I(V) with the normal-state I(V), measured or simulated as a parallel line [C-002].

**Alternatives.** Heating reduces the excess current continuously with bias [C-002]; this fits the falling offset.

**Standard practice.** P-14, P-20: stated fit window, normal-state reference, uncertainty.

**Strongest reading.** An excess current of order 40–60 nA at V_CG = 11 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Figs. 2d, 4a; C-002
- **Would settle it:** I_exc for several stated fit windows against a measured normal-state I–V.
- **Summary:** The value depends by tens of percent on unstated baseline choices.

### E-03: Excess current increases with mode number

**Check.** Fig. 4b rises from 0 to about 60 nA, with oscillations of up to 6 nA, across N = 0–7. The rise is many times the fluctuation and many times the baseline ambiguity of E-02 at a single gate voltage, though that ambiguity was only checked at 11 V. An excess current proportional to the normal conductance is what Andreev reflection predicts.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** The overall rise with gate voltage is large and clear.

### E-04: Steps at the plateau positions

**Claim (verbatim).** "The observed steps occur at the same gate voltages as the conductance plateaus identified in Fig. 1, confirming that both Isw and Iexc are governed by the sequential occupation of the fourfold-degenerate QPC modes." (p. 5)

**Internal evidence.** I_sw shows clear steps (Fig. 3). Fig. 4b shows a rising line with oscillations, not flat steps; the guide lines every 9 nA are drawn by the authors. The Fig. 1c plateaus (1.7 K) are centred about 1 V above those of Figs. 3 and 4b; the 10 mK traces of Fig. 2 match better.

**Alternatives.** Any quantity proportional to the conductance, including the mesoscopic fluctuations, would follow the gate dependence this way.

**Strongest reading.** I_sw steps with the 10 mK plateaus; I_exc rises roughly in proportion to the conductance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c, 3, 4b
- **Would settle it:** I_exc plotted against the measured G_QPC.
- **Summary:** I_exc shows no resolved steps, and Fig. 1c is offset in gate voltage.

### E-05: Clean-limit prediction of 28 nA per mode

**Claim (verbatim).** "which predicts increments of ∆Iexc ≈ 28 nA for a superconducting gap of 120 µV." (p. 5)

**Internal evidence.** Calculation: (4/3) × (4e²/h) × Δ/e = 1.333 × 1.5496 × 10⁻⁴ S × 1.2 × 10⁻⁴ V = 2.48 × 10⁻⁸ A = 24.8 nA. 28 nA would need Δ ≈ 135 µeV. With Δ = 107 µeV (C-01), 22 nA. The formula 4Δ/(3eR) itself matches the clean-limit result [C-002]. The dirty-limit 14 nA does follow from (π²/4 − 1)Δ/(2eR) = 13.6 nA.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5 (formula and Δ); C-002
- **Would settle it:** correction of the number.
- **Summary:** The stated formula and gap give 24.8 nA, not 28 nA.

### E-06: 9 nA per mode

**Check.** About 60 nA over seven modes gives 8.6 nA, consistent with the guide lines. No fit or uncertainty is given, and the absolute scale carries the baseline ambiguity of E-02 (of order ±30 % at 11 V).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 4b
- **Would settle it:** a slope fit with stated uncertainty and baseline.
- **Summary:** The slope matches the plot, but its absolute scale is uncertain.

### E-07: Reduction expected from transparency and heating

**Claim (verbatim).** "Such a reduction is expected given our extracted interface transparency of τ ≈ 0.88, as well as the elevated electronic temperatures at the high bias voltages Vsd > 500 µV required for the extraction" (p. 5)

**Internal evidence.** No calculation is given. Calculation (BTK at T = 0, numerical integration, Δ = 120 µeV): per-mode excess current 19.0 nA at τ = 0.88 and 17.4 nA at τ = 0.84, for the conductance 4e²/h per mode taken as normal. Transparency accounts for 24.8 → 17–19 nA; the further factor of 1.9–2.1 is left to heating, with no temperature estimate.

**Alternatives.** Incomplete return of Andreev-reflected particles through the QPC, inelastic loss over the 350 nm cavity, or the baseline choice (E-02).

**Strongest reading.** Lower transparency and heating both act in the right direction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** an estimate of T_e at the extraction bias and a BTK value at that T_e.
- **Summary:** Transparency explains only part of the reduction and heating is not quantified.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-03
- Registry changes made in this phase: none
