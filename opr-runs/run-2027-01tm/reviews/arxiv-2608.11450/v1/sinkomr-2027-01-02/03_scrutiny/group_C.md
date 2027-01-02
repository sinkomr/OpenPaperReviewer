# Phase 3: Group C, Interpretation of the layer dependence

### C-01: Ec·d as the interaction-strength measure

**Claim (verbatim).** "Based on Dc, the interaction strength can be evaluated via the critical potential difference between the top and bottom surface states, 𝐸𝑐 ⋅ 𝑑" (Results A, p. 5; Fig. 2d)

**Internal evidence.** Recomputed Dc(N-1)(0.335 nm)/4 from the Fig. 2c readings: 23.1, 36.2, 41.5, 40.2, 35.2, 33.5 meV for N = 4-9, which reproduces Fig. 2d (23, 37, 42, 41, 36, 34). So Ec·d is the applied D divided by the background ε = 4, with no electronic screening; the formula is not stated. SI 6 gives S = 1 - ΔU_screened/ΔU_unscreened = 0.88-0.95 for 4L-7L at low D, and Fig. 2e shows an end-to-end difference of about 1 meV at 0.04 V/nm.

**Literature.** Refs. 20 and 26 are transport spectroscopy by source-drain bias, which measures an energy directly; that is not what is done here.

**Alternatives.** A defence: the calculation is a gapless Hartree model, and inside the gapped LAF state screening would be much weaker, so ΔU there could approach Ec·d. At the transition from the semimetal side the paper's own model says it does not. No self-consistent treatment of the LAF state is given.

**Standard practice.** A derived energy scale needs its formula, its ε and its relation to the gap (P-2, P-11).

**Strongest reading.** Ec·d is a well-defined applied-field scale, proportional to Dc×(N-1). It has not been shown to equal the interlayer potential or to measure interaction strength.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 2d,e, SI 6, Fig. S7
- **Would settle it:** State the formula, and compute the interlayer potential at Dc with a self-consistent Hartree-Fock treatment of the LAF state, or measure the gap by source-drain bias spectroscopy.
- **Summary:** Fig. 2d equals the external field times thickness over 4, while the paper's own calculation screens 88-95 percent of that potential on the semimetal side.

### C-02: Interaction strength peaks at six to seven layers

**Claim (verbatim).** "the Ec*d increases with layer number and peaks at 6 and 7, indicating maximal interaction strength" (Results A, p. 5)

**Internal evidence.** Since Dc is constant from 4L to 6L (B-07), Ec·d rises there only because thickness rises. Error bars overlap between 5L, 6L and 7L. The 7L and 9L inputs come from other papers.

**Literature.** STM [C-002] finds correlated splitting largest at 6L; DFT [C-003] gives 38.6, 51.0, 55.7, 55.8, 55.3, 53.2 meV for N = 3-8, flat from 5L to 7L.

**Alternatives.** A constant Dc could instead reflect a balance of gap and screening that both change with N.

**Standard practice.** Needs an independent gap measure (P-8).

**Strongest reading.** Ec·d as defined is largest near 6-7 layers, in line with STM on where correlations peak.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d; C-002; C-003
- **Would settle it:** An independent gap measurement against N in the same devices.
- **Summary:** The Ec·d maximum is reproduced, but its rise from 4L to 6L is entirely the (N-1) thickness factor and its reading as interaction strength is not established.

### C-03: Agreement with STM and DFT

**Check.** STM [C-002] has the maximum at 6L and a nonzero 3L splitting. DFT [C-003] rises from 38.6 meV at 3L to a plateau at 5-7L. Fig. 2d has zero at 3L. The sentence should say which features agree.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003; paper: Fig. 2d
- **Would settle it:** A corrected statement with its scope and the supporting data.
- **Summary:** Agreement holds for a maximum near six layers, not for the trilayer, where both sources find a sizeable gap.

### C-04: Competition of density of states and screening

**Claim (verbatim).** "The nonmonotonic layer number dependence of LAF reflects the competition between the density of surface states and screening effects" (Results A, p. 5)

**Internal evidence.** No calculation includes the interaction that makes the LAF gap.

**Literature.** STM [C-002] proposes the same competition with Hartree-Fock support; Koshino [C-004] treats field screening, not suppression of correlations.

**Alternatives.** Band reconstruction (the paper's own Discussion), disorder, or device differences; 7L-9L points mix sources.

**Standard practice.** A mechanism claim needs a calculation or a control variable (P-6).

**Strongest reading.** The trend is compatible with this competition.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5 and Discussion item 1; C-002
- **Would settle it:** A Hartree-Fock calculation of the gap versus N with and without screening and trigonal warping.
- **Summary:** A plausible mechanism, also proposed by the STM work, but not tested here, and the Discussion offers trigonal warping instead.

### C-05: Rise of the LPI onset defies unscreened models

**Claim (verbatim).** "defying unscreened Coulomb interaction models" (Abstract; p. 5)

**Internal evidence.** For rigid potentials ΔU = eDd/ε grows with thickness, so a fixed threshold would give a falling onset D.

**Literature.** Screened calculations [C-004] and the thickness data of [C-001] agree that screening matters.

**Alternatives.** Band overlap that grows steeply with N could raise the onset without screening; the paper names it as a second ingredient. No unscreened run with overlap is shown.

**Standard practice.** Showing the unscreened curve beside the inset of Fig. 2c would test this directly.

**Strongest reading.** The trend is not what the simplest unscreened picture gives.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 2c; C-004; C-001
- **Summary:** A larger onset field in thicker films is opposite to a rigid zero-overlap two-band estimate and is what screened calculations give.

### C-06: Calculated screening exceeds 0.94 from six layers

**Claim (verbatim).** "screening strength increases systematically with layer number, exceeding 0.94 for N ≥ 6" (Results A, p. 6; SI 6)

**Internal evidence.** Recomputed at D = 0.04 V/nm: ΔU_unscreened = D(N-1)d/4 = 10.1 (4L), 16.8 (6L) meV; ΔU from Fig. 2e about 1.2 and 0.9 meV, so S ≈ 0.88 and 0.95.

**Literature.** Koshino [C-004] also finds strong, nonlinear screening in large ABC stacks.

**Alternatives.** Not applicable to a model output.

**Standard practice.** Parameters and ε are stated; no interaction beyond Hartree.

**Strongest reading.** S ≥ 0.94 for N ≥ 6 at low D (roughly below 0.2 V/nm), falling at higher D.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S7
- **Would settle it:** Add the field range to the sentence.
- **Summary:** S exceeds 0.94 only at low field; Fig. S7 shows about 0.88 (6L) and 0.92 (7L) at 0.29 V/nm.

### C-07: Calculated LPI onset agrees with the trend

**Check.** Inset values about 0.085, 0.16, 0.23, 0.29 V/nm against 0.116, 0.217, 0.312, 0.39 measured. The claim is limited to the trend. How the calculated Dc is defined should be stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c inset
- **Summary:** The trend agrees; calculated values are 25-30 percent below the measured ones and the calculated criterion is not defined.

### C-08: Semimetal overlap gives strong screening

**Check.** Fits give nearly equal n and p; Fig. S8 puts the low-energy weight on outer layers; [C-004] gives the screening.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S4, S8; C-004
- **Summary:** Two-carrier fits and surface-weighted calculated density of states are consistent with it.

### C-09: Trigonal warping limits LAF in thick films

**Check.** No calculation varies the warping terms. The Results attribute the decrease to screening. Koshino and McCann (ref. 28) is cited in the Results for screening, not used here. The Discussion should give one account or say both are hypotheses.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Discussion item 1; p. 5
- **Would settle it:** Calculate the LAF gap versus N with t2 and t3 switched on and off.
- **Summary:** No result in the paper isolates trigonal warping, and p. 5 attributes the same trend to screening.

### C-10: Drude competition explains the 6L peak

**Check.** Fig. S4 gives one D per device. This account also does not involve surface-state decoupling, unlike the main text's reading of the same peak.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI 7, Fig. S4
- **Would settle it:** Two-band fits of the 6L device at several D across the peak.
- **Summary:** No density or mobility against D is measured, so the proposed competition is not shown.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06
- Registry changes made in this phase: none
