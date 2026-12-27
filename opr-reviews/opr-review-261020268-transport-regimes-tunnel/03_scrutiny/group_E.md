# Group E: Model and fits

Re-read: Sec. IV pp.4–7 (Eqs. (1)–(14)), Figs. 2(b), 3(b), Suppl. I–V (Tables S1, S2; Figs. S1–S7; Figs. S1 and S7 viewed as images).

### E-01: a unified Usadel description connects the three regimes

**Claim (verbatim).** "A unified Usadel-based description connects these regimes through the self-consistent pair potential of the intermediate s-layer." (Abstract)

**Internal evidence.** The framework (Eqs. (1)–(8)) is the standard dirty-limit Usadel and Kupriyanov–Lukichev formulation, the same one used in [46]. It is solved for Samples B and C only (Table S1). Sample A is placed in the framework by argument ("place the device in the limit ∆s ≃ ∆Al", p.6), with no calculation, no parameter set and no curve. Fig. 1(b) shows an "AB fit", not a model curve. Within the Nb pair, B and C share Tc, Tc,s, γ and ξs, but they need different effective Py and interface parameters (E-02). The "connection" between regimes is therefore an organizing framework in which each sample gets its own Py/interface parameters. It is not one parameter set that the interlayer thickness alone carries from one regime to the next.

**Literature.** C-001 (full text) uses the same equations and predicts the modes (1a), (1b) and (2). The framework is standard and correctly applied as far as the equations go.

**Alternatives.** Not applicable to a framing claim. The question is how much the framework constrains.

**Standard practice.** A unifying model claim is strongest when one parameter set, varied only in the controlled variable, reproduces every sample (P-21, P-34).

**Strongest reading.** One Usadel framework describes both Nb devices with partly shared parameters. The Al device is consistent with its bulk-like limit by argument.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV p.6; Table S1; Fig. 1(b); C-001
- **Would settle it:** a Sample A calculation with stated parameters, and Nb fits in which only ds differs between samples (or a quantified reason why the Py parameters must differ)

### E-02: the self-consistent calculation accounts for both Nb devices

**Claim (verbatim).** "a self-consistent calculation of the s/F/S proximity electrode, combined with perturbative tunnel coupling to the outer electrode, accounts for Nb devices with different thickness of the superconducting interlayer." (Abstract)

**Internal evidence.** The curves reproduce the data well. For Sample B (Fig. S1) the RMSE is 15.03 µV on a 1.1-mV scale, about 1.4 %. For Sample C (Fig. 3(b)) the RMSE is 2.47 µV on a 44-µV scale over 0.5–4 K, about 6 %. The parameters, though, are not common. Each Nb sample has four of its own (Table S1):
- dF/ξD,F = 0.35 against 0.50, for nominally identical 3-nm Py layers;
- heff = 1.0 against 6.8, a factor 6.8, and both far from the bare estimate hbare ≈ 92 (Suppl. V);
- γB = 2 against 4;
- ζI = 0.73 against 0.59.

Sample C has 6 points in Fig. 3(b) (8 in Fig. S7), and the 10-mK point is excluded from the fit. Four sample-specific parameters, together with the fixed shared ones, are therefore set by about 6–7 points. The paper states the parameters are "correlated effective quantities" and "should not be interpreted as unique microscopic determinations" (p.6, Suppl. I). It gives no uncertainties, correlation analysis or fitting procedure (P-21, P-22, P-24, P-2). The difference between the two devices is thus carried by thickness together with large changes in Py and interface parameters. "Accounts for Nb devices with different thickness" suggests more than that.

**Literature.** C-001: this kind of model can produce the regimes in question.

**Alternatives.** With this many correlated free parameters, other parameter sets, for example a higher Tc,s with different γB or heff, may fit as well. The paper does not explore this.

**Standard practice.** Fits used as evidence for a mechanism report parameter uncertainties and correlations, residuals, and sensitivity to fixed inputs (P-21–P-24).

**Strongest reading.** The self-consistent model can reproduce both Nb IcRN(T) curves when the Py and interface parameters are allowed to differ between the samples. It demonstrates consistency, not a test.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1; Figs. 3(b), S1, S7; Suppl. V; Sec. IV p.6
- **Would settle it:** a fit with the Py/interface parameters shared between B and C (only ds differing), or parameter confidence regions showing which parameters the data actually constrain

### E-03: common footing for the two Nb devices

**Check.** As a description of the method it is accurate. Table S1 confirms that Tc = 8 K, Tc,s = 6 K, γsF = γFS = 1 and ξs = 10.7 nm are shared, as stated. The limits of this common footing are dealt with in E-02.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-04: Sample B fit reproduces the low-T scale and the 5.5–8 K tail

**Check.** Fig. S1(a,b) shows the curve passing through the data across the full range, including the 5–8 K tail, with RMSE 15.03 µV (Table S1). This is a statement about the fit and is shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-05: the calculation places Sample C in a strongly suppressed s state

**Claim (verbatim).** "The calculation places the 10-nm-interlayer sample in a proximity-supported, strongly suppressed s state, close to the SInFS limit in which the interlayer is effectively driven normal (n)." (Abstract)

**Internal evidence.** Figs. S4–S6 show the model's output for Sample C: |Δs| ≤ 33 µeV in the interlayer (Fig. S4), against ΔR ≈ 0.9–1.2 meV in the right electrode (Fig. S5), with a finite tunnel-side F0 (Fig. S6). This is what the calculation gives for the chosen parameters. The thickness criterion supports the same conclusion independently of the fit. With ξs ≈ 10.7 nm (D-07), ds = 10 nm lies below dsc = (π/2)ξs ≈ 17 nm (C-001). Two points remain open. (i) Robustness: whether every parameter set that fits the 6–8 points also gives a strongly suppressed Δs is not shown (E-02). (ii) Consistency with the measured gap: Vgap = 1.94 mV (D-03), against 2.6 mV for the reference. If the left electrode contributes about 1.3 meV (half the reference's 2.6 mV), the s side has a spectral gap of about 0.6 meV. That is compatible with a proximity minigap even when the local Δs is small, but the model's tunnel-side density of states was not compared with it.

**Literature.** C-001 calls mode (2) "SInFS" and notes that a residual pair potential comes from proximity to the right S electrode. This matches "proximity-supported".

**Alternatives.** Not applicable to what the model outputs. For the sample itself, see E-02.

**Standard practice.** Checking the model's predicted spectral gap against the measured Vgap would be a strong independent test (P-35). It is good to have and does not undermine the claim as worded.

**Strongest reading.** As written: the calculation, and independently the thickness criterion of [46], put Sample C in the suppressed-s regime.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-06: π branch as a model prediction

**Check.** In Fig. S4, Δs < 0 with ΔR > 0, which the model calls the π branch. The paper says explicitly that this is "a model prediction" needing a phase-sensitive measurement, so the claim is stated within its evidence.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-07: reduced model with ETh^eff ≃ 70 µeV over 0.5–4 K

**Check.** Table S2 gives ETh^eff = 71.5 µeV, ηq = 0.278 and RMSE 1.59 µV for the 0.5–4 K fit, and Fig. S7 shows the curve following the points. Including the 10-mK point changes ETh^eff to 101.1 µeV (+41 %) and ηq to 0.169 (P-14), so the fitted scale depends on the fit range. A minor consistency point: Fig. S7 plots eight Sample-C points (0.01, 0.5, 0.8, 1.0, 1.5, 2, 3, 4 K), while Fig. 3(b) plots six (no 0.8 K or 1.5 K points) (P-3).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-08: the reduced long-junction model captures the same limiting physics

**Claim (verbatim).** "A reduced nonlinear long-junction description captures the same limiting physics." (Abstract)

**Internal evidence.** The reduced model (Eqs. (9)–(14)) assumes Δs ≃ 0 and, with two free parameters, reproduces the 0.5–4 K decay (E-07). The authors call it "complementary" and say it "is not used to determine the self-consistent parameters" (p.7, Fig. S7 caption). So it is a consistency check made under the same suppressed-s assumption, not an independent test. ETh^eff moves by 41 % when the 10-mK point is included, so the composite scale is only loosely fixed. The abstract claim is modest: that the reduced description "captures" the limit.

**Literature.** C-001 treats the mode (2) limit analytically. The reduced model is consistent with it.

**Alternatives.** A two-parameter monotonic form can follow many decaying IcRN(T) curves, so the fit itself discriminates little. The claim does not say it does.

**Standard practice.** Fine as stated (P-14, P-21).

**Strongest reading.** As written: in the suppressed-s limit, a two-parameter nonlinear long-junction expression describes the Sample C data between 0.5 and 4 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group E summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02 (C-04, F-02), E-03 (F-04, F-07), E-05 (F-01)
- Registry changes made in this phase: none
