# Group D: The ~1.4 THz coherent oscillation

### D-01: Fit parameters of the oscillation

**Check.** Fig. 3a shows a residual with about two visible cycles (first positive maximum ≈ +0.04 at ~0.1 ps, first minimum ≈ -0.03 at ~0.45 ps) that a damped cosine follows. The values T = 715.9 ± 13.2 fs, τ = 411.8 ± 29.3 fs and φ = 26.6 ± 4.6° are least-squares standard errors (Methods p. 28) conditional on one background form A_bg[1 - exp(-t/τ_bg)] + const. and a 30-fs Gaussian IRF; background parameters and the fit window are not given, and with τ ≈ 0.57 T only ~1.7 periods fall inside the decay time, so the systematic error from the background model can exceed the statistical one (P-10, P-26). SI Fig. 7a shows the dip and partial recovery at three fluences (0.93, 1.86, 3.7 mJ cm^-2) with the same timing after scaling, a partial reproduction. The existence of an oscillation near 1.4 THz is supported; the quoted error bars are likely understated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A damped oscillation near 1.4 THz is visible and reproduced across fluences; the error bars are statistical only.

### D-02: The Fourier transform is dominated by a single, well-defined frequency

**Claim (verbatim).** "its spectral weight is dominated by a single, well-defined frequency of ~1.4 THz." (p. 15)

**Internal evidence.** Fig. 3b: the FFT amplitude peaks at ≈ 0.35 near 1.5 ± 0.2 THz; there are features at ≈ 1.0 THz (≈ 0.22) and ≈ 2.0 THz (≈ 0.2) and a floor of ≈ 0.1-0.15 up to 3 THz. A 3-4-ps window gives a frequency resolution of ~0.3 THz, so the peak width of ~1 THz and the side features are comparable to the main peak. The peak sits at ≈ 1.5 THz, within resolution of the fit's 1.40 THz. No window function or zero padding is stated.

**Strongest reading.** The spectrum has its maximum near 1.4-1.5 THz, with secondary features at 60% of its height; the time-domain fit, not the FFT, carries the frequency.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** the FFT of the fit residuals and of a baseline interval (noise floor), with the window function stated.
- **Summary:** A broad maximum near 1.4-1.5 THz, with side features, is not "a single, well-defined frequency".

### D-03: Acoustic deformations cannot account for 1.4 THz

**Check.** Recomputed: with 5.88 nm ps^-1 and a 100-nm film the longitudinal standing-wave frequencies are v/2d ≈ 0.03 THz (or v/4d ≈ 0.015 THz for a clamped film); shear velocities are lower. Both lie in the GHz range, about 50 times below 1.4 THz. The claim as written holds (the velocity value comes from an unread source, B-04, but a 50-fold margin makes that immaterial).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Film-thickness acoustic modes lie at ~0.03 THz, far below 1.4 THz.

### D-04: The oscillation is an in-plane shear phonon of the Fe sheets

**Claim (verbatim).** "This frequency correspondence suggests an optical-phonon-like shear motion within the W layer, involving coherent, time-dependent, anti-phase displacements of the Fe2+-rich and Fe3+-rich sheets away from their static, charge-ordered registration, δ." (p. 17; Abstract "a phonon mode")

**Internal evidence.** The assignment rests on a frequency similarity with interlayer shear modes of graphite (1.29 THz) and MoS2 (0.96 THz), on a THz mode of LuFe2O4 (0.85-1.15 THz, ref. [46]), and on the (0 0 9) null (D-05). No Raman, infrared, neutron or computed phonon spectrum of YbFe2O4 or LuFe2O4 near 46.6 cm^-1 is shown, no polarization or temperature dependence of the oscillation, and no calculated structure factor of (1/3 1/3 14.5) for the proposed displacement pattern (P-24, P-26). The paper later writes of "a coherent shear oscillation, uIS(t)" as established (p. 20, Fig. 3c, 4b). Graphite and MoS2 are van der Waals crystals; the W-layer sheets of an ionic oxide are bound by Coulomb and bonding forces, so equal frequency is a weak criterion (it is, in practice, an order-of-magnitude match: 0.96, 1.29 and 1.4 THz).

**Literature.** Ref. [46] reports a THz resonance of LuFe2O4 at 0.85 THz at 300 K (rising to 1.15 THz at 40 K) assigned to a charge-density-wave collective excitation [C-006]: a different assignment, 40% below the observed frequency at room temperature. Refs. [44], [45] confirm shear modes in layered crystals; ref. [44]'s abstract gives ~43 cm^-1 for bulk graphite (1.29 THz), as the paper says [C-009, C-010]. Ref. [47] says DECP excites only totally symmetric (A1) modes in the systems it treats [C-007]; the symmetry of the proposed mode is not discussed.

**Alternatives.** Other optical modes with in-plane or out-of-plane Yb-O or Fe-O character; a zone-folded mode (the superlattice reflection is itself at a zone-boundary wave vector, so an optical mode with the charge-order wave vector qualifies); an electronic collective mode (ref. [46]); a magnetic excitation. Only c-axis breathing of the Fe sheets is considered and rejected (and that rejection is itself unsupported, D-05).

**Standard practice.** Assign a coherent-phonon frequency with independent spectroscopy or a lattice-dynamics calculation, and show a mode-specific dependence such as polarization, temperature through the charge-order transition, or fluence (P-26).

**Strongest reading.** A coherent oscillation at ≈ 1.4 THz modulates the superlattice intensity and is not a film-thickness acoustic mode. It is an optical-frequency mode of the charge-ordered lattice (or a collective excitation); an in-plane shear of the two Fe sheets is a hypothesis consistent with the data, not an assignment that was tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 16-18, Fig. 3; C-006; C-009; C-010
- **Would settle it:** Raman or THz spectra of YbFe2O4 films with a lattice-dynamics calculation of the 46-cm^-1 region, and the oscillation amplitude versus temperature through the charge-order transition (~400 K).
- **Summary:** A ~1.4-THz mode is shown; its identity as an Fe-sheet shear phonon rests on analogy to van der Waals crystals.

### D-05: (0 0 9) excludes breathing and identifies in-plane shear

**Claim (verbatim).** "No resolvable oscillation or change in peak intensity or width was observed in this reflection over the same time window ... This excludes breathing-type motion of comparable amplitude and identifies in-plane shear as the oscillating coordinate." (p. 17)

**Internal evidence.** Breathing of the Fe sheets along c changes the (0 0 9) structure factor (intensity, possibly width); the fitted position follows the lattice constant. The only finely sampled (0 0 9) trace over 0-3 ps is Δq (Fig. 2a, ≈ 0.1 ps steps). The intensity and width traces (SI Fig. 4b,d) have ~1-2 ps steps from -5 to 50 ps, longer than the 0.72-ps period, so they cannot show it. Their stated per-point uncertainty is ≈ ±2.5% (SI p. 9: "~2-3%"), comparable to the 3-4% superlattice oscillation. No calculation of the relative structure-factor sensitivities of (0 0 9) and (1/3 1/3 14.5) to c-axis displacements is given, so "comparable amplitude" is not quantified. The plotted points scatter by ≈ ±0.003 within a band of ±0.025 (SI Fig. 4b,d), about ten times below the stated uncertainty (P-22). Excluding one coordinate does not "identify" in-plane shear. The authors can reply that the (0 0 9) profiles behind Fig. 2a were recorded at every delay, so intensity and width at 0.1-ps sampling may exist from the same scans, and SI Note 3 states that all three channels show no oscillation; but only the coarser SI Fig. 4 traces are shown, and the review judges what is shown.

**Alternatives.** Breathing below the (0 0 9) resolution; any displacement that leaves (0 0 L) unchanged (in-plane motion of any sublattice); an electronic mode.

**Standard practice.** Show the channel sensitive to the excluded coordinate at sampling finer than the period, with an amplitude bound (P-24, P-22).

**Strongest reading.** No oscillation appears in the (0 0 9) position at 0.1-ps sampling; intensity and width were not sampled finely enough to test for one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, SI Fig. 4b,d, SI Note 3 (p. 9), p. 17
- **Would settle it:** (0 0 9) intensity and width at ≤ 50-fs steps over 0-3 ps with error bars, with calculated structure-factor sensitivities to breathing and shear.
- **Summary:** The channel that would reveal breathing (intensity) is shown only at 1-2 ps sampling; the exclusion is not established.

### D-06: The oscillation reflects uIS alone, without an oscillation of η

**Claim (verbatim).** "The oscillation observed in the (1/3 1/3 14.5) reflection therefore reflects uIS(t) alone, without any accompanying oscillation of η." (p. 18)

**Internal evidence.** The argument says η "collapses within the instrument response and, apart from a partial recovery within ~1 ps, remains essentially constant thereafter, as indicated by the SHG signal" (p. 18). The SHG is used as a proxy for η (C-03). The SHG sampling is ~0.1 ps with scatter ≈ ±0.02 (Fig. 2c, read off the plot), while the superlattice oscillation is ≈ ±0.035 (≈ ±1.7% in η if ΔI ∝ η²), so an η oscillation of that size would be only marginally above the SHG noise. No bound is given, and the Landau-type expansion (p. 18) has no parameter values.

**Literature.** Ref. [48] separates charge-order and structural contributions using resonant diffraction (spectra at and below the Mn K edge) [C-004]. The present data are non-resonant (10 and 15 keV) and cannot make that separation. The precedent does not transfer.

**Alternatives.** An η oscillation at the same frequency (a collective amplitude mode, as ref. [46] suggests); a mixed response. Nothing in the data excludes either.

**Standard practice.** Resonant diffraction at the Fe K edge, or an SHG amplitude bound with error bars, to separate charge from displacement (P-24).

**Strongest reading.** The oscillation appears in the superlattice intensity and is not visibly present in the SHG signal at about ±0.02 noise. That fits an oscillation of uIS and not of η, but does not exclude a component of η.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03, D-04
- **Basis:** paper: Fig. 2c, Fig. 3a, p. 18; C-004
- **Would settle it:** resonant (Fe K-edge) diffraction of the (1/3 1/3 L+1/2) reflection, or an SHG measurement with an oscillation-amplitude bound.
- **Summary:** The SHG null is too noisy, and the proxy is assumed; η and displacement are not separated.

### D-07: The fitted phase is close to cosine

**Check.** The fitted φ = 26.6 ± 4.6° corresponds to a time offset of 26.6/360 × 716 fs ≈ 53 fs from a pure cosine, about 1.8 times the 30-fs IRF and larger than the 7-fs timing accuracy, and the sign convention and t=0 definition are not given. It lies far from 90°, as ref. [47]'s theory requires for a step-like drive (a finite electronic rise time of ~50 fs would itself give a lag of arctan(ωτ_r) ≈ 25°) [C-007]. The phase is a statistical fit result, conditional on the background form and t=0 (D-01). This distinguishes step-like from impulsive driving; it does not say what produces the step (D-08).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** φ ≈ 27° is far from the impulsive 90°, so the drive is step-like; the support is for a displacive character only.

### D-08: The phonon follows, not drives, charge-order melting

**Claim (verbatim).** "A coherent oscillation at ~1.4 THz in the charge-order reflection is consistent with a phonon mode that follows, not drives, charge-order melting." (Abstract; pp. 17-20)

**Internal evidence.** The causal ordering rests on (i) the DECP phase (D-07), (ii) the Landau-type coupling F = ½aη² + ½K uIS² + g(η0 - η) uIS with uexc = -g(η0 - η)/K, whose parameters a, K, g are not given, and (iii) the SHG and superlattice drops occurring within the IRF (C-01, C-02). A step-like force on uIS arises equally if the electronic excitation itself, not the loss of η, changes the potential (a direct electron-lattice force), and in both cases the drop and the force start at the same time within resolution. Since the first quarter-period of the mode is ~180 fs, the prompt drops (≲ 100-300 fs) precede any large uIS displacement, which supports the statement that the phonon displacement does not produce the prompt suppression. It does not show that the mode is driven by η and not by the excitation directly. The coupling sign and size are untested; the identity of the mode is itself a hypothesis (D-04), and the separation of η from uIS is unsupported (D-06).

**Literature.** Ref. [47] gives the DECP form [C-007]; ref. [48] a precedent on a different system with resonant diffraction [C-004].

**Alternatives.** Direct electronic force on the lattice; impulsive Raman-type excitation plus a delayed electronic response (disfavoured by the phase); coupling in the opposite direction in part.

**Standard practice.** Show the mode's amplitude scaling with the η change (fluence dependence of the oscillation amplitude against the prompt step, SI Fig. 7 gives only a visual collapse) and compare with the model (P-26, P-27).

**Strongest reading.** The prompt drops of the superlattice and SHG precede the first quarter-cycle of the 1.4-THz mode, so the mode's displacement cannot be the origin of the prompt suppression. The data are consistent with the mode being displacively excited by a step-like force, but do not tell whether that force comes from the loss of η or directly from the electronic excitation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04, D-06
- **Basis:** paper: pp. 17-20, Fig. 3, SI Fig. 7; C-007; C-004
- **Would settle it:** the oscillation amplitude against the prompt η-reduction over a fluence series, with fitted a, K, g, and resonant diffraction separating η from uIS.
- **Summary:** The prompt drops precede the mode; that the drops, not the excitation, drive it is not tested.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate (D-01 S, D-02 P, D-03 S, D-04 P, D-05 U, D-06 U, D-07 S, D-08 P)
- Claims that other groups depend on: D-04, D-06, D-08 (C-04, F-05)
- Registry changes made in this phase: none
