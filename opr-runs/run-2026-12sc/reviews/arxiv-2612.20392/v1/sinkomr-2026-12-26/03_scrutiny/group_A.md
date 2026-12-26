# Group A: Array, resonators and background

### A-01: Array material and band

**Check.** The VNA dips run from about 5.030 to 5.210 GHz (Fig. 3b), about 180 MHz inside the 5.025-5.225 GHz range stated in Sec. I. The material is a fabrication statement given only in the abstract; it is taken as described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; paper: Abstract
- **Summary:** VNA dips lie within the stated band.

### A-02: Quality factors and linewidth

**Claim (verbatim).** "quality factors of order 105" (Abstract (10^5); Sec. II; Sec. III-B (linewidth estimate))

**Internal evidence.** No fit or table of quality factors is given (P-13). Widths read from the figures' vector paths, taking the half-power level of a symmetric notch: Fig. 6 about 100 kHz (loaded Q about 5 x 10^4); Fig. 7, after fibre installation, about 245, 300 and 265 kHz for pixels 5, 6, 7 (loaded Q about 1.7-2.1 x 10^4). Internal Q, estimated as loaded Q divided by the on-resonance transmission, is about 1-5 x 10^5. Sec. III-B estimates a linewidth of about 50 kHz from a loaded Q of 10^5, which is 2 to 6 times narrower than the plotted resonances.

**Literature.** No outside source is needed.

**Alternatives.** An asymmetric line shape would change these estimates by tens of percent, not by a factor of 2 to 6.

**Standard practice.** A table of fitted f0, Qr, Qc and Qi would be normal.

**Strongest reading.** Internal quality factors are of order 10^5; loaded quality factors, for the resonators shown, are a few times 10^4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 6, 7; paper: Sec. III-B
- **Would settle it:** Fit the resonators and tabulate Qr, Qc and Qi before and after fibre installation.
- **Summary:** Loaded Q read from the figures is 2-5 x 10^4; only internal Q is of order 10^5.

### A-03: Fifteen of sixteen resonances

**Check.** Fig. 3b shows fifteen dips of about 5 to 21 dB and Fig. 3a draws sixteen resonators.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Fifteen dips are visible and the drawing has sixteen resonators.

### A-04: Cause of the missing resonance

**Check.** No micrograph, continuity test or other check is shown. A resonance falling outside the swept window, or overlapping another, would look the same in Fig. 3 (the window is 5.025-5.220 GHz).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3 caption
- **Would settle it:** A micrograph of the defect, or a wider VNA sweep.
- **Summary:** No inspection or test of the missing resonator is shown.

### A-05: Heat load and the 14 MHz shift

**Claim (verbatim).** "after installing the cryogenic optical fiber, the additional heat load shifted the resonance frequencies by about 14 MHz toward lower values" (Sec. IV-B)

**Internal evidence.** The shift itself agrees with the plotted frequencies (5098.6 to 5084.9 MHz for the pixel-6 position). No base temperature or heat load is reported. The shift is a fraction 2.7 x 10^-3 of f0.

**Literature.** For quasiparticles in thin-film aluminium, the Mattis-Bardeen expressions [C-001] tie the added internal loss to the frequency shift. With their eqs. 1-4 the ratio delta(1/Qi)/|delta f/f| is about 0.4 to 1 between 0.9 and 0.2 K at 5.085 GHz (computed here; broadening term neglected). The paper's own light-on data give ratios of about 0.5, 0.16 and 0.67 for pixels 5, 6 and 7, the same order. A 2.7 x 10^-3 shift from quasiparticles would then imply an added 1/Qi of order 10^-3 (Qi of about 10^3), whereas Fig. 7 shows Qi of order 10^5 with the light off.

**Alternatives.** A change in the electromagnetic environment from mounting the fibre (nearby dielectric or changed enclosure), or a difference between cooldowns, could move all resonances; nothing in the paper excludes these. Stray light is a further possibility for part of the effect.

**Standard practice.** Thermometry at the sample stage and a temperature sweep would be normal (P-2, P-4).

**Strongest reading.** The resonances were 14 MHz lower after the fibre was installed. The cause is not established, and the data argue against heating of the aluminium film.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV-B; paper: Figs. 6, 7; C-001
- **Would settle it:** Report the stage temperature with and without the fibre, and sweep the temperature without the fibre to see whether f0 and Qi can both be reproduced.
- **Summary:** No temperature is reported, and the loss seen with the shift is far too small for thermal quasiparticles.

### A-06: Cost of existing readout electronics

**Check.** [9], [11] and [12] describe dedicated or custom-assembled readout hardware [C-005, C-006, C-007]; [11] stresses that it builds on open-source CASPER boards. A text search of the three arXiv versions found no statement of what fraction of a system's cost the electronics take. The hardware half of the sentence stands; the cost share is asserted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-006; C-007
- **Would settle it:** A source with cost figures.
- **Summary:** The cited works describe dedicated hardware but were not found to quantify cost.

### A-07: Photon energy against the gap

**Check.** hc/λ at 1550 nm is 0.800 eV. The gap of aluminium is below 1 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Summary:** 1240/1550 eV is 0.80 eV, far above any aluminium gap.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
