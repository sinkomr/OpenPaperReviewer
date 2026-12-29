# Phase 3: Group C, Model results and comparison

### C-01: Model reproduces the experiments

**Claim (verbatim).** "whose relaxation dynamics reproduces remarkably well the findings observed in our experiments" (Abstract)

**Internal evidence.** The model gives a stress peak after unloading that grows and moves later with waiting time and step. It does not reproduce the waiting-time scaling (C-02): model peak time goes as about t_W^2, the experiments as t_W^1.0-1.17. Model α_K is linear-to-sigmoidal in t_W, the experimental one logarithmic; the paper bridges this by a time mapping (C-04). The text says no quantitative agreement can be expected, yet states that results are 'remarkably consistent'.

**Literature.** Ref. [62] reports the same qualitative effect in this model [C-004].

**Alternatives.** Many models give a non-monotonic two-step response, including independent relaxation modes [C-001] [C-002]; qualitative agreement does not discriminate.

**Standard practice.** A comparison would state which observables are matched and which are not (P-5, P-11).

**Strongest reading.** The model reproduces the qualitative phenomenology: a delayed peak whose time and height increase with waiting time and step.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3 row 3, p. 5; C-001
- **Would settle it:** A model prediction for peak time against waiting time, in laboratory time, compared with the data.
- **Summary:** Qualitative agreement only; the waiting-time scaling differs.

### C-02: Model peak time linear in waiting time

**Claim (verbatim).** "we recover that the peak location ∆tP scales approximately linearly with the waiting time." (p. 5)

**Headline flag.** Set to no: the abstract claims that the model reproduces the findings (C-01), not this law; the law is a body result.

**Internal evidence.** Fig. 3 bottom right, digitized here (±0.03): Δt_P = 0.07, 0.16, 0.28, 0.43, 0.68, 0.78, 1.13, 1.32, 1.72, 2.06 for t_W = 0.5 to 2.75. A log-log fit gives exponent 1.96 ± 0.03 (1.95 ± 0.06 for t_W ≥ 1). Δt_P/t_W rises from 0.14 to 0.75. Fig. 2 bottom right agrees: the rescaled peaks spread from about 0.04 to 0.74. The same page also says the dependence 'appears to be slightly faster than linear'.

**Literature.** The companion [62] (Fig. 25) plots mean-field peak time against waiting time under a different protocol (step chosen to bring the stress to zero): it rises, then levels off or falls, so it gives no support for proportionality [C-004].

**Alternatives.** Above t_W = 1.25 a linear fit has slope about 1.1 and offset about −1, close to the onset of isophragmic aging (t ≈ 1). That is linearity in time past an onset, not the proportionality claimed and seen in the materials.

**Standard practice.** A fit on log-log axes (P-6).

**Strongest reading.** Model peak time increases with waiting time, close to quadratically over the range simulated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2 and 3, bottom row; C-004
- **Would settle it:** Simulations over at least two decades of t_W with a fitted exponent.
- **Summary:** The paper's own model data scale as about t_W squared.

### C-03: Model alpha_K increases

**Check.** Fig. 3 bottom row: α_K rises monotonically from 0.004 to 0.33 with t_W and from 0.08 to 0.28 with step.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly by the plotted simulation data.

### C-04: Material and laboratory time

**Claim (verbatim).** "the stress recovery ratio scales linearly with material time and logarithmically with laboratory time. This is again consistent with a scenario of activated events." (p. 5)

**Internal evidence.** Model α_K is roughly linear in event time for t_W ≈ 0.75-2.25; experimental α_K is roughly linear in log t_W, suggesting t_lab ∝ exp(c n). Then Δt_lab/t_W,lab = exp(cΔn) − 1, constant only if Δn = n_P − n_W is independent of n_W. The model's Δn grows about as n_W^2, so this ratio would rise steeply, against the data. (This review's derivation; it assumes one global mapping, which a state-dependent activation rate need not obey.)

**Literature.** The companion [62] (Sec. VII.C) sketches a low-temperature rate depending on the gap state; it is not applied to these peak times [C-004].

**Alternatives.** A different, waiting-time-dependent mapping could be proposed, but none is given.

**Standard practice.** A stated mapping tested on both observables (P-5).

**Strongest reading.** The two α_K trends can be related by an exponential time mapping; the same mapping does not carry the model peak times onto the measured ones.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 3; C-004
- **Would settle it:** Apply an explicit event-to-time mapping (for example kinetic Monte Carlo) to the model and compare peak times.
- **Summary:** No event-to-time mapping is shown; the simplest one implied by the α_K trends does not reproduce the peak-time law.

### C-05: Temperature and barrier times not essential

**Claim (verbatim).** "Since our underlying model is event-based and driven by activities at the weakest sites, our results imply that neither temperature nor barrier-crossing times are essential for reproducing the experimentally observed non-monotonic stress relaxations" (Abstract)

**Internal evidence.** The model shows non-monotonic stress without a clock. But its update rule, lowest barrier first, is introduced as the T → 0+ limit of thermal activation (p. 4), and its peak-time law does not match experiment (C-02).

**Literature.** Athermal or independent-mode descriptions of the effect exist [C-001].

**Alternatives.** Thermal activation or yarn and chain viscoelasticity may set the measured kinetics; nothing excludes them.

**Standard practice.** Claims about what is inessential for real materials need a test on the materials, such as temperature variation (P-5).

**Strongest reading.** An event-ordered model without physical time can give qualitative non-monotonic relaxation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4-5
- **Would settle it:** Temperature dependence of the peak time in both materials, and model peak times after a time mapping.
- **Summary:** Holds for qualitative behaviour in the model, not for the measured kinetics.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see the registry
- Registry changes made in this phase: none
