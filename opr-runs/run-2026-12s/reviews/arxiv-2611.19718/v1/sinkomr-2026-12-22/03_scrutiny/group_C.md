# Group C

### C-01: Definition of R used

**Claim (verbatim).** "Here R is the slope of a linear fit to the high-bias branch over the bias window from 1 to 2 mV at each temperature." (III-B)

**Internal evidence.** Digitized Fig. 4a (±3 µA), least-squares 1–2 mV: R = 5.9, 5.7, 5.4, 4.34 Ω at 1.6, 10, 20, 50 K, against plotted 4.97, 4.96, 4.78, 4.29 Ω. At 1.6 K the plotted value equals V/I near 2.4 mV (2.4 mV/483 µA = 4.97 Ω). Only the 50 K value agrees within reading error.

**Literature.** [C-003] obtains Rn from an RCSJ fit including noise, not a straight line.

**Alternatives.** The stated R may come from an RSJ-type fit or another window: a hyperbola with the stated R fits the 20 K and 50 K curves (rms under 2 µA with a small offset), but at 1.6 K needs a −36 µA offset.

**Standard practice.** P-8, P-9, P-18.

**Strongest reading.** Plotted R values are close to V/I near the top of the plotted range (within 3% at every temperature) and, from 20 to 50 K, to the R of an ideal RSJ curve; they are not the 1–2 mV slopes. A line forced through the origin over 1–2 mV does not give them either (4.71 Ω at 1.6 K).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a, 4b, III-B
- **Would settle it:** Release the IV data and the fit code; show the fitted lines on Fig. 4a.
- **Summary:** The 1–2 mV slopes in Fig. 4a do not give the plotted R at low temperature.

### C-02: IC and R trends

**Claim (verbatim).** "As the temperature increases, IC decreases steadily while R stays nearly constant" (III-B, Fig. 4b)

**Internal evidence.** Fig. 4b: IC falls monotonically from 187 to 18 µA. The plotted R changes 16%. With 1–2 mV slopes, R changes about 35% (5.9 to 4.35 Ω), so "nearly constant" depends on the definition (C-01).

**Standard practice.** P-9.

**Strongest reading.** IC decreases steadily; R varies by 16–35% depending on definition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a, 4b
- **Would settle it:** Same as C-01.
- **Summary:** The IC trend holds; how constant R is depends on the unconfirmed definition.

### C-03: Excess current of 5 µA at all temperatures

**Claim (verbatim).** "The high-bias branches at all temperatures extrapolate to Iexc = 5 µA at zero voltage" (III-B; IV)

**Internal evidence.** Over the stated 1–2 mV window the Fig. 4a branches extrapolate to 68 µA at 1.6, 10 and 20 K; only 50 K gives about 5 µA. A line I = V/4.97 Ω + 5 µA passes about 27 µA below the 1.6 K data at 1.2 mV. The curves cross near 1.1 mV, which straight branches through nearly the same zero-voltage point could not do. Section IV says instead that the branch "extrapolates through the origin".

**Literature.** [C-003] extracts excess current from RCSJ fits.

**Alternatives.** RSJ curvature: a hyperbolic branch has a positive finite-bias intercept even with no excess current, so the large intercepts do not show that true excess current is large. The paper describes a linear extrapolation, not an RSJ fit.

**Standard practice.** P-12, P-13, P-18.

**Strongest reading.** At 50 K the branch extrapolates to about 5 µA. At low temperature the intercept depends on the model and window.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Fig. 4a, III-B, IV
- **Would settle it:** A stated fit (RSJ with noise, plus offset) applied to each curve with Iexc and its uncertainty.
- **Summary:** The described linear extrapolation gives about 68 µA at 1.6–20 K, not 5 µA.

### C-04: 929 µV at 1.6 K

**Claim (verbatim).** "A single line irradiation with a dose of 500 ions/nm across a 4 µm wide electrode produced a junction with IC R of 929 µV at 1.6 K" (Abstract; III-B; IV)

**Internal evidence.** IC R = 187 µA × 4.97 Ω = 929 µV reproduces Fig. 4c. The 5 µV criterion is stated. R is not the stated 1–2 mV slope (C-01): that slope gives 187×5.9 = 1.10 mV, and (IC−Iexc)R with the linear intercept gives 0.71 mV. No uncertainty is given. One junction. At 35 K, Fig. 5 gives 90 µA where the IV series gives 64 µA, and at 20 K Figs. 4a and 6 disagree at finite bias (E-09).

**Literature.** Sub-mV to mV values are reported for He-FIB YBCO junctions [C-003], [C-006], so the size is unremarkable.

**Alternatives.** Product inflated by non-Josephson zero-voltage current: the Fig. 5 modulation at 35 K limits a field-independent part to a few µA, which argues against this. Fit-definition choice: not excluded.

**Standard practice.** P-3, P-4, P-9, P-16.

**Defence check.** Apart from subtracting a linear intercept, which RSJ curvature makes a poor measure of excess current, the plotted R and the 1–2 mV slope give 0.93–1.10 mV. The size survives; the stated procedure for it does not.

**Strongest reading.** One junction with IC R of order 0.9–1 mV at 1.6 K, the value depending on how R is defined (about 0.7–1.1 mV across the readings above).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Fig. 4; III-B
- **Would settle it:** R from a stated model fit with uncertainty, on several junctions.
- **Summary:** A large IC R is shown, but its value rests on an R that the stated procedure does not give.

### C-05: Excess current below 5 percent

**Claim (verbatim).** "show Josephson behavior with an excess current below 5 percent of the critical current." (Abstract; IV)

**Internal evidence.** The 5 µA figure gives 5/187 = 2.7% at 1.6 K, but by the same number 5/64 = 7.9% at 35 K and 5/18 = 28% at 50 K. At 1.6 K the figure does not fix Iexc: a linear 1–2 mV fit gives 68 µA, an RSJ hyperbola with R = 4.97 Ω a negative offset. The Fig. 5 ratio is miscalculated (E-05), though the lowest minima still limit a field-independent supercurrent to about 5% at 35 K. An ideal hyperbola with the plotted R and no excess term follows the 20–50 K curves to within a few µA from 1.5 mV up, so the data do not show a large excess current; the paper states no such fit.

**Alternatives.** RSJ curvature (would make the true excess small); real excess current with larger R (would make it sizeable). Neither is excluded by a fit shown.

**Standard practice.** P-4, P-18.

**Strongest reading.** The excess current is compatible with being small: Fig. 5 limits a field-independent supercurrent at 35 K to about 3–6%, and RSJ curvature can account for the finite-bias intercepts. Below 5% of IC at all temperatures is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Figs. 4a, 5; III-B, III-C
- **Would settle it:** RSJ-plus-offset fits at each temperature; IC(B) minima with the voltage floor quantified.
- **Summary:** Small excess current is plausible, but no stated analysis gives below 5%, and the paper's own 5 µA exceeds 5% of IC above about 30 K.

### C-06: Thermal rounding parameter

**Check.** γ = ħIC/(e kB T) gives 17 at 50 K (IC = 18 µA) and 87 at 35 K, matching the quoted 20 and 90 to rounding. γ well above 1 means weak rounding [C-010].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Recomputed and consistent.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-04
- Registry changes made in this phase: none
