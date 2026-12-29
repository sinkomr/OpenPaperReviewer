# Phase 3, group E: temperature dependence and gap modulation

The reviewer digitised Fig. 4a and refitted it; values carry digitisation and fit-window uncertainty.

### E-01: amplitude follows Lifshitz-Kosevich at higher temperature

**Claim (verbatim).** "the normalized amplitudes of the interlayer QOs (Rzz / Rzz0) increase initially with decreasing temperature, following a trend described by the conventional L-K formula" (p. 7)

**Internal evidence.** The increase is visible in Fig. 4a. A Lifshitz-Kosevich form can follow the points above about 12 K, but no effective mass or fit range is reported. A refit at fixed nominal field gives masses of about 0.07, 0.19 and 0.45 electron masses for B2, B3, B4, well above the roughly 0.02 used on p. 5, while the feature positions themselves move with temperature.

**Literature.** Lifshitz-Kosevich behaviour with field-dependent mass is reported for in-plane ZrTe5 [C-007].

**Alternatives.** Any smooth decrease over a short high-temperature range fits such a curve.

**Standard practice.** Report mass, field and fit range (P-2).

**Strongest reading.** Amplitude grows on cooling from high temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; p. 5
- **Would settle it:** Fitted masses with uncertainties and windows.
- **Summary:** The trend is there; the Lifshitz-Kosevich description is unquantified.

### E-02: thermally activated amplitude at low temperature

**Claim (verbatim).** "The amplitudes of oscillations deviate from the Lifshitz–Kosevich formula and show thermally activated behavior at low temperatures" (Abstract)

**Internal evidence.** Fig. 4a shows the amplitude falling on cooling below about 5 to 9 K, a clear departure from Lifshitz-Kosevich. An activated form describes the fall approximately: refitted gaps depend on weighting and window (for B2, 2.7 to 4.5 K). These are pulsed data from one crystal at 0.2 mA; the steady-field data shown cover 7 to 20 K only.

**Literature.** Non-monotonic amplitude in ZrTe5 is explained without a gap by interference of two spin branches [C-006].

**Alternatives.** Spin-split interference; moving extrema sampling different fields; competition with the growing insulating background. Excitation heating could distort the shape of the low-temperature fall and so the fitted gap, but cannot by itself create it: if the sample temperature rises monotonically with the bath temperature, a monotonic amplitude stays monotonic.

**Standard practice.** Excitation-independence check, several samples, comparison of competing forms (P-11, P-20, P-24).

**Strongest reading.** In one data set the amplitudes are non-monotonic in temperature and fall at low temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; Methods; C-006
- **Would settle it:** Amplitude against temperature at two excitation currents on a second crystal, with competing models fitted.
- **Summary:** The departure is visible; "thermally activated" is one unexcluded description.

### E-03: modified formula for the amplitude

**Claim (verbatim).** "We then adopt a modified L-K formula ce−Δex;QO/T−bT, where Δex;QO is the activation energy and b is the thermal damping coefficient" (p. 7)

**Internal evidence.** The formula is applied from 2 to 28 K. The figure legend prints +bT where the text has -bT. The plotted curves correspond to gaps about half those shown in Fig. 4b, consistent with a factor of two in the exponent that is not printed.

**Literature.** Ref 32 derives an expression of this kind as a low-temperature asymptote, for temperatures well below the gap, for oscillations periodic in 1/B from a gap comparable to the Landau spacing [C-001].

**Alternatives.** The full temperature expression of that theory, or of activated conduction in an oscillating gap [C-005].

**Standard practice.** State the validity range and check it (P-28).

**Strongest reading.** An empirical form borrowed from a related theory.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; Fig. 4a; C-001
- **Would settle it:** Correct formula as used, with its validity conditions.
- **Summary:** Used outside its stated asymptotic range, with a sign and factor inconsistency.

### E-04: fit over the entire temperature range

**Check.** In Fig. 4a the dashed curves lie well above the highest-temperature points: at 28 K about 0.026 against 0.0047 for B2 and 0.014 against 0.0033 for B3, factors of 4 to 5.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** Stating the range actually fitted, or showing residuals.
- **Summary:** The dashed curves miss the high-temperature points by factors of 4 to 5.

### E-05: gaps from oscillations comparable to resistivity gaps

**Claim (verbatim).** "The activation gaps fitted by the modified formula are comparable to those obtained from the temperature-dependent resistivity measurements (Fig. 4b), indicating the same origin" (p. 7)

**Internal evidence.** Fig. 4b pairs: 0.91 against 0.51 meV near 5 T, 2.38 against 1.46 near 14.5 T, 1.30 against 1.94 near 34.5 T. From 14.5 to 34.5 T the resistivity gap falls by 45 % while the oscillation gap rises by 33 %. Only the order of magnitude agrees. The resistivity at fixed field also contains the oscillatory structure, so the two are not independent. Error bars are drawn, but their origin is not stated; the differences far exceed them.

**Literature.** Not applicable.

**Alternatives.** Any two activation-like fits over the same few-kelvin window give values of a few kelvin to tens of kelvin.

**Standard practice.** Error bars of stated origin and a quantitative comparison (P-3, P-21).

**Strongest reading.** Both are of order 1 meV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** Both gaps at more fields, with a stated error budget,, showing a common field dependence.
- **Summary:** The two series trend in opposite directions at high field.

### E-06: gap modulation matches B2, B3, B4

**Claim (verbatim).** "The field-induced modulations of the excitonic gap correspond to the characteristic fields B2, B3, and B4 of the interlayer QOs" (p. 7)

**Internal evidence.** The resistivity gap in Fig. 4b has one maximum near 15 T and one minimum near 40 T. It rises monotonically through about 5 T, so there is no feature at B2. B3 and B4 also move strongly with temperature, so a fixed correspondence is ill-defined.

**Literature.** Not applicable.

**Alternatives.** One maximum and one minimum in a sparse curve can lie near two of four features by chance.

**Standard practice.** Show gap and oscillation on a common field axis with errors.

**Strongest reading.** The gap is non-monotonic with field.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3e, 4b
- **Would settle it:** A dense gap-against-field curve compared with extrema at matched temperature.
- **Summary:** The plotted gap has no extremum at B2.

### E-07: oscillations arise from gap modulation

**Claim (verbatim).** "indicating the oscillations arise from field-induced modulations of the excitonic gap." (Abstract)

**Internal evidence.** Rests on E-05 and E-06, which fail, and on an excitonic gap (C-04) not established. No computed modulation, no periodicity analysis.

**Literature.** Gap-modulation theories give oscillations periodic in 1/B [C-001]. For activated conduction in an excitonic insulator the relative amplitude of such oscillations grows on cooling [C-005], unlike the low-temperature suppression here. The density-of-states theory of ref 32 does give a thermally activated fall of the amplitude well below the gap [C-001], which favours the authors on the temperature trend; it does not remove the periodicity condition.

**Alternatives.** Zeeman-bent levels with spin interference [C-006]; freeze-out; channel competition.

**Standard practice.** A model predicting positions and amplitudes (P-12, P-13).

**Strongest reading.** Gap modulation is a hypothesis worth testing.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Figs. 3e, 4b; C-001; C-005; C-006
- **Would settle it:** A gap-modulation calculation reproducing the extrema and their temperature dependence.
- **Summary:** The supporting comparisons fail and no model links the gap to the oscillations.

### E-08: temperature analysis excludes multiple transitions

**Check.** Neither a smooth amplitude curve nor a relation to high-temperature oscillations is a test for multiple phase transitions; no thermodynamic or transport criterion is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** Specific heat, magnetisation or ultrasound across the field and temperature range.
- **Summary:** The stated exclusion does not follow.

## Figure used for E-05 and E-06

![Fig. 4b: gaps from resistivity and from oscillation amplitudes](../figures/fig4b_gaps.png)

*What to look at: the resistivity gap peaks near 15 T and falls, while the oscillation gaps keep rising to B4. From Fig. 4b of Wang et al., arXiv:2612.38218v1; CC BY-NC-ND 4.0; cropped.*

## Group E summary

Verdicts: Partially Supported 3, Unsupported 3, Contradicted 2. E-05 and E-06 feed E-07, which F-01 uses. No registry changes.
