# Phase 3: Group C, Edge density profile

### C-01: Edge peak at the lowest ε_dd

**Claim (verbatim).** "Even for the least dipolar samples, a density enhancement is observed at the boundary" (p. 3; Fig. 2a)

**Internal evidence.** Fig. 2a: peak n/n0 = 1.28 ± 0.02 at ε_dd = 0.6, over several points from x = 1 to 2 µm, 100 shots. Fig. 2a also shows a flat n/n0 ≈ 0.19 at x < 0, where the wall excludes atoms; an additive offset of that size would make the true excess slightly larger, not smaller.

**Literature.** Box-trapped dipolar gases are predicted to accumulate at walls [C-001] [C-003].

**Alternatives.** Imaging edge ringing or a potential dip near the wall: the change with ε_dd at fixed optics rules them out for the trend, and agreement with GP makes a dominant artefact unlikely for the peak itself.

**Standard practice.** A contact-only (ε_dd → 0) control would be the clean null (P-6); the field range may not allow it.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** A 28% edge excess is visible at ε_dd = 0.6.

### C-02: Common initial rise

**Check.** In Figs. 2a and 2b the points from x = 0 to 0.6 µm agree within about 0.05 to 0.1 in n/n0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** The rising points overlap.

### C-03: Test of the quadratic law

**Claim (verbatim).** "This is consistent with our expectation that n(x) ∝ µx2 at the wall, and we note modest variation in the chemical potential across the parameter ranges addressed" (p. 3)

**Internal evidence.** Methods give μ = 690 Hz to 1500 Hz over the η_dd sweep (p. 8), a factor 2.2 (about 2.1 after removing zero-point energy), which is not modest. The healing length ħ/√(mμ) is 0.22–0.32 µm, at or below the diffraction limit of 0.4 µm, and the data are non-zero at x < 0. A quadratic onset is not resolved.

**Literature.** Not needed.

**Alternatives.** A common rise set by imaging blur and wall softness gives the same observation; nothing excludes it.

**Standard practice.** Convolve the GP curves with the measured resolution, or fit the onset (P-10).

**Strongest reading.** The rise looks the same in all data sets.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8; Fig. 2
- **Would settle it:** Measured point-spread function and a resolution-convolved comparison across the η_dd sweep.
- **Summary:** μ changes by a factor two and the onset is below the resolution, so the µx² law is not tested.

### C-04: Growth with ε_dd and η_dd

**Claim (verbatim).** "However, the enhancement of n(x) above n0 increases dramatically with both dipolar parameters ϵdd and ηdd, as shown in the insets." (p. 3; Fig. 2)

**Internal evidence.** Excess over n0: 0.28 → 0.56 for ε_dd from 0.6 to 1.47 (eleven points, monotonic) and 0.28 → 0.55 for η_dd from 2.4 to 3.9 (three points). The changes are far larger than the plotted bars (standard deviation across the cut).

**Literature.** Agrees with the expected trend [C-001].

**Alternatives.** A change in imaging with ε_dd or ω_z is not excluded by a measurement, but GP reproduces the direction and rough size.

**Standard practice.** Uncertainties from shot-to-shot resampling would be preferable to the spread across the cut (P-3).

**Strongest reading.** As written; "dramatically" is about a doubling of the excess.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** The excess doubles across both sweeps.

### C-05: Agreement with Gross–Pitaevskii

**Claim (verbatim).** "we show theoretical curves obtained from solving the GP equation to find the ground state density profiles [49], which show good agreement without any free parameters" (p. 3; Fig. 2)

**Internal evidence.** Agreement is good for the peak heights of the η_dd sweep (within about 0.06) and at ε_dd ≤ 1.0. It degrades with ε_dd: in Fig. 2a, ε_dd = 1.4, GP peaks at 1.71 against 1.55 measured; in the inset at ε_dd = 1.47, 1.76 against 1.56, so the predicted excess is about 35% larger than the measured one, several bar lengths. The curves are also broader on the far side of the peak, and they do not show the dip to n/n0 ≈ 0.95 at x = 3–5 µm that the data have. No uncertainty is put on the theory from N, wall or x = 0.

**Literature.** Not needed.

**Alternatives.** Finite resolution, finite temperature, an N error or a soft wall could each lower the measured peak; none is tested.

**Standard practice.** Theory bands and convolution with the resolution (P-4).

**Defence.** The insets plot the discrepancy openly, the η_dd sweep and ε_dd ≤ 1.0 agree (Fig. 2), and the headline results (an edge peak that grows) are read from the data, not from GP. The wording needs a qualifier; no conclusion changes.

**Strongest reading.** GP reproduces the peak position and trend, and the heights at low to moderate ε_dd.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a and inset
- **Would settle it:** GP curves convolved with the measured resolution, with bands from N, wall width and x = 0.
- **Summary:** The predicted excess is about 35% high at the largest ε_dd shown and the dip is not reproduced; the paper's other conclusions do not depend on this.

### C-06: Attribution of the peak to rotons

**Claim (verbatim).** "Here, we realize an ultracold dipolar superfluid confined in a homogeneous trapping potential and directly confirm the emergence of rotonic density enhancement at its edge." (Abstract, p. 1; conclusion, p. 5)

**Internal evidence.** An edge peak is measured, grows with ε_dd and η_dd, and is largely reproduced by GP (C-01, C-04, C-05). What is seen is one overshoot with a shallow dip (about 0.95, comparable to the bars). The prediction the paper cites is of oscillations with period 2π/k_r ("periodic planes", p. 1); repeated oscillations are not observed. The dip is the authors' best reply, since a monotonic 1/x tail cannot go below n0; but it is about one bar deep, GP does not reproduce it, n0 is undefined, and its distance from the peak (about 2.6 µm, so a period near 5 µm) exceeds half of 2πℓ_z ≈ 3.5 µm. At ε_dd = 0.6, where the single-mode spectrum has no roton minimum (B-01), the peak is already 1.28.

**Literature.** Juhász et al. explain density build-up at sharp walls of a box by the long-range side-by-side repulsion, in a Thomas–Fermi picture that needs no roton, and separately find a wall oscillation at the roton wavelength near the instability [C-001]. Lu et al. predict density oscillations in dipolar box traps [C-003]; Roccuzzo et al. find accumulation at box walls from the competing attraction and repulsion [C-002].

**Alternatives.** (1) Mean-field dipolar edge accumulation without roton physics: the paper's own 1/x tail is of this kind; no measurement or calculation separates it from the finite-k (rotonic) part. (2) Wall softness or imaging: unlikely to give the trend (C-01).

**Standard practice.** To call the structure rotonic one would show that it needs the finite-k softening, for example GP with a local (k-independent) effective coupling plus tail versus the full kernel, or a period tracking 2πℓ_z as ω_z changes (P-19). The peak position moves only slightly between the η_dd curves of Fig. 2b, and this is not analysed.

**Strongest reading.** A dipolar edge-density enhancement that grows with the dipolar parameters, consistent with extended GP, as expected for a gas whose static response peaks at finite k.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; p. 2; C-001
- **Would settle it:** Edge profiles near the instability or in a sharper-resolved system showing a second maximum, with period compared to 2π/k_r at several ω_z; and a GP comparison with the roton softening removed.
- **Summary:** The enhancement is shown; that it is the predicted rotonic oscillation, distinct from plain dipolar edge build-up, is not.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
