# Group A: Method, devices and transport

### A-01: Images map current and response

**Check.** S2 and S4 describe the acquisition (0.3 s time constant, separate channels). Time-averaging is stated, so fast dynamics are not resolved, which the text also says. The DR resolution is set by the field coil (3–6 µm radius), coarser than the 'micrometer' figure quoted for the sensor; this is taken up in B-11.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 1; S2
- **Summary:** Time-averaging lock-in and DC acquisition are described.

### A-02: Square Tc

**Check.** No resistance-temperature curve appears in the paper or supplement, and the measuring current and definition of Tc are not given. S9 shows DR changing between 95.6 and 104.8 mK, which is compatible but is not a transport measurement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Would settle it:** R(T) at stated excitation current.
- **Summary:** No R(T) data, criterion or bias current is given.

### A-03: Hysteresis origin

**Check.** A voltage-biased, weakly heat-sunk superconductor switching at its critical current and staying dissipative down to a lower bias is ordinary electrothermal hysteresis. No non-membrane control is shown, but the statement is routine.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Summary:** Standard electrothermal behaviour of a membrane-suspended TES.

### A-04: Square bias points

**Check.** R = Rs (I_bias − I_TES)/I_TES with Rs = 0.180 mΩ and I_TES read from Fig. 1b (±0.01 mA): 0.180×0.99/0.41 = 0.43 mΩ (4.9 %); 0.180×1.72/0.28 = 1.11 mΩ (12 %); 0.180×4.78/0.22 = 3.9 mΩ (44 %). All agree with the text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** Recomputed from the I-V curve: 4.9, 12 and 44 %Rn.

### A-05: Meander bias points

**Check.** Same formula: 0.180×1.52/0.38 = 0.72 mΩ (11 %); 0.180×2.80/0.20 = 2.5 mΩ (39 %); 0.180×4.80/0.20 = 4.3 mΩ (68 %).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Recomputed values agree within reading error.

### A-06: Meander Tc reduction

**Check.** Lowering of bilayer Tc by added normal-metal structures is established [C-003]. The meander also differs in size (100 vs 50 µm, weaker lead proximity) and Au bank width (5 vs 1 µm), both of which lower Tc and are not mentioned. No measurement separates the contributions, and the current used to define Tc is not given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-003
- **Would settle it:** R(T) of control devices varying one feature at a time.
- **Summary:** The Au-finger effect is plausible; the split with current is not tested.

### A-07: Meander critical current

**Check.** Fig. 3b switches near 3.1 mA and Fig. 1b near 3.7 mA; the meander is measured colder, which strengthens the direction of the comparison.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1b, 3b
- **Summary:** 3.1 mA against about 3.7 mA, at different bath temperatures.

### A-08: DC background small

**Check.** At 1.1 mA the signal (about 30 mΦ0) dwarfs any offset. At 2–5 mA the signal is 5–8 mΦ0, and Figs. 2k–l reconstruct current in the top-right corner, where the geometry shows no conductor, at about 20–25 A/m, 0.3–0.4 of the panel maximum (colour matched against the colour bar). No zero-current DC image is shown. The corner current could come from the background or from the inversion at the image boundary; the paper does not let a reader tell which. The lead and device features still dominate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2h, 2k, 2l, S7
- **Would settle it:** A zero-current DC image at the same settings, shown and subtracted.
- **Summary:** Holds at low %Rn; weakly shown where the signal is a few mΦ0.

### A-09: AC signal follows splitting ratio

**Check.** Colour-bar ranges fall from about 1.3 to 0.1 mΦ0 (square) and 5 to 0.25 mΦ0 (meander) from left to right. Strictly they fall with the magnitude of ∂I_TES/∂I_bias, which changes sign; the text discusses the sign separately.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S5, S6
- **Summary:** Colour-bar ranges fall monotonically with bias.

### A-10: S7 bias labels

**Check.** Fig. S7 rows are labelled 5.0, 2.0, 1.4 and 1.1 mA. The Fig. 2 caption gives 45, 13, 5 and 0 %Rn for these, and the recomputation in A-04 agrees with the Fig. 2 values.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2 caption; Fig. S7 row labels; Fig. 1b
- **Would settle it:** Correct the caption.
- **Summary:** Rows at 5.0 and 2.0 mA are 45 and 13 %Rn, not 10 and 7.

### A-11: Meander AC amplitude

**Check.** Figs. 1b and 3b are vector graphics. The shaded rectangles are 9.82 pt wide on an axis of 19.63 pt per mA (Fig. 3b) and 2.02 pt on 20.22 pt per mA (Fig. 1b): 0.500 mA and 0.100 mA, exactly twice the stated 250 µA and 50 µA peak-to-peak (the outline stroke makes them look slightly wider still). Either the bands are drawn as ± the stated value, in which case they do not show the peak-to-peak swing as S4 says, or the stated values are amplitudes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b; Fig. 1b
- **Would settle it:** State which of amplitude or peak-to-peak applies and redraw.
- **Summary:** The shaded bands are exactly twice the stated peak-to-peak width.

## Group A summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
