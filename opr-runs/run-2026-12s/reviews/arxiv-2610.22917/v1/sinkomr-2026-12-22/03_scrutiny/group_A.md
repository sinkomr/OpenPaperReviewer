# Group A: Samples, structure and normal state

### A-01: Standard crystallography; space group agrees with cited and independen

**Check.** P63/mmc (No. 194) is centrosymmetric and nonsymmorphic; C-001 and C-002 give the same space group for In2Bi.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard crystallography; space group agrees with cited and independent work.

### A-02: Methods say single crystal; elsewhere polycrystalline

**Claim (verbatim).** "The In2Bi single crystal sample used in this study was prepared by the melt growth method" (Sec. II, p.2)

**Internal evidence.** The abstract, Sec. III A and Sec. IV call the sample polycrystalline; no single-crystal evidence (Laue, rocking curve) is shown, and Fig. 1 is a powder-type pattern with all reflections.

**Literature.** No outside source needed.

**Alternatives.** Possibly a wording slip in Sec. II; nothing in the paper says two samples were used.

**Standard practice.** P-7: one description of the sample is needed because disorder bears on the dirty-limit claim.

**Strongest reading.** The sample was melt-grown; its crystallinity is described inconsistently and is most plausibly polycrystalline.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II; paper: Abstract; paper: Sec. III A
- **Would settle it:** A statement of which sample(s) were single crystals.
- **Summary:** Methods say single crystal; elsewhere polycrystalline.

### A-03: Values read from Fig. 2a agree

**Claim (verbatim).** "with a sharp transition in resistivity (∆Tc = 0.1 K) and RRR = 57.32" (Abstract; Sec. III B; Fig. 2a)

**Internal evidence.** Inset of Fig. 2a shows a step from about 1.2 µΩ cm to zero within about 0.1 K at 5.86 K; 76/1.33 = 57 matches RRR.

**Literature.** Consistent with a clean metallic sample; C-001 reports a transition narrower than 0.1 K at 5.9 K.

**Alternatives.** A filamentary path could sharpen a resistive transition; magnetization and calorimetry show bulk transitions.

**Standard practice.** P-2: two-decimal RRR has no uncertainty; optional.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Values read from Fig. 2a agree.

### A-04: Main phase indexed; a weak unindexed reflection and no refinement

**Claim (verbatim).** "The diffraction pattern exhibits no impurity peaks, showing good agreement with previous reports" (Sec. III A, p.2)

**Internal evidence.** All labelled peaks sit at the positions expected for P63/mmc In2Bi. A weak unindexed reflection is visible near 31.6 ± 0.2 deg. No lattice parameters or refinement are given.

**Literature.** C-001 finds In5Bi3 and InBi appear on air-exposed surfaces, so phase purity is a live question.

**Alternatives.** The weak peak could be a minor phase or an instrumental line.

**Standard practice.** A refinement with residual and a detection limit would be normal.

**Strongest reading.** The main phase is In2Bi; minor phases at the per-cent level are not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1
- **Would settle it:** A Rietveld refinement with lattice parameters and identification of the 31.6 deg feature.
- **Summary:** Main phase indexed; a weak unindexed reflection and no refinement.

### A-05: T² describes the data; electron-electron origin not isolated

**Claim (verbatim).** "which follow the Fermi liquid behavior for a typical metal and can be fit using the formula" (Sec. III B, p.2; Fig. 2b inset)

**Internal evidence.** The inset shows a good T² description from 7 to 20 K (ρ0 = 1.0097, A = 8.03e-3). With ΘD near 95 K, electron-phonon scattering is not negligible over much of this range, and no T^5 or free-exponent comparison is made.

**Literature.** No source cited for In2Bi.

**Alternatives.** A sum of a small T² and a phonon term, or a free exponent, would also fit a narrow range.

**Standard practice.** P-4: free-exponent fit.

**Strongest reading.** ρ(7-20 K) is well described by ρ0 + AT²; that this is electron-electron scattering is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b inset
- **Would settle it:** A free-exponent fit and a fit range test.
- **Summary:** T² describes the data; electron-electron origin not isolated.

### A-06: Comparison values and source are missing

**Claim (verbatim).** "The close agreement with the values reported for singlecrystalline In2 Bi suggests that grain-boundary scattering makes a negligible contribution" (Sec. III B, p.3)

**Internal evidence.** Neither the single-crystal values nor their source is given, so the comparison cannot be checked.

**Literature.** C-001 (single crystals) reports no resistivity value in the text read.

**Alternatives.** Grain boundaries could contribute to the residual resistivity unnoticed.

**Standard practice.** A comparison states both numbers and the reference.

**Strongest reading.** Not established; the RRR of 57 does indicate modest residual scattering.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III B
- **Would settle it:** The single-crystal ρ values with their reference.
- **Summary:** Comparison values and source are missing.

### A-07: Parameters exceed measured residual resistivity and do not reproduce ρ

**Claim (verbatim).** "The BG fitting yields ΘD = 95.195(69) K, ρ0 = 2.211(32) µΩ cm, and R = 101.54(70) µΩ cm K−2" (Sec. III B, p.3)

**Internal evidence.** The fitted ρ0 = 2.211 µΩ cm exceeds the measured ρ(7 K) ≈ 1.3 µΩ cm. Eq. 2 with these R and ΘD gives 318 µΩ cm at 300 K against 76 measured, so Eq. 1 would need a negative T² coefficient near -2.7e-3 µΩ cm K⁻², which is not reported. The stated unit of R is also wrong for Eq. 2.

**Literature.** No outside source needed.

**Alternatives.** A different normalisation of R in the fitting software would change R but not ρ0 > ρ(7 K).

**Standard practice.** P-8: parameters should reproduce the curve.

**Strongest reading.** The data can be fitted by a curve through them; the listed parameters are not a physical description.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 1-2; paper: Fig. 2a
- **Would settle it:** The fit function, all parameters including a, and the residuals.
- **Summary:** Parameters exceed measured residual resistivity and do not reproduce ρ(300 K) without an unphysical term.

### A-08: Transitions seen in four probes

**Check.** Each value matches its figure; the 0.25 K spread is consistent with different onset criteria and thermometry. C-001 reports 5.9 K, C-002 5.6-5.9 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Transitions seen in four probes.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
