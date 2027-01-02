# Phase 3: Group C, Intensity winding

### C-01: Inside/outside switch

**Check.** Figs. 2(c) and (e) show it clearly: at 14 meV the intensity lies outside the central zone near its corners, at 10 meV inside. Axis note: the corners sit at about (0.29, 0.5) and (0.58, 0) on the plotted axes, while K = (1/3, 1/3) is at H = 0.33; the horizontal axis labelled [H,H] appears to be scaled by sqrt(3) from true [H,H] units. This does not change the pattern.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c-e)
- **Summary:** Raw constant-energy maps show the intensity switching sides across the gap.

### C-02: 12 and 10 meV in the text

**Check.** The sentence contrasts energies above and below the gap, but 12 meV is the gap energy. Figs. 2(c), (e) and the preceding sentences show that 14 meV is meant.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. III B, Fig. 2(c-e)
- **Would settle it:** A corrected sentence.
- **Summary:** 12 meV should read 14 meV.

### C-03: Energy labels of Fig. 2(f, g)

**Claim (verbatim).** "(f) and (g) Intensity maps near K-point at 10 meV and 14 meV, respectively" (Fig. 2 caption, p. 3)

**Internal evidence.** The image in panel (f), labelled 10 meV, reproduces, to within resampling, the neighbourhood of the top-right zone corner in panel (c), labelled 14 meV. Panel (g), labelled 14 meV, reproduces panel (e), labelled 10 meV. After rescaling, (f) correlates with (c) at 0.97 and with (e) at 0.25; (g) with (e) at 0.97 and with (c) at 0.63. See figures/fig2_panels.png. The curve labels in (h) agree with (c, e). The acoustic branch is strong inside the first zone (Figs. 2(a), (e)), which favours the labels of (c) and (e).

**Literature.** The 1 + cos / 1 - cos form of the two branches [C-004] agrees that the two energies have opposite patterns.

**Alternatives.** Panels (f, g) could be at another equivalent K point, but then (f) would not be expected to coincide with (c) in detail.

**Standard practice.** Labels must identify the data (P-8).

**Strongest reading.** Panels (f, g) carry each other's energy labels (or (c, e) do).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(c), (e), (f), (g)
- **Would settle it:** Replotting the four panels from the reduced data with their energies.
- **Summary:** Panel (f) shows the 14 meV data of panel (c), and (g) the 10 meV data of (e).

### C-04: Location of panels (f, g)

**Check.** The corner drawn in (f, g) is at (0.29, 0.5) on the plotted axes. That is the point (-1/3, 2/3), or its partner, only if the [H,H] axis is read as scaled by sqrt(3); in true [H,H] units it would be at 0.17.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c-g)
- **Would settle it:** Axis labels with correct units.
- **Summary:** The panels are at a zone corner, but the [H,H] axis is not in the units its label implies.

### C-05: Cosine profiles with a phase shift

**Claim (verbatim).** "The angular profiles at 10 meV and 14 meV are approximately described by cosine functions with a clear phase shift" (Sec. III B, p. 4, Fig. 2(h))

**Internal evidence.** Fig. 2(h) shows two roughly sinusoidal, nearly opposite profiles. Values read from the figure and refitted here give maxima at about 343 and 144 deg (difference about 200 deg), relative modulation 0.54 and 0.59, and rms residuals 2.1 and 1.3 on a mean of 11-13. The paper says the errors are smaller than the symbols, so the residuals exceed the errors. No phases, amplitudes or fit quality are given.

**Literature.** For two branches the expected form is 1 +/- cos(theta) [C-004]. For a gapped cone the modulation is reduced to v q / E = sqrt(1 - (D/dE)^2): with half-gap D = 1.3 meV and dE = 2 meV from the centre this is 0.76, above the 0.54-0.59 seen, as expected if resolution also smears it.

**Alternatives.** A cos-like angular modulation can also come from a ring not centred on the Dirac point, or from the form factor and L integration. The opposite sign at the two energies on the same ring argues against these.

**Standard practice.** Quote phase and amplitude with uncertainties, and show the gap-energy profile (P-9, P-11).

**Strongest reading.** Two approximately sinusoidal profiles, shifted by roughly half a turn.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(h); C-004
- **Summary:** The phase reversal is plain; residuals are larger than the stated errors, so the cosine is only approximate, as worded.

### C-06: Definition of the winding angle

**Claim (verbatim).** "(h) Intensity as a function of winding angle (θ) extracted from the data in (f) and (g), where the winding angle is defined in panel (f)." (Fig. 2 caption, p. 3)

**Internal evidence.** Panel (f) draws theta counter-clockwise from a dotted line at about 30 deg to the horizontal. This review sampled the panel images on a ring of radius about 0.1 r.l.u. (colour scale inverted; saturation at 8 limits accuracy). With the drawn definition, the profile of the (f) image correlates with the orange curve of (h) at only 0.55. With theta counted from the vertical, or clockwise from the dotted line, the correlation is about 0.9.

**Literature.** Expected phase origin is the Gamma-K line [C-004], at 60 deg in this plot.

**Alternatives.** The difference could lie in the ring radius or centre used by the authors; radii 0.08-0.11 were tried with the same result.

**Standard practice.** State origin and sense of the angle so the phase can be compared with theory (P-11).

**Strongest reading.** Panel (h) comes from data like those of (f, g), with an angle convention that differs from the arrow drawn.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(f), (h)
- **Would settle it:** The authors' extraction code or a table of ring intensities against angle.
- **Summary:** The angle in Fig. 2(h) does not appear to follow the origin and sense drawn in Fig. 2(f).

### C-07: Direct evidence for Dirac character

**Claim (verbatim).** "This phase shift demonstrates the winding of the magnon spectral weight around the K-point and constitutes direct neutron-scattering evidence for the Dirac character of the magnon excitation in CrI3 ." (Sec. III B, p. 4)

**Internal evidence.** The evidence is the reversal of the angular intensity between 10 and 14 meV, visible in the unprocessed-looking maps 2(c, e) independently of the labelling slips in (f-h).

**Literature.** A two-sublattice Dirac cone gives intensity 1 +/- cos(theta), opposite in the two branches [C-004]. The same signature was used in CoTiO3 and CrBr3 [C-009, C-007].

**Alternatives.** The pattern is a property of the two-sublattice phase; it is not produced by sample artefacts. It is also present with a mass term away from the gap, so it does not by itself show the cone is massless.

**Standard practice.** Quantitative comparison with a resolution-convolved spin-wave model would strengthen it (P-11). This is optional for the qualitative claim.

**Strongest reading.** The data show the sublattice-phase winding expected for (gapped) Dirac magnons.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c), (e), (h); C-004
- **Summary:** The opposite angular patterns above and below the crossing are the expected Dirac-magnon signature.

### C-08: The winding feature is resolved

**Claim (verbatim).** "we uncover the magnon winding feature around the K-point of the hexagonal Brillouin zone, a key signature of Dirac magnons." (Abstract; Sec. V)

**Internal evidence.** Figs. 2(c-e) show it at all visible zone corners with good statistics.

**Literature.** No earlier angular analysis for CrI3 was found among the sources opened or in one web search; ref. 15 shows lower-resolution maps at 10 and 14 meV.

**Alternatives.** None that would reverse between the two energies.

**Standard practice.** One technique, one sample assembly, several equivalent corners (C-EVIDENCE).

**Strongest reading.** The paper resolves the intensity winding at K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c-e)
- **Summary:** The winding is clearly visible in the constant-energy maps.

### C-09: Topological nature

**Claim (verbatim).** "These results provide previously missing information on the magnon spectrum of CrI3 and further consolidate the topological nature of its spin excitations." (Abstract, last sentence (topology part); also Sec. III B)

**Internal evidence.** The only topology-related observation is the winding. Nothing measures a Berry curvature, Chern number, sign of the mass at K and K', or edge mode.

**Literature.** Elliot et al. call the winding a direct measurement of the topology of nodal Dirac wavefunctions [C-009]; that applies to the winding number around a node. For a gapped cone H = v(qx sx + qy sy) + D sz, the intensity above and below is 1 +/- (v q/E) cos(phi - phi0), which does not contain the sign of D (derivation in 05_methods.md, Topic 3).

**Alternatives.** A sublattice-staggered mass, of the same sign at K and K' (topologically trivial), would give the same maps as a Dzyaloshinskii-Moriya mass, of opposite sign at K and K' (topological). Inversion symmetry argues against the trivial case, and refs. 15 and 17 model the gap with a topological term, but neither comes from the winding.

**Standard practice.** Topological gapped bands are usually argued from a fitted Hamiltonian and computed Chern numbers, or from edge or thermal Hall measurements (P-4).

**Strongest reading.** The data confirm the two-sublattice Dirac-cone phase structure, which is a prerequisite for, not a test of, the topological nature of the gapped bands.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: abstract, Sec. IV; C-009
- **Would settle it:** A measurement sensitive to the sign of the gap term, or a statement limiting the claim to the node winding.
- **Summary:** The winding shows the Dirac pseudospin phase but cannot tell a topological gap from a trivial one.

### C-10: Sample quality was crucial

**Claim (verbatim).** "The improved sample quality achieved here is crucial for resolving this subtle momentum-dependent signature, which is not available in previous experiments [15, 17]." (Sec. III B, p. 4)

**Internal evidence.** No comparison shows the winding failing at larger mosaic.

**Literature.** Ref. 15 already shows maps at 10 and 14 meV (17 deg mosaic, lower resolution, no angular analysis) [C-001]; ref. 17 used 8 deg mosaic [C-002].

**Alternatives.** Resolution mode, counting time and sample mass could equally explain the clearer pattern. Estimate: 8 deg mosaic at |K| = 0.61 A^-1 is a 0.085 A^-1 FWHM arc, or sigma of 0.36 rad on a ring of radius 0.10 A^-1, which reduces a cos(theta) modulation only by exp(-0.36^2/2) = 0.94 (tangential blur only).

**Standard practice.** A resolution simulation at the two mosaics (P-6).

**Strongest reading.** Lower mosaic helps; it is not shown to be necessary.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III B; C-001; C-002
- **Would settle it:** Simulated maps convolved with 3.8 and 8 deg mosaic.
- **Summary:** No test shows the improved mosaic was needed, and a simple estimate suggests 8 degrees would keep most of the modulation.

### C-11: Independent of a gap

**Check.** For the gapped cone the modulation is v q/E, nonzero for any q > 0, and reduced near the gap edge (05_methods.md, Topic 3). The winding therefore persists with a gap.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004; paper: Sec. III B
- **Summary:** Follows from the two-level model for any energy away from the crossing.

### C-12: Winding seen elsewhere

**Check.** CoTiO3 [C-009], CrBr3 [C-007] and Gd [C-011] sources report it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-009; C-007; C-011
- **Summary:** The cited works report intensity winding.

### C-13: Gap debate in CrCl3 and CrBr3

**Check.** Cai et al. report an apparent gap in CrBr3 [C-012], Nikitin et al. find none [C-007] and Do et al. discuss extrinsic gaps with CrCl3 [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-012; C-007; C-005
- **Summary:** The cited works disagree about gaps as stated.

## Group C summary

- Verdicts: 7 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05, C-07, C-08
- Registry changes made in this phase: none
