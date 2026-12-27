# Group A: Memristive unit and pseudospin states

### A-01: Binary states as pseudospins

**Claim (verbatim).** "Experiments establish binary conductance states as Ising-type pseudospins" (Abstract; Sec. II A)

**Internal evidence.** Fig. 2c is one I-V loop with a high branch (about 4.5×10^-2 at +5) and a low branch (about 0.7×10^-2), read from the panel; the current axis prints no unit. Labelling two branches m = ±1 (Eq. 1) is a definition. No retention time, cycle count or second unit is shown; the 36-unit data are referred to the unsupplied supplement. Sec. VII D records current at an AD844 voltage-to-current stage and Fig. 2b shows a populated circuit board, so the element characterised is a circuit that behaves as a memristor; the paper does not say whether any physical memristive device is in it.

**Literature.** A methods article on resistive switching states that it describes recommended characterisation and data display [C-008, abstract only]; no specific requirement is taken from it. That repeatability and retention are needed before two branches can serve as stored states is this review's own judgement.

**Alternatives.** A loop from a designed emulator circuit shows that the circuit implements its transfer rule; it does not speak to the variability or retention of memristive devices. Nothing in the main text excludes slow loss of the stored state.

**Standard practice.** P-19: endurance, retention and spread are not shown; P-13: the number of units behind the main-text evidence is one.

**Strongest reading.** A fabricated circuit unit has two hysteretic conduction states that can be labelled as a binary variable.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c; Sec. II A; Sec. VII D; C-008
- **Would settle it:** Cycle-to-cycle and unit-to-unit distributions of G_H and G_L and a retention measurement over the time the states are used.
- **Summary:** One circuit unit shows two hysteretic conduction branches; retention, repeatability and the 36-unit data are not in the paper.

### A-02: Threshold rule attribution

**Claim (verbatim).** "The resistance evolves under the applied voltage according to the threshold rule [2, 40]" (Sec. II A, Eq. 2)

**Internal evidence.** Eq. 2 has no upper or lower bound on R_M, so as written R_M grows or falls without limit while |V| > V_t. V_t and β are never given.

**Literature.** Pershin et al. write the rate as -βV + 0.5(β-α)(|V+V_T| - |V-V_T|), multiplied by step functions that hold the resistance between M1 and M2 [C-001]. With α = 0 this is a threshold law of the same magnitude with the opposite sign convention. Dowling and Pershin use stochastic memristors with voltage-dependent switching rates, not Eq. 2 [C-002].

**Alternatives.** The sign can follow from a polarity convention; the paper does not state it.

**Standard practice.** P-20: parameters of the model are absent.

**Strongest reading.** A deterministic threshold law of the kind in ref. 2, with bounds omitted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002; paper: Eq. 2; Fig. 2c
- **Would settle it:** State V_t, β and the resistance bounds and overlay the model loop on Fig. 2c.
- **Summary:** Ref. 2 has a threshold rule with resistance bounds and opposite sign convention; ref. 40 uses stochastic switching; no fit to Fig. 2c is shown.

### A-03: Hysteretic I-V loop

**Check.** Fig. 2c shows hysteresis through the origin with two slopes, about 6:1. The current unit is not printed and only one loop is shown; neither changes this observation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Fig. 2c shows a loop through the origin with two branches.

### A-04: 36-unit reproducibility

**Claim (verbatim).** "Cycle-resolved measurements of all 36 units further demonstrate reproducible programming and readout, with consistently separated high- and low-conductance states across the array" (Sec. II A)

**Internal evidence.** No main-text figure shows data from more than one unit.

**Literature.** Not a literature question.

**Alternatives.** Cannot be assessed.

**Standard practice.** P-19 device-to-device spread.

**Strongest reading.** Nothing beyond the single loop of Fig. 2c.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II A; Ref. [46]
- **Would settle it:** Supply the 36-unit cycle data.
- **Summary:** The data are only in the supplement, which is not available.

### A-05: State variable set by history

**Check.** Hysteresis (Fig. 2c) shows history dependence, and Eq. 2 is the design rule of the unit (Fig. 2a). Retention is judged under A-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. 2; Fig. 2c
- **Summary:** The hysteresis loop and the designed threshold law agree qualitatively.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
