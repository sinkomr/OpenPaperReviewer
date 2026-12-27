# Scrutiny: Group B, Zero-field thermal expansion

### B-01: downturn at Tc

**Check.** Figs. 1a-b and the peaks in Fig. 2a show the change at about 0.31 K in all four directions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1-2
- **Summary:** All four curves bend down at Tc.

### B-02: sign of anomaly at T0

**Claim (verbatim).** "At T0 , on the contrary, there is a clear downward kink in ∆L[110] and ∆L[110] but an upturn in ∆L[100] and ∆L[010] ." (p. 3)

**Internal evidence.** Length minus the paper's dashed background at 0.35 K, digitized from Fig. 1 at 600 dpi: [100] +0.145e-6, [010] +0.055e-6, [1-10] -0.019e-6, [110] -0.029e-6 (reading ±0.005e-6, background extrapolation not included). The signs are as stated. The [1-10] kink is weak in Fig. 1b; Fig. 2a shows it as a peak in α/T near 0.4 K.

**Literature.** No earlier in-plane measurement along all four directions was looked for beyond ref. 27.

**Alternatives.** Background extrapolation changes magnitudes; the sign difference is also visible in α/T without any background (Fig. 2a).

**Standard practice.** One run per direction; no repeat is reported (P-11).

**Strongest reading.** The two direction families respond with opposite sign at T0 under the measurement conditions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 2a
- **Summary:** Digitized curves confirm opposite signs for the two direction families, though sizes differ within each family.

### B-03: fourfold symmetry broken below T0

**Claim (verbatim).** "Our results demonstrate the breaking of the fourfold in-plane symmetry below T0 , evidencing a small tetragonal-to-orthorhombic distortion" (abstract)

**Internal evidence.** The opposite signs at T0 (B-02) are the evidence. Set against it: the directions already differ above T0, where the crystal is taken to be tetragonal (slopes 0.6-0.98 K: 1.38-1.39e-6/K along [100], [010], 0.98-1.03e-6/K along [110], [1-10]); Fig. 1c reaches 1.8e-7 at 1 K (C-04); and [100] and [010] differ at T0 by 0.09e-6, about the size of the claimed distortion (B-04). All curves were taken under about 3 MPa along the measured direction.

**Literature.** Ref. 26 [C-001] finds a large C66 anomaly at T0, an independent sign of strong coupling to B2g strain. It cites a tetragonal-to-orthorhombic distortion but its ultrasound does not itself measure a static distortion. Ref. 49 [C-007] uses the same dilatometer method and corrects δ for the force-induced part.

**Alternatives.** (i) Force-induced elastic response: under stress σ along n the measured α includes σ times dS_nn/dT, which differs between ⟨100⟩ and ⟨110⟩. Estimate (calculation, assumed modulus): ref. 26 Fig. 2b shows a C66 excursion of about ΔC/C ≈ 2Δv/v ≈ 3-5e-4; with σ = 3 MPa and compliance below 2e-11 1/Pa (assumed C66 of order 50 GPa or more), σS ≈ 6e-5 and the strain change is about 2-3e-8, against an observed direction difference of 0.7-1.7e-7. This alone is probably too small, which favours a real symmetry-breaking response; it scales inversely with the assumed modulus. (ii) Mounting or cell effects: not excluded, no cell-effect procedure or repeat is described. (iii) Misalignment: a 7° error mixes shear strain by sin 14° = 0.24, not enough to remove a sign change.

**Standard practice.** A demonstration normally varies the force, corrects for the elastic term, repeats mountings and shows that equivalent directions agree (P-12, P-13). None is shown.

**Strongest reading.** The transition at T0 produces an in-plane anisotropic length response that is not expected for an isotropic transition, under uniaxial stress of a few MPa. A spontaneous orthorhombic distortion is the leading explanation but is not isolated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 1c, 2a; C-007; C-001
- **Would settle it:** Force-dependent runs (or a detwinned/twinned pair corrected for the elastic compliance) repeated on a second mounting, or high-resolution diffraction.
- **Summary:** The in-plane anisotropy of the T0 anomaly is shown; separation of spontaneous distortion from force-induced response is not.

### B-04: not single domain

**Claim (verbatim).** "In fact, the magnitude of the expansion below T0 in the [100] direction is different from the one along the [010], although these are equivalent directions. The same is observed for [110] and [110]. This demonstrates that the sample is not single domain within phase I" (p. 3)

**Internal evidence.** The claim is the inference from the difference to the domain state. The difference exists: at 0.35 K the anomaly is +0.145e-6 along [100] and +0.055e-6 along [010]; α/T between 0.33 and 0.40 K is about -0.6 and +1.3e-6/K2 (Fig. 2a). But for B2g strain εxy, the longitudinal strain at angle θ from [100] is εA + εxy sin 2θ, which is εA for both θ = 0 and 90° whatever the twin fractions. The paper says the same on p. 4: ∆L[100] and ∆L[010] correspond to the diagonal "for an unaltered domain structure". Misalignment of 7° lets in at most sin 14° = 0.24 of the B2g strain per run; even with opposite single domains in the two runs that gives 2 × 0.24 × 1.3-1.7e-7 = 0.6-0.8e-7, short of the 0.09e-6 observed. The authors could point to p. 4 ("small misalignments, and slightly differing uniaxial pressures in each measurement"); that caveat is made about the size of δ, and unequal force is a cause other than domains, so it does not rescue the inference. The [110]/[1-10] pair does not settle it either: the force along each may reorient domains run by run (p. 3).

**Literature.** No outside source is needed; this is symmetry of the strain tensor.

**Alternatives.** Candidate causes: a B1g component with unequal domains, a force-dependent response, mounting or cell effects, or run-to-run irreproducibility. Nothing shown decides between them.

**Standard practice.** Equivalent directions are the built-in control of this experiment (P-5, P-13). The control differs by an amount comparable with the signal (δ ≈ 1.3e-7).

**Strongest reading.** [100] and [010] agree in the sign of the T0 anomaly but not in its size, for a reason the paper has not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1a, 2a; p. 4
- **Would settle it:** Remount and repeat [100] and [010], at two forces.
- **Summary:** Under the paper's own B2g model, longitudinal strain along [100] and [010] does not depend on the domain population, so their difference does not show a multi-domain state.

### B-05: why the earlier Ehrenfest estimate failed

**Claim (verbatim).** "In that work, only thermal expansion along [110] was considered, and the in-plane thermal expansion was assumed to be isotropic, which is not true for an orthorhombic distortion." (p. 3)

**Internal evidence.** The paper concludes that this "immediately explains" the wrong sign of dT0/dp, but computes no corrected Δβ and says it cannot (B-06).

**Literature.** The arXiv version of ref. 27 [C-002] describes its samples as chosen "because of their larger size along both the a-axis (l⊥) and c-axis". That indicates the in-plane coefficient was measured along [100], not [110]. The published PRX version could not be opened and may differ. p. 2 of the present paper writes the old formula as 2∆α[110].

**Alternatives.** If ref. 27 measured along [100], then under the present B2g model 2α100 is already the in-plane area term for any twin population, and isotropy is not the source of the error. Other sources (sample batch, broad or weak anomaly at T0, the c-axis jump) are not examined.

**Standard practice.** An explanation of a conflicting result would recompute it with the new data.

**Strongest reading.** An anisotropic in-plane response can affect an Ehrenfest estimate made from a ⟨110⟩ measurement; that this happened in ref. 27 is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; paper: p. 2-3
- **Would settle it:** State the direction used in ref. 27 and recompute Δβ with α001 + α100 + α010.
- **Summary:** The accessible version of ref. 27 gives the in-plane length as along the a axis, not [110], and no corrected Ehrenfest value is computed.

### B-06: dT0/dp cannot be computed

**Claim (verbatim).** "it is impossible to calculate dT0 /dp precisely from our measurements alone" (p. 3)

**Internal evidence.** No single-domain sample is needed for the volume under B2g: in-plane area strain is εaa+εbb = 2 × the [100] longitudinal strain. The [010] result differs, which is the real obstacle (B-04); the c-axis term is not from this crystal.

**Literature.** None needed.

**Alternatives.** A B1g component would restore the need for domain information.

**Standard practice.** The paper could give the Ehrenfest estimate with a range spanned by [100] and [010] (P-3).

**Strongest reading.** A precise value is not available from these data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3-4
- **Would settle it:** Compute the range of dT0/dp from the [100] and [010] data.
- **Summary:** It is limited by the unexplained [100]/[010] spread and missing c-axis data, not by twinning as argued.

### B-07: non-Fermi-liquid rise above T0

**Check.** Fig. 2a shows α/T rising from about 1 at 1.2 K to about 2.1 ([100], [010]) and 1.35-1.55e-6/K2 ([110], [1-10]) at 0.6 K, as C/T rises in Fig. 2b.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** α/T rises on cooling above T0 along all four directions.

### B-08: nematic fluctuations above T0

**Claim (verbatim).** "we associate this behavior with nematic fluctuations already present above the ordered state" (p. 4)

**Internal evidence.** The observation (about 2.1 vs 1.35-1.55e-6/K2 at 0.6 K) is in Fig. 2a.

**Literature.** Derivation, no outside source needed: a 90° rotation about c maps α11 to α22 and α12 to −α12; invariance requires α11 = α22 and α12 = 0, so α is the same in every in-plane direction. Thermal averages of fluctuations keep the symmetry of the phase.

**Alternatives.** (i) Stress-induced anisotropy: the 3 MPa force times a temperature-dependent compliance, or nematic susceptibility; this can involve nematic fluctuations but only through the applied force. (ii) Dilatometer-cell or mounting contributions. (iii) Residual symmetry breaking above T0 (static strain). None is tested. Order of magnitude (calculation): the anisotropy is Δα ≈ (0.55-0.75)e-6 /K2 × 0.6 K ≈ 3.3-4.5e-7 /K, so σ dS/dT at 3 MPa would need dS/dT ≈ 1.1-1.5e-13 1/(Pa K), about 0.55-0.75 % of an assumed S = 2e-11 1/Pa per kelvin. That is large compared with the ultrasound changes of order 1e-4 in ref. 26 [C-001], so instrumental causes need to be examined.

**Standard practice.** Force dependence or a measurement with no load along the axis (P-12).

**Strongest reading.** The measured α/T above T0 differs between the two direction families; its origin is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a; C-001
- **Would settle it:** Measure α(T) above T0 at two forces and after remounting.
- **Summary:** In a stress-free tetragonal crystal the in-plane expansion is isotropic even with nematic fluctuations; force-induced and instrumental causes are not tested.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
