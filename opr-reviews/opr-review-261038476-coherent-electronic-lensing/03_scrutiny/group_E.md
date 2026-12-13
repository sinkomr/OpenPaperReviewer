# Group E: The analytical lensing model

Passages re-read: p. 6–7, Eqs. 1–3, Fig. 2g (rendered at 250 dpi), SI p. 12–13, Eqs. S4–S10, Fig. S4.

### E-01: The model generalizes Shytov et al. [20]

**Claim (verbatim).** "we developed an analytical approach that generalizes, by taking the tip into account, the one that demonstrates the presence of FP oscillations in a graphene p-n-p junction employed by Shytov et al. in Ref. [20]." (p. 6)

**Internal evidence.** Eq. 2 keeps the structure of [20] (Fabry-Pérot transmission, conductance as an integral over transverse momentum) and replaces the width W by an integral over x with an x-dependent phase δθ(x − xtip). Three inputs are not derived or justified in the text:

1. r = 1 − exp(−2kx²/kF,eff²) (p. 6). In [20] the exponent is λ(py)² with λ = π/(2a xε), set by the slope of the potential at the interface; the paper's form fixes the interface sharpness to a value that is not related to its own m = 80 nm transition length (Table S1).
2. Perturbative expansion in the tip term (SI p. 13): with η = 0.1 V⁻¹, ηVtip, described as "the dimensionless fraction of Fermi energy induced by the perturbation", reaches 0.7 at the ±7 V of Fig. 2g and 1 at 10 V, outside a small-parameter regime (P-46).
3. Eq. 3 contains L inside the arctan while the sine contains Lc, and the SI calls Lc "an effective length over which electrons start to feel the effect of the tip", leaving it unclear which length is which.

**Literature.** Shytov et al. [C-001] give T = t1t2/|1 − √(r1r2) e^{iΔθ}|² and G = (4e²/h) W ∫ T dpy/2π, with t1 ≈ e^{−λ(py − eBxε)²}, "λ = π/(2axε)". The paper's Eq. 2 is a faithful extension of this structure.

**Alternatives.** Not applicable.

**Standard practice.** A model whose parameters (r form, η, R, Lc) are fixed independently or whose sensitivity to them is shown (P-33, P-36).

**Strongest reading.** The model extends the Fabry-Pérot treatment of [20] to an x-dependent phase, with a simplified interface reflection and outside its stated perturbative regime at the largest tip voltages.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Eqs. 2–3, SI p. 12–13, Fig. 2g caption; C-001
- **Would settle it:** a derivation of r and of the δθ expansion for the experimental parameters, or a numerical check of Eq. 2 against the Kwant model at Vtip = 7–10 V

### E-02: The local phase shift is "in all respects, a coherent lensing effect"

**Claim (verbatim).** "The effect of the Lorentzian perturbation vtip (x, y), by contrast, is local: it deforms the semiclassical phase θ into θ + δθ(x − xtip )… This is, in all respects, a coherent lensing effect [56], in which the tip actively modifies the quantum phase accumulated along each FP path" (p. 6)

**Internal evidence.** In the model, the local tip term adds a phase δθ(x − xtip) that is largest on axis and falls off over R (Eq. 3). That is the action of a thin phase element: a lens in optics imposes a phase that varies with distance from its axis. The model, however, assumes that kx is locally conserved and that each x channel propagates straight across (SI p. 12–13); trajectories are not bent, focused or defocused in it. The observable consequence used (oscillations in G vs Vtip) depends only on the phase. So the analogy holds for the phase profile, while "in all respects" goes beyond what the model contains: no focal length, focusing or change in the angular distribution is computed or measured. Ref. [56] (Born & Wolf) was not opened in this run.

**Literature.** Brun et al. [C-006] describe an SGM tip over graphene as a "movable and tunable circular p-n junction" acting as a Veselago lens, a lensing in the refractive sense; the present effect is the unipolar phase-shift case.

**Alternatives.** Calling the same physics a local gate-induced phase shift (or phase plate) describes it equally well.

**Standard practice.** Not applicable beyond the wording.

**Strongest reading.** In the model, the tip acts as a thin, smooth phase element on the FP paths; its "lensing" is the phase-profile part of the optical analogy.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Eq. 3, SI p. 12–13; C-006
- **Would settle it:** a calculation or measurement of a focusing property (e.g. tip-induced change of the angular distribution of transmitted carriers)

### E-03: Model reproduces the data, "excellent agreement"

**Claim (verbatim).** "This coherent phase shift gives rise to a complex oscillation pattern that closely reproduces what is experimentally observed in conductance line cuts as a function of Vtip at fixed kF,eff … An excellent agreement is obtained between the experimental curves (dashed lines) and the theoretical ones" (p. 7)

**Internal evidence.** Fig. 2g compares three experimental line cuts with Eq. 2, in arbitrary units after "the same normalization", for Vtip between −7 and 7 V (the data span ±10 V; the reason for the narrower window is not given). At kF,eff = −114.87 and −133.11 µm⁻¹ the main features line up: a dip near −1.5 to −1 V, a peak near 0 to 1 V, slow minima near 3 V. At −125.08 µm⁻¹ the agreement is poor: the experiment has a broad minimum between ~0 and 2 V where the theory has its largest maxima. The fine structure is not matched point by point in any panel. Parameters: η = 0.1 V⁻¹, Lc = 530 nm, R = 430 nm. Lc = 530 nm differs from both measured values (460 ± 25 and 427 ± 30 nm) by about 3σ; how the three parameters and the normalization were chosen is not stated; no residuals or goodness-of-fit measure is given (P-33 to P-36). With an arbitrary normalization, three tuned parameters and three curves, agreement in the position of a few extrema is moderate evidence.

**Literature.** Not needed.

**Alternatives.** Any model with an Airy-type transmission and a phase linear in Vtip with a position-dependent slope would give a main harmonic plus beating; agreement of the main harmonic does not single out the Lorentzian local-phase form (see D-05).

**Standard practice.** Fit with stated parameters and uncertainties, residuals, and parameters tied to independent measurements (Lc from Fig. 2f; R from the background profile of Fig. 3a).

**Strongest reading.** With tuned η, Lc and R, the model reproduces the main oscillation of ΔG vs Vtip at two of the three kF,eff values shown, qualitatively.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g and caption, p. 6 (Lc values)
- **Would settle it:** a fit over the full ±10 V range at all kF,eff with Lc fixed to the measured value, reporting residuals and parameter uncertainties

### E-04: Main harmonic from single modes, finer oscillations from the x-integral

**Check.** At fixed x, Eq. 2 gives [1 + F sin²(kF,eff Lc + b(x)Vtip)]⁻¹ with b(x) from Eq. 3, periodic in Vtip; integrating over x with different b(x) produces beating and finer structure. The statement describes the model correctly; the paper does not show the single-mode curve separately, which would be easy and optional.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-05: The radius dependence supports the lensing interpretation

**Claim (verbatim).** "Moreover, analyzing the dependence of the conductance oscillations on the tip radius, the main harmonic increases systematically as the Lorentzian radius decreases, which supports the lensing interpretation of the incident electron beam (see Supporting Information)." (p. 7)

**Internal evidence.** Fig. S4 shows model curves at kF = 125.08 µm⁻¹ for R = 100, 250, 430 nm and the experimental curve. The SI says that lowering R "means increasing the period of the main harmonic"; the main text says "the main harmonic increases", which reads as the opposite unless "increases" refers to the period. The R dependence is built into Eq. 3: for R ≲ L, δθ scales roughly with R, so a smaller R gives a smaller phase per volt and a longer period. Showing that the model behaves as its formula implies is not evidence that the physical mechanism is lensing; the only contact with data is that R = 430 nm resembles the experiment more than 100 or 250 nm, i.e. R is a fitted parameter. R is not compared with an independent estimate of the tip potential width (e.g. from the background profile in Fig. 3a or the CNP shift vs tip position; P-45).

**Literature.** SGM practice stresses that the tip potential must be evaluated independently for a proper interpretation of images [C-007].

**Alternatives.** Any model in which the tip phase scales with the size of the perturbed region shows the same trend.

**Standard practice.** Independent determination of the tip potential width.

**Strongest reading.** In the model, the period of the main harmonic grows as R decreases, and R ≈ 430 nm is the value that best resembles the data at one kF,eff.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4 and caption, SI p. 13, p. 7, Eq. 3; C-007
- **Would settle it:** an independent measurement of the tip potential width compared with R = 430 nm

### E-06: The tip becomes an active agent for coherent phase control

**Check.** That the tip modifies the FP phase locally is established in the broad form of D-05; that the model "is able to explain the nature of the observed oscillations" rests on E-03, which holds qualitatively. An SGM tip is a local gate by design [C-007], so "departs from the role of a passive probe" restates its known invasive nature; the new element is phase control of an FP cavity, which is shown in the narrower form of D-05.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c–g; C-007
- **Would settle it:** the fit and tests listed under E-03 and D-05

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03 (F-04, G-01, G-06, G-08)
- Registry changes made in this phase: none
