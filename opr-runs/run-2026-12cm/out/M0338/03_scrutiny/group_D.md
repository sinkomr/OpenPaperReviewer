# Phase 3: Group D, Two-population model

### D-01: Steady state of the model

**Check.** Rederived: with exchange balance CU = rCD and flux vD CD - vU CU = Vave Cin, Css/Cin = (1 + r)/(βD - rβU). Diffusive terms vanish for a uniform state.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Algebra is correct.

### D-02: Population ratio fit

**Check.** Fig. S5: model r = A/(γ̇(w + ℓc)) with two fitted constants follows 24 measured ratios mostly within their error bars (30 µm, 63.5 µm/s: 0.80 against 0.695 ± 0.12). It is a fit, not a prediction, and A and ℓc carry no uncertainties.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Two-parameter fit matches the ratios within error.

### D-03: Fitted a and b

**Claim (verbatim).** "yields a = (1.24 ± 0.03) µm/s (Fig. S3) and b = a/A = (1.21 ± 0.03)×10−3" (Sec. C)

**Internal evidence.** Fig. S3 has a shallow minimum near 1.2-1.3 µm/s: the sum of squared errors is about 4130 there, 4190 at 1.0 and 4170 at 1.5 (±20), a change of about 1-1.5% (it rises much more below 0.7 and above 5). No noise model is given for ±0.03. Other figures do not use this value: Fig. 4E is a line reaching 200 s at 200 µm, which is w/a with a = 1.0 µm/s, and Figs. 4C-D correspond to a near 2 µm/s (F-02).

**Literature.** No source applies.

**Alternatives.** Cin from t = 0, the fixed velocities and the assumed rate laws are all held fixed in the fit; an error in any of them moves a. A direct numerical solution of Eqs. (1)-(4) by the reviewer (30 µm, DD = DU = 0) gives a half-rise time at 3.58 mm of 6.56, 6.52 and 6.46 min for a = 1.0, 1.24 and 2.0 µm/s, so the transient at one position constrains a weakly.

**Standard practice.** Uncertainty from resampling runs, a profile over the fixed inputs, and a test on the 6.07 and 10.74 mm data that were not fitted (P-15).

**Strongest reading.** The fit prefers a of order 1-2 µm/s under the assumed forms; a precision of 2% is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S3; paper: Fig. 4E; paper: Fig. S7
- **Would settle it:** Refit using all three positions with a stated error model, and regenerate Fig. 4 from one parameter set.
- **Summary:** Shallow minimum, unexplained ±0.03, and figures built with other values.

### D-04: Transition times 24-160 s

**Claim (verbatim).** "The inferred downstream-to-upstream transition times, τDU = w/a, range from 24 to 160 s." (Sec. C)

**Internal evidence.** w/1.24 gives 24 s and 161 s, but the plot of the same quantity, Fig. 4E, runs from 30 s to 200 s (±3 s). Fig. 4F is consistent with 4E (66 s at 200 µm = r × 200 s with r = 0.34), not with the text (55 s).

**Literature.** No source applies.

**Alternatives.** A plot made with an earlier value a = 1.0 µm/s would explain it; the paper gives no explanation.

**Standard practice.** P-9.

**Strongest reading.** Under the assumed form, τDU is tens to hundreds of seconds; the paper gives two different ranges.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4E; paper: Sec. C
- **Would settle it:** State which a produced each panel.
- **Summary:** Fig. 4E shows 30-200 s, not 24-160 s.

### D-05: 1/w scaling supported by simulation

**Claim (verbatim).** "The scaling kDU ∝ 1/w is supported by simulations of self-propelled ellipsoids" (Sec. C; Fig. S2)

**Internal evidence.** Fig. S2 shows simulated times rising nearly in proportion to width, from 1.2 to 7.3 s at 63.5 µm/s, so six to sevenfold for a 6.7-fold width change. The fitted times are 24-160 s (30-200 µm), about 20 times longer. The simulated quantity is the time to go from a 1×1 µm² region near an edge to a like region a distance ℓ downstream, with ℓ not given; this is not the waiting time for a downstream swimmer to become an upstream one. The simulations omit wall and corner interactions.

**Literature.** Run statistics follow ref. [36], not opened here.

**Alternatives.** Many geometries give a transit time linear in width, so the slope alone does not identify the mechanism.

**Standard practice.** A model justification states the quantity computed and compares magnitudes.

**Strongest reading.** A related simulated transit time grows about linearly with width.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S2; paper: Supporting Information
- **Would settle it:** Compute from the simulations the actual downstream-to-upstream waiting time, with ℓ stated, and compare its size with w/a.
- **Summary:** Simulated times are ~20 times shorter and defined differently.

### D-06: Steady states reproduced with shared parameters

**Claim (verbatim).** "The model reproduces the measured steady-state concentrations across all four flows and six channel widths using the same parameters a, b, and ℓc" (Sec. C, Fig. 4B)

**Internal evidence.** Fig. 4B (logarithmic axes) shows close agreement. In steady state Css = Cin(1 + r)/(βD - rβU), so a and b enter only through r, which was fitted to the measured CU/CD (D-02). Cin is taken from each run's own data and vD, vU are measured. The model plateau divided by the model amplification for 30 µm gives Cin ≈ 4.0 C0, the t = 0 reading, whereas the measured flux J/J0 = 4.6 implies 4.6 (the difference is within the plotted standard deviation of J/J0, about ±1).

**Literature.** No source applies.

**Alternatives.** Agreement would follow for any a, so it does not test the rates.

**Standard practice.** A test would predict Css for conditions not used in any input (P-15).

**Strongest reading.** Given each run's inlet value and velocities and a two-parameter fit of r, steady states are recovered.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4B; paper: Eq. (7)
- **Would settle it:** Predict held-out widths or flows with Cin from an independent rule.
- **Summary:** Agreement relies on per-run inputs from the same data and does not test a or b.

### D-07: Model captures dynamics in 24 conditions

**Claim (verbatim).** "A two-population model captures the internal transport dynamics across 24 combinations of confinement and flow" (Abstract)

**Internal evidence.** Figs. 4A and S4 show model and data for all 24. The rise and level are followed at 63.5 µm/s; residual offsets reach about 1 C0 (70 µm, 63.5 µm/s), and at 265.5 µm/s the data drift over tens of minutes while the model is flat after about 2 min. The model is compared only at 3.58 mm. It gives no axial decline, although Css falls 18% and r 11-15% along the channel, which the paper states.

**Literature.** One-dimensional two-state descriptions are used in refs. [3], [8] [C-009] [C-003].

**Alternatives.** A single effective population with the same Cin and velocities would give the same plateaus and nearly the same arrival time (D-03); no comparison is made.

**Standard practice.** P-15: compare with data not used in the fit, such as the two downstream positions, which exist.

**Strongest reading.** At 3.58 mm the model, with per-run inputs, describes the rise and plateau of 24 curves approximately.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4A; paper: Fig. S4; paper: Fig. S6A
- **Would settle it:** Overlay the model on the 6.07 and 10.74 mm transients without refitting.
- **Summary:** Shown at one position only, with inlet values taken from the data.

### D-08: Exchange rates inferred

**Claim (verbatim).** "This allows us to infer exchange rates inaccessible to conventional short-trajectory measurements." (Abstract)

**Internal evidence.** The ratio r is measured. The absolute rates come from one constant a, fitted under two assumed forms. The minimum is shallow and the paper's figures use three different effective values (D-03, D-04, F-02).

**Literature.** No independent measurement of the rates is cited or made.

**Alternatives.** Other rate laws with the same ratio could fit the transients as well; none is tried.

**Standard practice.** Independent check by long Lagrangian tracking in one channel, which the paper notes is needed for direct measurement, or comparison of alternative forms (P-15).

**Strongest reading.** The data fix the ratio of the rates and, loosely, their order of magnitude, conditional on the assumed forms.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. C; paper: Fig. S3; paper: Fig. 4E
- **Would settle it:** Track single cells over minutes in one channel and compare the dwell times with w/a and 1/kUD.
- **Summary:** Only the ratio is well constrained; absolute rates are loose and inconsistently reported.

### D-09: Distinct dependencies of the two times

**Claim (verbatim).** "The inferred transition times show distinct dependencies on confinement and flow (Fig. 4E–G)." (Sec. C)

**Internal evidence.** kDU = a/w and kUD = γ̇ b(1 + ℓc/w) are written down before fitting, so the independence of τDU from flow and the slope -1.0 of τUD against Vmax in Fig. 4G are built in. The text says τDU "depends weakly on flow", while Fig. 4E has no flow dependence by construction. The abstract calls these "proposed functional forms".

**Authors' reply.** The paper says the forms are chosen: Sec. C, "Modeling exchange rates" ("we model the rates as", "we assume shear-controlled escape"), the Abstract ("proposed functional forms") and the Conclusions ("We propose expressions"). The limitation is therefore stated, and the Abstract and Conclusions do not ignore it; the Sec. C sentence should not present the dependencies as a finding. Severity is Minor for this reason.

**Literature.** No source applies.

**Alternatives.** Any pair of rates whose ratio goes as 1/(γ̇(w + ℓc)) fits the steady state; which factor sits in which rate is not tested.

**Standard practice.** Fit each condition's rates freely and then examine the dependence (P-15).

**Strongest reading.** The ratio τUD/τDU falls with width and shear (measured, D-02). The separate dependencies are assumptions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. C, Eq. (8); paper: Fig. 4E-G
- **Would settle it:** Per-condition free fits of kDU and kUD.
- **Summary:** The dependencies are imposed by Eq. (8), not inferred.

### D-10: Cin measured

**Claim (verbatim).** "we used the measured channel-specific inlet concentration Cin in the boundary condition, Eq. (3)" (Sec. C)

**Internal evidence.** For each channel the model takes "the concentration measured at t = 0 in Fig. 3A" at 3.58 mm as Cin, after a flush at flows some 10-40 times higher than those studied. Fig. 3A shows only 63.5 µm/s; values for the other three flows are not given. Methods says the inlet position was imaged, but no inlet data appear.

**Literature.** No source applies.

**Alternatives.** The t = 0 value may reflect the high-flow state or residual cells and not the supply at the working flow. For 30 µm it (about 3.9-4 C0) is 13-16% below J/J0 = 4.6, though the model's flux condition requires them to be equal; the gap is within the plotted standard deviation of J/J0, so it is a weak indication only.

**Standard practice.** Measure Cin, or the flux, at the entrance at the working flow (P-3).

**Authors' reply.** The use of the t = 0 reading is stated (Sec. C), and Methods says the flush restores the inlet concentration throughout the channels. That is an assumption, not a measurement at the working flow, and the paper does not offer it as a limitation: it calls the value the measured inlet concentration.

**Strongest reading.** A channel-specific concentration at t = 0 at 3.58 mm was used as a proxy for the inlet value.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. C; paper: Methods, Experimental protocol
- **Would settle it:** Report the recorded inlet-position concentration and flux against time for all runs.
- **Summary:** Cin is a t = 0 reading downstream, not an inlet measurement.

### D-11: Common inlet value underpredicts

**Check.** Recomputed: with Cin = C0 the 30 µm plateau is (1 + r)/(βD - rβU) = 3.4 (r = 0.77) to 3.6 (r = 0.80), against 14.3 measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the model; recomputed.

## Group D summary

- Verdicts: 3 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-08
- Registry changes made in this phase: none
