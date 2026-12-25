# Group B: Field sweeps and the in-plane signal

### B-01: Nonlinear B∥ab Hall signal appears with Se

**Check.** MST is close to linear to ±4 T (with 0.12 Ω cm at 4 T, itself a finite B∥ab signal); MSTS8 and MSTS30 are S-shaped and saturating. One device per composition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c)
- **Summary:** The raw curves show this directly.

### B-02: Signal vanishes on warming

**Check.** The S shape weakens from 5 K and ρxy(B) is linear at 30 K. This establishes the trend of the nonlinear signal, not its identification (B-04). The paper does not explain why it vanishes well below T_C ≈ 69-79 K [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a),(b)
- **Summary:** The nonlinearity is gone at 30 K in both devices.

### B-03: Finite B∥ab signal trends

**Check.** The high-field intercepts in Fig. 7 rise on cooling and are larger for MSTS30 (about 0.49 against 0.37 Ω cm at 5 K). The Se trend rests on two substituted devices; flake dimensions, which set the absolute scale in Ω cm, are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(a)-(d)
- **Summary:** The saturated signal is larger at low temperature and in MSTS30.

### B-04: B∥ab signal identified as IPAHE

**Claim (verbatim).** "For B ∥ ab, a finite Hall signal is observed despite the absence of an out-of-plane magnetic field component, providing evidence for an in-plane anomalous Hall effect." (Results, p. 3)

**Internal evidence.** Shown: a field-antisymmetrized transverse signal with B nominally in the plane. Three things weaken the identification. (i) The B∥ab signal (about 0.46 and 0.62 Ω cm at 4 T) is 14-20 times the B∥c signal of the same compositions (0.023 and 0.045 Ω cm, Fig. 1(c),(d)); tilt can contribute at most a small fraction of the B∥c value, so tilt is excluded, but the size is not explained or discussed. (ii) The same quantity differs between figures: at 4 T Fig. 1(c) gives 0.62 and Fig. 7(b) 0.51 Ω cm (MSTS30); at 1 T and 5 K the angle sweep at 90° gives 0.69 (MSTS30) and 0.35 (MSTS8) Ω cm against 0.41 and 0.20 in Fig. 7; at 10 K and 3 T the MSTS8 sweep gives 0.10 against a saturated value near 0.29 from Fig. 7(c). Reading uncertainty is about ±0.02 Ω cm. (iii) Above 4 T the sweep value falls to 0.115 Ω cm at 9 T (MSTS30), while the field sweeps stop at 4 T.

**Literature.** [C-004] states that the in-plane Hall measurement in a single 3D device can be contaminated by out-of-plane conduction, and that twin domains and symmetry-forbidden directions must be considered. The azimuth of B relative to the crystal axes is not given.

**Alternatives.** Current redistribution and mixing of ρxx, ρzz terms in an irregular thick flake (Fig. 7 insets), with a large, field-dependent ρxx; not excluded (ρxx not shown). Ordinary misalignment voltage: addressed by antisymmetrization for field sweeps.

**Standard practice.** Second device or geometry, ρxx, φ rotation in the plane (P-10, P-11, P-13).

**Strongest reading.** Se-substituted devices show a field-odd, saturating transverse voltage at low temperature with B nominally in the plane along the current.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(c),(d), 3, 7(a),(b); C-004
- **Would settle it:** An in-plane azimuthal rotation on a second device with ρxx measured, checking the cos3φ dependence and its nodes.
- **Summary:** A field-odd transverse voltage with B∥ab is shown, but it is not shown to be an intrinsic in-plane anomalous Hall conductivity.

### B-05: Extraction of the anomalous part

**Claim (verbatim).** "Subtracting the extrapolated fit with actual resistivity data gives the remnant in-plane anomalous Hall resistivity." (Appendix B, p. 5-6, Fig. 7)

**Internal evidence.** Fig. 7(a),(b) plot |fit − ρxy|. It equals the intercept (0.37 and 0.49 Ω cm) at B = 0, where ρxy = 0, and vanishes above saturation. A field-odd Hall response without hysteresis must vanish at B = 0, and in the usual decomposition ρxy = R0·B + ρA(B) the anomalous part is ρxy − R0·B, zero at B = 0 and largest at saturation. Fig. 7(c)-(f) therefore show the complement of the anomalous part against field, and the conductivities derived from it inherit this.

**Literature.** The conventional extraction subtracts the field-linear term so that the anomalous part is flat above saturation [C-005].

**Reply from the paper.** The text (p. 6) uses the result only to say the signal is finite at 5 K, weakens on warming and is negligible at 30 K. The zero-field values of the plotted curves equal the high-field intercepts, so these conclusions stand after replotting.

**Alternatives.** None: this follows from the plotted curves.

**Standard practice.** ρA(B) = ρxy − R0·B, or quote the intercept with its uncertainty (P-5).

**Strongest reading.** The B = 0 values of the plotted curves equal the saturated anomalous-like amplitudes, so their temperature dependence is usable; their field dependence is not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7(a)-(f); C-005
- **Would settle it:** Replot ρxy − R0·B and the conductivity derived from it, with ρxx.
- **Summary:** The residual is largest at zero field, where the measured Hall signal is zero, so it is not the anomalous Hall part.

### B-06: Hysteresis-free reversal as coherent reversal

**Check.** No branch-resolved loops are shown, and soft domain-wall motion also gives reversible, hysteresis-free curves. A domain-sensitive measurement or angle-dependent switching analysis would test coherence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** Branch-resolved loops and a domain-sensitive probe.
- **Summary:** Reversibility does not distinguish coherent rotation from domain processes.

### B-07: Smooth crossover on tilting the field

**Check.** The evolution is smooth at the sampled orientations; the angles are not stated and MSTS30 shows a plateau at one of them. No magnetization against angle is given. The data support smooth evolution, not the exclusion of a transition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 2(c),(d)
- **Would settle it:** Torque or M against angle at 5 K.
- **Summary:** The curves evolve smoothly, but seven unlabelled orientations cannot exclude a transition.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
