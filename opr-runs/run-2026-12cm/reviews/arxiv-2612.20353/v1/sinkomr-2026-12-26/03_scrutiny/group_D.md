# Phase 3: Group D, Theory and simulation

### D-01: rotation arises from circular-mode splitting

**Claim (verbatim).** "Finite-element dispersion analysis reveals that the effect originates from the splitting of left- and right-circularly polarized shear modes." (p. 3; Abstract; Conclusion)

**Internal evidence.** Simulation shows split transverse branches and rotation that reverses with handedness. But at 16 kHz it gives 6.3° against about 45–49° measured for the typical sample (Figs. 3e, 2e); for 10 mm at 12 kHz about 15° against 74° and 132° (Figs. 4h, 4g). Accounting for 132° over 10 mm needs Δk = 2α/L ≈ 460 rad/m; 15° corresponds to 52 rad/m. Fig. 4b (up to 72°) is closer but disagrees with Fig. 4h (see E-03). The paper states the shortfall and attributes it to geometry (D-05).

**Literature.** Splitting of circular modes is the established mechanism of acoustical activity [C-001].

**Alternatives.** (1) Linear birefringence from off-centre or elliptical yarn or a non-square cut: makes output depend on input angle and become elliptical; not tested. (2) Pillar flexural resonances amplifying a small splitting; no amplitude spectrum is shown. Neither alone reverses sign with handedness, but either can set the magnitude.

**Standard practice.** Rotate the sample about its axis relative to the drive (P-10), report ellipticity (P-12), and measure wavenumbers.

**Strongest reading.** A twisted inclusion splits the two circular transverse modes in the model, with the observed sign; this accounts for part of the measured rotation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e against Figs. 2e, 4g; p. 12
- **Would settle it:** Measure α for several input polarization angles on the same samples: activity gives a constant α, linear birefringence does not.
- **Summary:** The simulated splitting gives 5-9 times less rotation than measured, and alternatives are not excluded experimentally.

### D-02: polarization angle equation

**Claim (verbatim).** "Thus the polarization direction at height z follows: Ψy/Ψx=tan (Δk⋅z/2) with Δk=kL−kR (Equation 4)" (p. 11)

**Internal evidence.** With A_L = A_R = A: Ψx = A(e^{ik_L z} + e^{ik_R z}) and Ψy = iA(e^{ik_L z} − e^{ik_R z}), so Ψy/Ψx = i · i tan(Δk z/2) = −tan(Δk z/2). The text then states 'since Δk > 0, the rotation is counterclockwise', but Fig. 3b (left-handed, per Fig. 3a) has f_LH > f_RH at equal k, so at equal f k_L < k_R and Δk < 0. The Methods (p. 20) likewise convert Δf = f_LH − f_RH to Δk = 2πΔf/v_g without the minus sign. The two errors cancel, leaving counterclockwise. |α| = |Δk| z/2 is correct.

**Literature.** Not applicable.

**Alternatives.** A different time or handedness convention, which the paper does not state.

**Standard practice.** Equations should follow from one another (P-8).

**Strongest reading.** Rotation magnitude is |Δk| z/2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 1-4; Fig. 3b
- **Would settle it:** Correct the signs in Eq. 4, the text and the Methods.
- **Summary:** The equations give -tan(Δk z/2), and Fig. 3b implies Δk < 0; the two sign errors cancel.

### D-03: simulated 6.4° at 16 kHz

**Check.** Fig. 3e reads ±6.3 ± 0.2° at 16 kHz, mirror-symmetric as an ideal model should be. The geometry used for Fig. 3a–e is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Summary:** Fig. 3e shows about ±6.3° at 16 kHz.

### D-04: simulation captures all trends

**Claim (verbatim).** "More broadly, the simulations capture all qualitative features of the experiments, including the sign reversal with handedness and the increasing rotation with frequency, propagation length, and yarn diameter." (p. 12)

**Internal evidence.** Sign reversal (Fig. 3e) and increase with frequency, height and diameter (Figs. 4e, 4h) are reproduced. The measured pitch dependence peaks at 4.2 mm and falls at 6.4 mm; the simulation (Fig. 4b) rises through 5 mm, and no simulation at 6.4 mm is shown.

**Literature.** Not applicable.

**Alternatives.** The measured maximum may be within error (65 ± 16° against 55 ± 23°).

**Standard practice.** Compare at matched parameters (P-14).

**Strongest reading.** The four listed trends are reproduced qualitatively.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 4a, 4b, 4e, 4h
- **Would settle it:** Simulate the measured pitches, including 6.4 mm.
- **Summary:** The listed four trends are reproduced, but not the measured pitch maximum.

### D-05: discrepancy due to waveguide geometry

**Claim (verbatim).** "We attribute this discrepancy primarily to the finite-waveguide geometry of the samples." (p. 12)

**Internal evidence.** The only test is one trapezoidal section (Fig. S5), at p = 800 µm, d = 160 µm, which is not a measured sample. No measurement of actual cross-sections or eccentricity is given.

**Literature.** None.

**Alternatives.** Resonance in a finite pillar, linear birefringence, wrong material moduli or yarn anisotropy, or a drive or imaging artefact (C-06).

**Standard practice.** Simulate the measured geometry of particular samples (P-13).

**Strongest reading.** Simulated rotation is sensitive to cross-section shape.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S5
- **Would settle it:** Simulate micro-CT geometries of measured samples and compare α(f).
- **Summary:** The one geometry test does not reproduce the measured magnitude or shape.

### D-06: trapezoid brings simulation closer

**Claim (verbatim).** "The resulting symmetry breaking substantially enhances the polarization rotation at higher frequencies and produces a steeper frequency dependence, bringing the simulations closer to the experimental observations." (p. 12)

**Internal evidence.** In Fig. S5b the trapezoidal curve oscillates about the rectangular one below ~17.5 kHz, going negative several times, and exceeds it substantially only above ~18 kHz, reaching ≈ 30° at 20 kHz. The measurements lie at or below 16–18 kHz, rise smoothly and keep one sign. The text does mention the oscillations.

**Literature.** None.

**Alternatives.** A different asymmetry might behave otherwise.

**Standard practice.** Compare in the measured band (P-14).

**Strongest reading.** Asymmetry strongly changes the simulated rotation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5b
- **Would settle it:** A quantitative misfit between each model and data over 2–16 kHz.
- **Summary:** Enhancement appears only above about 18 kHz; below, the trapezoid oscillates and changes sign, unlike the data.

### D-07: sign reversal and degeneracy at pitch extremes

**Claim (verbatim).** "At very small pitch lengths (< 1 mm), a band crossing between the left- and right-handed transverse modes is expected, leading to a reversal in the sign of the rotation angle." (p. 15)

**Internal evidence.** Fig. 3g plots both branches from about 0.45 to 10 mm; no crossing is visible at the small-pitch end at this resolution. The companion statement about degeneracy above 10 mm lies outside the plot, and at fixed k = 0.8π/p both frequencies go to zero, so their absolute difference shrinking does not show vanishing rotation at fixed frequency.

**Literature.** None.

**Alternatives.** A crossing may exist below the plotted range or be too small to see.

**Standard practice.** Plot the signed splitting (P-13).

**Strongest reading.** The two branches are split over the plotted range.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g
- **Would settle it:** Plot Δk at fixed frequency versus pitch, from 0.3 to 20 mm.
- **Summary:** Fig. 3g shows no visible crossing in its plotted range.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
