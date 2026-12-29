# Group F: Wavelength dependence

### F-01: Crossover from blueshift to redshift

**Check.** Figs. 1d, 3 and S7 show blue at 7550 and 6885 nm, red-then-blue at 6200 nm for higher orders, and red only at 5625 nm, the last qualitatively like the redshift reported at 0.263 eV [C-001]. At 6200 nm HH7 stays red, so "pure" refers to the two end points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1d, 3, S7; C-001
- **Summary:** Crossover is shown in extracted shifts and raw spectra.

### F-02: Why longer wavelengths favour the blueshift

**Claim (verbatim).** "longer wavelengths pack fewer optical cycles into the envelope, resulting in a substantially larger variation of the electric field from one half-cycle to the next. This enhances the nonadiabatic phase accumulation on the rising edge of the pulse" (p.6)

**Internal evidence.** In Eq. S20 the shift is (dθ/dI)(dI/dt). At a fixed 100 fs envelope, dI/dt does not depend on the carrier wavelength; a half cycle is longer, so the change per half cycle is larger, but the frequency shift is a rate. A wavelength dependence can enter through dθ/dI (longer excursions), which the sentence does not invoke. Fig. S20 does show, in a single-particle model at constant dephasing and three photon energies (0.16–0.22 eV), a chirp that grows as the photon energy falls. That supports the outcome (larger nonadiabatic chirp at longer wavelength), not the stated reason. No ED run varies wavelength, and the change of the competing redshift and of carrier yield with wavelength is asserted.

**Alternatives.** Free-carrier phase modulation also grows with wavelength (B-01); longer excursions raise dθ/dI.

**Standard practice.** P-18.

**Strongest reading.** The calculated nonadiabatic chirp grows with wavelength (Fig. S20); why the balance with redshift crosses over has not been calculated at the experimental wavelengths.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. S20, Figs. S20, S33
- **Would settle it:** ED or calibrated model runs at the four experimental wavelengths separating gating, gap change and drive phase.
- **Summary:** A larger chirp at longer wavelength is simulated, but the stated reason does not follow and the crossover balance is untested.

### F-03: Ė/E term implies wavelength dependence

**Claim (verbatim).** "the latter term also indicates that the nonadiabatic phase generally accumulates more rapidly with longer driving wavelengths and shorter pulse durations" (SI 15.1)

**Internal evidence.** The "latter term" is Ė/E of the envelope in Eq. S20. It scales inversely with pulse duration and contains no carrier wavelength.

**Literature.** The cited gas experiments report the dependence on pulse duration; their abstract reports no wavelength dependence [C-005].

**Strongest reading.** The term implies larger shifts for shorter pulses; wavelength enters only through dθ/dI.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. S20; C-005
- **Would settle it:** State the wavelength scaling of dθ/dI.
- **Summary:** The named term has no wavelength dependence.

## Group F summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
