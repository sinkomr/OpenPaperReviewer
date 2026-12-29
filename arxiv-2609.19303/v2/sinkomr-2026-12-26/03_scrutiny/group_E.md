# Group E: Combined interpretation and significance

### E-01: Model as built

**Check.** Eqs. 8 and 9 multiply Cs by J. Choy and Stoneham already obtain a superconducting fraction from a distribution of junction resistances and use it for conductivity and susceptibility [C-003, abstract only]. The statement describes what was done and claims no more.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** The model is built as described; its effect is judged under E-02.

### E-02: Does the transport fraction link the data?

**Claim (verbatim).** "Incorporating the transport-derived superconducting fraction into the modified Choy–Stoneham model, together with the connectivity factor J(T), quantitatively relates the resistive and magnetic transitions." (Sec. V, conclusion)

**Internal evidence.** Cs from the fit differs from 1 by less than 2% wherever J exceeds 0.012 (Cs = 0.998 at 71 K, 0.979 at 75 K, J = 0.093 and 0.012 there). Evaluating Eqs. 8 to 10 with the paper's TJ, ΔJ, x0, Tc0 and σ, replacing Cs by 1 changes χ by at most 3×10⁻¹⁰, which is 0.005% of the 27 K value and far below the line width in Fig. 6b. The fitted curve is J(T)(1 − T/Tc0) times a free amplitude. The only transport number that enters it is Tc0, through the assumed λ(T). The same holds for the reference films (at most 0.4%).

**Literature.** The original model derives its fraction from the same resistance distribution it uses for conductivity [C-003].

**Alternatives.** Any smooth step function near 65 K times (1 − T/Tc0) would fit as well; J is chosen for that purpose.

**Standard practice.** Showing that a linked quantity matters requires fitting with and without it (P-12).

**Strongest reading.** The susceptibility can be fitted by a separate two-parameter step plus an amplitude, using Tc0 in λ(T). The fit does not use the transport fraction in any way that matters.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. 5, 8-10, Sec. IV C parameters
- **Would settle it:** A model in which transport-derived quantities fix the magnetic transition with no separate midpoint, width and amplitude.
- **Summary:** Removing the transport-derived fraction leaves the fitted susceptibility unchanged to about 0.005%, so it does not link the resistive and magnetic data.

### E-03: Common framework

**Claim (verbatim).** "This analysis provides a common framework for relating spatial inhomogeneity, dissipative phase dynamics, and magnetic screening in inhomogeneous superconducting films." (Abstract)

**Internal evidence.** Spatial inhomogeneity enters the magnetic model only through Cs, which has no effect (E-02), and through Tc0 in λ(T). The AH quantities (EJ, Ic0, Tc = 92 K) do not appear in Eqs. 7 to 10 at all, and J(T) is not computed from EJ(T): at 65 K, EJ/kBT from the AH fit is already about 6.

**Literature.** None needed.

**Alternatives.** Three separate descriptions (a Gaussian step for R, an AH form for R, an error-function step for χ) with separate parameters account for the figures.

**Standard practice.** A common framework normally has shared parameters that are tested across data sets (P-5).

**Strongest reading.** The paper presents transport and susceptibility of one film and fits each.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: Eqs. 6-10, Sec. IV C
- **Would settle it:** A joint model, for example J(T) computed from EJ(T)/kBT with the Tc distribution, fitted to both data sets.
- **Summary:** Phase dynamics does not enter the magnetic model and the inhomogeneity fraction has no effect there, so no common framework is demonstrated.

### E-04: Four temperature regimes

**Claim (verbatim).** "The results identify separate temperature regimes corresponding to the onset of local superconductivity, expansion of the superconducting fraction, development of magnetic screening, and establishment of global phase coherence." (Abstract; Fig. 7)

**Internal evidence.** Two scales are measured: the resistive transition (about 92 K down to the noise floor near 66 K) and the screening onset near 71 K. TcAH = 92 K is a fit parameter (C-02), Tc0 is the resistive midpoint relabelled as growth of a fraction (B-04), and TJ is a fit midpoint (D-02). Coherence is not measured: at TJ = 65.3 K resistance is already at the floor and screening is half grown by construction.

**Literature.** Global shielding appearing with zero resistance is the reported two-coil behaviour in a film network [C-002].

**Alternatives.** Fluctuation rounding above a single Tc, then ordinary growth of the superfluid density below zero resistance, gives the same curves.

**Standard practice.** Regimes assigned to local pairing and coherence need probes of each (P-5, P-10). Fig. 7 is labelled schematic, but the abstract states the regimes as results.

**Strongest reading.** The film shows a broad resistive transition and, lower, a broad onset of screening.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04, C-02, D-02
- **Basis:** paper: Figs. 5b, 6, 7; C-002
- **Would settle it:** Local probe or fluctuation analysis for pairing, and calibrated superfluid stiffness for coherence.
- **Summary:** Resistive and screening transitions are separated in temperature; the assignment of four physical regimes to fit temperatures is not established.

### E-05: Progressive route to coherence

**Claim (verbatim).** "The transition therefore proceeds progressively, from locally superconducting regions to a connected, phase-coherent state." (Abstract)

**Internal evidence.** The order in which resistance falls and screening appears is in the data. That the film consists of locally superconducting regions that then connect is not observed; no imaging or local probe is reported.

**Literature.** Nanoscale gap inhomogeneity in Bi-2212 is widely reported and cited by the paper; it was not opened here and is not needed for the verdict.

**Alternatives.** A homogeneous anisotropic film with vortex or phase fluctuations also passes from finite resistance to screening progressively.

**Standard practice.** A film-specific demonstration would measure local variation or non-linear transport (P-5).

**Strongest reading.** On cooling, resistance falls over a wide range before screening grows.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: Figs. 3, 6
- **Would settle it:** Spatially resolved gap or Tc mapping on this film.
- **Summary:** The sequence of resistive then magnetic response is shown; the local-regions mechanism is one consistent picture, not a demonstrated one.

### E-06: Two mechanisms combined

**Claim (verbatim).** "the broadened superconducting transition of the 30-nm-thick BSCCO film is consistently described by the combined effects of spatially varying local transition temperatures and thermally activated phase dynamics." (Sec. V, conclusion)

**Internal evidence.** The Gaussian model attributes the whole resistive width to a Tc spread with no phase dynamics (B-01). The AH model attributes the whole width to phase slips with one Tc = 92 K (C-01). Both reproduce R(T), with residual rms of about 0.2 Ω (Gaussian) and 0.4 Ω (AH) from 30 to 150 K. No fit combines them, so neither contribution is measured. The Arrhenius check offered for phase dynamics fails (C-04, C-05).

**Literature.** The AH form is for a single junction [C-004]; using it for a film is phenomenological, as the paper says.

**Alternatives.** Either mechanism alone, or others, can account for the curve.

**Standard practice.** Apportioning needs a combined model or a measurement that separates them, such as I-V or field dependence (P-5).

**Strongest reading.** Each of two alternative phenomenological forms reproduces the resistive transition.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 5a
- **Would settle it:** Fit a model containing both, or measure I-V and field dependence.
- **Summary:** Each mechanism alone reproduces the whole transition; no combined fit or discriminating measurement shows that both act or in what proportion.

### E-07: Reference films

**Claim (verbatim).** "These reference analyses support the internal consistency and broader applicability of the framework" (Supplement C)

**Internal evidence.** In Fig. S1c the NbTiN data flatten below about 9.5 K towards −1.6×10⁻⁶ while the model line runs off the plot; in Fig. S2c the NbN model reaches about −1.0×10⁻⁶ at 11 K against about −0.75×10⁻⁶ measured. The Cs factor changes these curves by at most 0.01% and 0.4%. The fits follow only the steep part, with TJ at the onset. The main text says the effective-medium model captures the transition region but not all of the low-temperature response (Sec. IV C); that does not restore the validation, since within the captured region J alone produces the curve and Cs changes nothing. The supplement says the NbTiN measurement recovers nearly coincident transport and magnetic transitions, which the data do show without the model.

**Literature.** The NbN source reports two resistive steps and shielding only at the lower one [C-002], consistent with the supplement's reading; it does not test the model. λ0 ≈ 400 nm for the 12 K NbN film matches it [C-002].

**Alternatives.** Any step function at the screening onset reproduces these sharp transitions.

**Standard practice.** A validation fits the whole measured range and shows the inputs matter (P-3).

**Strongest reading.** Both reference films show screening where resistance vanishes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: Figs. S1c, S2c; C-002
- **Would settle it:** A model that fits the reference data over the whole range and fails when the transport input is wrong.
- **Summary:** The model departs strongly from both reference data sets below the transition, and the transport fraction plays no role, so the framework is not validated.

### E-08: Width against literature

**Check.** 4.62/84.44 = 5.47%, inside the 2.63 to 7.82% of Table I; medians 86.9 K and 4.44 K recompute. The digitized curves and fits are not shown, and Table I mixes preparation routes, so this is a loose comparison (P-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The arithmetic and the range statement hold for the tabulated values.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
