# Group D: TDGL model

The reviewer reimplemented the model from Table I, Eqs. (S6)-(S7), (S9) and (S5), with the temperature rise digitized from Fig. S5. With Gamma = 4.2e-4 it gives rise times of 136, 299, 383 and 141 ps at 170, 172, 175 and 180 K (Fig. 4(b) curve: about 133, 290, 385, 142), and with Gamma = 8.1e-4 it gives 128 to 175 ps across the fields of Fig. S7 (curve: 126 to 171). The paper's curves are therefore reproduced.

### D-01: One temperature-independent Gamma

**Claim (verbatim).** "we treated Γ as a temperature-independent parameter throughout the simulations." (p. 4)

**Internal evidence.** SM p. 10: Gamma = 4.2e-4 K^-1 ps^-1, chosen at 175 K, "held it fixed at all other temperatures"; then for the field dependence at 172 K, Gamma = 8.1e-4, 1.9 times larger. Both are at the same temperature and, at full field, the same pump.

**Literature.** Not needed.

**Alternatives.** Read literally the sentence is about temperature dependence, and that holds: Fig. 4 uses one value at all temperatures, and Fig. S7 is computed at a single temperature. The supplement states both values. What does not hold is the natural reading that one constant serves all the simulations. A Gamma depending on pump field would be another model and is not proposed. A typing error is excluded: each value reproduces its own figure in the reviewer's calculation.

**Standard practice.** One parameter set for all comparisons, or a stated reason (P-16).

**Strongest reading.** Gamma does not depend on temperature within either calculation, but it is not one value for both.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM p. 10; paper: Fig. S7
- **Would settle it:** Fig. 4 and Fig. S7 computed with a single Gamma, or the reason for two.
- **Summary:** Temperature-independent within each calculation, but two values differing by 1.9 times are used.

### D-02: Model reproduces both behaviours

**Claim (verbatim).** "Our time-dependent Ginzburg-Landau model successfully reproduces both the enhancement of the demagnetization amplitude and the critical slowing down near the Curie temperature." (Abstract)

**Internal evidence.** Fig. 4. The model peaks near Tc in both quantities, and, with Gamma set at 175 K, follows the rise times from 130 to 177 K roughly. Differences: at 172 K model 299 ps against 184 (factor 1.6); at 180 K 141 against 243. Normalized amplitude, model against data: 0.10 and 0.25 at 6 K; 0.035 and about 0.11 at 50 K; 0.28 and 0.87 at 175 K; 0.10 and 0.53 at 177 K; 0.04 and 0.28 at 180 K. So above Tc the data fall several times more slowly than the model. The normalization is to each curve's own peak, so the absolute size is not tested.

**Literature.** Not needed.

**Alternatives.** Base-temperature error: in the reviewer's runs, +-1 K changes the model rise time at 172 K from 299 to between 192 and 482 ps, so agreement near Tc depends on knowing the local temperature better than the paper states (P-18). Doubling or halving the temperature rise changes it by under 15% at 172 K but by up to 25% elsewhere (P-17). The specific heat omits the magnetic contribution.

**Standard practice.** Residuals or a stated measure of agreement, and parameter sensitivity (P-17).

**Strongest reading.** A mean-field-type relaxational model with one fitted rate captures qualitatively the peak in amplitude and in rise time near Tc.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; paper: SM p. 10
- **Would settle it:** Model and data on a common absolute or common-temperature normalization, one Gamma, and a fitted local-temperature offset with its range.
- **Summary:** Agreement is qualitative; amplitudes differ by up to several times.

### D-03: Model captures the field dependence

**Claim (verbatim).** "the TDGL model also captures the increase in the rise time with increasing THz field strength at 172 K" (p. 4)

**Internal evidence.** Fig. S7 uses Gamma = 8.1e-4. With the Fig. 4 value, 4.2e-4, the reviewer's model gives 247 ps at the lowest field and 299 ps at full field, against measured 132 and 175 ps.

**Literature.** Not needed.

**Alternatives.** The increase itself appears with either Gamma, about 21% with 4.2e-4 and about 37% with 8.1e-4, against 33-48% in the data.

**Standard practice.** A test of a model uses parameters fixed beforehand (P-16).

**Strongest reading.** The model gives the direction of the field dependence; the magnitude shown needs a refitted rate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S7; paper: SM p. 10
- **Would settle it:** Fig. S7 redrawn with the Fig. 4 value of Gamma.
- **Summary:** The quantitative match comes from retuning Gamma, so it is not an independent test.

### D-04: Curvature explains the slowing

**Claim (verbatim).** "the pronounced slowing down of the demagnetization near Tc can be explained by the reduced free-energy curvature without invoking a suppression of microscopic spin relaxation." (p. 4)

**Internal evidence.** Eqs. (S11)-(S14) were checked: below Tc the curvature is (delta-1)|a|, so the linear time goes as 1/|T-Tc| at zero field and stays finite at 0.1 T. A constant Gamma produces a peak of the observed order.

**Literature.** This is the standard relaxational critical dynamics of Ref. [41] (not opened) [C-007].

**Alternatives.** A temperature-dependent Gamma could also contribute; the claim only says it need not be invoked.

**Standard practice.** As D-02.

**Strongest reading.** The claim as written ("can be explained").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A constant rate gives slowing of the right order near Tc.

### D-05: Fit to the static magnetization

**Check.** Fig. S4 shows the five-parameter form following the data over 0-200 K; the reviewer's solution of dF/dM = 0 gives M = 0.287 muB/Co at 5.8 K, matching the figure. It is a parametrization, not a test of the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The fit follows the measured curve.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
