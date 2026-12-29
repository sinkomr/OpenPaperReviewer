# Group A: Range, instrument and processing

### A-01: Field and temperature range

**Claim (verbatim).** "extended for the first time up to 60 T and down to 1.4 K." (Abstract, p. 1)

**Internal evidence.** 60-T pulses are shown in Figs. 2-4 and 1.4-K data in Fig. S6 (negative polarity, two shots, lower signal-to-noise on the first).

**Literature.** The earlier work by part of the same group reports pulsed-field MOKE up to 43 T [C-001]. Two web searches in this run found no earlier Kerr measurement at 50-60 T. A search cannot exclude one.

**Alternatives.** None apply to a range statement.

**Standard practice.** The 1.4 K point is in liquid helium that boils during the first shot, which the caption of Fig. S6 states.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. S6; C-001
- **Summary:** Data to 60 T and at 1.4 K are shown; searches found no earlier pulsed-field Kerr work above 43 T.

### A-02: Sagnac rejects reciprocal birefringence

**Check.** The cited instrument paper states the design is immune to reciprocal effects such as linear birefringence [C-002]; the paper itself adds 'in principle'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** A property of the zero-area-loop Sagnac established in the cited instrument paper.

### A-03: Field-linear background

**Check.** The slope varies from -0.38 to -0.13 mrad/T between insertions (p. S2), which a sample property would not do. The setup paper finds a similar position-dependent slope, also with gold [C-001]. The paper says the fit may absorb a small intrinsic part. No reference mirror was measured in this work.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. S2, Fig. S2; C-001
- **Summary:** The slope changes on reinsertion and a comparable background appears with non-magnetic gold in the cited setup paper.

### A-04: Reflectivity nearly constant

**Claim (verbatim).** "the sample reflectivity exhibits only minute variation across the transition" (p. 3; Sec. S3, Fig. S3)

**Internal evidence.** Vm runs from about 0.301 V to 0.291 V (read from Fig. S3, ±0.001 V). The text states the assumption of constant optical coupling (p. S2). Vm also has abrupt steps near 47.6 T on the up-sweep, does not return to its starting value (0.295 V), and has small bumps near 15-16 T on the down-sweep, where the Kerr spikes are. These suggest the coupling is not perfectly constant.

**Literature.** Not applicable.

**Alternatives.** A change in coupling that offsets a change in reflectivity would be needed to hide a large one; nothing suggests that.

**Standard practice.** A separately normalized reflectance channel would separate the two.

**Strongest reading.** The returned amplitude stays within a few percent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3
- **Summary:** Interference amplitude changes by a few percent; separating coupling from reflectivity assumes constant coupling.

### A-05: Spectral change excluded

**Claim (verbatim).** "indicating that the observed MOKE anomaly cannot be attributed to spectral changes" (p. 3)

**Internal evidence.** The only evidence is the small variation of Vm at 1550 nm. The Kerr angle depends on the off-diagonal conductivity as well as on the diagonal one, which the paper's introduction says (p. 1).

**Literature.** Fe2Mo3O8 has tetrahedral-site d-d excitations near 3500 cm^-1 (about 0.43 eV) [C-003], so 0.8 eV lies in a region where site-resolved transitions can matter. That source says octahedral-site excitations usually lie higher.

**Alternatives.** A shift or reshaping of a magneto-optically active transition can change σxy strongly with little change in reflectivity. Nothing in the paper excludes it. Sec. S3 itself words the conclusion more weakly ('disfavors').

**Standard practice.** A second wavelength, or ellipticity as well as rotation.

**Strongest reading.** A spectral change large enough to move the reflectivity at 1550 nm by much more than a few percent is disfavoured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3, Sec. S3
- **Would settle it:** Kerr angle and ellipticity at two or more photon energies through the transition.
- **Summary:** A small change in single-wavelength reflectivity does not bound the off-diagonal spectrum that sets the Kerr angle.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
