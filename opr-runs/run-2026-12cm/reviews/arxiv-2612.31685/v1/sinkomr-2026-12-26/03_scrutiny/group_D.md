# Scrutiny, group D: reversal mechanism

### D-01: nucleation formula and values

**Claim (verbatim).** "Equation (2) then predicts an axial coercivity of 4–6 Oe for NT-5 to NT-20 and about 17 Oe for NT-2.5 (Table 3)" (Sec. 4.1, Eq. (2))

**Internal evidence.** Eq. (2) is H = (M0/2)(a - Nz). Escrig et al. give H/M0 = -alpha Lex^2/R^2 (Eq. 1) and, with shape terms, H = M0(a - Nz) at 0 deg (Eq. 5), with the same Lex [C-001]. alpha falls with beta: exact values 1.32, 1.49, 1.98, 2.96 for beta = 0.75, 0.65, 0.45, 0.19, not 3.39. Recomputed H = M0(a - Nz) with A = 2e-12 J/m: 11.9, 1.6, about 0, 1.4 Oe. Eq. (2) as printed with numerical Nz gives 18, 7.5, 4.2, 2.0 Oe, not 17, 6, 5, 4.

**Literature.** The source was read as arXiv:0710.5710v1.

**Alternatives.** Finite length and end nucleation are not in either formula.

**Standard practice.** P-13.

**Strongest reading.** The ideal isolated-tube field for this A is of order 10 Oe or less.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (2); C-001
- **Would settle it:** Correct Eq. (2), use alpha(beta) and recompute Table 3.
- **Summary:** Eq. (2) has a factor 1/2 that its source and Brown theory do not, uses alpha for a solid cylinder, and does not reproduce Table 3.

### D-02: vortex field below 20 Oe

**Claim (verbatim).** "For the measured magnetization, the vortex nucleation field of an isolated tube is below 20 Oe, an order of magnitude below the measured coercivity." (Abstract)

**Internal evidence.** Corrected values are 12 Oe or less (D-01) against 77-129 Oe. The result scales with A, which is assumed without source: A = 4e-12 J/m gives up to 28 Oe, 9e-12 J/m up to 67 Oe for NT-2.5. M0 and geometry uncertainty (A-07) enter too.

**Literature.** Curling expression checked in [C-001].

**Alternatives.** A larger A for this alloy; an A near that of crystalline Ni would weaken the order-of-magnitude gap for the thinnest wall.

**Standard practice.** P-2, P-13: cite A and give the sensitivity.

**Strongest reading.** For A of a few 1e-12 J/m, ideal curling in an isolated long tube lies far below the measured Hc.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.1; C-001
- **Summary:** The corrected formula gives even smaller values, so the statement holds for the A the paper uses.

### D-03: M0 against composition

**Claim (verbatim).** "The values of the thicker walls agree with the composition dependence measured for these deposits" (Sec. 4.1)

**Internal evidence.** 0.30-0.45 x 485 = 146-218 kA/m against 143-164. The fraction is of specific magnetization; converting to volume with 8.0 rather than 8.9 g/cm3 lowers the window to about 130-196 kA/m.

**Literature.** The abstract of [15] gives a maximum of 33.7 emu/g for Ni88B12 against 55.4 for Ni [C-003]; the Ni86B14 and Ni59B41 points could not be checked.

**Alternatives.** Composition of these samples unmeasured (A-03).

**Standard practice.** P-9.

**Strongest reading.** M0 of the thicker walls is of the order expected for Ni-rich Ni-B.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.1; C-003
- **Would settle it:** Measured composition and alloy magnetization per sample.
- **Summary:** The composition points used were not found in the accessible part of [15].

### D-04: earlier fits are artifacts

**Claim (verbatim).** "The fitted values are therefore fitting artifacts, not the magnetization of the alloy." (Sec. 4.1)

**Internal evidence.** With A = 2e-12 J/m, M0 = 0.05-0.22 Ms(Ni) in Eq. (2) gives at most about 70 Oe, below the measured 77-129 Oe, so the fits must differ in some input. The fitted and measured ranges also overlap (0.17-0.22).

**Literature.** [24] not reachable [C-004].

**Alternatives.** A different A, angle range or formula in the thesis.

**Standard practice.** P-13.

**Strongest reading.** A fit that needs M0 below the measured value indicates the model does not set Hc.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 4.1; C-004
- **Would settle it:** The fit procedure, inputs and curves.
- **Summary:** The fits are in an unreachable thesis, and Eq. (2) as printed does not show how they reproduced Hc.

### D-05: angular shape of vortex reversal

**Claim (verbatim).** "The angular shape of Hc(θ) is compatible with vortex-like reversal, but its magnitude is set by a different, extrinsic process." (Sec. 4.1; Conclusions)

**Internal evidence.** Monotonic Hc(theta) with ratio 1.2-1.6. From the angular curling expression in [6], at 90 deg the field is about M0(Nx - a), Nx near 0.5, which is several hundred Oe for M0 = 83-164 kA/m, a ratio far above 1.6, with coherent rotation taking over before 90 deg [C-001].

**Literature.** [15] and [16] abstracts report vortex-mode reversal [C-003][C-013].

**Alternatives.** Pinned wall motion also gives Hc rising with angle; so do distributions of local anisotropy.

**Standard practice.** P-5, P-13.

**Strongest reading.** Hc(theta) rises without an intermediate maximum; this does not identify the mode.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-001
- **Would settle it:** Model curves for each mode with these parameters overlaid on Fig. 3a.
- **Summary:** No calculated curve is compared; ideal curling predicts a far stronger angular rise followed by coherent rotation.

### D-06: opposite thickness trend

**Claim (verbatim).** "Our tubes show the opposite: the thinnest walls are the hardest." (Sec. 4.1)

**Internal evidence.** Axially 129 Oe is highest; at 90 deg NT-5 (159) exceeds NT-2.5 (154). Sec. 4.3 attributes the same decrease of Hc to the interaction field, and M0 doubles.

**Literature.** [10] is micromagnetics of 1 um Fe3O4 tubes of radius 80 nm, where Hc falls as the wall thins [C-010]; it supports the direction for that system only.

**Alternatives.** Interaction-field growth; magnetization change; geometry uncertainty.

**Standard practice.** P-4, P-5.

**Strongest reading.** Along the axis the thinnest wall is the hardest (Table 2), unlike isolated-tube simulations of another material; this does not isolate intrinsic behaviour.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.3; paper: Table 2; C-010
- **Would settle it:** Coercivity against t for isolated or highly dilute tubes.
- **Summary:** True along the axis only, and it cannot support an extrinsic mechanism because interactions and M0 also change with thickness.

### D-07: pinning-controlled reversal

**Claim (verbatim).** "Reversal is therefore controlled by domain-wall pinning at Ni-rich crystallites embedded in the amorphous matrix" (Abstract; Sec. 4.2; Conclusions)

**Internal evidence.** The argument is: Hc exceeds ideal curling (D-02), and crystallites exist (A-05, not shown). No initial-magnetization curve, maximum-field, temperature, time-dependence or annealing series is given.

**Literature.** [29], [30] (abstracts) concern exchange coupling and hardening in dilute nanocrystalline alloys, not tube walls [C-016][C-017]. [17] reports pinning-type reversal in nearly non-magnetic Ni-Cu-B [C-014].

**Alternatives.** Stress or magnetoelastic anisotropy in the membrane; shape or crystal anisotropy of grains; switching of weakly coupled magnetic regions (the granular picture the paper also cites [C-015]); end-nucleated walls hindered by roughness.

**Standard practice.** P-4, P-5, P-7. The claim needs a test that separates pinning from these.

**Strongest reading.** Hc is much larger than the ideal curling field, so something not in that model sets it; pinning is a plausible candidate.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.1; paper: Sec. 4.2; C-016; C-017
- **Would settle it:** Initial curves and Hc against maximum field and temperature, on as-deposited and annealed tubes with measured crystalline fraction.
- **Summary:** Ruling out one ideal isolated-tube model does not identify pinning, and no measurement tests it.

### D-08: crystallites in thin wall

**Claim (verbatim).** "In the 50 nm wall, crystallites of 25 nm occupy a large fraction of the wall cross-section, so a propagating wall cannot avoid them" (Sec. 4.2)

**Internal evidence.** A 25 nm grain spans half a 50 nm wall, but the paper also calls the phase a minority with no fraction; whether walls cross grains depends on their spacing. Walls may be 100 nm or more (A-07).

**Literature.** Not established by cited work.

**Alternatives.** Higher shape effects or different composition in NT-2.5 (Sec. 4.3).

**Standard practice.** P-5.

**Strongest reading.** Grains, if present in NT-2.5, are not small compared with the wall.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.2; paper: Sec. 2.2
- **Would settle it:** TEM of the wall with grain statistics per sample.
- **Summary:** Crystallite size, density and distribution per sample are not shown.

### D-09: microstructure dependence

**Claim (verbatim).** "the much higher values measured here are not an intrinsic property of amorphous Ni–B but depend on the microstructure of the deposit" (Sec. 4.2)

**Internal evidence.** The comparison is between different templates, shapes (rhombohedral), and isolated against arrayed tubes.

**Literature.** RSC refused access; only abstracts of [20], [21] were read and they give no values [C-005][C-006].

**Alternatives.** Geometry, composition and stress differences.

**Standard practice.** P-5.

**Strongest reading.** Coercivity of electroless Ni-B tubes may depend on preparation.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 4.2; C-005
- **Would settle it:** Values from the source with matched composition and geometry.
- **Summary:** The 2-11 Oe mica-tube values could not be checked.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: D-07
- Registry changes made in this phase: none
