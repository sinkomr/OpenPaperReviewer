# Group A

### A-01: Radial texture that lets waves loop

**Claim (verbatim).** "The particle's stray field induces a radially symmetrical magnetization landscape, which allows spin-waves to loop around." (Abstract, p.1)

**Internal evidence.** Fig. 1(c) shows a simulated radial in-plane magnetization; Fig. 1(d) gives the field of the sphere. A point-dipole check (calculation, this review: µ0Mr = 0.72 T, radius 35 µm, z taken as the film-to-sphere gap) gives an in-plane maximum of 5.8 mT at r = 57 µm for z = 80 µm, against 5.6 mT in Fig. 1(d): the curves are consistent with a uniform vertical magnetization. Looping is shown in the simulation (Fig. 4a).

**Literature.** Magnetostatics of a uniformly magnetized sphere is textbook material; no outside source is needed for the symmetry.

**Alternatives.** A real particle that is off-axis, tilted or not spherical would give a distorted texture. In Fig. 2(b) S11 peaks near 1.04 GHz and S22 near 0.95 GHz at the same height, so the two antennas of the 90° device do not see the same local field; the paper does not comment. Fig. 3(b) shows matched S11 and S22.

**Standard practice.** A measured field map or a centring criterion would normally be shown (P-2); the GMR data are in the missing supplement.

**Strongest reading.** For an ideal centred sphere the texture is radially symmetric and, in simulation, waves travel round it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(c,d), 4(a)
- **Summary:** Symmetry follows from magnetostatics and looping appears in the simulation; the real particle's symmetry is not shown.

### A-02: Symmetry of the real particle

**Claim (verbatim).** "This initialization of the microsphere's magnetization ensures a rotational symmetry of its static stray field with sufficient intensity to create a radial magnetization profile in the YIG film when approached sufficiently close." (p.2)

**Internal evidence.** The paper states saturation at 2.1 T and GMR gauging; no gauging result is shown.

**Literature.** [36] is a sensor paper and cannot show this particle's field; [37] is a placeholder.

**Alternatives.** Shape or easy-axis irregularities of a powder particle, tilt of the needle. The S11/S22 offset in Fig. 2(b) (about 0.09 GHz, roughly 1 mT by the DE slope of about 0.08 GHz/mT) points to an asymmetry in position or field in the 90° device (calculation, this review).

**Standard practice.** A field map or the GMR traces would be expected (P-2).

**Strongest reading.** The particle was saturated; its symmetry is not documented in the material available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b); supplement Sec. I not supplied
- **Would settle it:** The GMR map of the particle and the sphere's lateral position and tilt during the measurements.
- **Summary:** The evidence is in supplementary material that was not supplied.

### A-03: No transmission in a uniformly magnetized film

**Claim (verbatim).** "It is important to note that no spin waves are transmitted between such staggered antennas when the YIG film is homogeneously magnetized" (p.2)

**Internal evidence.** Only an argument about the radiation pattern is given. The no-particle traces in Figs. 2(b) and 3(b) were taken with no external field, so the film was in its remanent state, not uniformly magnetized.

**Literature.** No source is cited. Anisotropic spin-wave dispersion can send emission off the antenna normal (caustic beams; background knowledge, no source opened), so a geometric argument alone is not decisive.

**Alternatives.** A uniform bias could still couple the antennas weakly through diffraction or caustic beams.

**Standard practice.** A uniform-field control would separate 'a bias field is needed' from 'a rotating texture is needed' (P-3).

**Strongest reading.** Without the particle, no transmission is seen in the measured band.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2; Figs. 2(b), 3(b)
- **Would settle it:** VNA transmission for both devices under a uniform in-plane field over the same frequency range.
- **Summary:** The statement is argued, not measured; the control shown is a zero-field one.

### A-04: Antenna wavevector response

**Check.** Asserted; antenna widths and gaps are not given. 2π/0.59 = 10.6 µm agrees with the quoted wavelength of about 10 µm, and the broad S11 in Fig. 2(b) is compatible.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2
- **Would settle it:** Antenna dimensions and the computed current-density spectrum.
- **Summary:** Antenna cross-section and computed excitation spectrum are not given.

### A-05: Earlier steering methods cannot close a path

**Claim (verbatim).** "Nevertheless, these demonstrations offer a limited range for bending the spin waves propagation, therefore not suitable to circulate spin waves onto a closed path." (p.1)

**Internal evidence.** Literature statement.

**Literature.** [29] reports a 90° turn in a designed magnetization landscape in a corrugated waveguide [C-004], which agrees with the paper's description. [33] and [34] were not opened.

**Alternatives.** A 90° turn element could in principle be repeated four times; no source shows that it cannot.

**Standard practice.** Not applicable.

**Strongest reading.** The cited demonstrations bend spin waves by limited angles and do not show a closed path.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** A source or estimate showing why the turn elements cannot be cascaded into a loop.
- **Summary:** Limited angles were shown; 'not suitable' for a closed path is not demonstrated.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
