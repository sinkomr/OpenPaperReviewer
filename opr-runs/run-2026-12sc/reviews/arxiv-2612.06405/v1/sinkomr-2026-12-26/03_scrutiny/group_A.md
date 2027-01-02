# Phase 3: Group A, Transduction and theory

### A-01: pseudomagnetic field amplitude

**Check.** Independent estimate: rms Ba = gae·sqrt(ρ)·v/e with sqrt(ρ) = 1.75e-21 GeV² (0.4 GeV/cm³), v/c = 7.34e-4, e = 0.303, gives 4.2e-24·gae GeV² = 2.2e-8·gae T, so α = 4.6e7 T⁻¹ and sqrt2·gae/α = 3.1e-21 T at gae = 1e-13. Agrees with Eqs. (7), (A17), (A18).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (7), Eqs. (A14)-(A18)
- **Summary:** Independent natural-unit estimate reproduces 3e-21 T at gae = 1e-13 and α = 4.6e7 per tesla.

### A-02: earlier searches and stochasticity

**Claim (verbatim).** "many searches e.g.[28–32], assume a constant signal amplitude, which can overestimate constraints by up to an order of magnitude for measurement times below the coherence time" (Sec. "ALP-gradient interaction", p.3)

**Internal evidence.** Asserted by citation.

**Literature.** Centers et al. [C-006] report overestimates by factors of 3 to 10, and name the nEDM and CASPEr comagnetometer limits as needing correction, which supports [29] and [31]. They state that the CASPEr-ZULF sideband analysis (their ref. 18, Garcon et al. 2019, the paper's [30]) took the stochastic parameters into account, though with an incorrect approximation. The HAYSTAC procedure [C-009] was searched for a statement either way and none was found; it was not read in full.

**Alternatives.** [30] could be listed for the incorrect approximation; the sentence says constant amplitude.

**Standard practice.** Not a result of this paper. (P-25)

**Strongest reading.** Some earlier searches assumed a fixed amplitude, and this can overestimate limits by up to about ten.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-009
- **Would settle it:** Restrict the example list to analyses shown to assume a fixed amplitude.
- **Summary:** The size of the effect matches Centers et al.; one listed example is reported there as having included it.

### A-03: shield response per Ref. [16]

**Claim (verbatim).** "for an exotic field coupled to electron spin, soft ferromagnetic shields are expected to generate an induced interior field that approximately compensates the effect of the exotic field on electron spins" (Sec. "A magnetic shield as a dark matter transducer", p.4)

**Internal evidence.** Imported from [16].

**Literature.** Jackson Kimball et al. [C-001] conclude that a soft ferro- or ferrimagnetic shield responds to an exotic field coupled to electron spin with an induced interior field.

**Alternatives.** Orbital-moment magnetisation would reduce the response; the paper notes this (p.8).

**Standard practice.** A prediction, stated as expected. (P-26)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The cited theory paper predicts this induced compensating field.

### A-04: no threshold

**Claim (verbatim).** "The shield therefore responds to the ALP gradient through a differential susceptibility about its operating point, with no threshold." (Methods, p.8)

**Internal evidence.** Eq. (11) gives a linear term that dominates at small H.

**Literature.** [C-001] measured a mu-metal shielding factor roughly constant for 1e-6 to 1e-3 G (1e-10 to 1e-7 T), as the paper says.

**Alternatives.** Domain-wall pinning with a threshold: argued against by reversible bulging and rotation; not testable at 1e-21 T directly.

**Standard practice.** Extrapolation over about eleven decades below the tested fields, resting on the established reversibility argument. (P-26)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; paper: Eq. (11)
- **Summary:** Linear reversible response below Rayleigh-scale fields is standard; measured constancy covers 1e-10 to 1e-7 T.

### A-05: quasistatic transfer factor

**Claim (verbatim).** "For our experiment, this gives S ≈ 73 for the innermost layer, which gives T ≈ −0.986." (Methods, Eqs. (12)–(13), p.8)

**Check.** S = 1 + (2/3)·45000·(3 mm/1250 mm) = 73.0; T = −(1 − 1/73) = −0.986. An exact numerical solution of the boundary conditions (B17) by the reviewer gives |T| = 0.986 at 1 µHz. Valid for the spherical shell; the value depends on μ only weakly here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (12)-(13), (B10)
- **Summary:** Recomputed: S = 1 + (2/3)(45000)(0.003/1.25) = 73; T = −0.986.

### A-06: frequency dependence of T in the model

**Claim (verbatim).** "According to this model, the magnitude of the transduction remains close to unity while |µδs | ≫ R and falls as ω −1/2 , above a few kHz for the PTB ZUSE MSR." (Methods, Eq. (14), p.9; App. B)

**Internal evidence.** The reviewer solved (B17) with spherical Hankel functions for the stated parameters. |T| = 0.98 (10 Hz), 0.80 (1 kHz), 0.54 (10 kHz), 0.25 (100 kHz), 0.092 (1 MHz, constant μ), and with the Snoek μ(f) 0.055 (1 MHz) and 0.0142 (4 MHz). Eq. (14) agrees to three figures above 10 Hz. Phase lag 1.3° at 10 Hz. These match Fig. 5 and the factor of about 3 at 4 MHz.

**Literature.** Self-contained electrodynamics.

**Alternatives.** None for the model as defined; its match to the real room is judged in A-09.

**Standard practice.** Numerically checked. (P-17, P-26)

**Strongest reading.** As a statement about the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. B, Fig. 5
- **Summary:** An independent exact solution of the stated boundary-value problem reproduces the curve.

### A-07: source of the material parameters

**Claim (verbatim).** "These were obtained by reproducing the measured wall noise between ≈ 20 Hz and 20 kHz with a model of a closed, conducting mu-metal cube in an MSR at PTB similar to the one used in this experiment" (Methods, p.9)

**Internal evidence.** The paper quotes μ = 45000+1800i and σ = 1.5×10⁶ S/m with no range.

**Literature.** Storm et al. [C-002] use these as "typical values" for mu-metal in a model of BMSR2 and find good agreement from 20 Hz to about 20 kHz. They add that the small disagreement may come from simplified geometry and a somewhat overestimated conductivity, and that stress after assembly could reduce σ and μ. So the values are literature-typical ones checked against noise, more than a fit that determines them.

**Alternatives.** Other (μ, σ) pairs could reproduce the same noise.

**Standard practice.** Above a few kHz |T| goes as about sqrt(μ/σ), so a factor of 2 in μ moves |T| and the limit on gae by about 1.4. (P-27)

**Strongest reading.** Values consistent with wall noise in a similar PTB room.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Fit μ and σ to the wall noise of the ZUSE room itself, or measure T with applied fields, and propagate the range.
- **Summary:** The source reports the fit, but in another room (BMSR2, 3.2 m cube), and says σ may be overestimated and σ and µ could be lower.

### A-08: conservatism of the transfer model

**Claim (verbatim).** "For the exclusion bounds we use the latter, which gives the smaller transduction and the more conservative limits." (Methods, p.9)

**Internal evidence.** Fig. 5 and the reviewer's solution show the μ(f) curve below the constant-μ curve above about 300 kHz.

**Literature.** Snoek's law is used as an estimate, as the paper says.

**Alternatives.** The real wall is made of panels of four 0.75 mm strips; joints, stress or a lower μ would all lower |T| (A-07). Nothing in the paper bounds these.

**Standard practice.** The paper states the assumption on μ(f); it does not give an uncertainty on T. (P-4, P-26)

**Strongest reading.** Of the two μ models considered, the one giving weaker limits is used.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5, p.9
- **Would settle it:** A bracket on T(f) from measured shielding or applied-field data of this room.
- **Summary:** Conservative relative to constant μ only; lower real μ, seams or laminations would give weaker limits.

### A-09: transduction efficiency (headline)

**Claim (verbatim).** "The transduction efficiency is close to unity at low frequencies and drops at higher frequencies." (Abstract)

**Internal evidence.** Calculated, not measured: A-05 and A-06 reproduce. "Close to unity" holds to a few hundred Hz (0.93 at 100 Hz, 0.80 at 1 kHz).

**Literature.** [C-001] supports the mechanism.

**Alternatives.** A real room with panel joints and two mu-metal layers could differ; this affects the size of |T|, not the direction of the frequency dependence.

**Standard practice.** A field-applied measurement of the shield response would test it (P-26); noted under A-08. (P-26)

**Strongest reading.** As written, as a model statement. The abstract presents it as a property of the method, which the body shows to be a calculation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. B; C-001
- **Summary:** Follows from the model, which the reviewer reproduced; T was not measured, so it is a calculated property.

### A-10: phase across the room

**Claim (verbatim).** "Across a room dimension L ≈ 2.5 m the phase of Ba therefore varies by at most ∆ϕ ∼ 2πL/(va−1 λa ) ≲ 10−4" (Methods, p.8)

**Internal evidence.** 2π × 2.5 m / (75 km) = 2.1×10⁻⁴.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** The conclusion (uniform drive) is unaffected. (P-17)

**Strongest reading.** The phase variation is about 2×10⁻⁴.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Methods p.8
- **Would settle it:** Write ≲ 2×10⁻⁴.
- **Summary:** The formula with the paper's own numbers gives 2.1e-4.

## Group A summary

- Verdicts: 6 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06, A-09
- Registry changes made in this phase: none
