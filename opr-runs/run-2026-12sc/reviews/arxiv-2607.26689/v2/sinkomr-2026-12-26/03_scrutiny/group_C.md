# Phase 3: Group C, Numerical simulations

### C-01: Simulated slope agrees

**Claim (verbatim).** "we obtain βsimul,n = 18.0 ± 1.4 nA/V, in excellent agreement with the experimental value." (p. 5; Abstract; Fig. 2f)

**Internal evidence.** Slopes agree within errors. Table S2 has several quantities specific to this device (β, γ, δµb,0, RLor, µleads, disorder) with no fitting or independent determination described; γ was introduced to offset the tip effect on the barrier. Point values differ by up to about 40 nA (-10 V: 115 against 74).

**Literature.** The method follows Lombardi et al. [C-001].

**Alternatives.** With free tip strength β and width RLor, a slope can be matched whatever the microscopic picture.

**Standard practice.** State which parameters were fitted and to what, and test the model on data not used, such as Isw(d) or J2 (P-14).

**Strongest reading.** A tight-binding model with chosen parameters reproduces the measured slope for J1.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f, Table S2, p. 14-15
- **Would settle it:** A list of fitted parameters and a parameter-free prediction of a second observable.
- **Summary:** Agreement follows parameter choices whose origin is not stated; it is not an independent prediction.

### C-02: Simulated maps capture features

**Claim (verbatim).** "Both simulated SGM maps quantitatively reproduce the experimental results and capture all relevant features." (p. 5-6; Fig. 2g,h)

**Internal evidence.** Fig. 2g,h are blank over much of the 3.2 µm window, so the decay away from the junction is mostly not compared. The left-right asymmetry that the text highlights is absent. Central magnitude and the elongated shape agree qualitatively.

**Literature.** Not needed: the question is internal to the paper.

**Alternatives.** Not applicable.

**Standard practice.** A difference map or line cuts over the common area.

**Strongest reading.** The simulation reproduces the central magnitude and sign, and the features p. 6 lists (maximum within the channel, decrease toward the edge, persistence over the contacts). "Quantitatively" and "all" need qualifying; the conclusion that simulations support the data is judged under C-01.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a,e,g,h
- **Would settle it:** Simulated maps over the full scan window and line cuts against data.
- **Summary:** Simulated maps cover only a strip around the junction and lack the asymmetry.

### C-03: Origin of s-shape

**Claim (verbatim).** "This feature can be ascribed to the energy-dependence of the barrier at the Nb-graphene interface that is renormalized by the tip potential." (p. 5)

**Internal evidence.** p. 14 says the barrier "in the experiment is nearly independent of Vtip due to screening by the Nb" and adds a linear δµb(Vtip) to cancel the tip effect. No simulation isolates the barrier as the cause of the curvature, and the experimental points show only weak and irregular curvature.

**Literature.** Ref. 61 is cited [C-001].

**Alternatives.** Nonlinear Isw(VBG) (Fig. 1d), or saturation from largest-pixel selection.

**Standard practice.** Remove the term and compare.

**Strongest reading.** The data deviate slightly from a line.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f, p. 14
- **Would settle it:** Simulations with and without the energy-dependent barrier.
- **Summary:** No comparison with and without the barrier term; the supplement treats the barrier as nearly independent of Vtip.

### C-04: Fermi energy conversion

**Claim (verbatim).** "we consider that the induced charge density is a linear function of Vbg ." (p. 14, S3)

**Internal evidence.** With µg = α sgn(Vbg)√|Vbg| as printed, VBG = -3 V gives µg = -47 meV (holes), but the neutrality point is -6.3 V and the working point is electron doped. α = 27 meV V^-1/2 matches the gate capacitance if Vbg is read as VBG - VCNP (+49 meV).

**Literature.** Not needed: the question is internal to the paper.

**Alternatives.** Probably a notation slip; the code was not supplied.

**Standard practice.** State the offset.

**Strongest reading.** Density is linear in VBG - VCNP.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, p. 14
- **Would settle it:** The expression used in the code.
- **Summary:** Written without the neutrality-point offset, so -3 V would be hole doping.

### C-05: Fermi velocity preserved

**Claim (verbatim).** "the graphene Fermi velocity of the Dirac cones vF ∝ at is maintained constant." (p. 13, S3)

**Internal evidence.** Scaled tight binding keeps a t equal to the graphene value [C-004]. With a as the primitive vector (0.246 nm) and t0 = 2.7-3.0 eV, a t = 0.66-0.74 eV nm; the table gives 0.95 eV nm, vF ≈ 1.24×10^6 m/s. If a meant the scaled bond length, the mismatch is larger (factor about 2.4). Either t should be about 47-53 meV or a about 10-11 nm.

**Literature.** Liu et al. define a = sf a0, t = t0/sf [C-004].

**Alternatives.** A different definition of a or t0 not given in the paper.

**Standard practice.** State sf and t0.

**Strongest reading.** The simulation uses a velocity above that of graphene unless a definition is missing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S2; C-004
- **Would settle it:** The scaling factor and lattice constant used in Kwant.
- **Summary:** 14 nm x 67.5 meV is about 1.4 times the graphene product a t.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
