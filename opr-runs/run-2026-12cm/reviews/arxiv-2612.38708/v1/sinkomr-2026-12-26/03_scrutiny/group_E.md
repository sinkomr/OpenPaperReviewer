# Group E: Mechanism

### E-01: one sub-bandgap mechanism for both sources

**Claim (verbatim).** "The similar damage behavior observed under both the broadband D2 lamp and the 297 nm CW laser points to a common sub-bandgap excitation mechanism." (Sec. IV, p. 5)

**Internal evidence.** The support is that both sources lower VUV transmission at 300 K. No defect spectrum or dose law is compared, and the laser crystals were not cleaned.

**Literature.** Not addressed by an opened source.

**Alternatives.** Surface films under both sources; different absorption routes (the lamp includes photons below 125 nm that CaF2 absorbs strongly, the laser does not).

**Standard practice.** P-14.

**Strongest reading.** Both sources can be followed by VUV loss at 300 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, p. 5
- **Would settle it:** Compare color-center absorption spectra and dose dependence for the two sources.
- **Summary:** Similar-looking transmission loss does not identify a shared mechanism.

### E-02: multiphoton excitation negligible

**Check.** Two 297 nm photons give 8.35 eV, below the 11.8 eV gap, so three would be needed at about 3 kW/cm2 (220 mW in 100 µm); a lamp is far weaker still.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the photon energies and low intensity.

### E-03: H-center migration from transport calculations

**Claim (verbatim).** "Transport calculations indicate that this migration is strongly reduced below roughly 180 K [27], keeping H-centers largely confined within the irradiated spot over typical experimental timescales." (Sec. IV, p. 4)

**Internal evidence.** Only the thesis [27] is offered. It could not be opened here, nor could [23]. Order-of-magnitude check with the paper's 0.27 eV, an assumed attempt rate of 10^13 /s and a 0.27 nm jump: at 180 K the jump rate is 10^13 × exp(-17.4) = 3×10^5 /s, D = a^2 rate/6 = 3×10^-11 cm2/s, and the diffusion length in 20 h is sqrt(6Dt) = 40 µm. That is inside the 1 mm lamp spot and comparable to the 100 µm laser spot.

**Literature.** [23] and [27] not accessed [C-012, C-013]. A preprint on CaF2 charge centers states that they are known to be mobile above 170 K [C-014].

**Alternatives.** The assumed barrier or prefactor may differ; a factor of 100 in rate changes the length by 10.

**Standard practice.** P-15.

**Strongest reading.** With the quoted barrier, H centers at 180 K stay within a millimetre-sized spot over a run, while still jumping very often.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. IV; C-012; C-013; C-014
- **Would settle it:** The calculation itself: barrier, prefactor, traps and the resulting length against temperature.
- **Summary:** The cited calculation is in a thesis that could not be read.

### E-04: protection by immobilized H centers

**Claim (verbatim).** "We attribute this protection to the thermal immobilization of interstitial H-centers, which promotes local recombination with F-centers" (abstract, p. 1)

**Internal evidence.** No F or H center, luminescence, annealing step or temperature series through an onset is measured. The abstract speaks of immobilization; the discussion of confinement. By the estimate at E-03 an H center at 183 K jumps of order 10^5 times a second, so it is mobile, though it may not leave a large spot. For the 1 mm lamp spot the same numbers give a diffusion length at 300 K of about 1.2 mm in 20 h, comparable to the spot, so out-diffusion predicts only a weak contrast there, although damage at 300 K is large. For the 100 µm laser spot the contrast (about 1.2 mm against 40 µm) agrees with the paper's picture.

**Literature.** [39], by an overlapping group, pictures F–H recombination and migration slowing on cooling [C-006]; it does not test this mechanism for transmission damage.

**Alternatives.** Temperature-dependent surface photochemistry; annealing on warm-up; impurity trapping of one partner. None is tested.

**Standard practice.** P-14, P-15.

**Strongest reading.** Frozen H-center diffusion is a reasonable hypothesis for a temperature effect.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; C-006; C-014
- **Would settle it:** Measure color-center absorption in situ against temperature and during warm-up, and find whether the onset follows the H-center mobility.
- **Summary:** The mechanism is asserted from the literature picture; nothing in the experiment tests it, and the rate estimate sits uneasily with 'immobilization'. Not counted as headline: the measured temperature contrast does not depend on it.

## Group E summary

- Verdicts: 1 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: E-04 headline set to no
