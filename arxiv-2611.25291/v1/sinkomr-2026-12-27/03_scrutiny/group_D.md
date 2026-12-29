# Phase 3: Group D: Model Hamiltonian

### D-01: Mean field reproduces torque

**Claim (verbatim).** "We propose a minimal spin Hamiltonian including easy-axis exchange anisotropy and symmetry-allowed Dzyaloshinskii-Moriya (DM) couplings, for which a mean-field calculation reproduces the main features of the observed angle-dependent torque." (Abstract)

**Internal evidence.** I rebuilt the model from Table II and eq. (6) (`reviewer_model.py.txt`; Methods, Topic 3). At T = 0 and 4 T the peak torques are 6.48, 2.67 and 4.50 ×10⁻³ meV/rad/site in ac*, ab and bc*, matching Fig. 8(a–c). The T = 0 spin-flop field comes out at 24.2 T. Jumps appear in ac* and ab only. Comparison with data is in shape and ratios, since the data are in arbitrary units.

**Literature.** J and Jz/Jx agree with the XXZ fit of [C-001] (1.06 meV, 1.22). A later study prefers a different model and g tensor [C-002] (D-04).

**Alternatives.** Agreement does not single out this Hamiltonian (D-02).

**Standard practice.** The calculation is at T = 0 while the data are at 4.5 K, 0.98 T_N (P-14); this biases D (D-03) but not the qualitative features. Panel 8(f) uses 2 K data with only two fields, and the caption says 4.5 K.

**Strongest reading.** As written: the main features are reproduced.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table II, Fig. 8
- **Summary:** An independent implementation reproduces the calculated torque amplitudes of Fig. 8.

### D-02: DM causes the weak ferromagnetism

**Claim (verbatim).** "DM interactions, which we propose are responsible for the canting of the magnetic moments and the observed weak spontaneous ferromagnetism along the in-plane a-axis." (Sec. VIII, p. 14)

**Internal evidence.** DM along b on the Pr(1)–Pr(2) bonds is symmetry-allowed and produces the canting. But both Pr sites sit on 2-fold axes along b, which allows each its own g_xz. With collinear pseudospins along c* this gives a net moment along a equal to μB(g_xz(1) − g_xz(2))/4 per site. I set D = 0 and g_xz = ±0.023 (3% of g_z). At 4 T and T = 0 the torque peaks are 6.49, 2.66, 4.49 against 6.48, 2.67, 4.50 ×10⁻³ for the paper's D = 0.05 meV, and the jumps at 180° are 2.57 and 2.66 against 2.76 and 2.67. The g_xz value was chosen to give the same net moment. Over full angular scans at 1 and 4 T the two models differ by at most 3% of the peak, at T = 0 and at 0.98 T_N (`reviewer_model.py.txt gfinite`). Data of the precision shown cannot tell these apart.

**Literature.** No cited work measures g_xz or D.

**Alternatives.** The paper discusses a small g_xz and site-dependent g only as perturbations to the DM model (p. 15), and takes g identical on the two sites; it does not test them as the source of the moment.

**Standard practice.** Parameter degeneracy should be examined before assigning a microscopic origin (P-15).

**Strongest reading.** DM interaction is a symmetry-allowed and sufficient source of the weak ferromagnetism; a site-staggered g tensor is another, and the two can coexist. The phase-diagram predictions that depend on DM (D-06) are conditional on DM being the source.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. VI; reviewer calculation
- **Would settle it:** Measure the magnon spectrum on single crystals (DM shifts and splits modes), or determine the site-resolved g tensor (polarized neutrons, or ESR with a site-specific analysis).
- **Summary:** A staggered off-diagonal g term, allowed by the same symmetry, gives the same low-field torque with no DM interaction.

### D-03: Value of D

**Claim (verbatim).** "its magnitude, which was chosen such as to reproduce the observed ratio of the torque peak-to-peak bandwidth at 4 T in the ac∗ plane in Fig. 3(a) and ab plane in Fig. 4(c)" (Sec. VI A, p. 9)

**Internal evidence.** D is set from the ac*/ab bandwidth ratio at 4 T (data: 11.4×4 / 4.6×4 ≈ 2.47) measured at 4.5 K, T_N = 4.6 K. At T = 0, D = 0.05 meV gives 2.43. In finite-temperature mean field at T/T_N = 0.978 the same D gives 4.5; D = 0.10 meV gives about 2.5.

**Literature.** None gives D.

**Alternatives.** Mean field is inaccurate this close to T_N, so 0.10 meV is indicative, not a replacement value.

**Standard practice.** Fit at the data temperature, or use data far below T_N (P-14); quote an uncertainty (P-2). The paper calls its parameters under-constrained and representative (p. 9), which limits the severity.

**Strongest reading.** D is small and non-zero within the DM interpretation; its value, and the 1.2° canting angle, are uncertain by at least a factor of about two.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI A; reviewer calculation
- **Would settle it:** Refit D with finite-temperature mean field, or with angle scans well below T_N with domain hysteresis handled.
- **Summary:** Fitted with a T = 0 model to 0.98 T_N data; the same model at matching reduced temperature needs about twice the D.

### D-04: g tensor opposite to Ref. 16

**Claim (verbatim).** "We assume a uniaxial g-tensor with unique axis z, with values chosen to simultaneously satisfy the following constraints" (Sec. VI A, p. 9)

**Internal evidence.** The values meet the paper's three constraints; g_rms = [(2×1.09² + 0.77²)/3]^½ = 0.995 as stated. They depend on an assumed spin-flop field (E-02, E-03).

**Literature.** The powder g is 0.98 [C-001]. Ref. [16] gives g_z = 1.35, g_± = 1.05 [C-002], the opposite anisotropy; with Jz/Jx ≈ 1.1 that would give χc* > χa at all temperatures, against the data, so the paper is right to flag the conflict. The model moment g_z/2 = 0.39 µB exceeds the µSR static-moment bound of 0.22 µB in [C-002]; the paper does not mention this. A nuclear-heat estimate of 0.41 µB [C-001] agrees with the model.

**Alternatives.** Temperature-independent Van Vleck anisotropy is not considered.

**Standard practice.** The model could be tested against the measured A2(T) to 100 K; it is not. My Curie–Weiss estimate gives A2(100 K)/A2(24 K) ≈ 0.30 against 0.35 measured, a fair agreement.

**Strongest reading.** A representative g tensor, as the paper calls it (p. 9).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II; C-001; C-002
- **Would settle it:** Single-crystal susceptibility along a, b, c* to high temperature.
- **Summary:** The observed paramagnetic ordering argues against g_z > g_x, but the chosen g values are not determined and imply a moment above the µSR bound.

### D-05: JΓ+D indistinguishable

**Check.** The mean of the three bond Γ matrices is (Γ/3)(1 − δ) in the Kitaev frame, which in the crystal frame is diag(−Γ/3, −Γ/3, 2Γ/3), giving eq. (8). Equivalence is limited to q = 0 states, as the paper states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: eq. (8)
- **Summary:** The averaged Γ exchange rotates to an XXZ form as stated.

### D-06: DM stabilizes a phase boundary line

**Claim (verbatim).** "stabilize a phase boundary line connecting the spin-flop transition in field normal to the layers to magnetization saturation for in-plane field normal to the a-axis; such a phase boundary line does not exist in the absence of DM interactions." (Abstract)

**Internal evidence.** With Table II parameters my solver finds the spontaneous a-moment vanishing at 24.2, 59.8, 63.0 and 56.6 T for fields 0°, 20°, 45° and 70° from c* in the bc* plane, the line drawn in Fig. 10(b). For D = 0 the XXZ saturation line ends on c* at the saturation field, not at the spin-flop point, so the statement about its absence follows.

**Literature.** The general behaviour of easy-axis antiferromagnets in tilted fields is in [C-003].

**Alternatives.** The paper notes that other symmetry-allowed terms (site-dependent g) turn the line into a crossover (p. 15); the abstract does not.

**Standard practice.** A prediction, not tested by these data: no bc* high-field sweeps are shown (P-9).

**Strongest reading.** As a property of the minimal model, as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 10, Sec. VI D; reviewer calculation
- **Summary:** The model does have the stated boundary; it is a T = 0 mean-field result conditional on DM.

### D-07: Pure XXZ spin-flop behaviour

**Claim (verbatim).** "the spin-flop transition is first order and confined to fields strictly along c∗ , with any infinitesimally small transverse field component converting this transition into a smooth crossover [22]." (Sec. VI D, p. 12)

**Internal evidence.** Citation only.

**Literature.** Bogdanov et al. describe first-order transition lines at finite transverse field, |Hx| ≤ κ, for κ > 0, with a finite critical angle [C-003]. An infinitesimal transverse field removes the jump only in the degenerate case κ = 0, which pure two-spin XXZ mean field may realise.

**Alternatives.** Real crystals with higher-order anisotropy could keep a hysteretic first-order transition at small tilt; this bears on E-02.

**Standard practice.** State that the result is specific to the model (P-13).

**Strongest reading.** True for the classical pure XXZ model; not a general result of Ref. [22].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** Restate as a property of the pure XXZ mean-field model and cite accordingly.
- **Summary:** The cited work finds the first-order spin-flop persists up to a finite tilt when the fourth-order anisotropy is positive.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
