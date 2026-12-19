# Group D: Simulations and universality (Sec. 2.3, Sec. 4)

Passages re-read: Sec. 2.3, pp. 9-10; Sec. 4, p. 16; Figs. 5 and 6(a) (viewed as images). References [37] and [39] were read in full (arXiv versions) before these verdicts; see `04_references/`.

### D-01: 2D model shows two BKT transitions (cited to [37])

**Claim (verbatim).** "Monte Carlo (MC) simulations of this 2D model demonstrate that the system evolves from the paramagnetic state to the ordered ground state via two Berezinskii-Kosterlitz-Thouless (BKT) transitions, with a floating BKT critical region featuring emergent U(1) symmetry." (Sec. 2.3, p. 9)

**Internal evidence.** None shown; cited to [37].

**Literature.** [C-001] ([37]) reports a 2D simulation on an 18×18 lattice with three specific-heat peaks and says the state "has a Z6 order parameter ... and the transition into it should be of Kosterlitz-Thouless (KT) type (37)", citing theory, but also that "The precise nature of the two low-temperature transitions in our 2D model may only be elucidated through comprehensive finite-size scaling analysis, which deserves a separate study." [37] therefore does not demonstrate two BKT transitions or a floating phase. [C-003] contrasts HoAgGe's 3D behaviour with "the U(1) symmetry in the J1-J2 model", again citing model theory.

**Alternatives.** The statement may rest on unpublished or supplementary 2D simulations in [39], which were not available.

**Standard practice.** A claim of BKT transitions in a simulation normally shows finite-size scaling of helicity modulus or order-parameter exponents.

**Strongest reading.** Theory of six-state-clock kagome ice models predicts BKT-type transitions; [37] did not establish them for the HoAgGe 2D model.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3, p. 9; C-001
- **Would settle it:** Cite or show the 2D finite-size analysis (for example helicity modulus scaling) for the HoAgGe 2D model.

### D-02: Interlayer coupling Jc expected between J1 and J2

**Claim (verbatim).** "the interlayer exchange coupling Jc is expected to fall between J1 and J2, and critically influence the critical behavior of the 3D system." (Sec. 2.3, p. 9)

**Internal evidence.** The argument is that the interlayer distance lies between the first- and second-neighbour in-plane distances, and that the interactions are RKKY-like. No value of Jc, nor how it was chosen for the 3D simulation, is given.

**Literature.** [C-001] attributes the dominance of exchange over dipolar coupling to RKKY interactions and mentions "strong exchange coupling between neighboring kagome planes" (supplement, not available). RKKY couplings oscillate in sign and magnitude with distance, so ordering by distance does not fix ordering by size.

**Alternatives.** Jc could be smaller than J2 or of different sign; only a fit to data would tell.

**Standard practice.** Model parameters for a simulation that carries a universality claim are stated with how they were determined (P-2).

**Strongest reading.** A non-zero interlayer coupling is needed to make the model 3D; its size relative to J1 and J2 is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3, p. 9
- **Would settle it:** State the Jc used in the 3D simulation and the data it was fitted to (for example c-axis dispersion from INS or interlayer correlations in diffraction).

### D-03: 3D MC "agree well" with experiment

**Claim (verbatim).** "The 3D MC simulation results agree well with experimental measurements" (Sec. 2.3, p. 9)

**Internal evidence.** Fig. 5(e) shows the simulated sharp peak at about 17-18 K and the broad anomaly near 6.5 K. The measured T2 is 11.6 K (Figs. 3, 6(a)). 17.8/11.6 = 1.53, so the simulated T2 is about 50 % too high. The figure's own panel temperatures (15 K for the "slightly below T2" histogram) are in simulation units, which the text does not say.

**Literature.** [C-003] gives "T2 =17.8 K" and "T1 = 6.5 K" for the simulation and describes the agreement as qualitative: "The two specific heat features qualitatively agree with that in the experimental data".

**Alternatives.** Not applicable.

**Standard practice.** A simulation used to interpret data should be compared quantitatively where it can be, and its discrepancies stated (P-50).

**Strongest reading.** The 3D model reproduces qualitatively a sharp, size-dependent peak and a broad, size-independent anomaly; it overestimates T2 by about half.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(e); Sec. 2.1 (T2 = 11.6 K); C-003
- **Would settle it:** Report the model parameters and the ratio of simulated to measured T2, or rescale the temperature axis explicitly.

### D-04: Size dependence of the two specific-heat features in MC

**Check.** Fig. 5(e): the sharp peak grows from about 0.40 (L = 6) to about 0.6 J mol⁻¹ K⁻¹ (L = 30) and sharpens; the broad anomaly near 6.5 K is unchanged across L. A 1.5-fold growth over a 125-fold change in volume is far weaker than the volume scaling of a first-order peak, consistent with a continuous transition. Equilibration and MC error bars are not reported (P-51), which the claim does not need at this level.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-05: Data collapse "quantitatively confirming" 3D XY

**Claim (verbatim).** "The data for all system sizes collapse onto a single universal curve, quantitatively confirming that the T2 transition falls into the 3D XY universality class." (Sec. 2.3, p. 10)

**Internal evidence.** The collapse is not shown in this paper. The exponents α = −0.02 and ν = 0.67 were imposed, not fitted. Fig. 5(e) shows the peak height still rising between L = 24 and L = 30.

**Literature.** In [C-003] the collapse (its Fig. 4(a), with T2 = 18.21 K) is described as "reasonable data collapse close to T2", and the peak values are said to "show saturation". No other exponent set is reported as tested. With α close to zero the scaling of the specific-heat amplitude, L^(α/ν), changes by only about 5 % from L = 6 to 30 (30/6 = 5; 5^(−0.03) = 0.95), so a specific-heat collapse alone discriminates weakly between candidate classes.

**Alternatives.** Other classes with small |α| (for example 3D Ising, or a weakly first-order transition at these sizes) were not tested against the same data.

**Standard practice.** CL-PHASE-TRANSITIONS 5 (P-27) asks for the fitted range, how Tc was fixed, corrections to scaling and sensitivity to these choices; T-MODEL-FITTING 6 (P-57) asks how results change when fixed parameters change. None is reported.

**Strongest reading.** The simulated specific heat near T2 is consistent with 3D XY exponents; it does not quantitatively single them out.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3, p. 10; Fig. 5(e); C-003
- **Would settle it:** Fit ν and α/ν (or Binder-cumulant crossings and order-parameter scaling) from the simulations, and compare collapses with 3D XY and 3D Ising exponents.

### D-06: β = 0.342(5) as direct support for 3D XY

**Claim (verbatim).** "the fit of the (1/3, 1/3, 0) magnetic neutron peak yields a critical exponent β ~ 0.342(5) in a temperature window very close to T2 [Fig. 6(a)]. This value is nearly consistent with the theoretical value β = 0.3485 for the 3D XY model, providing direct experimental quantitative support for the universality class assignment of the transition." (Sec. 2.3, p. 10)

**Internal evidence.** Fig. 6(a) shows the fitted curve. The fit window, how T2 was fixed and whether a background was included are not stated (P-27, P-56, P-57). The difference from 3D XY is (0.3485 − 0.342)/0.005 = 1.3 standard errors.

**Literature.** The same peak has been fitted twice before. [C-001] ([37]) reported "the critical exponent β=0.321(3) of the (1/3, 1/3, 0) peak intensity near T2", which "indicates the 3D Ising nature of the magnetic order". [C-003] ([39]) reports β ~ 0.342(5) very close to T2, "However, using the data between 9 K and 11.6 K (15) leads to different β~0.321(3)", and attributes the difference to the dangerously irrelevant anisotropy. The review quotes only the first value. 0.321(3) differs from 0.3485 by 9 standard errors.

**Alternatives.** The window dependence means the exponent is not fixed by these data; values near 0.32 and near 0.34 have been used to argue for two different classes.

**Standard practice.** A critical exponent offered as evidence of a class should be shown to be stable against the fit window and Tc (P-11, P-21, P-27).

**Strongest reading.** One fit window gives β consistent with 3D XY; a wider window gives a value that the same authors previously read as 3D Ising. The exponent is consistent with 3D XY but does not provide direct quantitative support on its own.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.3, p. 10; Fig. 6(a); C-001; C-003
- **Would settle it:** Report β as a function of the fit window and of T2, with the earlier 0.321(3) result, or a measurement with finer temperature steps near T2.

### D-07: The T2 transition is 3D XY with spontaneous TRS breaking (headline)

**Claim (verbatim).** "The system then undergoes a three-dimensional XY transition with spontaneous TRS breaking" (Abstract)

**Internal evidence.** TRS breaking at T2 follows from the onset of magnetic Bragg scattering (Fig. 6(a), C-01). The 3D XY assignment rests on (i) the √3×√3 order having six degenerate states, i.e. a Z6 clock order parameter (Sec. 1 and Fig. 1(c)); (ii) MC of a 3D model: size-dependent peak (D-04), ring-shaped order-parameter histogram just below the simulated T2 (Fig. 5(c)), and a collapse with imposed exponents (D-05); (iii) β = 0.342(5) (D-06).

**Literature.** That a Zq anisotropy with q ≥ 4 is dangerously irrelevant at the 3D XY fixed point is established theory [C-013], so a continuous 3D transition into a six-state clock order is expected to be 3D XY. [C-003] presents the same argument and notes that exponents "are difficult to be obtained by fitting the data below T2". [C-001] earlier read the same neutron data as 3D Ising.

**Alternatives.** The experimental exponent depends on the window (D-06); the simulation overestimates T2 by about 50 % (D-03) and uses imposed exponents (D-05). A transition in another class, or one affected by disorder or by the long-range dipolar and RKKY tails, is not excluded by an experimental measurement. The symmetry argument is the strongest support.

**Standard practice.** Independent experimental support (for example specific-heat exponent near T2, or susceptibility exponents) would normally accompany a universality claim (P-12, P-27).

**Strongest reading.** At T2 HoAgGe orders continuously into a six-fold degenerate, TRS-breaking √3×√3 state; by symmetry this transition is expected to be in the 3D XY class, and a model simulation and one fit window agree. The experimental data do not on their own distinguish 3D XY from 3D Ising.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 6(a); Sec. 2.3; C-001; C-003; C-013
- **Would settle it:** An experimental exponent set (β with window analysis, plus α or γ from finely spaced Cmag or χ near T2) that is stable and incompatible with 3D Ising.

### D-08: T1 is a crossover, not a phase transition (headline)

**Claim (verbatim).** "Since this process does not involve any additional spontaneous symmetry breaking, T1 does not correspond to a thermodynamic phase transition but rather to a gradual crossover associated with magnetic charge ordering [39]." (Sec. 2.3, p. 10)

**Internal evidence.** The simulated T1 anomaly does not depend on system size (Fig. 5(e)); the neutron refinements at 10 K and 4 K have the same MSG P-6′m2′ (C-01, C-02); the (2,−1,0) intensity grows gradually below T2 with no sharp onset at T1 (Fig. 6(a)); the measured Cmag/T anomaly at T1 is broad (Fig. 6(a)).

**Literature.** [C-003] gives the same argument. [C-004] ([41]) finds the nonlinear transverse conductivity "nearly zero" between 7 and 11.6 K and finite below 7 K, and with [C-007] ([40]) assigns different toroidal characters to the two regimes. Both phases nevertheless share the MSG from neutron data, so this is a difference of magnitude, not a symmetry change identified by measurement.

**Alternatives.** A symmetry lowering below T1 that the refinements could not resolve would make T1 a transition; the NLTC difference is the only measured hint and is open.

**Standard practice.** CL-PHASE-TRANSITIONS 2 (P-24): the evidence for a crossover (size independence in simulation, absence of symmetry change in refinement, broad thermodynamic anomaly) is the expected kind.

**Strongest reading.** As written, with the NLTC contrast left as an open question.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-09: 3D XY universality links frustrated magnets with superfluid 4He (headline)

**Claim (verbatim).** "The discovery of the 3D XY universality in HoAgGe links frustrated magnetic systems with the superfluid transition of 4He." (Sec. 4, p. 16)

**Internal evidence.** Rests on D-07.

**Literature.** A frustrated pyrochlore antiferromagnet, Er2Ti2O7, was reported in 2003 to order with "the critical exponent β = 0.33(2), characteristic of the 3D-XY model" [C-012]. The connection between frustrated magnets and the 3D XY class (and hence the 4He λ transition) therefore predates HoAgGe. The paper does not cite this.

**Alternatives.** Not applicable.

**Standard practice.** A significance claim should be stated relative to prior examples (P-13).

**Strongest reading.** If the 3D XY assignment holds, HoAgGe is a further, metallic and kagome-ice example of a frustrated magnet in the 3D XY class.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-07
- **Basis:** paper: Sec. 4, p. 16; C-012
- **Would settle it:** Establish D-07 experimentally and state the claim relative to earlier frustrated 3D XY magnets.

### D-10: A new member of the 3D XY class at higher temperature

**Claim (verbatim).** "HoAgGe therefore adds a new member to the family of 3D XY universality, providing a phase transition at higher temperature in this class." (Sec. 2.3, p. 10)

**Internal evidence.** Rests on D-07. "At higher temperature" is unspecified; the only comparison in the passage is 4He at 2.17 K.

**Literature.** As for D-09 [C-012].

**Alternatives.** Not applicable.

**Standard practice.** A comparison needs a stated reference point (P-13).

**Strongest reading.** Conditional on D-07, HoAgGe is a kagome-ice, metallic member of the 3D XY class with T2 = 11.6 K, above the 2.17 K of 4He.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-07
- **Basis:** paper: Sec. 2.3, p. 10
- **Would settle it:** Establish D-07 and state the comparison set for "higher temperature".

## Group D summary

- Verdicts: 2 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07 (H-02), D-08
- Registry changes made in this phase: none
