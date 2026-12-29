# Group E: Implications

### E-01: Dressing can limit fidelity

**Check.** Marxer et al. 2025 [C-001] attribute part of a CZ error budget to hybridisation with the coupler, and [C-002] measure hybridised-mode coherence and its effect on the gate limit. This paper measures no gate.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001, C-002
- **Summary:** Established by the cited literature.

### E-02: Resolution up to the critical point

**Check.** Q-U data reach about 4.244 GHz and Q-L data about 4.242 GHz, past fUc = 4.252. D = 50% is the model value there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Data extend through the critical frequency.

### E-03: Dressing and effective interactions

**Check.** Figs. 3a and 4a vary together over the tuning range; both derive from the same fitted Hamiltonian.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A consistent relation within the fitted model.

### E-04: Non-linear relaxation error

**Check.** Conditional statement. If T1,eff depends on the coupling through hybridisation, as measured for coupler-hybridised modes in [C-002], then tau/T1,eff(tau) is not linear in tau. Reference [28] [C-004] uses the swap time tau = pi/(2g), equal to 1/(4g/2pi). No coherence data are given here, and the D to use would be the per-state value (C-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows as a conditional; not measured in this work.

### E-05: Characterising coherence from separately measured modes

**Claim (verbatim).** "the coherence properties of computational states cannot be characterized accurately by measuring unperturbed modes separately at a fixed detuning from the non-computational mode." (Sec. IV, p.7)

**Internal evidence.** The only basis is that at one coupler bias D(full) = 31% and D(unperturbed) = 26% (31.5 and 27.0% on the curves). No T1 or T2 is measured. The two numbers differ in what they include: the full value counts the Q share and the direct gQ-C term, the reduced one does not (C-03, D-05); at large detuning the same 0.78 ratio appears where nothing critical happens.

**Literature.** Marxer et al. 2023 [C-002] model hybridised-mode relaxation and dephasing from the rates of the uncoupled modes weighted by participation ratios evaluated at each coupler frequency, and find agreement in the gate-relevant range. That uses separately characterised modes together with a model of the operating point.

**Alternatives.** Using uncoupled-mode properties with the full Hamiltonian at the operating bias would give D(full) without the omission.

**Standard practice.** A coherence statement needs coherence data (P-21).

**Strongest reply for the authors.** The two resonant hybridised states carry very unequal coupler weights (in the reviewer's model about 24% and 6% at this bias), which measurements of Q and bus taken separately do not show by themselves; so coherence must be obtained at the operating point. Answer: that follows if separate measurements are used without a model. Ref. [25] uses uncoupled-mode rates with participation ratios at each coupler frequency and matches the data, and the paper offers no coherence data to show that this fails. The advice in E-06 is unaffected. The statement is physically plausible, hence Confidence Medium.

**Strongest reading.** A reduced model that leaves out couplings gives a different D from the full model, so the operating-point hybridisation should be computed with all couplings.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; Sec. III-IV; C-002
- **Would settle it:** Measure T1 and Tphi of the hybridised states against C bias and compare with predictions from uncoupled-mode rates and full participation ratios.
- **Summary:** No coherence is measured, and the difference shown comes from the reduced model's omissions.

### E-06: Characterise at the operating point

**Check.** Measuring hybridised-mode coherence at the gate bias is the procedure of [C-002] and [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001, C-002
- **Summary:** Standard practice in the cited works.

### E-07: Importance of estimating dressing for gates

**Check.** Fig. 4a shows D varying from 1% to 50% over about 150 MHz of tuning; [C-001], [C-002] and [C-008] connect coupler hybridisation with gate error. The paper itself measures no gate or coherence.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-001, C-002
- **Summary:** Reasonable given the shown variation and the literature.

## Group E summary

- Verdicts: 6 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
