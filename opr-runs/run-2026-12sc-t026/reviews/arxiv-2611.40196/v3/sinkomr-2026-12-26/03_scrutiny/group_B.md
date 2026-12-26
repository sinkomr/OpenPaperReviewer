# Phase 3: Group B, Phase stiffness

### B-01: The fitted exponent has a clear twofold modulation with maxima near

**Check.** v1 ED Fig. 4b shows α(ϕ) at 11–21 K with a twofold modulation, maxima near 0°/180°, and fit standard errors. The fit windows are chosen per curve and not listed (P-6).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c; v1 ED Fig. 4b
- **Summary:** The fitted exponent has a clear twofold modulation with maxima near 0° and 180°.

### B-02: The temperature at which the fitted exponent equals 3 varies from

**Check.** Read from Fig. 2c: 14.2 ± 0.3 K at 0°/180°, 10.8 ± 0.3 K at 90°/270°, the same in Fig. 3d. The statement is about the α = 3 temperature; what that temperature means is B-03 and B-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c; Fig. 3d
- **Summary:** The temperature at which the fitted exponent equals 3 varies from about 10.8 to 14.2 K with twofold symmetry.

### B-03: Global phase ordering happens at one temperature in a

**Claim (verbatim).** "identifying a C2 global phase-ordering boundary in Sm0.75Ca0.05Eu0.2NiO2" (Results p. 4)

**Internal evidence.** Fig. 3d shows TBKT between about 10.8 and 14.2 K depending on current direction. The paper's own Discussion (p. 7) says that in an anisotropic 2D condensate Tc is set by the geometric mean (ρxρy)^1/2.

**Derivation.** For H = ∫ (1/2)[Jx(∂xθ)² + Jy(∂yθ)²] dx dy, rescale x = x′(Jx/Jy)^1/4 and y = y′(Jy/Jx)^1/4. Then H = ∫ (1/2)(JxJy)^1/2 |∇′θ|² dx′ dy′: an isotropic XY model with stiffness (JxJy)^1/2 and therefore one BKT temperature, kTBKT = (π/2)(JxJy)^1/2 at the jump (energy units on both sides). Current direction cannot change it.

**Literature.** Inhomogeneous films give nonlinear I–V that is not BKT physics [C-004].

**Alternatives.** Percolative or filamentary superconductivity with directional connectivity; a finite-current crossover set by the device geometry. Neither is excluded.

**Standard practice.** P-13: no universal jump in α(T) (v1 ED Fig. 4c shows smooth curves), no Halperin–Nelson resistance check.

**Strongest reading.** Low-current transport is twofold anisotropic.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; p. 7; C-004
- **Would settle it:** Show linear resistance R(T) vanishing at TBKT along each axis, and a Halperin–Nelson fit; or measure the stiffness inductively along two axes.
- **Summary:** Global phase ordering happens at one temperature in a film; a current-direction-dependent α = 3 temperature is a transport threshold, not a C2 ordering boundary.

### B-04: The axis agrees, but the relative anisotropy differs and the TAFF

**Claim (verbatim).** "the vortex activation energy and the phase stiffness extracted from thermally-assisted vortex motion show the same C2 anisotropy and principal axis" (Results p. 4)

**Internal evidence.** v1 ED Fig. 5b shows twofold U(ϕ) at all fields. ED Fig. 5d gives JsTAFF with a radial axis of 100–154 K; Fig. 4b gives Js from TBKT of 6.9–9.1 K. The ratio is about 11–22. ED Fig. 5e compares only normalised values, and there the TAFF trace is visibly more anisotropic than the BKT trace.

**Recomputed.** The formula Js = −16 d(U/kB)/d ln B follows from U = Φ0² t ln(B0/B)/(64π² μ0 λ²) and Js = ħ² t/(4 μ0 e² λ²); the algebra is consistent. The two methods therefore disagree in magnitude, not in units.

**Alternatives.** U comes from the same resistive transition whose anisotropy is in question, so it is not an independent probe of stiffness.

**Standard practice.** P-12 is not met.

**Strongest reading.** Vortex activation energies and nonlinear transport share a twofold principal axis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: v1 ED Fig. 5d,e; Fig. 4b
- **Would settle it:** State both stiffness values in kelvin and account for the factor between them.
- **Summary:** The axis agrees, but the relative anisotropy differs and the TAFF stiffness is more than ten times the BKT value, which normalised plots hide.

### B-05: At the reported TBKT the resistance is still above 1 % of normal

**Claim (verbatim).** "BKT-derived phase-stiffness scale, Js(TBKT-)=2kBTBKT/π, estimated immediately below the TBKT and exhibiting pronounced twofold anisotropy." (Fig. 4b caption)

**What does not hold.** The reading of these numbers as a stiffness just below a BKT transition conflicts with the paper's own resistance data; the anisotropy of the α = 3 temperature itself stands.

**Internal evidence.** Js(TBKT−) is TBKT multiplied by 2/π, so it adds no information to B-02. Fig. 3d shows Tc,0, where R falls to 1 % of RN, at about 10.6 K (0°) and 7.4 K (90°), while TBKT is about 14.2 and 10.8 K. So at the reported TBKT the linear resistance exceeds 1 % of RN by the paper's own definitions. v1 ED Fig. 6e puts these TBKT values at about the 15 % criterion (0°) and the 5 % criterion (90°). Below a BKT transition the linear resistance is zero apart from finite-size tails.

**Geometry and symmetry.** A 2D stiffness tensor gives a single TBKT set by (JxJy)^1/2 (derivation in B-03); the paper states the same geometric mean on p. 7. A universal-jump relation cannot be applied separately to each current direction.

**Literature.** The same quantity was used in the earlier study [C-003]; that does not remove either objection. Nonlinear I–V can arise from inhomogeneity [C-004].

**Alternatives.** Directionally dependent percolation or a device-geometry crossover.

**Standard practice.** P-3: no uncertainty on TBKT. P-13 not met.

**Strongest reading.** The α = 3 temperature, and vortex activation energies (B-04), are twofold anisotropic. That supports anisotropy of low-current transport; it does not give the stiffness values shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; p. 7; v1 ED Fig. 6e
- **Would settle it:** Two-axis inductive or microwave stiffness measurement; linear-response R(T) with a very low current showing zero resistance below the quoted TBKT.
- **Summary:** At the reported TBKT the resistance is still above 1 % of normal (Fig. 3d), and one film has one BKT temperature; 2TBKT/π per direction is not a directional stiffness.

### B-06: The argument is

**Claim (verbatim).** "The observed C2 phase stiffness is not simply a normal-state resistance anisotropy rewritten in superconducting variables." (Results p. 4)

**Internal evidence.** The reason given is that resistance is dissipative and stiffness elastic. Every quantity offered for stiffness is derived from resistive voltage (α, U, TBKT). v1 ED Fig. 3 shows the longitudinal resistance twofold from above onset to low temperature with the same principal axis, ΔR/R0 rising smoothly from about 0.11 at 25 K.

**Literature.** The earlier study [C-003] found the normal-state and superconducting axes to differ in other films, which would be a real test; here they coincide.

**Alternatives.** One anisotropic disorder or connectivity network would give both the normal-state anisotropy and the anisotropic low-current transition. Not excluded.

**Standard practice.** P-4, P-5: no control with an isotropic or rotated device.

**Strongest reading.** Stiffness and normal resistance are conceptually different; the data do not show that the measured anisotropy is independent of the resistive one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; v1 ED Fig. 3
- **Would settle it:** Rotate the device pattern relative to the crystal axes, or measure stiffness by a non-dissipative probe.
- **Summary:** The argument is definitional; the resistance anisotropy evolves continuously from the normal state into the transition with the same axis, and no measurement separates the two.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05
- Registry changes made in this phase: none
