# Group D: Dispersion and group velocity

Sources used: C-001 [19], C-003 [38], C-008 [37] and C-009 [36] (abstracts), C-010 (uncited PRB 103). Refit and recalculation are my own, from values read off Fig. 2a (see 00_extraction.md, section 3). Items: P-3, P-4, P-10, P-14, P-16, P-26, P-28 to P-30, P-33.

### D-01: The frequency rises with k and follows a parabola

**Check.** Fig. 2a: from my readings, a fit f = f0 + a k² to the fourteen points (Stokes and anti-Stokes treated as independent, which overstates the significance because they share k and sample) gives f0 = 507.6 ± 2.0 GHz and a = 0.0508 ± 0.0072 GHz µm² with χ² = 4.8 for 12 degrees of freedom; a straight line gives χ² = 9.5 (12 dof); a constant gives 55 (13 dof). A rise of about 25 GHz between k = 5 and 23 rad/µm is therefore well established against the ±3 to ±5 GHz error bars; the parabolic form is preferred to a straight line only by Δχ² ≈ 4.7 and is a choice made from the theory (p. 3), not a test. The first three points (515, 511, 515 GHz for Stokes) are not monotonic. No fit uncertainty is stated and the error bars are not explained (P-3, P-28). A linear form would give a nearly constant group velocity of about 8.7 km/s, so the size of the velocity (D-05) does not depend on the parabola but the "slope of the group velocity" does.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a (values read with ±0.5 rad/µm and ±1 GHz)
- **Would settle it:** more k points, in particular below 5 rad/µm, and the fit with its uncertainty compared with alternatives.
- **Summary:** The frequency clearly rises with k; the parabolic form is assumed and a linear form fits nearly as well.

### D-02: Stokes and anti-Stokes dispersions are nearly the same

**Check.** Stokes minus anti-Stokes is +5, +2, +3, +3, +2, +6, +4 GHz at the seven k (my readings, ±1 GHz), mean +3.6 GHz, with error bars of ±3 to ±5 GHz. The two agree within the error bars, and the same sign at every k is a small systematic offset that could be a calibration or a small real nonreciprocity (Q-13). "Nearly the same" is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two branches agree within the error bars, with a 3.6 GHz mean offset.

### D-03: Dipolar interaction has a minuscule effect on the frequency

**Check.** The relation 2πf = η⁻¹ + O(H) + Dω k² is stated without derivation. Its exchange part is the result of [38] (nutation band shifted by 1/η with the precession group velocity, C-003). The dipolar part is asserted. Scale: the dipolar energy scale γµ0Ms/2π is about 27 GHz for µ0Ms ≈ 0.93 to 0.95 T ([19], C-001), the same size as the whole observed shift (about 28 GHz), and the nutation frequency responds to a field at 14 to 21 GHz/T (B-05); a dipolar term of a few tenths of a tesla at k d = 0.25 to 1.15 would then give a few GHz, which is not obviously minuscule compared with ±5 GHz error bars and 28 GHz total (my order-of-magnitude estimate). The nearest published calculation of the dipolar surface nutation waves (C-010, not cited) predicts a backward dispersion in the magnetostatic limit, so the sign and size of the dipolar term are open.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, no derivation; C-003; C-010
- **Would settle it:** the dipole-exchange calculation of the dispersion for the 50 nm film at the parameters of the sample.
- **Summary:** The exchange term is supported by [38]; "minuscule" for the dipolar term is asserted and could be of order 10% of the effect.

### D-04: Exchange stiffness of the samples

**Claim (verbatim).** "We determined the spin-wave stiffness Dω ≈ γ · (2 · 10−17 T m2) of our Permalloy samples from measurements of the precessional standing spin waves performed at the beginning of this study." (p. 3)

**Check.** The value has no uncertainty and its extraction is not shown. Fig. 1b shows peaks at 14.3, 19.0, 31.3 and about 50 GHz (±0.3, ±1 for the last). If the last three are the n = 1, 2, 3 standing waves of an unpinned 50 nm film, the spacings give Dω k1² /2π ≈ 4.0 GHz with k1 = π/50 nm, that is Dω ≈ γ · 3.6·10⁻¹⁷ T m², 1.8 times the stated value. The assignment, the boundary conditions and the field are not given, so the discrepancy may be in my reading; the stated value is not reproducible from the figure. The statement also speaks of "samples" (plural) while one standing-wave spectrum is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 1b; p. 3
- **Would settle it:** the mode assignment and fit for Fig. 1b with Dω and its uncertainty, for each sample.
- **Summary:** The stiffness is plausible for Py but not shown; the figure read at face value gives 1.8 times more.

### D-05: Group velocity about two orders of magnitude above the exchange expectation

**Claim (verbatim).** "Their group velocity exceeds exchange-based expectations by about two orders of magnitude" (Abstract; "about 100 times larger", p. 4; Fig. 2b)

**Internal evidence.** Recomputed: with γ = 1.76·10¹¹ rad s⁻¹ T⁻¹ and Dω = γ · 2·10⁻¹⁷ T m² = 3.5·10⁻⁶ m²/s, the exchange-only velocity at 24 rad/µm is 2Dω k = 0.17 km/s (Fig. 2b: about 0.15 to 0.2); my fit gives 14.7 km/s at 23 rad/µm (Fig. 2b: 15 km/s at 24), so the ratio is about 91 (78 to 103 from the ±1σ range of a). Equivalent statement: the frequency shift between k = 1 and 24 rad/µm is about 29 GHz against 0.3 GHz from exchange. With the stiffness of my reading of Fig. 1b (3.6·10⁻¹⁷) the ratio would be about 50 (D-04). The figure's numbers are consistent with the text.

What the figure does and does not show. The velocity is not measured: it is the derivative of a fitted parabola (D-01), shown without uncertainty (about ±14% on a from my refit); the data would also fit a constant velocity of about 8.7 km/s, still far above the exchange value. Single sample, one series; the control-sample "similarly large enhancement" is not shown (D-06). The effect is a 5% change of the frequency over the k range, small enough that an angle-dependent systematic could produce it, and the following are not tested: the laser power and its absorption change with incidence angle (power not stated; P-26), the frequency calibration at 0.5 THz near 0.7 of the free spectral range (P-5), the alignment of the field with the rotation axis, the k resolution (A-02) and the dipolar term (D-03). A check at a second laser wavelength (a different angle at the same k) would test the first group.

**Literature.** [38] (C-003): nutation waves have the exchange group velocity of the precession waves, so no enhancement is expected. [19] gives µ0Ms (C-001). No source reports an enhancement.

**Alternatives.** Dipolar contribution of the dispersion (D-03); k-dependent damping entering the inertial coefficient (E-03); hybridization with another mode; instrumental angle dependence.

**Standard practice.** For a tier-3 quantity that deviates from theory by two orders of magnitude, the expected checks are an uncertainty on the ratio, an independent determination of Dω, a second sample and a test of the instrumental alternatives (P-11, P-14, P-28).

**Strongest reading.** In the main film the frequency of the peak rises by about 25 GHz between 5 and 23 rad/µm, which is 50 to 100 times the rise expected from exchange stiffness alone; the corresponding group velocity, inferred from a fit, is about 10 to 15 km/s at the top of the range. The cause is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2b, Fig. 1b; C-003
- **Would settle it:** the fit with its uncertainty, Dω with its uncertainty from the standing waves, the control-sample dispersion, and a repeat at another laser wavelength and power.
- **Summary:** The recomputed ratio of about 90 matches the text; it rests on one sample, a fitted curve and an unshown Dω, and instrumental alternatives are untested.

### D-06: Control sample shows a similar enhancement

**Claim (verbatim).** "We observe a similarly large enhancement of the group velocity in the previously mentioned control sample as well." (p. 4)

**Check.** No control-sample dispersion appears in the paper (as for B-08). This is the only replication offered for D-05.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, no data
- **Would settle it:** the control-sample f(k) with error bars and its fit.
- **Summary:** The only replication is asserted; no data are shown.

### D-07: Velocities comparable to antiferromagnetic magnons

**Check.** [37] reports group velocities up to 22.5 km/s in hematite with propagation of about 10 µm at GHz frequencies; [36] a few 10 km/s up to k ≈ 24 rad/µm (abstracts, C-008, C-009). The inferred 15 km/s is of the same magnitude. The comparison leaves out propagation distance: the decay length estimated for the inertial mode is about 50 to 75 nm (C-01). [37] carries a correction notice whose content was not seen.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-008; C-009
- **Would settle it:** a statement of the propagation length next to the velocity.
- **Summary:** The velocity magnitudes are comparable; the comparison leaves out propagation distance.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (C-01), D-05 (E-01, E-03, E-04, F-04, F-05)
- Registry changes made in this phase: none
