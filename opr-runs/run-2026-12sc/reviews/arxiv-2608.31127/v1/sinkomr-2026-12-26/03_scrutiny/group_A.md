# Phase 3: Group A, Theoretical framework

### A-01: Normal-fluid suppression at 5 GHz

**Check.** ω = 2π × 5 GHz = 3.14e10 s⁻¹. With τn = 1e-14 s (not stated in the paper, typical order for a metal), (ωτn)² = 9.9e-8, which reproduces 1e-7. The factor is per carrier; it assumes equal nn/m*² and ns/m*². It follows from Eq. (2), whose form matches the gyration coefficient of [15] [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (2); C-001
- **Summary:** At 5 GHz the factor in Eq. (2) is that small if τn is about 10 fs.

### A-02: Fields permeate the whole film

**Claim (verbatim).** "Consequently, supercurrents and magnetic fields permeate the entire film volume." (Discussion, p. 6)

**Internal evidence.** d/λ = 0.43, so fields and currents are nearly uniform through the thickness. The lateral statement does not follow: the Pearl length 2λ²/d = 2 × (693.7 nm)²/300 nm = 3.2 µm is about 5600 times smaller than the 18 mm film, so the film screens strongly in its plane.

**Literature.** [16] states that the dc moment in a superconductor is screened by Meissner currents, partly or fully depending on geometry and size relative to λ [C-002].

**Alternatives.** The paper may mean only through-thickness penetration, which the preceding sentence about d ≪ λ supports.

**Standard practice.** An estimate of the field inside the film is needed before Eq. (1) is evaluated (P-12).

**Strongest reading.** Currents and fields are roughly uniform across the 300 nm thickness.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6, λab and d; paper: p. 6, w = 18 mm on p. 4; C-002
- **Would settle it:** A screened-field calculation or simulation for an 18 mm sheet with the stated λ, with the in-film field map shown.
- **Summary:** Uniform through the thickness, but a 3 µm Pearl length on an 18 mm film means strong lateral screening.

### A-03: Moving vortices give longitudinal, not Hall, voltage

**Claim (verbatim).** "Instead, the motion of these localized magnetic flux tubes generates a longitudinal phase-slip electric field parallel to the bias current [25]." (Transport Signature, p. 4)

**Internal evidence.** Vortices driven across the current give an electric field along it, which is the ordinary flux-flow picture. The paper shows no longitudinal data, although it says a four-probe measurement was made.

**Literature.** [25] is a mean-field model of vortex motion; only its abstract was read, which does not mention a Magnus force from quantum pressure or a phase-slip field [C-003].

**Alternatives.** A Hall component also arises in the mixed state from vortex motion along the current, so 'longitudinal instead of Hall' is an approximation.

**Standard practice.** A longitudinal voltage trace across the claimed threshold would test it.

**Strongest reading.** Vortex motion transverse to the bias produces mainly a longitudinal voltage.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-003
- **Would settle it:** Longitudinal voltage versus microwave power on the same film.
- **Summary:** Flux-flow voltage is longitudinal, but the mixed state also has a Hall component and no data are shown.

### A-04: Hall voltage is quenched above Bc1

**Claim (verbatim).** "Therefore, once the radiation-induced optomagnetic field crosses the threshold for vortex entry (Bc1 ), the measured Hall voltage decays rapidly toward zero, even as the total local magnetization of the film remains large [26]." (Transport Signature, p. 4)

**Internal evidence.** No calculation is given for why the average transverse voltage goes to zero when the film's magnetization remains large.

**Literature.** [26] could not be read: the record was confirmed, but no abstract or open copy was reached [C-004].

**Alternatives.** In the mixed state the Hall voltage is generally non-zero, with a size set by vortex viscosity and pinning.

**Standard practice.** The paper needs either a flux-flow Hall estimate or data.

**Strongest reading.** It is a proposed mechanism, also sketched on pp. 6-7 (scattering at vortex cores, disordered phase slips). Its support is [26], which was not read, and a derivation in the missing Supplementary Information, so it cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: p. 4; C-004
- **Would settle it:** A flux-flow Hall estimate with stated viscosity and pinning, or Hall data in an applied dc field above Bc1.
- **Summary:** The quench rests on an unread citation and a missing supplement; the main text gives no estimate.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
