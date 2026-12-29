# Group A: Method and instrument

### A-01: Focal spot size

**Check.** The size is compatible with a 60 nm outer-zone-width zone plate (diffraction limit about 1.22 × 60 nm = 73 nm, so it is at the small end); Fig. S1 was not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Fig. S1.
- **Summary:** Ptychography evidence is in the missing supplement.

### A-02: 65 nm resolution

**Claim (verbatim).** "we employ scanning X-ray diffraction microscopy (SXDM), with 65 nm resolution, to image the full lattice strain and rotation tensors" (Introduction, p. 3; Conclusion, p. 15)

**Headline flag.** No: the title and abstract say only "high-resolution", which survives; the 65 nm figure is in the introduction and conclusion.

**Internal evidence.** No edge-response or resolution test is shown. Numbers in the paper do not allow 65 nm in every direction (derivations):
1. Sampling: 70 nm step, so periods below 140 nm cannot be represented. Counted as half-period this is 70 nm, only marginally above 65 nm; the step alone is a weak objection.
2. Footprint at (0 0 12): 51/sin 36.6° = 86 nm to 58/sin 36.6° = 97 nm (the paper says "about 90 nm"); this direction is along the walls.
3. Across the walls, (-2 4 12) is taken at about 95° incidence, which smears by about 0.5 µm (A-03).

**Literature.** SXDM is reported at 200–800 nm typical resolution [C-001]; better is possible with a zone plate, so this is context only.

**Alternatives.** None needed.

**Standard practice.** A knife-edge or known sharp feature, or a stated resolution per direction (P-9).

**Strongest reading.** Probe of about 51 × 58 nm; lateral resolution no better than about 0.1–0.2 µm, and possibly about 0.5 µm across the walls for quantities that use (-2 4 12).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4, 6, 7; Fig. 1(b)
- **Would settle it:** A measured edge response across a wall for each reflection, with a finer step.
- **Summary:** The stated footprint (90 nm, along the walls) and the beam projection across them exceed 65 nm.

### A-03: No projection across walls

**Claim (verbatim).** "It has to be noted that this projection effect is absent in the direction perpendicular to the DWs for all three probed Bragg reflections, which is crucial for the outcome of this study." (p. 6)

**Internal evidence.** From the paper's a = 5.15 Å, c = 13.86 Å and 9 keV (λ = 1.3776 Å): d(-2 4 12) = 0.8597 Å, θ_B = 53.24°, angle of q from the surface normal 41.89°, so incidence = 95.1° (matches "η ~90°"). Scattering vector (-2a*+4b*+12c*) has no component along a*, which the paper puts along y; it lies in the x–z plane, x being across the walls (Fig. 1(b) draws it so). A beam at 95.1° moves |cot 95.1°| = 0.090 µm in x per µm of depth.
Depth weight: with 1/e length L ≈ 35 µm (paper; my estimate about 29 µm) and exit angle 11.3°, the signal-weighted depth is L/(1/sin 95.1° + 1/sin 11.3°) = 35/6.08 = 5.8 µm (4.8 µm for 29 µm). Lateral e-folding spread 0.090 × 5.8 = 0.52 µm (0.43 µm).
Fig. 1(e) does not decide it: the (-2 4 12) walls are less distinct, but its broad intensity ramps are much wider than this smear and it also shows narrow lines.
Possible reply: Fig. 2 has sharp wall spikes in components that use (-2 4 12). Those are differences with the unsmeared (0 0 12) field (Eq. 2), so a sharp feature can survive or arise; the smear's real size is untested.

**Literature.** Beam inclination is known to average laterally [C-002].

**Alternatives.** A non-coplanar geometry that keeps the beam in the y–z plane would avoid this; none is described and Fig. 1(b) shows otherwise.

**Standard practice.** State incidence angle and projection direction per reflection (P-10).

**Strongest reading.** Projection across walls is absent for (0 0 12) and small for (3 0 12) (beam in y–z), not for (-2 4 12). Assumption: coplanar diffraction as drawn.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4 (9 keV), p. 6, p. 8 (a0, c0), Fig. 1(b)
- **Would settle it:** The diffractometer angles for the (-2 4 12) scan.
- **Summary:** Bragg geometry puts the (-2 4 12) beam 5° off normal in the plane crossing the walls.

### A-04: Sub-pixel precision of 10⁻⁵

**Claim (verbatim).** "the precision in determining T and therefore ϵ and ω is only limited by the smallest relative movement of the Bragg peaks in reciprocal space that can be measured; this is of sub-pixel precision" (p. 9)

**Internal evidence.** ΔQ = 0.01 Å⁻¹ on |Q(0012)| = 5.44 Å⁻¹ is 1.8×10⁻³; the signals (2×10⁻⁵) are shifts of about 1/90 of that. Sub-pixel fitting can reach this for noise, but no fit uncertainty, repeat scan or error map is shown. Terms not included: registration between the three maps (A-05), the angular-error correction (which fixes average values by assumption), drift and radiation-induced change over 11 h (Fig. 4: about 2×10⁻⁵), depth and projection differences (A-03).

**Literature.** Sensitivity below 10⁻⁵ is reported for this kind of mapping in one reflection [C-001]; that does not cover a three-map combination.

**Alternatives.** Systematic errors of 10⁻⁵ size would look like strain.

**Standard practice.** Repeat map or unstrained reference giving the noise floor (P-2, P-3).

**Strongest reading.** Statistical precision of peak positions may be about 10⁻⁵; accuracy of the tensor components is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 9, Fig. 4; C-001
- **Would settle it:** Repeat one reflection at the end of the series and show the difference map.
- **Summary:** No error budget; only fit precision is considered.

### A-05: Registration of the three maps

**Claim (verbatim).** "a precise relative alignment of the Q vector fields over the (x, y) grid was achieved to spatially match the datasets thanks to the diffuse scattering signal originating from the domain walls" (p. 8)

**Internal evidence.** Fig. S4 is missing and no shift or uncertainty is stated. It matters most at walls: components are differences of Q fields (Eqs. 2, 3), so a misregistration δ produces a false term of about δ × ∂Q/∂x, with opposite-signed lobes where Q changes fast.

**Literature.** Matching coordinates by correlated contrast is an established step [C-002].

**Alternatives.** The narrow ± structures at the walls in Fig. 2(b) could be such residues.

**Standard practice.** Quote the registration uncertainty and propagate it (P-11).

**Strongest reading.** An alignment was made; its quality cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Would settle it:** Fig. S4 and wall profiles recomputed with shifts of ±1 pixel.
- **Summary:** The wall strain depends on this alignment and its accuracy is not given.

### A-06: Reference lattice

**Check.** Matches accepted room-temperature lattice parameters of LiNbO3 (from recollection; no source opened); the strains are relative to the matrix average, so absolute values do not enter them strongly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Summary:** Values are the accepted ones for LiNbO3.

### A-07: Full tensor from three reflections

**Claim (verbatim).** "high-resolution scanning X-ray diffraction microscopy of three non-collinear Bragg reflections using sub-100 nm hard X-ray beams allowed to image all strain tensor and rotation tensor components" (Conclusion, p. 15)

**Internal evidence.** The three reflections are non-coplanar, so they fix the nine components of T; I checked Eqs. (1)–(3) against the indices and they are correct. Polar decomposition is appropriate. But each component combines maps taken one after another during about 11 h of irradiation that changed εzz by about 2×10⁻⁵ (Fig. 4), and with different beam paths (incidence 36.6°, 86.9°, 95.1°; weighted depths about 10, 6 and 6 µm for L = 35 µm).

**Literature.** The method follows [C-002], which also notes beam-inclination averaging.

**Alternatives.** Not applicable.

**Standard practice.** Show the state is stable or bound its change (P-12).

**Strongest reading.** Depth-integrated tensor maps of a composite of three measurement states, with accuracy not quantified. The paper states the path integration, not its consequence for combining reflections.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 1–3, p. 13, Fig. 4
- **Would settle it:** Interleaved or repeated reflections showing stability, and an error budget.
- **Summary:** The algebra is right; the three inputs are not the same volume or state.

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
