# Group D: Band-structure and junction models

### D-01: DFT band alignment

**Check.** The text states core-level alignment and unfolded bands agree, with 0.03 eV slab convergence. The paper says the DP cannot be located and the Cd3As2 valence maximum is used instead, and it neglects Mn doping. This is a model estimate; PBE band gaps were not checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 1(c-e); paper: p. 4
- **Summary:** Two alignment procedures are described as agreeing; computational details are in the missing SI.

### D-02: Model shows non-monotonic gate response

**Claim (verbatim).** "The charge density, electric field, and electric potential in the depletion region is shown in Fig. 2 (a-c). We observe a non-monotonic behavior in terms of the gate voltage Vg ." (p. 5)

**Internal evidence.** On the InMnAs side the depletion edge (about 0.9, 1.0, 1.2 nm for -Vg, 0, +Vg) and potential step (0.51, 0.61, 0.71 eV) are monotonic, and so is the interface density. The long Cd3As2 tail at Vg = 0 follows from the cubic law having no linear term there. The InMnAs charge density drawn, about 0.7 e/nm³, is ten times the S1 value 1.75e14 cm^-2 / 25 nm = 0.07 nm^-3, and exceeds the 0.36 nm^-3 Mn content at x = 0.02 (lattice constant 0.606 nm). For four-fold degeneracy times two nodes conventions, n = g k³/(6π²) with g = 4 gives twice the prefactor of Eq. (1); this should be checked.

**Literature.** No outside source bears on this claim beyond what is said above.

**Alternatives.** None: this is a statement about the model output.

**Standard practice.** State all parameters; use the measured densities.

**Strongest reading.** The model's Cd3As2 screening length varies non-monotonically; it does not predict non-monotonic hole density in InMnAs. The Discussion and Conclusions (pp. 10-11) do not rest the TC behaviour on this model, so the finding changes no conclusion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (1); paper: Fig. 2
- **Would settle it:** Rerun with measured densities and stated parameters, plotting InMnAs hole sheet density against Vg.
- **Summary:** Only the Cd3As2-side tail is non-monotonic; the InMnAs-side quantities are monotonic in Vg.

### D-03: Thinner InMnAs enables quenching

**Check.** The cartoons are not data. S6-F keeps hysteresis at +6 V (C-09). The paper labels this a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(d-f); paper: Fig. 4(d)
- **Would settle it:** A thickness series of gated devices.
- **Summary:** It is offered as a hypothesis; the 12 nm device does not reach quenching.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
