# Group B: mode assignment and low-temperature spectra

### B-01: resonance positions

**Check.** Figs. 1a and S2 show peaks at 8.2, 12.5 and 20.5 meV and a broad band near 24 meV at 532 nm, with the weak 21.9 meV feature also visible at 785 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The peaks are visible in the raw spectra.

### B-02: E and A assignment

**Check.** Fig. S3 shows II and III in the co-circular spectrum and strongly suppressed in cross-circular, and I and IV the reverse, as the D3d selection rules in SI section 4 require. The Fig. S3 caption swaps the two panels' symmetries relative to the panel labels.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Selection rules and spectra agree; the caption is swapped.

### B-03: DFT underestimates but agrees

**Check.** Recomputed: 7.4/8.2, 11.5/12.5, 18.8/20.5 and 20.0/21.9 give -9.8, -8.0, -8.3 and -8.7 percent, with matching symmetries and order. The calculation omits any statement on spin-orbit coupling or spin direction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A uniform 8 to 10 percent underestimate with correct ordering.

### B-04: positions and linewidths agree with first principles

**Claim (verbatim).** "The positions and linewidths of the observed resonances for both samples are consistent with first-principles calculations." (p. 9)

**Internal evidence.** The Methods (p. 15) describe finite-displacement harmonic phonons for FM order only. A harmonic calculation gives no linewidth, no anharmonic calculation is reported, and no AFM calculation is reported. FM positions agree to within 10 percent (B-03).

**Literature.** Not applicable.

**Alternatives.** None needed: the comparison for linewidths and for the AFM sample does not exist in the paper.

**Standard practice.** Compare only computed quantities (P-14).

**Strongest reading.** The FM positions are within 8 to 10 percent of DFT values; the AFM positions are close to the FM ones.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 4, 9, 15; Fig. 1b
- **Would settle it:** anharmonic linewidth and AFM-order phonon calculations.
- **Summary:** No linewidths and no AFM phonons were calculated.

### B-05: no in-plane magnetic anisotropy

**Claim (verbatim).** "the polarization dependence remains isotropic, implying that Raman modes in the FM ordering have no in-plane magnetic anisotropy." (p. 4)

**Internal evidence.** Figs. 1c and S4 show intensities independent of the linear polarization angle at 8, 20, 30 and 40 K. This is a real null within the scatter, which the paper does not quantify.

**Literature.** The FM structure reported by neutrons has moments along [210], canted out of plane, which lowers the three-fold symmetry [C-006].

**Alternatives.** In parallel-polarized backscattering from the ab face, A1g intensity and the summed Eg doublet are angle independent in D3d (established selection rules; SI section 4). So isotropy is what the paramagnetic symmetry gives, and only a magnetic term could break it. A laser spot covering several in-plane domains would average such a term away. A term too small to resolve would look the same. Neither is excluded: domain size, spot size and the noise floor of the angular scan are not given.

**Standard practice.** State an upper limit on the anisotropy, and use a single domain or an aligning in-plane field (P-3, P-4).

**Strongest reading.** No angular dependence is resolved in this measurement.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, S4; C-006
- **Would settle it:** the same scan under an in-plane field of a few hundred mT, which aligns the domains [C-002], with a stated upper limit.
- **Summary:** A null is observed, but domain averaging or a small effect is not excluded.

### B-06: omega1 and omega2 as Eu electronic transitions

**Claim (verbatim).** "denoted ω1 and ω2, may be related to electronic transition from the Eu rare-earth element." (p. 4)

**Internal evidence.** The only evidence is that the bands appear in both circular configurations.

**Literature.** Santos-Cottin et al. list infrared-active Eu-symmetry phonons at 86 and 165 cm-1 (10.7 and 20.5 meV) [C-004].

**Alternatives.** Eu2+ has a half-filled 4f shell with zero orbital moment, so it has no crystal-field excitation near 10 or 24 meV (established atomic physics; no source opened). Other options are luminescence (omega2 is not seen at 785 nm on the FM crystal), a second phase or surface layer, or disorder-activated scattering. None is tested.

**Standard practice.** Move the excitation wavelength and check that the Raman shift is fixed (P-4).

**Strongest reading.** The origin of the two bands is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. S3
- **Would settle it:** excitation-wavelength dependence and the field and temperature dependence of both bands.
- **Summary:** No evidence points to an Eu electronic transition.

### B-07: weaker 785 nm signal from the fourth-power law

**Claim (verbatim).** "The intensities of these phonon resonances with 785 nm excitation weaken because the intensity of Raman scattering is proportional to the fourth power of the laser frequency in non-resonance Raman scattering [21]." (p. 3)

**Internal evidence.** (785/532)^4 = 4.7 would scale all modes alike. In Figs. 1a and S2, peak IV is comparable to III at 785 nm and barely visible beside it at 532 nm, so relative intensities change by a large factor.

**Literature.** Ref. [21] was not opened [C-010].

**Alternatives.** Wavelength-dependent (resonant) Raman matrix elements, penetration depth, detector and grating efficiency. Both photon energies exceed the 0.77 eV gap reported in [C-004].

**Standard practice.** Correct for instrument response before comparing wavelengths.

**Strongest reading.** Signals are weaker at 785 nm; the cause is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1a, S2
- **Would settle it:** response-corrected intensities at several wavelengths.
- **Summary:** Mode-dependent intensity ratios show that a common fourth-power factor is not the explanation.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
