# Phase 3: Group C, Relaxation and ac susceptibility

### C-01: relaxation exponent

**Claim (verbatim).** "n was found to be 1.16 and 1.17 for ZF200 and ZF500, respectively, clearly indicating the signature of SG-behaviour." (Sec. III; Fig. 3b)

**Internal evidence.** Slopes read from Fig. 3b give 1.16 and 1.17. The earliest points lie off the lines; no uncertainty or fit range is given. The field protocol in the text (field-cooled in 5 T, raised to 5 T, removed) is unclear.

**Literature.** Ulrich et al. find power-law decay in Monte Carlo simulations of dipolar single-domain particles at all densities, and read intermediate and large densities as spin-glass-like (abstract only) [C-003].

**Alternatives.** Interacting superparamagnetic particles or clusters; a distribution of energy barriers.

**Standard practice.** P-14: no waiting-time (aging) or memory measurement, which a time-domain glass test normally includes [C-001].

**Strongest reading.** Relaxation at 10 K is slow and consistent with interaction-dominated dynamics, which is how Sec. III itself introduces it (collective relaxation in strongly interacting systems [42, 43]). 'Clearly' is too strong.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, C-003
- **Would settle it:** Waiting-time dependence and memory experiments below Tf.
- **Summary:** A power law with n near 1.2 shows slow collective relaxation but does not single out a spin glass.

### C-02: frequency dependence

**Check.** Tf rises by about 2.0 K (ZF200) and 3.1 K (ZF500) from 15 Hz to 1 kHz. 'Characteristic of spin glasses' is true but not exclusive to them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** The shift of Tf with frequency is clear; it is also seen in other slow magnetic systems.

### C-03: frequency-shift parameter

**Claim (verbatim).** "The values for ZF200 and ZF500 were found to be 0.02 and 0.04, respectively, being in agreement with SG and not SPM behaviour." (Sec. III)

**Internal evidence.** From the inset, ΔTf/(Tf Δlog10 f) = 0.022 and 0.045.

**Literature.** Topping and Blundell quote 0.001–0.08 for spin glasses [C-002]. Their formula is written with ln, which would give 0.010 and 0.020, also inside the range.

**Alternatives.** Cluster-glass and superspin-glass freezing give values in the same window, so the number does not choose between these and an atomic spin glass.

**Standard practice.** P-13: the definition is given; no uncertainty.

**Strongest reading.** The dynamics are much less frequency dependent than expected for non-interacting particles.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, C-002
- **Summary:** Recomputed values 0.022 and 0.045 lie in the spin-glass range quoted in a review, well below non-interacting superparamagnets.

### C-04: critical-scaling parameters

**Claim (verbatim).** "The obtained values are shown in Table I. In the case of the nanocrystalline ZnFe2O4 sample, τo is ≈ 10−8 s." (Sec. III; Table I; Fig. 4b)

**Internal evidence.** With TSG fixed at the Table I values, the Fig. 4a points give zν = 3.6 and 5.4, close to the table. Fitting all three parameters to the inset points (positions taken from the PDF's vector graphics) gives for ZF200 TSG ≈ 45 K, zν ≈ 11, τ0 ≈ 3e-13 s, with an rms residual in log10 τ of 0.007 against 0.072 at 48.6 K. With ±0.05 K noise the central 68% of TSG is about 40–47 K; with ±0.1 K it has no useful lower bound. ZF500 is better constrained (about 33–36 K). τ is taken as 1/f.

**Literature.** Jönsson describes critical slowing down with a particle relaxation time as the microscopic time for nanoparticles [C-001].

**Alternatives.** Vogel–Fulcher fits also describe the points (ZF200: T0 ≈ 40 K at τ0 = 1e-12 s). A simple Arrhenius law needs unphysical τ0 (about 1e-49 and 1e-25 s).

**Standard practice.** P-12: no fit ranges, errors or Tf criterion. The reading of Tf from the figure is the review's own, so the raw values could move these results.

**Strongest reading.** Freezing is not simple Arrhenius and a critical-law description is possible; the ZF200 values, τ0 ≈ 1e-8 s included, are not fixed by the data shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b, Table I
- **Would settle it:** Raw Tf values over four or more decades of frequency, with fit uncertainties.
- **Summary:** TSG, τ0 and zν carry no uncertainties; six points over 1.8 decades do not fix them, especially for ZF200.

### C-05: precedent for long flipping times

**Claim (verbatim).** "Although in general τo ≈ 10−13 s for SG systems, higher values indicating longer flipping time have been reported [45–47]." (Sec. III)

**Internal evidence.** No data of the paper bear on this.

**Literature.** The abstracts of [45]–[47] [C-011, C-012, C-013] report spin-glass or reentrant behaviour in other oxides but no τ0. Jönsson notes that for nanoparticles the microscopic time is the relaxation time of a single particle, not an atomic spin time [C-001].

**Alternatives.** Long τ0 is also the usual mark of cluster or superspin freezing.

**Standard practice.** Name the values and systems.

**Strongest reading.** Values of τ0 well above 1e-13 s occur for freezing of large magnetic units.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-011, C-012, C-013
- **Would settle it:** The τ0 values in the full texts of [45]–[47].
- **Summary:** The abstracts of the three sources do not state τ0, and full texts were not available.

### C-06: no frequency shift in ZF1300

**Check.** No ac data for ZF1300 appear in the paper or supplement. Showing them would settle it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** Plot χ' and χ'' of ZF1300 at several frequencies.
- **Summary:** The ZF1300 ac data are not shown.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-06
- Registry changes made in this phase: none
