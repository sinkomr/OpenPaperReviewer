# Phase 3: Group C, Bulk gap

### C-01: Calculated gap

**Check.** Fig. 3a shows a 25.48 meV indirect gap. Strain state, gate field and material parameters are not given, so the four figures quoted cannot be reproduced. Ref. [18] calculated up to about 25 meV for x = 0.40 [C-005], a similar scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-005
- **Summary:** A k·p calculation of plausible size; inputs unstated.

### C-02: Conductance minimum and gate control

**Check.** Fig. 3c shows a minimum in each trace that moves to more negative front-gate voltage as the back gate increases.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** The minimum and its gate shift are plain.

### C-03: Insulating hybridization gap

**Claim (verbatim).** "These results confirm that strained-layer InAs/In0.5Ga0.5Sb QWs display an insulating hybridization gap" (p. 7)

**Internal evidence.** At 300 mK the Vback = 0 V minimum is about 10 µS per square (text and Fig. 3c), about 0.26 e²/h; it falls to a value not resolvable on the 0-2000 µS axis at +8 V. In Fig. 3d the Vback = 0 V conductance flattens below about 10 K at about 18-20 µS (1/G about 50-55 kΩ).

**Literature.** The cited strained-layer studies reach about 100 MΩ per square at 20 mK [C-002] and over 100 MΩ at 30 mK [C-003]. These are much colder than the 300 mK here: the supplement of [C-002] gives about 300 kΩ per square at about 500 mK, against about 100 kΩ here at 300 mK. The bulk here may be far more resistive at 30 mK; it was not measured there.

**Alternatives.** A disorder-broadened gap with residual or hopping states, or inhomogeneity, gives the same minimum with finite conductance.

**Standard practice.** An insulating bulk is judged by the minimum conductance against temperature and against the edge conductance it must not short (P-14, P-15).

**Strongest reading.** A gap-like minimum exists; the bulk is strongly suppressed at large positive back gate but conducts substantially at Vback = 0 V.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7, Fig. 3c,d; C-002; C-003
- **Would settle it:** Corbino conductance at 30 mK, on a logarithmic scale, at the gate settings used for the edge data.
- **Summary:** At the back-gate setting of the edge data the bulk still conducts at 300 mK, and was not measured colder.

### C-04: Activation gap 244 K

**Claim (verbatim).** "Arrhenius analysis at higher temperatures yield a gap value of approximately 244 K (about 21 meV)" (p. 7, Fig. 3d)

**Internal evidence.** The dashed line in the inset of Fig. 3d follows only the highest-temperature points. Digitized (about ±10 % in 1/G): 1/G changes from about 4.4 kΩ at the top temperature (100 K) to 9.5 kΩ near 70 K, then to 16.6 kΩ near 45 K, and saturates near 55 kΩ. With 1/G ∝ exp(Δ/2kBT), the local Δ is about 2 × ln(9.5/4.4)/(0.0143 - 0.0100 K^-1) ≈ 360 K for the first segment (260 K if the first point is placed where it is drawn, at 0.0087 K^-1) and 2 × ln(16.6/9.5)/(0.0226 - 0.0146) ≈ 140 K for the next. No fit window or uncertainty is given.

**Literature.** [C-002] also estimates strained-layer gaps from high-temperature Arrhenius slopes and notes non-activated tails. [C-004] fits two activation terms plus a constant and reports 35 meV at x = 0.40, above the 21 meV here.

**Alternatives.** A parallel temperature-dependent channel or a constant background (the saturation) changes the apparent slope; thermal smearing at kT near Δ/3 does too.

**Standard practice.** A gap needs a stated window spanning a good fraction of a decade or more, or a multi-term fit, with uncertainty (P-1, P-4, P-6, P-15).

**Strongest reading.** A high-temperature activation scale of order 100-350 K, consistent in order of magnitude with the calculation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d inset; C-004
- **Would settle it:** A fit including the saturating channel, over data to 150-300 K, with window and uncertainty, and an in-plane-field or second-gate-setting check.
- **Summary:** The value depends on the chosen window; only its order of magnitude is set.

### C-05: Origin of gap difference

**Claim (verbatim).** "This difference can be attributed to the fact that the experimental values depend on the gate bias (which changes the degree of band inversion)" (p. 7)

**Internal evidence.** No calculation with gate field, and no gap against gate voltage, is shown.

**Literature.** [C-004] finds the gap of such wells does depend on back gate, so the mechanism is possible; it also notes single-exponential Arrhenius fits can underestimate the gap.

**Alternatives.** Fit window, disorder broadening and uncertainty in thickness or composition could each give a 17.6 % difference; the fit window alone moves Δ by far more (C-04).

**Standard practice.** An attribution needs the calculation repeated at the measurement bias (P-9).

**Strongest reading.** Gate bias is one possible contributor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7, Fig. 3d; C-004
- **Would settle it:** Self-consistent calculation at Vback = 0 V and measured Δ against Vback.
- **Summary:** The cause of the difference is asserted, and the difference is within the fit ambiguity.

### C-06: Gap and edges match theory

**Claim (verbatim).** "both the gap energy and property of edge states align with theoretical predictions" (p. 3)

**Internal evidence.** Gap: measured 21 meV (with the window dependence of C-04) against 25.48 meV calculated for sample A; no measured gap for sample B. Edge states: the paper gives only a qualitative expectation (a field breaks time-reversal symmetry and opens an edge gap, p. 9), no predicted value or functional form.

**Literature.** No outside source needed.

**Alternatives.** Not applicable.

**Standard practice.** Agreement claims need both numbers with uncertainties (P-9, P-11).

**Strongest reading.** The sample A activation scale is comparable to the calculated gap.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 3, 7, 9
- **Would settle it:** An explicit quantitative edge prediction with its measurement, and a gap uncertainty.
- **Summary:** Only rough gap agreement for one sample is shown; no quantitative edge prediction is compared.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04
- Registry changes made in this phase: none
