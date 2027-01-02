# Phase 3: Group A, Samples, strain delivery and constants

### A-01: Remote geometry

**Check.** The geometry is shown. A Gaussian-beam estimate by this review (w0 = 1.1 µm, lambda/n = 0.45 µm, Rayleigh range 9 µm, spot grows about 19 times over 170 µm, Ti transmission a few per cent) gives below 0.01 mJ/cm2 at the film, consistent with S7. Probe heating of the film is not estimated (P-4), which does not affect this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Geometry is as described and pump leakage is negligible by estimate.

### A-02: Magnetic state at 5 K

**Claim (verbatim).** "The Mn₃.₀₅Sn₀.₉₅ films investigated in the present study exhibit a low-temperature incommensurate magnetic state at T = 5 K." (Results, Experiment, p. 4)

**Internal evidence.** No magnetization or transport data on the films used.

**Literature.** Gas et al. [C-002] report that films with x = 0.10 enter an incommensurate state near 150 K and that the transition is suppressed above x of about 0.13. A film with x = 0.05 is expected to be incommensurate at 5 K.

**Alternatives.** Composition error or disorder could move the transition; nothing on these films excludes it.

**Standard practice.** M(T) on the same growth batch would be normal (P-7); it is optional because no conclusion depends on the phase.

**Strongest reading.** Films of this nominal composition are expected to be incommensurate at 5 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** M(T) of the two films used.
- **Summary:** Expected from the published phase diagram; not measured on these films.

### A-03: Picosecond-steep injected pulses

**Claim (verbatim).** "picosecond-steep acoustic pulses are injected into 20- and 30-nm-thick Mn3Sn kagome semimetal layers by photoexcitation of an acoustic transducer" (Abstract)

**Internal evidence.** Fig. 2a shows onsets that advance with fluence (about -15 to -35 ps) and lead-trail groups about 40 ps apart, which establishes nonlinear propagation and arrival. The ~1 ps edges come only from the 1D KdV-Burgers simulation (Fig. 1a). The measured rotation spectrum reaches noise near 0.3 THz (Fig. S9).

**Literature.** Soliton formation in MgO is reported by Singhsomroje and Maris [C-006], read as an abstract.

**Alternatives.** Edges could be broader than simulated: interface roughness, the Ta/W layers, and diffraction. For a 1.1 µm source radius and 50-100 nm acoustic wavelengths the Rayleigh range pi a^2/lambda is about 40-80 µm, shorter than the 170 µm substrate, so a 1D model omits diffraction. None of these is tested.

**Standard practice.** The waveform is usually checked with a reference detector or a fit to a signal whose optics are known [C-010] (P-11).

**Strongest reading.** An N-shaped strain packet with structure on a few-picosecond scale reaches the films.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, Fig. 2a, Fig. S9
- **Would settle it:** Measure the strain waveform on a reference film (for example Al or Ti) grown on the same MgO substrate, at the same spot sizes and fluence.
- **Summary:** Pulse arrival and nonlinear steepening are seen; picosecond steepness is simulated, not measured.

### A-04: Edge duration

**Claim (verbatim).** "The durations of the leading and trailing edges decrease to ~1 ps and coherent phonon wave packet reaches the THz frequency range." (Results, Experiment, p. 4)

**Internal evidence.** Fig. 1a shows ~1 ps edges in the simulation. No measurement resolves them.

**Literature.** Consistent in kind with soliton propagation in MgO [C-006].

**Alternatives.** Diffraction and interface scattering would lengthen the edges; not modelled.

**Standard practice.** State it as a simulated value (P-11).

**Strongest reading.** The 1D simulation predicts ~1 ps edges.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, p. 15
- **Would settle it:** An independent waveform measurement.
- **Summary:** A result of the 1D simulation, stated as fact; not observed.

### A-05: Terahertz phonons

**Claim (verbatim).** "Picosecond photoelastic response to terahertz coherent phonons in kagome semimetal Mn3Sn" (Title)

**Internal evidence.** S8 states that the spectral components of the photoelastic response are "predominantly confined to frequencies below approximately" 0.3 THz, and Fig. S9 shows the gray spectrum at the noise level above that. The paper itself says a 30 nm layer "covers only the sub-THz range" (p. 10).

**Literature.** Detection to about 3 THz has been shown with atomically thin sensors [C-007], which is what terahertz detection looks like.

**Alternatives.** Higher frequencies may be in the incident pulse but attenuated by the detection response; this is not shown.

**Standard practice.** Quote the measured bandwidth (P-12).

**Strongest reading.** A picosecond-resolved photoelastic response to sub-terahertz (up to about 0.3 THz) coherent phonons.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S9, p. 34
- **Would settle it:** A rotation spectrum with signal above noise near or above 1 THz.
- **Summary:** The detected response lies below about 0.3 THz.

### A-06: 40 ps separation

**Check.** Figs. 2a, c, d show lead and trail features about 38-40 ps apart, matching the scale bar and the simulated N-wave.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the measured group separation.

### A-07: Refractive index

**Claim (verbatim).** "give the values of the refractive indices nx ~ny ~0.6 + 3.0i, with an accuracy of approximately 10%, which does not exclude moderate anisotropy of the dielectric function" (Results, Analysis, p. 9; S9)

**Internal evidence.** Recomputing from Table S1 gives total deviations of 0.11 (x) and 0.09 (y); the text gives D_y = 0.83, evidently a typo, and then uses it to argue a residual of order 0.1. S9 gives ny = 0.6+3.1i where the main text and Methods give 3.0i. The S9 intervals are 0.3-1.0 for Re n, far wider than 10%; the 10% refers to |n|. The fourth interval is labelled nx where ny is meant. The paper states that Re n is weakly constrained in S9.

**Literature.** Ref. 53 reports ellipsometry of Mn3Sn(20)/MgO(110) films [C-003]; only the abstract was read.

**Alternatives.** Errors in Ta/W constants enter the extracted n and are not propagated.

**Standard practice.** Ellipsometry would constrain both parts (P-14).

**Strongest reading.** Im n = 2.8-3.2 (x), 2.9-3.3 (y) under the adopted tolerance; Re n uncertain by a factor of a few.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1, S9
- **Would settle it:** Ellipsometry on the same films at 525 nm.
- **Summary:** |n| is constrained to about 5-10%; Re n only to 0.3-1.0, and S9 has inconsistencies.

### A-08: Sound velocity

**Claim (verbatim).** "sound velocities sMgO = 9.96 km/s (calculated from the measured delay), sMn3Sn = 4.7 km/s [62,63]" (Methods, p. 16)

**Internal evidence.** The text gives tau_d about 7.5 ps for 30 nm (p. 10), which corresponds to 4.0 km/s; 30 nm / 4.7 km/s = 6.4 ps.

**Literature.** The film normal [1-100] lies in the kagome plane, so the longitudinal modulus is c11. Theuss et al. [C-001], Table I, give (c11+c12)/2 = 85.8 and (c11-c12)/2 = 50.8 GPa at 300 K, so c11 = 136.6 GPa and s = sqrt(c11/rho) = 4.2 km/s with rho = 7900 kg/m3 (4.3 with 7400). The value 4.7 is nearer the c-axis one, sqrt(165.3 GPa/rho) = 4.6 km/s. Ref. 63 is a catalysis study [C-008]; its abstract reports no velocity, and its full text was not read. The preprint of ref. 62 was read; its values are at 300 K, not 5 K.

**Alternatives.** Low-temperature stiffening or film strain could raise s; reaching 4.7 from 4.2 km/s needs a c11 about 25% higher.

**Standard practice.** Take the modulus for the propagation direction or measure the echo time (P-15).

**Strongest reading.** s is about 4.2-4.7 km/s, which changes simulated widths by about 10% and no conclusion.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-008
- **Would settle it:** A measured acoustic echo time in a thick film of the same orientation.
- **Summary:** The cited elastic constants give about 4.2 km/s for propagation along the film normal.

## Group A summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05, A-07
- Registry changes made in this phase: none
