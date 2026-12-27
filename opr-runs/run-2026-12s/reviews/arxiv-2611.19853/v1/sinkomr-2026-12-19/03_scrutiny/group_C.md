# Group C: Response of electrons on solid neon

### C-01: The neon response deviates from the lumped-element model

**Claim (verbatim).** "an observed complex response of the electron system on solid neon significantly deviates from the model" (Sec. V, p. 6, Fig. 4)

**Internal evidence.** Fig. 4 (300 dpi crop): the open-circle sample reaches Vx = 45 ± 0.5 µV with Vy = -5 µV at the low-T end, maximum |Vy| = 8 µV, then an S-shaped path to the origin; the lumped model with C = 0.42 pF (V0 = 255 µV) is a semicircle reaching Vy = -125 µV (inset). At Vx = 45 µV the model gives Vy = -97 µV (computed: x = sqrt(255/45 - 1) = 2.16, Vy = -V0 x/(1+x²)); the data give -5. The failure does not depend on V0: with V0 = 45 µV (all of the measured Vx) the model still predicts |Vy| up to 22 µV, against the observed 8. The other two samples (Vx up to 25 and 12 µV) also show small |Vy| (about 6 and 2 µV) and non-monotonic paths. A break in the point sequence near Vx = 40 µV is not explained.

**Literature.** Not needed.

**Alternatives.** None bear on whether the data deviate from the model; the cause is a separate matter (D-01).

**Standard practice.** A figure with model and data on common axes, as given (P-17).

**Strongest reading.** The lumped-element model fails for all three samples, in amplitude and phase.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4 and inset, p. 6
- **Summary:** Fig. 4 shows a quadrature component 5 to 20 times smaller than the model predicts.

### C-02: "cannot be satisfactorily described by conventional models"

**Claim (verbatim).** "cannot be satisfactorily described by conventional models" (Abstract; Sec. I, p. 1)

**Internal evidence.** Only the lumped-element model is confronted with the neon data (Fig. 4 inset). For helium the authors solved the electrodynamic problem with Bessel functions and found it better than the lumped model (Fig. 2a), and cite a Green's function method [20], but neither is applied to neon. Sec. VI (p. 8) says "it is not clear if the electron response on solid neon can be satisfactorily described by conventional models", a weaker statement than the abstract.

**Literature.** [18, 19, 20] describe the transmission-line, Poisson and Green's function models; not opened (record check only).

**Alternatives.** The distributed model with a different pool size, a non-uniform conductivity or a leaky sample could reproduce a small Vy; or something outside any such model, such as electrons lost from the surface.

**Standard practice.** Try the full model when the lumped model fails (P-23). Not done.

**Strongest reading.** The lumped-element model fails; whether distributed models do is untested.

- **Headline:** no (see the registry: the body already carries the narrower statement)
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 4 inset; Sec. VI p. 8
- **Would settle it:** fit the Bessel-series model to the neon locus, with pool size, C and sigma(T) free
- **Summary:** only the lumped model is shown to fail; the abstract's wider wording is not tested.

### C-03: Three samples "showed similar results"

**Claim (verbatim).** "Three different annealed samples of comparable thickness have been investigated and showed similar results." (Sec. V, p. 6)

**Internal evidence.** Fig. 4: maximum Vx of about 45, 25 and 12 µV (a factor of about 4), all with small |Vy| and a return to the origin: similar in form, different in size. The text gives ns = 1.6, 2.2, 2.4e10 m^-2 and mu = 94, 41, 48 m²/Vs for the three (p. 7), a spread of 1.5 and 2.3 times. Thickness and annealing are given for one sample only. Different Vx maxima at low T mean the stated parameters for the samples are not identical, and the paper does not say what varied.

**Strongest reading.** Three samples show qualitatively similar loci and derived values within a factor of about 2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4; p. 7
- **Would settle it:** thickness, annealing and low-T amplitudes for the other two samples
- **Summary:** the shape recurs but the amplitudes differ by 4 times and two samples are barely described.

### C-04: Expected density for the 0.78 mm sample

**Check.** Eq. (2): 8.854e-12 x 1.244 x 32 V / (1.602e-19 x 0.78e-3 m) = 2.82e12 m^-2, against the stated 2.7e12 (4% higher). A value of 2.7e12 follows from eps = 1.19 or d = 0.815 mm. The 4% does not affect the factor of about 100 at issue.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Summary:** the value recomputes to 2.8e12, 4% above the stated 2.7e12.

### C-05: V0 and C for neon from helium by scaling

**Claim (verbatim).** "we estimate it using the earlier result for C = 0.214 pF for electrons on superfluid helium by taking into account the ratio between the dielectric constants of solid neon and liquid helium of about 1.18" (Sec. V, pp. 5-6)

**Internal evidence.** Recomputed: 0.214 x 1.178 x 1.667 = 0.420 pF; V0 = 10 mV x 10 x 0.42 pF / 164.674 pF = 255 µV. The scaling assumes the same electron pool as for helium, where the pool diameter was fitted to the observed V0 (Sec. III). For neon V0 is never observed: the largest Vx is 45 µV (18% of V0). The paper says C is an estimate: "Because the capacitance between the Corbino disk and the charge layer over the solid neon is not known, we estimate it" (Sec. V, p. 6). Phase 7 recomputation (`07_verification.md`, section 2): R re-derived from the same Vx(T) with C = 0.1 to 1 pF changes the plateau R to 0.8 to 1.6 MΩ, ns by a factor 0.5 to 1.6 and slope/Rs to 90 to 150 m²/Vs. The failure of the lumped model (C-01) does not depend on V0. The larger exposure is the model's structure (D-01), not C.

**Strongest reading.** C is of the order of 0.4 pF, an assumption the paper states; V0 is never observed, and the headline numbers move by a factor of about 2 or less over the range tried.

- **Headline:** no (a foundation for the headline quantities)
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Sec. V pp. 5-6, Fig. 4 inset
- **Would settle it:** an independent determination of C (pool extent) for the neon sample, or a fit of the full model with C free
- **Summary:** V0 is scaled from helium and never observed, as the paper says; changing C over 0.1 to 1 pF moves R, ns and mu by a factor of about 2 or less.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05 (for D-01, D-04, D-06)
- Registry changes made in this phase: none
- Phase 7: C-05 severity lowered from Major to Minor (see `07_verification.md`, section 5).
