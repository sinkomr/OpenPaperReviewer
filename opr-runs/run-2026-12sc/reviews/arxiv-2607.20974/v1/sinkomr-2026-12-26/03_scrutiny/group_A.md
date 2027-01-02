# Phase 3: Group A: Samples and normal-state transport

### A-01: Phase purity from XRD

**Claim (verbatim).** "There is no impurity peaks present in spectra, indicates the high purity of the crystal." (Sec. III.A, p. 2, Fig. 1)

**Internal evidence.** Fig. 1 shows one sharp reflection, labelled (004), on a linear scale. The text says "only (00L) reflections", but no second order is visible. Sec. II says measurements were made "on the powdered sample"; no powder pattern is shown.

**Alternatives.** Bi flux or Ni-rich inclusions with weak or non-specular reflections would not appear in a linear-scale scan of one face.

**Standard practice.** A powder refinement or a log-scale scan with all orders (P-6).

**Strongest reading.** The crystal face is c-oriented and shows no strong secondary reflection.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; paper: Sec. II, p. 2
- **Would settle it:** Show the powder XRD pattern with a refinement.
- **Summary:** One face-on reflection shows orientation but cannot exclude impurity phases; the powder pattern mentioned in the methods is not shown.

### A-02: Sharp transition near 4 K

**Claim (verbatim).** "with a sharp transition in resistivity (∆Tc = 0.20 K)" (Abstract; Sec. III.C, Fig. 4 inset)

**Internal evidence.** The inset shows onset at 4.1 K and zero at 3.9 K, on points 0.1 K apart, so the width is 0.2 ± 0.1 K. Fig. 2a and the ∆λ inset of Fig. 5a place the transition at about 4.0 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4 inset
- **Summary:** Onset 4.1 K and zero 3.9 K are visible in the inset; the magnetisation onset agrees.

### A-03: RRR = 18

**Claim (verbatim).** "together with a residual resistivity ratio (RRR) of ∼ 18, confirms the excellent crystalline quality of the samples." (Conclusion, p. 6; abstract; Sec. III.C, p. 4)

**Internal evidence.** Fig. 4 gives ρ(300 K) ≈ 109 ± 2 µΩcm. The fitted ρ0 is 11.46 ± 1.02 µΩcm, and the normal state just above Tc is about 10 µΩcm (inset). So RRR = 109/11.46 = 9.5 ± 0.9, or 109/10 ≈ 11 using ρ just above Tc. RRR = 18 would need ρ0 ≈ 6 µΩcm, below every normal-state point in the figure.

**Literature.** Shang et al. report ρ(300 K)/ρ0 ∼ 18 with ρ0 = 4.5 µΩcm for their own crystals [C-001]; that does not apply to a curve with ρ0 ≈ 11.

**Alternatives.** A different crystal from the one plotted could have RRR 18; the paper does not say so.

**Standard practice.** The ratio recomputed from the plotted curve (P-13).

**Strongest reading.** The crystal of Fig. 4 has RRR of about 10, which with the narrow transition still indicates reasonable quality. No conclusion on the gap uses the number, so this is not treated as a headline claim.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4; paper: Sec. III.C, p. 5 (ρ0)
- **Would settle it:** State ρ(300 K) and ρ(4.2 K) for the measured crystal.
- **Summary:** ρ(300 K) ≈ 109 and ρ0 = 11.46 µΩcm give RRR ≈ 9.5, not 18.

### A-04: High crystal quality

**Claim (verbatim).** "reflecting the high quality of NiBi3 single crystals." (Abstract; conclusion)

**Internal evidence.** The transition is narrow (A-02). RRR is about 10 (A-03), a moderate value.

**Strongest reading.** The crystals have a narrow superconducting transition and moderate residual scattering.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Report quality measures for the crystals used in each measurement.
- **Summary:** The narrow transition supports good homogeneity; the RRR argument must use about 10, not 18.

### A-05: Bloch–Grüneisen–Mott fit parameters

**Claim (verbatim).** "The fitting yields ρ0 = 11.46 ± 1.02 µΩcm, R = 78.02 ± 1.39 µΩcm, θD = 105.20 ± 2.82 K" (Sec. III.C, p. 5, Eq. (7), Fig. 4)

**Internal evidence.** This review integrated Eq. (7) with R = 78.02, θD = 105.2 K, α = 3.24×10⁻⁶ and ρ0 = 11.46. At 100 K: 11.46 + 69.8 − 3.2 = 78 µΩcm, against about 61 on the plotted curve. At 300 K: 11.46 + 221.0 − 87.5 = 145 µΩcm, against about 111. The printed formula or a printed parameter differs from what produced the curve.

**Alternatives.** A prefactor convention different from the printed 4R would explain it.

**Strongest reading.** The data follow a Bloch–Grüneisen–Mott-like shape.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (7); paper: Fig. 4
- **Would settle it:** Give the fitted function exactly as coded and check the parameters.
- **Summary:** Eq. (7) as printed, with the printed parameters, gives about 145 µΩcm at 300 K; the plotted fit reaches about 111.

### A-06: Fit parameters consistent with earlier work

**Claim (verbatim).** "These values are consistent with the ones reported in Ref. [17, 18, 27]." (Sec. III.C, p. 5)

**Internal evidence.** The paper's values are ρ0 = 11.46, R = 78.02, θD = 105.2 K, α = 3.24×10⁻⁶.

**Literature.** Shang et al., with the same 4A form, report ρ0 = 4.5(2) µΩcm, A = 32(1) µΩcm, θD = 100(3) K, α = 8.0(2)×10⁻⁷ [C-001]. ρ0, the coupling constant and α differ by factors of 2.4 to 4. Refs. [18] and [27] were not compared in full.

**Strongest reading.** The Debye temperature agrees with ref. [17].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: Sec. III.C
- **Would settle it:** Tabulate the values side by side.
- **Summary:** Ref. [17] reports ρ0 = 4.5, A = 32 and α = 8×10⁻⁷; only the Debye temperature agrees.

### A-07: Transition at 4 K in ZFC/FC

**Claim (verbatim).** "a clear superconducting transition is found at 4 K and bifurcation in both the curves suggesting type-II superconductivity." (Sec. III.B, p. 2, Fig. 2a,c)

**Internal evidence.** Fig. 2a,c show onsets at about 4.0 K with ZFC below FC. The size of the H⊥b signal is a separate problem, discussed under B-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a,c
- **Summary:** Both orientations show a diamagnetic onset near 4 K with ZFC and FC splitting.

### A-08: No magnetic impurity

**Claim (verbatim).** "sample is completely diamagnetic above the superconducting transition through out the temperature range." (Sec. III.B, p. 2, Fig. 2f)

**Internal evidence.** Fig. 2f plots M from 1.8 to 350 K at 100 Oe on a scale set by the superconducting signal. Above Tc the trace is at zero within line width; neither its sign nor a mbar-level ferromagnetic offset can be read.

**Literature.** Ref. [17] excludes magnetic order in its own crystals by zero-field µSR [C-001]; ref. [20] finds amorphous-Ni signals in flux-grown crystals [C-004].

**Alternatives.** A small Ni-rich inclusion fraction would be invisible here.

**Standard practice.** An expanded normal-state M(T) and M(H) loop (P-3).

**Strongest reading.** No large magnetic signal is present.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f
- **Would settle it:** Plot normal-state M(H) loops on an expanded scale.
- **Summary:** On a scale of −0.25 emu/g the normal-state signal cannot be told apart from zero, so neither diamagnetism nor absence of a small Ni fraction is shown.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
