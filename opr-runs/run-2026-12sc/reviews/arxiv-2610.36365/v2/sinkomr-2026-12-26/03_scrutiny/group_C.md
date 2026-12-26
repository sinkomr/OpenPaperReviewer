# Phase 3, Group C: Extracted capacitances and attribution

### C-01: capacitances extracted from the fit

**Claim (verbatim).** "The capacitance values, extracted from the fit, are summarized in Table I" (Sec. III)

**Internal evidence.** Drive capacitances enter the model only through three effective amplitudes per line (Eq. 8, Eq. B25). The overall scale is removed by the power calibration, so a line's data fix two ratios and k, while five capacitances are fitted. Refitting XY2 with Cdc held at 0, 10, 20, 29.5 and 35 aF gives the same residuals (0.0039 self, 0.021 cross), the same effective ratios (−0.101, 0.162), the same k and null, while the victim capacitances run from (11.5, 12.4) to (0.6, 9.6) aF and the target pair from (116.7, 111.0) to (122.2, 105.5) aF (checks/ section 3, sum of the target capacitances held). No data reading is needed to show it: for both lines, capacitance sets with Cdc = 0, 10 or 35 aF, all positive, reproduce the Table I curves themselves to within numerical precision (checks/ section 8). No uncertainties or correlations are given (P-3, P-12). The authors' notebook comments that scaling all port-2 capacitances together changes nothing, and its saved outputs show correlations of ±1.00 [C-007].

**Literature.** Exact relations among parameters are structural non-identifiability, detected for instance by profile likelihood [C-005].

**Alternatives.** Design values as starting points and fit bounds select one member of the family.

**Standard practice.** Fix the degenerate directions from an electromagnetic simulation, or report identifiable combinations with uncertainties.

**Strongest reading.** Table I is one parameter set consistent with the data; only two effective ratios per line are measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 8, B25, Table I; checks/; C-007
- **Would settle it:** profile likelihoods for each capacitance, or independent electromagnetic extraction.
- **Summary:** For both lines a continuous family of positive capacitance sets gives the same curves as Table I.

### C-02: deviations from design

**Claim (verbatim).** "deviations from the design values may be partially attributed to fabrication, although other effects, such as electromagnetic modes in the sample holder may also contribute." (Sec. III)

**Internal evidence.** No measurement of fabricated geometry. The "deviations" are those of one degenerate solution (C-01), so their size is not determined.

**Literature.** Package and wiring paths are known contributors [C-002, C-003].

**Alternatives.** Degeneracy of the fit; missing paths; inaccurate design simulation.

**Standard practice.** Compare identifiable combinations with the design values of the same combinations (P-6).

**Strongest reading.** The fitted and designed values differ; why is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Table I
- **Would settle it:** identifiable combinations with uncertainties, compared with design.
- **Summary:** The deviations to be explained are not uniquely determined.

### C-03: excluding extra pathways fails

**Claim (verbatim).** "In contrast, excluding the additional drive pathways does not reproduce the observed frequency dependence" (Sec. III)

**Check.** Fig. 10 shows that target-only and target-plus-coupler fits fail; Table V shows the second ends with all values on bounds. A target-only drive cannot reproduce the dip in the reviewer's model either. The sentence says no more than that.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Target-only drive cannot produce the dips.

### C-04: all three path types required

**Claim (verbatim).** "This result demonstrates that the drive paths to the target qubit, coupler, and victim qubit are all required to capture the observed crosstalk." (App. F)

**Internal evidence.** Only target-only and target-plus-coupler were tested (Table V), never target-plus-victim. With the direct coupler capacitance set to zero, positive target and victim capacitances reproduce the Table I curves of both lines exactly (checks/ section 8: XY1 119.3, 122.8, 4.5, 5.5 aF; XY2 116.7, 111.0, 5.6, 7.3 aF). Refitted to the data points, XY2 with zero fits as well as with 29.5 aF (rms cross 0.021, self 0.0039; Table I values give 0.092 and 0.043). For XY1, with self points weighted fivefold, Cdc = 0 gives 0.041 self and 0.35 cross against Table I's 0.036 and 0.54 (checks/ sections 3, 7). The induced coupler amplitude from Eq. B25 remains in these fits; what is not required is the direct drive-to-coupler capacitance.

**Literature.** Not needed.

**Alternatives.** Degeneracy (C-01) explains why dropping one element costs nothing.

**Standard practice.** A necessity claim needs each element removed in turn (P-6, P-12).

**Strongest reading.** A target-only drive, or omitting all victim capacitances, fails; the direct coupler capacitance can be dropped.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 8, B25, Tables I, V; checks/
- **Would settle it:** the paper's own fit with Cdc = 0 and free victim capacitances.
- **Summary:** Without a direct coupler capacitance the model reproduces the Table I curves of both lines exactly.

### C-05: model accurately predicts experiment

**Claim (verbatim).** "The model in Sec. II, which incorporates parasitic drive capacitances, accurately predicts the experimental crosstalk observed in Sec. III." (Sec. IV)

**Internal evidence.** The curves in Figs. 3-4 are fits of five capacitances and k per line to the same data, not predictions. With the designed capacitances of Table I, the XY1 null falls at 2.85 GHz instead of about 3.9, XY2 has none, and the rms log residual of the cross-Rabi data is 1.74 on both lines with the fitted k (about 1.3 if k is chosen afresh) (checks/ section 2). XY1's dip depth is not reproduced (B-06).

**Literature.** No external test.

**Alternatives.** A model with free complex amplitudes would fit about as well; agreement after fitting does not single out the circuit values.

**Standard practice.** A prediction uses parameters fixed in advance or a held-out data set (P-15, P-9).

**Strongest reading.** The circuit model can be fitted to the XY2 data closely and to XY1 away from its dip.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01, B-04
- **Basis:** paper: Table I, Figs. 3, 4; checks/
- **Would settle it:** drive capacitances from electromagnetic simulation predicting measured nulls with no refit.
- **Summary:** The model describes the data after fitting; it did not predict them.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05
- Registry changes made in this phase: none
