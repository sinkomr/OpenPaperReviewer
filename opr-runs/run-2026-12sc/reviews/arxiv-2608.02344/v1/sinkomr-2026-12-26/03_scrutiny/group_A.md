# Phase 3: Group A: FIB damage

### A-01: Tc rises after room-temperature FIB

**Check.** Fig. 1b shows the two FIB devices with transitions near 35 K and 93 K against about 15 K for the bulk crystal (read from a 300 dpi crop). The resistivity at 200 K also rises (about 0.10 and 0.18 against 0.08 mOhm cm), which the text does not remark on.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** Both FIB devices show a higher transition temperature than the bulk crystal.

### A-02: Broadening and shift at 300 K

**Check.** Fig. 1c shows the 300 K lamella with a transition tail up to about 60 K against about 13 K for the bulk crystal. One lamella is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** The room-temperature lamella transition is visibly shifted and broadened.

### A-03: Cryo-FIB suppresses the degradation

**Claim (verbatim).** "cryogenic FIB microstructuring largely suppresses this degradation" (Abstract)

**Internal evidence.** Fig. 1c: the lamella milled at 135 K has its onset marker near 24 K against 13 K bulk and 60 K for 300 K milling. One lamella per temperature; lamella sizes are not given. The transport devices were milled at -190 C (Table I), colder than 135 K, so the direction of extrapolation is favourable.

**Literature.** Cooling to reduce beam heating is cited from [29]-[31]; not needed for the verdict.

**Alternatives.** A larger lamella or lower dose at 135 K than at 300 K would also shift less; dose and size matching are not stated.

**Standard practice.** Replicate lamellae and matched geometry would be normal (P-5, P-10); optional for this qualitative claim.

**Strongest reading.** Milling at 135 K gives a much smaller shift and broadening than milling at 300 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Summary:** One matched comparison shows a large reduction of the shift on cooling.

### A-04: Thermally driven oxygen loss

**Claim (verbatim).** "conventional FIB processing causes thermally driven oxygen loss" (Abstract)

**Internal evidence.** Tc rises in an overdoped crystal (A-01) and the rise is much smaller when milling cold (A-03). No oxygen content or temperature was measured, so the mechanism is inferred.

**Literature.** Disorder suppresses rather than raises Tc; the paper cites [28] for this.

**Alternatives.** Athermal beam-induced oxygen removal with temperature-dependent in-diffusion or redistribution could also depend on stage temperature. Disorder alone would lower Tc, so it does not explain the sign.

**Standard practice.** A thermal estimate or an anneal-equivalence test would be normal; optional here (P-6).

**Strongest reading.** FIB at room temperature lowers the hole doping, and cooling reduces the effect; a thermal origin is the natural reading.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, 1c
- **Summary:** The sign of the Tc change and its temperature dependence support oxygen loss by heating, as an inference.

### A-05: Residual inhomogeneity is removed by annealing

**Claim (verbatim).** "the small remaining inhomogeneity is reversible and can be removed by low-temperature annealing of the device" (p.3)

**Internal evidence.** No measurement of a cryo-milled lamella or device before and after annealing is shown. Methods (p.9) says repeated annealing of one device stabilised Tc after 25-30 h, without data.

**Literature.** None cited.

**Alternatives.** The sharpness of the device transitions after annealing may reflect the starting state rather than recovery.

**Standard practice.** A before/after susceptibility or R(T) curve is the normal demonstration (P-5).

**Strongest reading.** Annealed devices show transitions a few kelvin wide (Fig. 4b); reversibility itself is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3, p.9; Fig. 1c
- **Would settle it:** R(T) or susceptibility of one cryo-milled piece before and after the 250 C anneal.
- **Summary:** No before-and-after data show that the residual inhomogeneity is reversible.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
