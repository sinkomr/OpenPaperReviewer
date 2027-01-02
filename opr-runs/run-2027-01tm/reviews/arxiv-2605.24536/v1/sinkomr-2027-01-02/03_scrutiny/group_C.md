# Phase 3: Group C, Transverse-field µSR and superconducting parameters

### C-01: Vortex state

**Check.** At 5 mT the maximum-entropy spectrum broadens from a narrow line at 2 K to a broad, skewed distribution at 0.07 K (Fig. 8). Reference [30] independently finds type-II behaviour from heat capacity [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Field distribution broadens asymmetrically below T_c; consistent with single-crystal thermodynamics.

### C-02: Validity of the Brandt analysis

**Claim (verbatim).** "Together with a large Ginzburg–Landau parameter κGL = 7.8, this justifies the use of the Brandt equation to analyze the H dependence of σsc" (Sec. III C, p. 5; Eq. 4; Fig. 3(b))

**Internal evidence.** (i) Evaluating Eq. 4 with H_c2 = 70 mT and λ = 321 nm gives 0.64, 0.52, 0.38, 0.28 µs⁻¹ at 5, 10, 20, 30 mT; the drawn 0.07 K curve reads 0.555, 0.42, 0.255, 0.14. A two-parameter least-squares fit of Eq. 4 to the drawn curves gives (λ, H_c2) = (321 nm, 42 mT) at 0.07 K, (347, 40) at 0.4 K and (423, 42) at 0.6 K; at 0.8 K H_c2 is poorly constrained. A fit to the plotted points instead of the curves gives the same H_c2 ≈ 42 mT. The λ ratios reproduce Fig. 3(c), so these curves appear to be the ones behind the penetration depth. With H_c2 fixed at 70 mT the 0.07 K fit would give λ ≈ 360 nm and misses the shape. (ii) The text states the condition H/H_c2 ≤ 0.25, which 20 and 30 mT (0.29, 0.43 at 70 mT) break. (iii) σ_sc vanishes near 0.95 K at every field (Fig. 9b). **Literature.** [C-001] gives H_c2(0) = 70 mT with slope −0.12 T/K near T_c, so bulk H_c2 is roughly 14 mT at 0.8 K, yet σ_sc at 20 and 30 mT is nonzero there. Brandt's paper states the interpolation holds for b from about 0.25/κ^1.3 up to 1 [C-009], so the stated upper limit of 0.25 is itself a misstatement. **Alternatives.** Filamentary or inhomogeneous superconductivity with higher H_c2 (noted in [30] for resistivity), or a field-independent background in σ_sc from an inaccurate σ_nm; neither is examined. **Strongest reading.** The low-field data show a vortex-lattice broadening; the λ values depend on an H_c2 that is not the one stated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), Fig. 9(b), Eq. 4; C-001; C-009
- **Would settle it:** State H_c2(T) used at each temperature, refit with it free and fixed, and measure H_c2 of this powder.
- **Summary:** The drawn curves need H_c2 near 42 mT, not 70 mT, and 20–30 mT data persist above the bulk H_c2(T) of [30].

### C-03: Isotropic model preferred

**Claim (verbatim).** "Among these, the single isotropic s-wave model provides the best description of the data (see SM for details)" (Sec. III C, p. 6; Table I)

**Internal evidence.** Table I gives χ² = 1.30 against 3.95 and 4.06. The 'anisotropic s-wave' form g(φ) = |1 + cos 4φ|/2 goes to zero at φ = 45°, so it is a nodal gap; no nodeless anisotropic gap was tried. The 'SM' cited for details was not supplied. **Reviewer's calculation.** Using Eq. 5 and points read from Fig. 3(c) (±0.02, error bar 0.043), a gap ∝ (1 + a cos 4φ)/(1 + a) with Δ_max free gives reduced χ² of 0.09, 0.10, 0.10, 0.14 and 0.43 for gap minimum/maximum of 1, 0.82, 0.67, 0.54 and 0.33. The data therefore do not separate an isotropic gap from one varying by a factor of about 1.8 [C-014 for the method]. The two-gap fit contains the one-gap model as a special case, so its larger χ² suggests constrained parameters or a non-global fit. **Strongest reading.** No nodes are needed, and the three tested forms rank as listed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 3(c), p. 5; C-014
- **Would settle it:** Fit a nodeless anisotropic gap with the anisotropy free and quote its allowed range; define χ².
- **Summary:** Best of three particular models; moderate anisotropy fits equally well.

### C-04: Fully gapped state

**Claim (verbatim).** "Transverse-field µSR indicates a fully gapped superconducting state below Tc ≈ 0.94 K" (Abstract; Fig. 3(c), Fig. 9)

σ_sc at 5 mT is flat from 0.07 to about 0.35 K before any model is applied (Fig. 9b), and the normalized superfluid density is constant within errors to about 0.25 K (Fig. 3c). That excludes extended or strong linear-node behaviour at the level of the 4 % errors [C-014]. Very small gaps on a minor part of the Fermi surface would not be seen. 'Fully gapped' holds; 'isotropic' is a separate, weaker matter (C-03). The H_c2 problem (C-02) changes values more than this flatness, which is visible in the 5 mT data.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), Fig. 9(b); C-014
- **Summary:** σ_sc is flat at low temperature, down to about 0.07 T_c.

### C-05: Gap value

**Claim (verbatim).** "we obtain a superconducting gap value ∆(0) = 0.127(2) meV, corresponding to a gap ratio 2∆(0)/kB Tc = 3.13(5)" (Sec. III C, p. 6; Table I)

0.127 meV / (0.08617 meV/K × 0.94 K) = 1.57, so 2Δ/k_BT_c = 3.13. The quoted ±0.002 meV is a fit error for one model. In the reviewer's fits (C-03) Δ_max ranges from about 0.13 to 0.17 meV over anisotropies the data cannot exclude, and Δ depends on the λ(T) values affected by C-02.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I
- **Would settle it:** Quote a range including model and H_c2 choices.
- **Summary:** Arithmetic is right; the uncertainty omits model and H_c2 dependence.

### C-06: Penetration depth

**Claim (verbatim).** "The same analysis yields an effective penetration depth λeﬀ (0) = 321(17) nm" (Sec. III C, p. 6)

The 321 nm reproduces the drawn 0.07 K curve only with H_c2 ≈ 42 mT; with the stated 70 mT the reviewer's fit gives about 360 nm (C-02). The quoted ±17 nm does not include this 12 % difference. A powder-average factor is not discussed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** Refit with a stated H_c2(T).
- **Summary:** Depends on an H_c2 that the curves and text disagree about.

### C-07: Polycrystal explanation

**Claim (verbatim).** "is likely attributable to the use of polycrystalline samples in µSR measurements, in contrast to single-crystal samples used for TDR studies" (Sec. III C, p. 6)

The µSR value (321 nm) is about 1.9 times the tunnel-diode value 170(70) nm and 2.5 times the 130 nm that [30] calculates from dirty-limit theory [C-001]. No anisotropy ratio or averaging estimate is given. The 170 nm figure has a large error bar, so the discrepancy with it is about two of its standard errors. Different disorder in powder and crystals is another ordinary explanation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-001
- **Would settle it:** Measure resistivity or TDR on the same powder, or give the anisotropy needed.
- **Summary:** No estimate shows that powder averaging gives a factor near 2.

### C-08: Uemura classification

**Check.** With λ = 321 nm and m* = 1.44 m_e the reviewer gets n_s = 3.95×10²⁶ m⁻³, T_F = 1580 K and T_c/T_F = 5.95×10⁻⁴. The value 1.44 equals 1 + λ_el-ph = 1.443 from [30] [C-001], so it assumes a band mass of m_e; this is not said. Even factor-two changes keep T_c/T_F far below 0.01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Numbers recompute; the class does not change within plausible λ and m*.

### C-09: Heat-capacity jump from [30]

**Claim (verbatim).** "a reduced specific-heat jump at Tc , with ∆Ce /γn Tc ≈ 1.03 [30]" (Sec. IV, p. 6)

Reference [30], read as arXiv:1304.7148v2, states for SrPd2As2 that entropy construction on the measured heat capacity gives ΔC_e/γ_nT_c = 0.77(5) and α = 1.30(4) [C-001]. The values 1.03(8) and α = 1.50 appear as the α-model prediction for the α that best fits the thermodynamic critical field; [30] also notes the broad transition. The paper presents 1.03 as the jump. The measured reduction from BCS (1.43) is much larger than stated, which sharpens the tension with a single isotropic gap (C-03) and with 2Δ/k_BT_c = 3.13 (2α = 2.6 at α = 1.30). The paper already reads the jump as reduced and at odds with an isotropic gap (Sec. IV, p. 6), so the corrected number leaves its argument standing; "slightly larger" (p. 6) also needs correcting.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Quote both values of [30] and discuss the measured one.
- **Summary:** [30] measured 0.77(5), α = 1.30; 1.03 is the model value for α = 1.50 that fits H_c(T).

### C-10: Prior work on SrPd2As2

**Claim (verbatim).** "Previous measurements on single crystal SrPd2 As2 indicate bulk superconductivity below Tc = 0.92(5) K with signatures suggestive of unconventional behavior [30]" (Sec. I, p. 1)

T_c and bulk superconductivity match [C-001]. The same abstract concludes that CaPd2As2 and SrPd2As2 are 'conventional type-II nodeless s-wave electron-phonon superconductors'; it reports anisotropy (for the Ca compound) and a low α for the Sr compound, but does not suggest unconventional pairing. The paper should state that the earlier conclusion differs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Reword to report [30]'s conclusion.
- **Summary:** [30] gives T_c = 0.92(5) K but concludes conventional nodeless electron-phonon s-wave.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
