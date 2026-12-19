# Group B: Lattice response

### B-01: (0 0 9) shift develops over ~15 ps

**Check.** Fig. 2a and SI Fig. 4c (XFEL, 3.7 mJ cm^-2): Δq ≈ 0 ± 0.05e-3 Å^-1 to ~3 ps, then falls to ≈ -1.1e-3 Å^-1 (± 0.1e-3) at ~15-16 ps and partly recovers to ≈ -0.75e-3 at 50 ps. The shaded band (≈ ±0.2e-3) is much wider than the point-to-point scatter (≈ 0.03e-3): the quoted uncertainties exceed what the data scatter shows (P-22), which does not weaken the observation. The same shift is seen for the sample in SI Fig. 4a (shift of the profile at +15 ps with no change of height).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shift onset ~3 ps, maximum ~15-16 ps in the XFEL data, as stated.

### B-02: The lattice distortion is an acoustic strain wave

**Claim (verbatim).** "lattice distortion, an acoustic strain wave propagating through the film, develops over ~15 ps" (Abstract; pp. 13-14)

**Internal evidence.** The ~15-ps rise is consistent with a sound transit over ~100 nm: 100 nm / 5.88 nm ps^-1 ≈ 17 ps, 100 nm / 15 ps ≈ 6.7 nm ps^-1 (agreement ≈ 13%, comparable to the ±2-ps reading of the maximum). The shift is rigid with no change of intensity or width (SI Note 3), as expected for a long-wavelength strain. Fig. 2a/2d together show that Δq keeps growing after 50 ps (see B-05), which a single sound transit would not do.

**Literature.** Ref. [42] cannot be checked beyond its abstract, which confirms coherent acoustic phonons in LuFe2O4 and says the lattice-constant change originates from photoexcited electrons [C-005]; the sound-transit reading of thin-film strain rise is standard (benchmark Thomsen 1986, abstract read in Phase 7: picosecond light pulses generate and detect coherent longitudinal stress pulses [C-011]).

**Alternatives.** Thermal expansion of a film heated through its thickness (also limited by the film transit time); inhomogeneous excitation by a pump whose penetration depth may be shorter than 100 nm (not given). Both give a delayed Bragg shift on a transit time; they do not change the conclusion that the macroscopic c-axis strain is slow, which is what the claim states.

**Standard practice.** Excitation depth and a measured sound velocity for the film (P-25).

**Strongest reading.** A c-axis expansion of the film develops over ~15 ps in the XFEL data, with a transit-time scale consistent with the film thickness and a velocity taken from a different compound.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The ~15-ps rigid shift fits a sound transit across ~100 nm; the velocity source could not be checked.

### B-03: Δc/c ≈ +0.05%

**Check.** Recomputed: q(009) = 2π × 9 / 25.11 Å = 2.252 Å^-1; Δq/q = 1.1e-3/2.252 = 4.9e-4, so Δc/c ≈ +0.049% and Δc = 25.11 × 4.9e-4 = 0.0123 Å. Agrees with the stated +0.05% and +0.012 Å (reading uncertainty of Δq ±10%).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The numbers follow from Δq and c.

### B-04: Strain velocity matches the c-axis sound velocity

**Claim (verbatim).** "The resulting transit-time estimate of the strain velocity, Vs ≈ 100 nm/15 ps ≈ 6.7 nm ps−1, agrees well with the c-axis sound velocity of Vs = 5.88 nm ps−1, independently measured via coherent acoustic-phonon oscillations in bulk LuFe2O4" (p. 14)

**Internal evidence.** The arithmetic holds (100/15 = 6.7); the film thickness (~100 nm) has no uncertainty and the 15-ps maximum is read to ±2 ps, so the transit-time velocity is 6.7 ± 1 nm ps^-1 and the two values agree within that. The source of 5.88 nm ps^-1 is a different compound (LuFe2O4) and is a single citation.

**Literature.** Ref. [42] was reached at the abstract level only; the value is not in the abstract [C-005] (Could not access).

**Alternatives.** A different velocity in YbFe2O4 (rare earth change); inhomogeneous excitation.

**Standard practice.** A velocity for the material studied, or the source value checked directly.

**Strongest reading.** The paper's own transit time of 15 ps for 100 nm is consistent with a velocity of order 6 nm ps^-1 (arithmetic only); the cited value could not be verified.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 14; C-005
- **Would settle it:** the full text of ref. [42] (the c-axis velocity and its probe-wavelength dependence), or a measurement on the film.
- **Summary:** The comparison value is from an unread source on a different compound.

### B-05: Lattice distortion maximal and relaxing by ~15 ps, >10× before the charge-order maximum

**Claim (verbatim).** "the lattice distortion reaches its maximum and begins to relax within ~15 ps, more than an order of magnitude before the charge order reaches its maximum suppression at ~1 ns." (p. 23)

**Internal evidence.** XFEL (Fig. 2a, SI Fig. 4c): Δq(15 ps) ≈ -1.1e-3 Å^-1, Δq(50 ps) ≈ -0.73e-3 (band ±0.2e-3). SR at the same stated fluence (Fig. 2d, SI Fig. 5c): Δq reaches ≈ -1.3e-3 by ~0.15-0.2 ns (IRF 100 ps), is ≈ -1.15e-3 at 1 ns, and recovers to ≈ -0.3e-3 only by 100 ns. So the lattice distortion measured by SR is larger at 0.2 ns than at 15 ps, and at 1 ns (when the charge order peaks) it is still at ≈ 88% of its largest value. The text itself says Δq "reaches its instrument-broadened extremum within the first ~200 ps" (p. 14-15), and then cites "Figs. 2a, 2d, and 4c" for a maximum at 15 ps (p. 21). The two datasets, if on a common scale, imply a second expansion between 50 ps and 0.2 ns. They may not be on a common scale: the pump geometry (1° vs 15°), polarisation, spot overlap and X-ray energies differ, and the absorbed fluence is not given. The lattice maximum is therefore at ≤ 15 ps in the XFEL data and at ~0.2 ns in the SR data. The charge order peaks at ~0.5-1 ns (Fig. 2e). Relative to the SR maximum, the ordering gap is a factor ~2.5-5, not "more than an order of magnitude", and the recoveries of Δq and ΔI/I both span 10-100 ns (Δq recovers about 75%, ΔI/I about 55%, between 1 and 100 ns).

**Literature.** None needed; internal consistency (P-15, P-17, P-18).

**Alternatives.** Different absorbed fluence at the two beamlines (pump 1° vs 15° incidence); continued thermal expansion as heat equilibrates after the strain wave; resolution smearing (excluded as the source of an amplitude increase).

**Standard practice.** Overlap measurements at a common delay window on both facilities and a common amplitude calibration.

**Strongest reading.** In the XFEL data the strain maximum is at ~15 ps with partial relaxation by 50 ps; in the SR data the lattice distortion is at or near its maximum from ~0.2 to ~1 ns, when the superlattice is also at its maximum suppression. The charge order does peak later than the lattice (factor ~2.5-5 relative to the SR extremum), so an ordering holds, but not by an order of magnitude and not with the lattice already relaxing.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a vs Fig. 2d, SI Fig. 4c vs SI Fig. 5c; p. 14-15 vs p. 21 and p. 23
- **Would settle it:** Δq and ΔI/I measured over 10 ps-1 ns in one experiment, with a measured absorbed fluence and a heat-diffusion model for the film.
- **Summary:** XFEL says the strain peaks at 15 ps; SR shows the distortion near maximum through 1 ns.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05 (E-03, E-04, F-05)
- Registry changes made in this phase: none
