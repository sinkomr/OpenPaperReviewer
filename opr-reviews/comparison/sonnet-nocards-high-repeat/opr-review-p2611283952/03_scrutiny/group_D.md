# Group D: XPCS measurements and their immediate interpretation

Passages re-read before judging: Sec. IV.C and V, Fig. 4(c-j), SM Sec. I, SM Figs. 6-11, the (3 2 -4) and (1 2 0) fit values, and the Phase 4 files for [48] (C-003) and [61] (C-004).

### D-01: XPCS reveals multiscale, T- and Q-dependent compressed-exponential dynamics and critical slowing down (headline)

**Claim (verbatim).** "X-ray photon correlation spectroscopy (XPCS) reveals multiscale, temperature- and wave-vector-dependent magnetic dynamics characterized by compressed-exponential relaxation and signatures of critical slowing down near the magnetic transition." (Abstract; Sec. IV.C)

**Internal evidence.** The sentence has three parts. (a) Compressed exponentials with gamma of about 1.7 to 2.1 at 200-220 K and 1.3 to 2.4 at 100 K are measured (D-04, D-08). (b) Wave-vector dependence at 100 K is seen: the fast-component amplitude read from Fig. 4(e-g) is about 0.19, 0.50 and 0.61 for Q1, Q2, Q3 (D-07). (c) Temperature dependence exists for the (3 2 -4) reflection from 170 to 220 K (D-03, D-05), but the (1 2 0) peak, with its two components, is measured at 100 K only (and at 200 and 205 K for ROI fits in SM Fig. 6, not as ISFs in the main text). "Signatures of critical slowing down" rests on four relaxation times (217.5, 361.3, 399.7, 658.5 s at 200, 210, 215, 220 K), no data between 220 K and the quoted transition near 225 K, and the speckle contrast falling to 0.003-0.005 at 215-220 K (SM Fig. 9) (D-05). **Literature.** [48] (C-003) found double compressed exponentials in an antiferromagnet with a static lattice-Bragg speckle control; the present data are of the same form. **Alternatives.** Dynamics driven by the beam or by temperature drift; ordinary non-critical activated slowing. **Standard practice.** P-12, P-13, P-24 to P-28: stationarity, beam-effect and baseline checks. **Strongest reading.** Resonant speckle from Sr2IrO4 decorrelates on 100-1000 s timescales with compressed-exponential form, with a Q-dependent mix of fast and slow components at 100 K, and with a relaxation time that grows from 200 to 220 K; whether this is critical slowing down is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none (judged on its own evidence; D-05 carries the critical-slowing part)
- **Basis:** paper: Fig. 4(e-j); SM Fig. 9; SM Fig. 11; C-003
- **Would settle it:** relaxation times at five or more temperatures between 215 and 230 K with a divergence fit, plus the (1 2 0) ISFs against temperature.

### D-02: g_inf set to unity when there is no plateau

**Claim (verbatim).** "For intensity autocorrelation functions g2(τ) that do not reach a well-defined long-time plateau within the experimental time frame, the asymptotic baseline g∞ is taken to be unity for simplicity" (Sec. IV.C, p. 6; SM Sec. I)

**Internal evidence.** SM Fig. 9 reports for (3 2 -4) fitted baselines of 1.0847 (200 K), 1.0728 (210 K), 1.0039 (215 K) and 1.0021 (220 K), with contrasts of 0.0089, 0.0118, 0.0026 and 0.0054. At 200 and 210 K the baseline excess over unity is 0.0847 and 0.0728, which is 9.5 and 6.2 times the contrast, so an assumed g_inf = 1 differs from the measured plateau by several times the whole decaying signal. The SM does not say which g_inf enters the ISF plotted in Fig. 4(h) and fitted in SM Fig. 11 at each temperature. For the (1 2 0) ROIs the slow component has not reached a plateau within 1800 s (the Q1 ISF is still near 0.5 at 1800 s), so g_inf = 1 is an assumption on which the slow-component amplitude and gamma depend. Fits that treat a baseline offset of ~0.08 and a contrast of ~0.01 as having the quoted precision need the baseline to be stable to better than 1e-3. The background subtraction and "shift by minimum" in SM Sec. I add another unquantified offset. **Standard practice.** P-9 to P-11, P-26: baseline measured, or fitted as a free parameter, with its effect on the fitted time and exponent reported. **Strongest reading.** The method is stated; its effect on tau and gamma is not tested and, for the (3 2 -4) data, the numbers in SM Fig. 9 suggest a baseline that is not unity.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM Fig. 9; SM Sec. I; Fig. 4(e-g)
- **Would settle it:** the same fits with g_inf free and with g_inf at its measured value, with tau and gamma compared.

### D-03: (3 2 -4) nearly static at 170-190 K

**Check.** Fig. 4(h) inset and SM Fig. 9(a-c) show ISFs that stay near unity over the 1800 s window at 170, 180 and 190 K, then a clear decay at 200 K. A static speckle at these temperatures also works as an in-situ stability control for the beam, optics and sample mount (P-24), a point in the paper's favour. The statement that relaxation times exceed the window follows from the plateau.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: gamma of about 1.7 to 2.1 for (3 2 -4)

**Check.** SM Fig. 11 gives alpha = 1.946, 1.967, 1.716 and 2.090 at 200, 210, 215 and 220 K, and Fig. 4(j) agrees; all four lie in the quoted range. The fit uncertainties are large for the 215 and 220 K curves, where the contrast is 0.003 to 0.005, so the spread of 1.7 to 2.1 is within what the fits allow rather than a measured trend; the claim as written is only a range, and it is correct.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-05: tau_F grows toward T3D, "consistent with critical slowing down"

**Claim (verbatim).** "Above 200 K, τF increases systematically toward T3D ≈ 225 K, indicating a progressive slowing of magnetic fluctuations consistent with critical slowing down near the three-dimensional magnetic ordering transition." (Sec. IV.C.2, p. 8)

**Internal evidence.** Four times: 217.5, 361.3, 399.7 and 658.5 s at 200, 210, 215 and 220 K. They increase monotonically (a factor 3.0 over 20 K). No measurement lies between 220 K and the quoted T3D (225 K, or 227 K for the same reflection in Table I; the Fig. 3 caption gives 210 K), no divergence form is fitted, and four points cannot separate a power law in (T3D - T) from activated growth or a smooth crossover. Below 200 K the speckle is static, so tau is not monotonic in T over the full range: it exceeds the window at 190 K, falls to 217.5 s at 200 K (more than an 8-fold drop) and then rises. That is the signature of dynamics switching on at about 200 K, whose time grows on warming; it is unlike a critical divergence at T3D, where tau should be largest at T3D and fall on both sides. The contrast and the baseline excess both fall at 215-220 K (SM Fig. 9), so the last two times come from the weakest signal. **Literature.** None of the cited XPCS papers ([48], C-003; [61], C-004) measures a divergence of this kind in Sr2IrO4. **Alternatives.** Slowing with decreasing amplitude as the order parameter, and the magnetic speckle itself, vanish near the transition; a dynamic window effect (short observation time at higher T). **Standard practice.** P-12, P-13, P-21, P-25. **Strongest reading.** The decay time of the (3 2 -4) speckle increases about threefold from 200 to 220 K.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(h-i); SM Fig. 9; SM Fig. 11; Table I
- **Would settle it:** tau between 220 and 235 K in 2 K steps with a stated T3D from the same crystal, and a fit of tau against reduced temperature.

### D-06: two characteristic timescales for (1 2 0) at 100 K

**Check.** The ISFs of Fig. 4(e-g) show a two-step decay in all three Q-regions, with fitted times of the order of 10 s for the fast and 1000 s for the slow component; the two-step shape is visible in the raw g2 of SM Fig. 7. The paper does not compare a one-channel with a two-channel fit with uncertainties (P-27), and the slow channel is not completed within the window (D-02), so its time and exponent are weakly constrained. The observation that the decay is not a single step is supported; the claim "more than one dynamical process" is a reading of that shape.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-07: fast component dominates more from Q1 to Q3

**Check.** Reading the fitted amplitudes from Fig. 4(e-g) at 100 K gives a fast amplitude of about 0.19 (Q1), 0.50 (Q2) and 0.61 (Q3), a monotonic increase; the slow amplitude falls from about 0.81 to 0.39. No table of fitted amplitudes with uncertainties is given. The ordering is clear in the plotted data.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-08: gamma between 1.3 and 2.4 at 100 K

**Check.** Fig. 4(j) shows the fitted exponents with error bars at 100 K across fast and slow components and three Q-regions between about 1.3 and 2.4; the range is as stated. The large error bars (especially for the slow component, which is incomplete in the window) mean that the individual values are poorly constrained, which the paper's range statement does not claim otherwise.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-09: thermal fluctuations in equilibrium drive the domain-wall dynamics

**Claim (verbatim).** "In thermodynamic equilibrium, thermal fluctuations drive the temporal evolution of these domain wall boundaries." (Sec. IV.C, p. 6)

**Internal evidence.** The only support is a 1 h wait at each temperature and the statement in SM Sec. I that "the overall scattering intensity remains stationary throughout the measurement". Stationary mean intensity does not show that the correlation function is stationary: no two-time correlation, no first-half against second-half g2, and no aging test is shown (P-25). The time ordering of temperatures, beam flux, attenuation and any dose test are not stated (P-28); the beam is focused to ~50 micrometres at the Ir L3 edge, where absorption is strong. A relaxation time of 1000 s or more at 100 K and 170-190 K is comparable with or longer than the 1 h wait, so equilibration at those temperatures is not demonstrated. A compressed exponent of about 2 is the textbook sign of stress-driven, ballistic or drifting dynamics rather than of equilibrium thermal fluctuation (C-004). **Literature.** [48] (C-003) includes a static lattice Bragg-speckle control (static over 5 hours), and reports that the antiferromagnetic domain dynamics are thermally activated above 100 K but not at lower temperatures (the authors discuss quantum tunnelling), so thermal driving cannot be assumed at 100 K. **Alternatives.** Relaxation after cooling, beam-induced motion, sample drift. **Strongest reading.** Decorrelation is observed; its cause is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM Sec. I; Sec. II; Fig. 4(h); C-003; C-004
- **Would settle it:** a two-time correlation map, a first-half against second-half comparison, a repeat at reduced flux, and a charge-Bragg speckle control in the same run.

### D-10: gamma > 1 signifies correlated collective dynamics (headline)

**Claim (verbatim).** "The observation of exponents γ > 1 indicates that the measured magnetic fluctuations cannot be described by independent, localized diffusive processes, but instead signify correlated collective dynamics [47, 49]." (Sec. IV.C.1, p. 8; Sec. I; Sec. V)

**Internal evidence.** That gamma exceeds 1 is established at 100 K and 200-220 K (D-04, D-08). The negative half, that independent localized diffusion (gamma = 1) does not describe the data, follows. The positive half, "collective dynamics", is broad: a compressed exponential is also produced by ballistic drift, by sample or beam motion, by relaxation of internal stress after a thermal quench, and by aging, none of which is tested (D-09). Dynamics with gamma near 2 are in the limit of ballistic or stress-driven motion, with no fit comparison against gamma fixed at 1.5 or free over an extended q range. **Literature.** [61] (C-004) predicts (q tau)^(3/2) at early times, (q tau)^(5/4) at intermediate times and a q^(3/2) tau scaling later, so a value of 1.5 is one regime of several; [48] (C-003) obtained 1.5 in the same technique with a static control; [47] and [49] were not opened. **Alternatives.** As above. **Standard practice.** P-6, P-8, P-12, P-13, P-25. **Strongest reading.** The decorrelation is non-diffusive and has a compressed form; it is consistent with stress-driven or collective relaxation but is not shown to be so.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(j); SM Fig. 11; C-003; C-004
- **Would settle it:** the Q-dependence of tau across a range of q (tau proportional to 1/q for ballistic dynamics), a stationarity test, and a repeat at lower flux.

### D-11: slow dynamics is stronger where 3D correlations dominate (headline)

**Claim (verbatim).** "The results indicate that slow domain-wall dynamics (∼ 103 s) has a higher contribution at the reciprocal space (Q-region) dominated by 3D magnetic correlations (green shaded profile)." (Sec. IV.C.1, p. 8; Sec. I)

**Internal evidence.** The first half is observed: the slow amplitude falls from about 0.81 at Q1 to 0.50 at Q2 and 0.39 at Q3 (D-07). The assignment of Q1 as the "3D-dominated" region depends on the two-component description of the (1 2 0) profile (B-02, Unsupported): the narrow component is the defect-sensitive one in [25] (C-001), the profile fits at 200-205 K in SM Fig. 6 have unconverged-looking parameters, and the broad component is not shown to be 2D. Three ROIs lie along one pixel axis of a single peak, so the Q-regions also differ in intensity and speckle contrast. All of it is one data set at one temperature. The authors call the assignment "highly suggestive rather than definitive". [50] (C-007) is a pump-probe study of recovery times after photoexcitation, not an equilibrium measurement. **Alternatives.** Q-dependence of the mix from different resolution or contrast in each ROI, or from a Q-dependent ballistic term (D-10). **Strongest reading.** At 100 K the slow component is larger at lower Q within the (1 2 0) profile; its relation to 3D versus 2D correlations is a hypothesis.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Fig. 4(c-g); SM Fig. 6; C-001; C-007
- **Would settle it:** the (1 2 0) profile decomposed with a model comparison (B-02), ISFs at more Q-positions and temperatures, and the temperature at which the Q-dependence vanishes.

### D-12: the fast channel is "likely" 2D XY-like critical

**Claim (verbatim).** "a faster channel (∼ 101 s) is likely associated with correlations exhibiting 2D XY -like critical behavior." (Sec. I, p. 2)

**Internal evidence.** The fast channel is shown at 100 K only, about 0.4 of TN, where a critical regime is not expected; no temperature dependence of its time or exponent is shown, and Fig. 4(i) gives nothing for it above 100 K. A critical fluctuation process would be identified by a temperature dependence of tau and amplitude near the transition; none exists here. The 2D XY assignment of the broad (1 2 0) component itself is not established (B-02). The Introduction states the association as a finding preview, and the text keeps "likely". **Alternatives.** The fast channel is any short-time process of a heterogeneous system (local pinning relaxation, a noise term), or beam-induced. **Strongest reading.** A fast decay of about 10 s with large amplitude at high Q exists at 100 K; its association with 2D XY critical behaviour is a conjecture.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e-g, i); Sec. I
- **Would settle it:** the temperature dependence of the fast channel up to and across TN.

### D-13: tau_F and gamma of (3 2 -4) comparable with 3D-like (1 2 0)

**Claim (verbatim).** "The characteristic relaxation times (τF) and compressed-exponential exponents (γ) extracted from the (3 2 4̄) reflection are comparable in magnitude to those associated with the predominantly 3D-like correlations of the (1 2 0) reflection" (Sec. IV.C.2, p. 8)

**Check.** The (1 2 0) values are at 100 K and the (3 2 -4) values at 200-220 K (Fig. 4i, 4j), so the comparison is between different reflections and temperatures. The magnitudes overlap loosely (217-659 s against about 10^3 s; gamma 1.7-2.1 against 1.3-2.4). The slow (1 2 0) time is window-limited (D-02) and the (1 2 0) result carries wide error bars. The comparison holds in order of magnitude only; it does not support a common origin by itself.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium

## Group D summary

- Verdicts: 5 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07 (D-11); D-11 (D-12, E-09); D-10 (E-04, E-07, E-09); D-05 (E-08, E-09)
- Registry changes made in this phase: none
