# Scrutiny, group A: Geometry, calibration and samples

### A-01: LaB6 azimuthal check

**Claim (verbatim).** "The absence of artificial azimuthal shifts from the detector geometry and caking procedure was verified using a LaB6 powder reference" (Methods, p. 3; SI S1)

**Internal evidence.** Fig. S1b shows a flat q111(Phi), so the refined geometry and caking add no azimuthal dependence for that image. S1 states a sample-detector distance of 15 cm; Methods states 120 mm for the measurements.

**Literature.** No outside source needed.

**Alternatives.** A sample-height or beam-centre offset of the film would not appear in a capillary calibration. The flat dark profile of the 5% Cr film on sapphire (Fig. 2c, range about 0.001 1/A) and the change of the V2O3 profile with delay argue against a large instrumental term.

**Standard practice.** A calibrant at the measurement distance and geometry, or a strain-free film reference (P-3, P-4). The Cr film is a useful internal null that the paper does not use as one.

**Strongest reading.** The integration procedure is free of azimuthal bias for a calibrant at 15 cm; the measurement geometry is checked only indirectly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 2; SI S1 p. 14; Fig. 2c
- **Would settle it:** A calibrant image at 120 mm with its Phi dependence, or a statement that 15 cm is a typo.
- **Summary:** The LaB6 image shown was taken at 15 cm, not the 120 mm used for the data, in a capillary.

### A-02: Sector to orientation mapping

**Check.** Since q110 is perpendicular to c, at Phi=0 c lies in the substrate plane. For q at angle Phi, the c axis can lie anywhere on the circle normal to q, giving basal-plane tilts from 90-|Phi| to 90 degrees; on average it is closer to parallel than in the OP sector. The averaged nature of this is judged in A-03 and A-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** Geometry: at Phi=0 all diffracting grains have c in-plane; at large |Phi| basal planes are on average tilted toward the substrate.

### A-03: Azimuth isolates grain families

**Claim (verbatim).** "Using azimuthand time-resolved X-ray diffraction, we isolate grain families by orientation and directly measure the anisotropic response of the hexagonal basal-plane lattice (aH,bH ) via the (110)H reflection." (Introduction, p. 2)

**Internal evidence.** The anisotropy of q110 with Phi is measured. A (110) reflection fixes only that q is perpendicular to c. For q at angle Phi from the surface normal the angle beta between c and the normal obeys cos(beta) = cos(chi) sin(Phi), with chi free. At |Phi|=60 the sector therefore mixes basal-plane tilts from 30 to 90 degrees; at 90 from 0 to 90 degrees. No texture data are shown that would narrow this.

**Literature.** Azimuth- or tilt-resolved diffraction is an established route to film stress and needs a grain-interaction model [C-012, abstract only]. That each sector averages over several grain orientations follows from the geometry above, not from that source.

**Alternatives.** A strong fibre texture could narrow the mix, but c parallel to the normal would give no (110) intensity at Phi=0, and no pole figure or I(Phi) is shown.

**Standard practice.** Report texture and interpret q(Phi) as strain along q (P-11).

**Reply from the paper.** Methods pp. 3-4 say only that the OP sectors "mainly probe" basal-perpendicular families and the IP sectors families "closer to parallel". With that qualification the comparisons between sectors (B-05, E-08, E-09) stand for sector averages, so this is a correction of wording, not a narrowing of a conclusion.

**Strongest reading.** The paper measures the lattice spacing along different directions relative to the substrate, which is anisotropic; sectors other than Phi=0 are mixtures of grain orientations, so their values are averages and not the response of one clamped family.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c; Methods p. 3; C-012
- **Would settle it:** A pole figure or (110) intensity versus Phi, and a strain-tensor (sin^2 psi type) analysis with the grain average over the free rotation about q.
- **Summary:** Phi fixes the direction of the measured d-spacing, not the grain's basal-plane orientation, except at Phi=0.

### A-04: Basal plane at Phi=90

**Claim (verbatim).** "For Φ → ±90◦, the (aH,bH ) basal plane is parallel to the substrate plane and is therefore directly coupled to the interface." (Results, p. 5; Fig. 3c caption)

**Internal evidence.** (110) planes contain c. With q in the substrate plane, c may point along the surface normal (basal parallel, as sketched) or along the other in-plane direction (basal perpendicular) or anything between: cos(beta) = cos(chi). The sketch shows one member of this set.

**Literature.** Follows from crystallography; no source needed.

**Alternatives.** The statement would hold only for grains with c along the normal; the paper shows no texture that restricts the film to them.

**Standard practice.** State the distribution of orientations in each sector (P-11).

**Strongest reading.** Basal-parallel grains contribute only near Phi=90, so that sector has on average more basal-plane-to-substrate coupling than Phi=0. The measured sectors stop at 80 (60 at low T), so no conclusion needs the limit as written; the Fig. 3d curves for 90 degrees describe one orientation, not the sector.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c; Methods p. 3
- **Would settle it:** Texture measurement, or rewording to say that basal-parallel grains are a subset of the 90-degree sector.
- **Summary:** q110 in-plane allows any c direction normal to q, including basal planes perpendicular to the substrate.

### A-05: Thickness dependence

**Check.** Fig. S2 shows profiles differing by about 0.001 1/A against an anisotropy of about 0.007. Two films, one per thickness, support the bounded statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2
- **Summary:** 100 and 280 nm films give nearly the same concave profile.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
