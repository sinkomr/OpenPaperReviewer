# Phase 3: Group C, Decay length, lifetime and group velocity

### C-01: Wake decay length

**Claim (verbatim).** "The wake decays spatially with a 1/e amplitude decay length of Ldecay ≈ 7.9 µm at an applied external field of 9.5 mT" (Sec. III A; Sec. IV; Table S2)

**Internal evidence.** The fit (Eq. S2) covers about 5 µm of a 9.6 µm periodic pattern. The quoted 7.917 ± 0.078 µm is the statistical fit error only; no variation with fit window or time is given. The supplement finds L/tau 15-18 times the dispersion group velocity and expects (v - vg) tau of about 5 µm.

**Literature.** Heinz et al. extract decay lengths from an exponential along a waveguide beyond a single CW antenna [C-010], not from inside a periodic drive window.

**Alternatives.** Neighbouring harmonics shaping the envelope; switch-on transient. Periodicity of the drive alone would not change the constant of an exponential. The fitted value doubles from 5 to 9.5 mT (Table S2) while the lifetime does not change.

**Standard practice.** Fit a free-running tail outside the source, or show window and time independence (P-12). (checklist P-12, P-17, P-18, P-26)

**Strongest reading.** Within one period at t = 2.2 ns the envelope falls behind the pulse with an apparent 1/e length near 8 µm. Suppl. Sec. SIII E already says the length is set by |vg - vSAW| tau (about 5 µm) and shaped by the drive window and transients; the main text and Sec. IV give the number without that caveat, so the supplement's statement does not reduce this to Minor.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S2(d), Table S2, suppl. Sec. SIII E
- **Would settle it:** Decay of the tail of an isolated pulse, outside the drive, at several times.
- **Summary:** A fit to one snapshot, with fit error only; the supplement itself says window and transients shape it and expects about 5 µm.

### C-02: Gilbert-limited lifetime

**Check.** Recomputed: alpha x gamma x mu0 (H0+Hex+Hx/2) = 0.0043 x 1.761e11 x 0.794 T = 6.01e8 rad/s, tau = 1.66 ns; the 39 MHz excess is below one frequency bin.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: suppl. Table S3
- **Summary:** 191 MHz analytic against 230 MHz fitted, with 47 MHz bins.

### C-03: Reference group velocity

**Check.** The analytic dispersion gives vg = 0.28 km/s at 9.5 mT and 6.545 rad/µm, consistent with 0.314 ± 0.045 km/s. The quotient Ldecay/tau, up to 5.7 km/s, is correctly set aside; it is a further sign that Ldecay is not a propagation length (C-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: suppl. Table S3
- **Summary:** Recomputed group velocity 0.28 km/s agrees with 0.314 ± 0.045.

### C-04: Right axis of Fig. S2(e)

**Claim (verbatim).** "Ldecay (left axis) and vg = Ldecay /τ with the elliptical-precession lifetime τ = 1.66 ns (right axis) versus fitted wave number" (Fig. S2 caption)

**Internal evidence.** The right axis runs about 380-780 m/s; Table S2 gives 2380-4760 m/s. 7.917 µm / 763 m/s = 10.4 ns = 2 pi x 1.66 ns.

**Strongest reading.** Table S2 is consistent with the stated tau.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. S2(e), Table S2
- **Would settle it:** Replot the axis.
- **Summary:** Axis reads about 2 pi times smaller than Table S2, and in m/s.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
