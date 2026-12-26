# Phase 3: Group A: Method and calibration

### A-01: Vortex as a particle in a 2D potential

**Check.** Recomputed tilt cost: 4.7e-20 J at 18 nm and 3.2e-19 J at 50 nm (paper 5e-20 and 4e-19 J), both at least 10 times E_b. The printed ΔE has the sign reversed, d − √(d²+l²) (cosmetic).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Supp. Note 1
- **Summary:** Tilting the 55 nm vortex line costs well above the barrier and work scales; recomputed to the stated order.

### A-02: Displacement sensitivity

**Check.** 250 nT / 0.8 µT/nm = 0.31 nm. The gradient agrees with the ±0.8 µT/nm range of the Fig. 1d,e colour scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4; Fig. 1d,e
- **Summary:** 250 nT divided by 0.8 µT/nm is 0.31 nm, as stated.

### A-03: Image fit and phase convention

**Claim (verbatim).** "For small displacements of the vortex, the AC and DC field images are related by" (Results p. 3; Fig. 1 caption)

**Internal evidence.** Fig. 1f–i show that fitted gradient combinations reproduce both measured images. A field moved rigidly by δx changes by −δx ∂B/∂x, so the printed relation has no minus sign where one is expected. With l(t) = l_ip cos Ωt + l_oop sin Ωt under F cos Ωt, a dissipative (lagging) response needs the two force-projected components to have the same sign. The caption gives x_ip = −7.4, y_ip = −15.4 nm and x_oop = +3.2, y_oop = +6.5 nm: opposite signs, which in the printed convention is a phase lead and negative work.

**Literature.** The cited SOT work writes the same relation with minus signs, B_ac = −x_ac ∂B_dc/∂x − y_ac ∂B_dc/∂y [C-001].

**Alternatives.** A lock-in that reports the quadrature as −sin explains the sign with no physical consequence; this is the likely reading, since the measured work is used as positive throughout. The paper does not state the lock-in convention.

**Standard practice.** A phase convention is normally stated with the sign of each demodulated component (P-24). Supp. Fig. 1 shows the phase is set to about 0.003 rad on a vortex-free line scan at 7 kHz, which is good practice.

**Strongest reading.** The displacement magnitudes and the angle follow from the fits; the sign of the work rests on an unstated convention.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1 caption; p. 4; C-001
- **Would settle it:** State the lock-in quadrature sign and the sign in the image relation.
- **Summary:** The linear image fit is sound, but the printed sign convention, applied to the Fig. 1 values, gives an out-of-phase motion that leads the force.

### A-04: Work per cycle without thermometry

**Claim (verbatim).** "the average work per cycle can be directly assessed without relying on temperature measurements" (Introduction p. 2; Results p. 4)

**Internal evidence.** The Fourier step is correct: ∮F dl keeps only the first sine harmonic, W = πF l_oop cos θ. Supp. Fig. 1 shows the phase reference; Supp. Fig. 4 is a control in which a fully tilted well gives work at least 100 times smaller than the balanced one (about 1e-23 J scatter against 1e-20 J).

**Literature.** The thermometry figure quoted for comparison, 40 fW, matches the preprint of the cited work [C-007]: 4e-19 J at 150 kHz is 6e-14 W, about 1.5 times that.

**Alternatives.** Spurious out-of-phase signal from wiring phase or screening currents: addressed by Supp. Fig. 1 and the tilted control. Back-action of the tip: estimated at about 7 fN (Supp. Fig. 9).

**Standard practice.** No uncertainty is given on any W, on F (a thin-strip formula with Λ = 1.7 µm and width 10 µm) or on θ, and θ is shown for one vortex only (P-3, P-5). These limit the precision of W, not the method.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4; Supp. Figs. 1, 4; C-007
- **Summary:** For a sinusoidal force only the first out-of-phase harmonic does net work, so the lock-in images give W; uncertainty and force calibration are separate caveats.

### A-05: Tip force

**Check.** Supp. Fig. 9 reads 8.9 and 7.3 fN at 300 nm for the two wells. The paper says this is comparable to the smallest drive (4 fN) and only partly compensated, which bears on the weak-drive fits.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. 9
- **Summary:** Tip-bias reversal gives about 7 to 9 fN at 300 nm, matching the stated order; it is comparable to the smallest drive.

### A-06: Robustness to DC tilt

**Check.** Supp. Fig. 8 shows the three tilts converging to about 4 zJ and 23 nm at strong drive.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Supp. Fig. 8
- **Summary:** Tilts of 0, 8 and 15 fN move the onset but leave the strong-drive work and displacement unchanged.

### A-07: Single-well dissipation is undetectable

**Check.** π d η Ω l² with 55 nm, 9e-8 kg/(m s), 2π·150 kHz, 5 nm gives 3.7e-25 J (paper ∼1e-25 J). The field used in η is H_c2, although the note calls it H_c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Supp. Note 4
- **Summary:** Recomputed 4e-25 J per cycle from the stated values, below the smallest detected work.

### A-08: Double well identified by telegraph noise

**Check.** Supp. Fig. 2 shows two levels near the vortex and a flat background away from it; Supp. Fig. 6 shows the matching Lorentzian excess.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Supp. Figs. 2, 6
- **Summary:** Two-level switching near the vortex and none 1 µm away identifies a two-state system.

## Group A summary

- Verdicts: 7 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
