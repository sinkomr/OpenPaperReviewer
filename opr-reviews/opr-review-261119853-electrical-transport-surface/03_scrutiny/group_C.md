# Group C: Electron response on solid neon

Passages re-read: Sec. V (pp. 5-6), Fig. 4 and inset (page image viewed), Eq. 3.

### C-01: Screening density on neon

**Check.** 8.854e-12 x 1.244 x 32 / (1.602e-19 x 0.78e-3) = 2.82e12 m^-2. The paper gives 2.7e12; the 4% difference is within the rounding of d but would normally print as 2.8e12. Immaterial to any conclusion.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: Neon Argand plot differs from helium

**Check.** Fig. 2(a) (helium) is a near-semicircular locus with |Vy|max ~ 0.6 V0. Fig. 4 (neon) loci are elongated, non-semicircular, with |Vy| at most ~8 uV against Vx up to ~45 uV. Plainly different.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: Three samples showed similar results

**Claim (verbatim).** "Three different annealed samples of comparable thickness have been investigated and showed similar results." (Sec. V, p. 6)

**Internal evidence.** Fig. 4 shows three Argand plots: open circles to Vx ~45 uV, open squares to ~25 uV, solid triangles to ~10 uV. All three are small and quadrature-poor compared with the lumped prediction, so they are similar in that respect. Their magnitudes differ by a factor of ~4, and only the open-circle sample's R(T) is shown (Fig. 5). Thicknesses and anneal protocols are given only for the open-circle sample (d = 0.78 mm, 20 K for 36 h).

**Literature.** Not applicable.

**Alternatives.** The factor-of-four spread could come from different thickness, charging, coverage or anneal; nothing reported allows the reader to tell.

**Standard practice.** Replicates should be reported with their own parameters (P-15, P-30).

**Strongest reading.** All three annealed samples deviate from the helium-like response in the same qualitative way; quantitative similarity is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Sec. V p. 6
- **Would settle it:** thickness, anneal history and R(T) for each of the three samples.

### C-04: C = 0.42 pF, V0 = 255 uV

**Check.** 0.214 x (1.244/1.056 = 1.178) x (1.3/0.78 = 1.667) = 0.420 pF; V0 = 10 mV x 10 x 0.42/164.674 = 255 uV. The arithmetic is right. It is an estimate that assumes the same electron pool area and full coverage as on helium (where pool diameter was fitted), and is not measured on neon (P-14). Its consequences are taken up in D-01. Minor inconsistency: p. 6 writes "V0 = Vin(C/C0)" without G two sentences before using G.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-05: Response deviates from the lumped model

**Claim (verbatim).** "Clearly, unlike for the electron-on-helium system, an observed complex response of the electron system on solid neon significantly deviates from the model." (Sec. V, p. 6)

**Internal evidence.** Fig. 4 inset: the lumped locus has Vx up to 255 uV and |Vy|max = V0/2 ~ 128 uV; the data reach Vx ~45 uV and |Vy| ~8 uV. The quadrature is low by more than an order of magnitude at any Vx.

**Literature.** Lumped model [17, C-010] (record only).

**Alternatives.** None that would make the data agree with the model; the deviation is large.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4 inset

### C-06: Cannot be described by conventional models

**Claim (verbatim).** "the observed response of electrons differs significantly from that of the surface-bound electrons on liquid helium and cannot be satisfactorily described by conventional models." (Abstract)

**Internal evidence.** Only the lumped-element circuit is compared with the neon data (Fig. 4 inset). The Bessel-series solution that fitted helium very well (Fig. 2(a)), with pool diameter adjustable, and the Green's-function approach [20] are not applied to neon. The Intro's stronger wording, "The conventional models fail to account for both in-phase and quadrature components", likewise rests on the lumped model alone.

**Literature.** The paper itself lists four model families [17-20] (records only); three were not tested on neon.

**Alternatives.** A distributed model with a smaller pool, partial coverage of the BM electrode, or an inhomogeneous conductivity might reproduce a small, quadrature-poor response. Nothing in the paper excludes that.

**Standard practice.** Testing the claim that a class of models fails needs at least the best model of the class to be fitted (P-7, P-32).

**Strongest reading.** The neon response differs strongly from helium and is not described by the lumped-element model with C scaled from helium.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 inset; Sec. V p. 6
- **Would settle it:** fitting the Bessel-series model of Sec. III to the neon Argand plots with pool diameter and conductivity free.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04 (V0 for Eq. 5), C-05 (model failure that limits D-01)
- Registry changes made in this phase: none
