# Group D: MHz and GHz noise from vortex motion

Re-read before judging: Sec. IV (pp. 2-3); Fig. 3 and caption (p. 10, viewed at 200 dpi); Methods VII, VIII, X; Table II; Ext. Data Figs. 9, 10, 11, 14 (viewed as images).

### D-01: Noise maps modulated by vortices

**Claim (verbatim).** "We measure these rates as a function of position at 60 K, and observe a spatial dependence in both noise channels ... The sixfold symmetry in the autocorrelation maps [Fig. 3b, inset] suggests that the vortices spatially modulate the amplitude of magnetic noise." (Sec. IV, p. 2)

**Internal evidence.** Fig. 3b shows pixelated Γ1 and Γ2 maps (pixel ≈ 0.25 µm, field of view ≈ 6 µm) whose autocorrelation insets show a weak pattern with red dots that the caption calls "guide to the eyes". At 15 G the expected lattice constant is a0 = 4.887/√15 = 1.26 µm (≈ 5 pixels), so about 20-25 vortices are in the field. No measure of the sixfold component, no comparison with a shuffled or off-flake map, and no registration of noise maxima to vortex positions from a static map of the same area are shown (P-5, P-41).

**Literature.** [C-005] reports that at zero field and low temperature "T1 does not change appreciably across the vortex" in a BSCCO thin film; the present map is at 60 K in field, a different regime, so there is no conflict.

**Alternatives.** Shot-noise texture in a ~25×25-pixel map can produce apparent peaks in an autocorrelation; the eye-guide dots could fit a random pattern. A pixel-noise floor estimate is not given.

**Standard practice.** A spatial-modulation claim would normally register the noise map to the vortex map of the same region, or quantify the sixfold Fourier component against a noise baseline.

**Strongest reading.** The noise rates vary across the flake at 60 K; a lattice-periodic modulation is suggested but not quantified. The paper's later vortex-vs-far comparison (Fig. 4b) is at 0.5 G and near Tc, not at 60 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b and caption
- **Would settle it:** Register the Γ1 and Γ2 maps to the static vortex map of the same area and report noise vs distance to the nearest vortex, with a shuffled-position control.

### D-02: Temperature dependence at 40 G

**Check.** Fig. 3c (viewed at 200 dpi): Γ2 rises from ~0 at 20 K to a maximum ≈1.3 MHz at ~48-50 K, falls to a plateau ≈0.6-0.8 MHz, then drops sharply at ~83 K (T*); Γ1 rises from 55 K to a maximum ≈0.85 kHz at ~88-89 K and falls by ~95 K. The data are background-subtracted (off-flake rate removed; caption), which addresses intrinsic NV T1 and T2 changes with temperature (P-47). As stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: Field dependence of Γ2 cutoff and Γ1 shoulder

**Check.** Fig. 3d: the Γ2 drop moves from ~88 K (13 G) to ~70 K (129 G); the Γ1 traces grow on their low-temperature side with field (0.5 G: almost no shoulder; 129 G: ≈1 kHz at 80 K). As stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-04: Arrhenius hopping model consistent with the temperature dependence

**Claim (verbatim).** "The interacting vortex hopping model produces a Lorentzian noise spectrum with corner frequency given by Γhop and is consistent with the observed temperature dependence of the noise [Fig. 3c, dashed curves]" (Sec. IV, p. 3)

**Internal evidence.** In Fig. 3c the dashed hopping component reproduces the Γ2 maximum near 50 K and the Γ1 shoulder at 70-85 K with one Γ0, U0, Tm0 and d. This is a genuine constraint: one Arrhenius rate must cross the echo band (~0.1 MHz) near 50 K and the NV line (~2.8 GHz) near 80 K. But the two bands are not fitted with the same model. Methods VII and Table II: the barrier distribution (σU = 0.38, Umin = 568 K) is used "for Γ2 only", so Γ1 uses a single barrier; and the two bands have separate free amplitude scales, log10 C1 = 8.91 and log10 C2 = 11.93. The paper gives no reason why the same vortices should have a barrier distribution in one band and not in the other.

**Literature.** Thermally activated hopping between pinning sites as a noise source in BSCCO is established at low frequency: [C-011] (abstract) reports flux noise in BSCCO that "increases with temperature" with pinning energies "near 0.2 eV" (≈2300 K). Extending it to MHz-GHz is the paper's contribution; the order of the barrier scale is compared under F-06.

**Alternatives.** The Γ1 shoulder could also come from vortex-lattice vibrations or diffusive vortex-liquid noise, which [C-006] analyses for NV T1 in field; [C-005] attributes the field-growing Γ1 peak in BSCCO to mobile vortices. The paper tests none of these against the shoulder directly.

**Standard practice.** One physical process should enter both probes with the same distribution of rates; the conversion from spectral density to Γ1 and to the echo decay is computable from NV physics (P-46) and need not be free. The model choices that differ between bands need justification (P-34).

**Strongest reading.** An Arrhenius hopping rate with Γ0 ≈ 10⁹-10¹⁰ s⁻¹ and a barrier of a few hundred kelvin places the Γ2 maximum and the Γ1 shoulder at the observed temperatures; that both bands are described by one and the same hopping process is not shown, because the bands have different barrier distributions and independent amplitudes.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; Methods VII; Table II; C-011; C-005; C-006
- **Would settle it:** Refit Γ1 and Γ2 with one barrier distribution and amplitudes fixed by the computed NV filter functions, and report how much the fit worsens.

### D-05: Sum rule explains the three-orders-of-magnitude band difference

**Claim (verbatim).** "The Lorentzian noise spectrum also obeys a sum rule, meaning that as the corner frequency increases, the peak intensity decreases, giving the change in noise amplitude between the MHz and GHz bands by about 3 orders of magnitude." (Sec. IV, p. 3)

**Internal evidence.** The ratio of the plotted rates is about 10³ (Γ2 ~1 MHz, Γ1 ~1 kHz; Fig. 3c). In the fit the ratio is carried by two independent free scales: log10 C2 − log10 C1 = 11.93 − 8.91 = 3.02 (Table II), i.e. a factor 10³·⁰² set by the fit, not predicted. Γ1 and Γ2 also map spectral density to rate through different filter functions, so their ratio is not a ratio of noise amplitudes.

**Alternatives.** The 10³ ratio could arise entirely from the different conversions of noise to Γ1 and to an echo decay rate.

**Standard practice.** A sum-rule argument needs the amplitudes computed, not fitted, in both bands (P-46).

**Strongest reading.** The sum rule is a property of the Lorentzian model; the paper does not show that it produces the observed 10³ ratio.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II (log10 C1, log10 C2); Methods VII
- **Would settle it:** Compute C1 and C2 from the NV filter functions and geometry and compare with the fitted values.

### D-06: Γ2 cutoff follows the reported melting line

**Claim (verbatim).** "Following [8], we fit the cutoff temperature to the reported solid-to-liquid transition as a function of applied field, and we find good agreement to the data [Fig. 3d, inset]." (Sec. IV, p. 3)

**Internal evidence.** Fig. 3d inset: five T* points (13-129 G) on the line T* = Tm0[1 − (B/B0)^1/α] with α = 1.55 fixed and two free parameters (Tm0 = 94.06 ± 0.18 K, B0 = 1.04 ± 0.02 kG). Recomputed: at 13 G, (13/1044)^(1/1.55) = 0.0589, so T* = 94.06 × 0.941 = 88.5 K; at 129 G, (129/1044)^0.645 = 0.260, T* = 69.6 K; both match Table I (88.5-69.5 K). The functional form fits.

**Literature.** The form and α are attributed to [8]; [8] could not be opened (C-001, unverified), so whether α = 1.55 is the exponent reported there is not checked.

**Alternatives.** Any smooth, monotonic decrease of T* with B would be fitted by two free parameters on five points; the fit quality alone does not distinguish melting from an irreversibility or decoupling line, which lie close to the melting line in BSCCO at low field (C-009 notes "melting and decoupling are almost simultaneous"). D-07 adds the independent evidence.

**Standard practice.** Fixing α from the literature is reasonable; the sensitivity of Tm0 and B0 to α is not shown (P-39).

**Strongest reading.** The Γ2 cutoff decreases with field in the way a BSCCO melting line of the stated form does; the fit itself is a weak test.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d inset; Table I; C-009

### D-07: Static vortex pattern disappears at T*

**Check.** Ext. Data Fig. 14 (viewed): at ~18 G the static lattice and its Bragg peaks vanish between 80.5 and 81.0 K, the vortex peak power falls by two orders of magnitude to the noise floor at ~81.5 K, and Γ2 drops at the same temperature within ~0.5 K, in two separate sweeps. [C-009] reports the same abrupt loss of vortex contrast at melting in BSCCO by scanning Hall microscopy. The sample is not identified: with the Figs. 3-4 sample's fit, T*(17.6 G) would be ≈87 K (Tm0 = 94.06 K, B0 = 1044 G), not ≈81.5 K, so this is probably another flake (P-49). The coincidence of the two signatures is shown; that it holds in the Figs. 3-4 sample is not.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-08: MHz noise associated with the vortex solid/glass

**Claim (verbatim).** "From these observations, we conclude that the MHz band noise is associated with the vortex solid/glass phase." (Sec. IV, p. 3)

**Internal evidence.** Γ2 is non-zero below T* and falls to the background above it at all five fields (Fig. 3d); in one sample at one field the static lattice vanishes at the same T* (D-07). The two signatures are independent measurements (P-11).

**Literature.** [C-009]: vortex contrast "is lost abruptly and discontinuously at the melting line"; [C-013] (YBCO, NMR): pinned vortices below Tp show "a Lorentzian spectral density of field fluctuations with a sharp onset", the analogue the paper cites.

**Alternatives.** The cutoff could mark depinning (irreversibility) or layer decoupling rather than first-order melting; in BSCCO at these fields these lines nearly coincide ([C-009]). The claim says "associated with the vortex solid/glass phase", which holds under any of these.

**Standard practice.** A thermodynamic signature (local magnetization step, as in [8]) would fix the transition as melting (P-30, P-31); not needed for the association claimed.

**Strongest reading.** As written: MHz-band noise is present only below a field-dependent T* at which the static vortex lattice disappears.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; Ext. Data Fig. 14; C-009; C-013

### D-09: Viscous jitter model for the Γ2 plateau

**Claim (verbatim).** "Therefore, we model this extra noise as damped vortex motion under the same vortex-vortex interaction potential used in the previous model [38]. ... The model predicts corner frequencies in the range of 10s of MHz, and falls significantly at the several GHz range, consistent with its weak presence in the Γ1 measurement." (Sec. IV, p. 3)

**Internal evidence.** Methods VIII: overdamped Langevin motion with stiffness k = φ K_cage τ/τ* and drag η = c η_BS; the cutoff above T* is put in by hand through C(T − T*) with width w; free parameters φ = 0.65, c = 41 ± 12, B0, w. The sharp drop is therefore an input, not a prediction. The model does produce a Γ2 plateau rising toward T* (Fig. 3c, blue) and a Γ1 tail "at most 9-65 Hz" (Methods X), consistent with the small jitter share of Γ1. Γ2 is "weighted equally" in the fit (Methods X), so its fit quality is not judged against error bars.

**Literature.** The drag is 41 times the Bardeen-Stephen value [38]; the paper suggests pinning adds drag (Methods X) but gives no estimate. [C-006] treats pinned-vortex oscillation and vortex-lattice phonons as alternative MHz-range sources for NV noise in field; [C-005] attributes BSCCO Γ2 noise below T* to "complex vortex-solid fluctuations".

**Alternatives.** The low-barrier tail of the hopping distribution, lattice phonons [C-006], or collective creep could equally give noise that rises toward T* and vanishes in the liquid; none is fitted for comparison.

**Standard practice.** Comparing the jitter model with at least one alternative for the plateau (P-38), and justifying a drag of 41 η_BS independently (P-13), would be expected.

**Strongest reading.** A phenomenological overdamped-oscillator term with four free parameters and an imposed cutoff at T* describes the Γ2 plateau and contributes little to Γ1; its identification as viscous jitter with this stiffness and drag is not tested against alternatives.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods VIII, X; Table II; Fig. 3c; C-005; C-006
- **Would settle it:** Fit the plateau with an alternative (e.g., the low-barrier hopping tail or lattice-phonon noise) and compare; or vary the echo spacing to measure the plateau's frequency dependence against the predicted Lorentzian corner.

### D-10: Excellent fit away from Tc

**Check.** Fig. 3d shows the joint-fit curves following the data at all fields, with visible misfits (e.g., Γ1 at 129 G between 75 and 85 K lies above the curve; Γ2 at 129 G near 50-60 K above the curve). No residual plot is given and Γ2 is unweighted (P-36, P-37). "Excellent" is a judgement; the fits are good to the eye for a model of this size. Accepted as written with that caveat; the goodness-of-fit statistic is taken up in F-01.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group D summary

- Verdicts: 6 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-09 (subtracted to form Γ1′ in E-03, E-04); D-06, D-08 (F-05, F-07)
- Registry changes made in this phase: none
