# Phase 3: Group D, Model and unified picture

### D-01: Unified description

**Claim (verbatim).** "A unified Usadel-based description connects these regimes through the self-consistent pair potential of the intermediate s-layer." (Abstract)

**Internal evidence.** Sample A is not computed; it is assigned Δs ≈ ΔAl. B and C share Tc, Tc,s, ξs and γ but differ in dF/ξ (0.35, 0.50), heff (1.0, 6.8) and γB (2, 4) for nominally identical 3 nm Py. The bare estimate is heff ≈ 92.

**Literature.** The framework is established [46] [C-003].

**Alternatives.** Sample-specific interfaces; the paper calls the parameters effective.

**Standard practice.** Common Py parameters, or independent measurements of them. (Checklist: P-14.)

**Strongest reading.** One equation set fits the two Nb curves with sample-specific Py and interface parameters; Al is treated qualitatively.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table S1; Sec. IV
- **Would settle it:** A common parameter set, or Al calculation plus independent interface data.
- **Summary:** One framework, but different Py parameters and no Al calculation.

### D-02: Calculation reproduces both Nb curves

**Claim (verbatim).** "the self-consistent calculation reproduces the measured Ic RN (T ) of both devices, which differ by more than an order of magnitude and qualitatively in shape." (Sec. IV)

**Internal evidence.** The reviewer re-implemented Eqs. (1)-(8) with Table S1: B agrees to a few per cent; C has the same shape and is 15-25 % high (ζI = 0.52 instead of 0.59 removes most of it, within the sensitivity to the rounded parameters).

**Literature.** No outside source.

**Alternatives.** Four fitted parameters per sample.

**Standard practice.** Code release (P-1). (Checklist: P-1, P-8.)

**Strongest reading.** Parameter sets exist that reproduce both curves.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S1; Figs. S1, 3b
- **Summary:** Reproduced independently from the stated equations.

### D-03: Crossover connected to thickness

**Claim (verbatim).** "the self-consistent s/F/SR calculation combined with perturbative tunnel coupling describes both Nb devices and connects the crossover to the reduction of ds /ξs from 2.80 to 0.935." (Sec. V)

**Internal evidence.** The two parameter sets change ds and also dF/ξ, heff and γB. Reviewer's solution, changing only ds (ζI = 1): with the B set |I1|RN goes 1554 to 1333 µV at 0.5 K (1101 to 797 at 4 K); with the C set 1435 to 79 µV (750 to 6). The measured B/C ratio is about 25 at 0.5 K. The C set at 30 nm (ζI = 0.73) gives about 1.05 mV at low T, near Sample B, but collapses above 4.5 K, unlike the data (0.50 mV at 5 K). Sec. IV says the two samples require different Py and interface parameters; Sec. V's sentence does not.

**Literature.** No outside source.

**Alternatives.** Different Py thickness, magnetism or interface between the two wafers.

**Standard practice.** A thickness series with fixed Py and interfaces. (Checklist: P-5, P-14.)

**Strongest reading.** With Sample C's Py and interface parameters, thinning alone produces most of the low-temperature suppression; with Sample B's it produces little. Which applies is not fixed by the data, and no common set fitting both curves is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1; Eqs. (2)-(8); Sec. IV; Sec. V
- **Would settle it:** A ds series on one Py process, or a common-parameter fit.
- **Summary:** Whether thickness causes the suppression depends on which fitted Py parameters are used.

### D-04: IcRN(T) as regime signature

**Claim (verbatim).** "The evolution of Ic RN (T ) thereby provides a direct experimental signature of the three transport regimes." (Abstract)

**Internal evidence.** The three curves differ in size and shape. There is one junction type per regime, A's curve equals the SIsS one, and C's is affected by fluctuations (C-09). The paper itself says IcRN(T) does not fix every microscopic parameter.

**Literature.** No outside source.

**Alternatives.** Fluctuations, flux, barrier differences.

**Standard practice.** Independent regime markers. (Checklist: P-5, P-6, P-9, P-12.)

**Strongest reading.** The curves are distinguishable; assigning them to regimes needs further evidence.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1b, 2b, 3b
- **Would settle it:** Ic(H) and current-phase measurements on several junctions per type.
- **Summary:** Curves differ, but the shape is not uniquely diagnostic.

### D-05: Reduced model

**Claim (verbatim).** "A reduced nonlinear long-junction description captures the same limiting physics." (Abstract)

**Internal evidence.** The reviewer's evaluation of Eqs. (S3)-(S6) with ETh=71.5 µeV, ηq=0.278 and unit prefactor gives RMSE 1.5 µV (paper 1.59). It is a two-parameter fit; ETh becomes 101 µeV when the 10 mK point is included, and the paper says it is not used to fix other parameters.

**Literature.** No outside source.

**Alternatives.** Any weak link with a fitted Thouless scale.

**Standard practice.** Independent ETh. (Checklist: P-8.)

**Strongest reading.** A suppressed-s weak-link form can describe the C curve.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S2; Fig. S7
- **Summary:** The two-parameter form reproduces the data as stated.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
