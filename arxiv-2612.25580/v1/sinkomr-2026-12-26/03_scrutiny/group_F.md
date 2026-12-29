# Group F

### F-01: Simulated strain recovery below 0.1%

**Claim (verbatim).** "Simulated nanoparticle-containing structures with and without strains demonstrate strain recovery with a root mean square (RMS) error below 0.1%." (p. 13; Methods p. 17)

**Internal evidence.** Methods: undistorted RMS 0.064% (maximum 0.33%); distorted 0.083% "relative to the simulation transmission functions", with larger deviations from the analytic strain. Figure S6 was not supplied.

**Literature.** Depth-resolved strain from multislice ptychography is limited by depth resolution [C-004].

**Alternatives.** Experimental noise and damage layers are not in the simulation.

**Standard practice.** Noise floor at experimental dose (P-15).

**Strongest reading.** In simulation, NRR adds about 0.1% RMS error relative to what the reconstruction can contain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 13, 17
- **Would settle it:** Figure S6 and the simulated dose; error against the applied strain field.
- **Summary:** The error is quoted against the slice-averaged transmission function and at an unstated dose.

### F-02: Principal directions are radial and azimuthal

**Claim (verbatim).** "Locating the particle center … shows that the principal strain directions align with the radial and azimuthal directions." (p. 13, Fig. 5c, d)

**Internal evidence.** Fig. 5c,d show magnitudes only; the text says eigenvector angles were computed.

**Literature.** No outside source.

**Alternatives.** For a noisy field with a global offset, directions near the particle may not be radial.

**Standard practice.** Show the angle data (P-5).

**Strongest reading.** Asserted, not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c-d
- **Would settle it:** A quiver or angle map of the principal directions.
- **Summary:** No principal directions are shown.

### F-03: Matrix strain values around the particle

**Claim (verbatim).** "The two strains have opposite signs, averaging −0.1% (radial) and 1% (azimuthal) in the particle-containing slice, and reaching −0.5% and 1.1% at the particle boundary." (p. 13)

**Internal evidence.** Fig. 5f at 10 nm depth: about -0.31% at the boundary (read, +/-0.02); the -0.46% point belongs to the 10 nm minus 6 nm difference, and Fig. 5e reaches about -0.48% at 12-13 nm, below the slice named. An average radial value of -0.1% compares with the simulated RMS of 0.064-0.083% and maximum of 0.33%, and the paper says experiment is noisier. Both depth profiles share -0.23% at 4.2 nm radius, a feature as large as the particle signal. Azimuthal strain is never plotted as a profile. Calculation: a misfit field has azimuthal strain equal to minus half the radial one, so about +0.25% from the particle against the quoted 1.1%, of which 0.8% persists far away.

**Literature.** Depth-resolved strain by MEP has stated depth-resolution limits [C-004].

**Alternatives.** Scan and reconstruction distortion, bending, and the choice of near-surface reference (which the milled surfaces may strain) can all give few-tenths-percent fields (P-7, P-15).

**Standard practice.** Uncertainties and a control region.

**Strongest reading.** A radial compressive strain of order 0.3-0.5% near this particle below mid-depth, relative to the near-surface slices.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c-f; Methods p. 17
- **Would settle it:** Radial and azimuthal profiles with uncertainties, repeated for other reference slices and further particles.
- **Summary:** A few-tenths-percent radial signal appears; the averages sit near the noise floor and the azimuthal values are not plotted.

### F-04: Decay 6 nm from the particle

**Claim (verbatim).** "Although not monotonic, they decay to 0% and 0.8%, respectively, 6 nm from the particle." (p. 13)

**Internal evidence.** The radial axis of Fig. 5e,f ends near 5.7 nm and the boundary is near 2.2 nm, so "6 nm from the particle" can only mean from its centre.

**Literature.** None.

**Alternatives.** A wording slip.

**Standard practice.** Consistent definitions (P-11).

**Strongest reading.** The radial strain is near 0% at about 6 nm from the centre.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 5e-f
- **Would settle it:** State whether the distance is from centre or surface.
- **Summary:** The plotted range ends about 6 nm from the particle centre, under 4 nm from its surface.

### F-05: Above-below anisotropy from crystallography

**Claim (verbatim).** "But the difference in the radial strain above and below the nanoparticle also points to anisotropy, possibly arising from the crystallography of the nanoparticle relative to the matrix." (p. 13, Fig. 5e)

**Internal evidence.** The reference is near-surface slices and the paper reports a global strain that grows with depth.

**Literature.** None.

**Alternatives.** Reference asymmetry, bending, and a particle centre offset in depth. Not excluded; the paper says "possibly".

**Standard practice.** Vary the reference (P-15).

**Strongest reading.** The radial strain is larger below the particle than above it in this map.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 13, 17
- **Would settle it:** Reference slices taken from both surfaces, and several particles.
- **Summary:** The reference choice and depth-dependent global strain can produce the asymmetry.

### F-06: Far strain is preparation bending

**Check.** The only evidence cited is Figure S5, not supplied. The stated 0.2% global strain cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 13
- **Would settle it:** Figure S5 with a tilt-to-strain estimate.
- **Summary:** The PACBED tilt evidence is in Figure S5, not supplied.

### F-07: Difference isolates a particle strain

**Claim (verbatim).** "Accounting for these by considering difference between the strains in the slices reveals a smoothly decaying strain originating at the nanoparticle surface." (p. 14, Fig. 5f)

**Internal evidence.** Fig. 5f: difference falls from about -0.46% at the boundary to about 0 beyond 4 nm radius; it is smooth largely because the 6 nm and 10 nm curves coincide at large radius. About a third of the boundary value comes from the +0.15% of the 6 nm slice. An elastic sphere can give a positive in-plane radial strain in a slice off its centre at small radius, but for a 3.5-4 nm offset only about 0.01% (calculation), so that value is not accounted for.

**Literature.** None.

**Alternatives.** The 6 nm slice may itself carry particle strain, or differ by reconstruction noise or surface effects (P-7).

**Standard practice.** Repeat and error bars (P-15).

**Strongest reading.** In this dataset the 10 nm slice has extra negative radial strain within about 2 nm of the particle boundary compared with the 6 nm slice.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f
- **Would settle it:** The same subtraction for other slice pairs, references and particles, with uncertainties.
- **Summary:** The difference curve is smooth, but it is one pair of slices with an unstated uncertainty.

### F-08: Decay exponent 2.3

**Claim (verbatim).** "The radial decay is consistent with an inverse-power law, with an exponent of 2.3, close to the expected inverse-cube strains for inhomogeneities in linear elastic media" (p. 14, Fig. 5f)

**Internal evidence.** Refit of A r^-n + c to the eleven difference points visible in Fig. 5f (this review): all points with offset, n = 2.2, near the paper's 2.3; no offset, 3.7; first point dropped, 3.3; only r <= 4.2 nm with offset, 0.8. Adding 0.05% noise gives a 68% range of about 1.5-2.7. The caption mentions fits, but no curve is drawn. The paper says noise limits quantitative verification.

**Literature.** Inverse-cube strain around a spherical inclusion is standard elasticity (refs. 54, 55, not opened).

**Alternatives.** Many decaying forms fit eleven points over a factor 2.5 in radius.

**Standard practice.** Exponent with uncertainty (P-4, P-5).

**Strongest reading.** The difference strain decays with radius and is compatible with, but does not test, an inverse cube.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5f; p. 14
- **Would settle it:** Fit curve, offset, range and uncertainty; fits for further particles.
- **Summary:** Refitting the plotted points gives exponents from 0.8 to 3.7 depending on offset and range.

### F-09: Decay toward reference attributes strain to particle

**Claim (verbatim).** "This strain decays with depth toward the reference slice and can therefore be attributed to the nanoparticle structure." (p. 15 (local high strain marked in Fig. 5c))

**Internal evidence.** NRR uses near-surface slices as the reference, so any strain, from any source that varies with depth, tends to zero toward them. The decay therefore does not identify the particle as the source. The same applies to the radial strain that "drops sharply toward the reference slice".

**Literature.** None.

**Alternatives.** Depth-dependent bending or reconstruction distortion would decay the same way.

**Standard practice.** Independent reference (P-15).

**Strongest reading.** A local high-strain spot sits next to the particle and a fault; its position, not its depth trend, links them.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 15; Methods p. 17
- **Would settle it:** A reference independent of depth (for example a relaxed lattice away from all particles), or both surfaces as references.
- **Summary:** Strain measured relative to a reference slice must vanish at that slice.

### F-10: Azimuthal deviations are not reconstruction errors

**Claim (verbatim).** "These deviations are therefore not reconstruction errors but require informed interpretation." (Methods p. 17; p. 15)

**Internal evidence.** Ground-truth transmission functions binned to 1 nm show the same deviation from the analytic field, so it arises from projection within slices. That is a systematic error of the measurement as a strain measurement. Figure S6 was not supplied.

**Literature.** Consistent with depth-resolution limits [C-004].

**Alternatives.** None.

**Standard practice.** Carry it into the uncertainty (P-5).

**Strongest reading.** The deviation is not added by the iterative reconstruction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 17
- **Would settle it:** A forward-model correction or a stated systematic uncertainty on azimuthal strain.
- **Summary:** Matching the ground-truth slices clears the reconstruction, but the values remain biased relative to the true strain.

## Group F summary

- Verdicts: 0 Supported, 6 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-07
- Registry changes made in this phase: none
