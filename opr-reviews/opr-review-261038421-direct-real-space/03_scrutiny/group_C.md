# Group C: Observations on 1-UC Fe(Te,Se)/STO and their robustness

Passages re-read: pp. 3–8; Figs. 1G, 2, 3; figs. S4–S7, S17, S18; SM pp. 23–24. Fig. 3B and fig. S6D were viewed at 200 dpi.

### C-01: gJ vanishes on atoms, peaks at Fe–Fe bond midpoints

**Claim (verbatim).** "Strikingly, the Josephson tunneling almost vanishes on all atomic sites but exhibits a large signal at the midpoints of the nearest-neighbor Fe-Fe bonds (also the midpoints between the top and bottom Te/Se sites)." (p. 3)

**Internal evidence.** Fig. 1G (150 mK, 5 mV/4 nA): the midpoint spectrum has a ≈1.4 µS zero-bias peak; the Fe, top and bottom Te/Se spectra are flat near zero. Fig. S4B (different setpoint, 14 mV/80 nA) repeats this: ≈170 nS peak at the midpoint, zero within noise elsewhere. Geometry recomputed: with aTe/Se ≈ 0.38 nm, aFe ≈ 0.27 nm and the Fe–midpoint distance aFe/2 ≈ 0.134 nm, matching the stated 0.14 nm. The registration of sites rests on topography taken simultaneously (P-41); the top Te/Se lattice is resolved, and Fe and bottom sites are placed geometrically.

**Literature.** Not applicable beyond the comparison in C-11.

**Alternatives.** Different tunneling matrix elements at different sites would change the single-particle conductance as well; fig. S4A shows comparable single-particle spectra at the four sites. Mis-registration by a fraction of a lattice constant would move the peaks; the half-period structure and the zero at Fe in the x cut (fig. S5) make a consistent assignment.

**Standard practice.** "Typical" spectra (P-22) are backed by line cuts and maps (C-02, C-06).

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1G; fig. S4; fig. S5

### C-02: Half-unit-cell periodic Josephson modulation

**Claim (verbatim).** "Here, using scanning Josephson tunneling microscopy (SJTM), we report the half-unit-cell periodic Josephson tunneling modulations in monolayer high-Tc Fe(Te,Se) film epitaxially grown on SrTiO3(001)." (Abstract)

**Internal evidence.** Fig. 2B–D: along b over 4.5 aTe/Se there are nine gJ maxima (1.0–1.4 µS) and minima near 0.1 µS, period aTe/Se/2; Fig. 2E shows the FT peak at q = 2 (units 2π/aTe/Se), i.e. 4π/aTe/Se. Fig. S5 (x direction, different field and setpoint 5 mV/6 nA) shows aFe period with zeros on Fe. Fig. 3 maps and figs. S6, S7 show the same periodicity in 2D, with FT peaks at 2Qa,b. Pixel density in Fig. 3 (816 px/nm², ≈0.035 nm spacing) gives about five pixels per 0.19 nm period (P-40), adequate. The scatter between adjacent maxima (≈±20%) is larger than the visible noise in individual spectra but no uncertainty is given (P-21, P-23).

**Literature.** Ref. 39 [C-002] reports intra-unit-cell modulation of single-particle gap size in the same films, a different and much weaker effect. An independent group reports a similar intra-unit-cell Josephson pattern in FeSe/STO with a Nb tip (Li et al. [C-010], abstract only), which supports the observation in the closely related system.

**Alternatives.** Setpoint (C-04, C-05), junction conductance (C-08), tip artefact (C-07) and higher harmonics of topography (C-09) are treated separately; each is addressed by a measurement except the harmonics argument.

**Standard practice.** Line cuts plus maps, FT and repeats with a second setpoint and tip are what this observation needs (P-25, P-27). Numbers of films and fields are not stated (P-35).

**Strongest reading.** As written, for the fields shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2B–E; Fig. 3; figs. S5–S7; C-010

### C-03: 2Qa,b dominant in gJ(r), Qa,b in topography

**Check.** Fig. 3C shows Bragg peaks at Qa,b in |T(q)|; Fig. 3D shows the strongest non-central peaks at 2Qa,b, with weaker peaks elsewhere. The same holds in the insets of fig. S6 and in fig. S7C–D. The FT processing (window, symmetrization) is not described (P-30, P-42), but the real-space maps show the same periodicity, so nothing hinges on it. The lowest-harmonic d-wave form Ic ∝ cos(kx·r) − cos(ky·r) squared gives components at 2Qa,b (and weaker at 2kx,y), none at Qa,b, consistent with the figure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-04: Different wavevectors demonstrate no setup effect

**Claim (verbatim).** "The different wavevectors between the modulations of gJ(r) and topography T(r) demonstrate that the setup effect in the gJ(r) map does not influence the observed modulation in Josephson tunneling." (p. 6)

**Internal evidence.** The argument is that a setpoint artefact would follow the topography (Qa,b). But a setpoint effect multiplies gJ by a function of the local stabilization conductance, and that conductance need not have the same harmonics as the topograph; in Fig. 3 the stabilization bias (5 mV) lies inside the sample gap, where fig. S4A shows little single-particle conductance, so the tip height is set by sub-gap current whose spatial form is not shown (Q-1). The wavevector difference alone therefore does not demonstrate the absence of a setup effect. What does exclude it is the repeat at 14 mV/80 nA (fig. S6, C-05), the comparable single-particle spectra at the four sites (fig. S4A) and the absence of 2Q in g(r, V) away from zero bias (fig. S17, C-08). Ref. 37 [C-005] normalizes by RN to remove this effect; this paper does not (P-45).

**Literature.** C-005 (normalization practice).

**Alternatives.** A setpoint effect with 2Q structure is the alternative; excluded by C-05 and C-08, not by this argument.

**Standard practice.** Repeat at an out-of-gap setpoint or RN normalization (P-27, P-45): the repeat was done.

**Strongest reading.** The modulation is not a setup effect, as shown by fig. S6 and S17; the wavevector argument on its own does not demonstrate it.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; figs. S4A, S6, S17; C-005
- **Would settle it:** a gJ map normalized by the normal-state conductance measured above the gap at each pixel.

### C-05: Same 2Q modulation with a different setpoint

**Claim (verbatim).** "To further confirm this result and exclude possible influence from the setup effect, we perform the SJTM measurements with different setup conditions and obtain similar 2Qa(b) modulation in the gJ(r) map (fig. S6)." (p. 6)

**Internal evidence.** Fig. S6 (99 mK, Vs = 14 mV, Is = 80 nA) shows the 2Qa,b pattern and the zoom (S6D) shows maxima between atoms with low values on atoms. At 14 mV the stabilization is near or above the coherence-peak region (fig. S4A), so tip height is set by quasiparticle tunneling across the gap, a materially different condition from 5 mV. Only one alternative setpoint is shown; the pattern's amplitude (0.2 µS scale) differs from Fig. 3 (0.5 µS), as expected for a different junction.

**Literature.** C-005 for setpoint practice.

**Alternatives.** Both setpoints could share a common artefact (same tip-height dependence); fig. S17 (g(r,V) only shows 2Q within ±0.1 mV) argues against it.

**Standard practice.** At least two setpoints, one outside the gap (P-27): met.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: fig. S6; fig. S17

### C-06: Josephson tunneling almost vanishes along next-nearest-neighbor Fe lines

**Claim (verbatim).** "The Josephson tunneling almost vanishes along the lines connecting next-nearest-neighbor Fe atoms under an s-wave superconducting tip." (Abstract)

**Internal evidence.** Fig. 3B (viewed enlarged): gJ is high in compact spots at bond midpoints on a low background that forms a connected network passing through all atoms; the green md line passes through low pixels. The line cuts (Fig. 2D, fig. S5D) cross md lines at their minima, which reach ≈0.1 µS in Fig. 2D and ≈0 after the constant background is removed (fig. S18B, C-10). Figs. S6, S7 and FeSe/STO (fig. S8E, minima "extremely close to zero") repeat it. Two limits on what is shown. First, no line cut runs along an md line, so the depth and uniformity of the minimum along the line (rather than at crossing points) is shown only by the colour maps, from which values near zero cannot be read. Second, no quantitative comparison is made between gJ on the lines and at off-line points: the d-wave form predicts zeros only on the lines (e.g. Ic² ≈ 1/4 of maximum at a quarter of a Fe–Fe bond), whereas a pattern of isolated peaks would be near zero over a wider area. In Fig. 3B the low region looks broader than lines, but the colour scale does not allow a number to be read (Q-3).

**Literature.** Li et al. [C-010] (abstract) independently report "robust nodal lines along the Fe-Se directions" with maxima on Fe–Fe bonds in FeSe/STO with a Nb tip, which matches this pattern (the md line through next-nearest-neighbor Fe passes through Se sites).

**Alternatives.** Isolated pair-tunneling hot spots at bond midpoints without line zeros (an orbital matrix-element effect) would look similar at this resolution; the paper does not separate the two quantitatively. Setpoint and tip artefacts are addressed in C-05, C-07, C-08.

**Standard practice.** A line profile along md and a histogram of gJ on- and off-line would make the observation quantitative (P-21); good practice, not required for "almost vanishes".

**Strongest reading.** gJ is near zero at every sampled point on the md lines, including all atomic sites, in four maps and three line cuts; that it is zero only on the lines is not quantified.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B; Fig. 2D; figs. S5–S8, S18; C-010

### C-07: Zero lines are intrinsic

**Claim (verbatim).** "Such lines of zeroes in the Josephson tunneling signal are also observed under different setup conditions (fig. S6) and using a different microscopic superconducting tip (fig. S7), which demonstrate that they are intrinsic properties of the high-Tc superconducting state in the 1-UC Fe(Te,Se)/STO." (p. 6)

**Internal evidence.** Fig. S7 (another tip apex, 145 mK, 5 mV/6 nA) shows the same 2Q pattern with low values on md lines; fig. S6 a second setpoint. The same Pb-tip recipe gives no 2Q on bulk Fe(Te,Se) (same top chalcogen lattice) or Pb/Si(111) (E-03, E-04), which argues against a tip-shape artefact. The paper does not state how many films, how many tip apexes beyond two, or how many fields were measured, or whether any field lacked the pattern (P-20, P-35, P-43). Because a Josephson signal exists only through the pair condensate, a pattern that does not depend on setpoint or tip is a property of the superconducting state, which is what "intrinsic" means here.

**Literature.** Li et al. [C-010] see the same pattern with a Nb tip on FeSe/STO, an independent tip material and laboratory.

**Alternatives.** Tip artefact (two apexes plus control samples), setpoint (C-05), junction conductance (C-08): each tested by a measurement. Film-to-film variation: not addressed.

**Standard practice.** Different tips and setpoints (P-25, P-27): met; sample count (P-35): not stated, a note.

**Strongest reading.** As written, for the film(s) measured.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: figs. S6, S7, S9, S10; C-010

### C-08: Not caused by junction-conductance variation

**Claim (verbatim).** "Therefore, the observed half-unit-cell Josephson tunneling modulation cannot be caused by variations in the junction conductance." (SM p. 24)

**Internal evidence.** Fig. S17 (same area as S6): g(r, 0) shows the 2Q pattern; according to the caption only maps within ±0.1 mV show it, and in the figure the ±0.2 mV maps look featureless while the ±6 mV maps show lattice-scale contrast without the 2Q zero lines. Fig. S4A shows comparable single-particle spectra at the four sites. Both are measurements, not arguments.

**Literature.** Not needed.

**Alternatives.** A junction-conductance variation confined to within 0.1 mV of zero bias is not a junction-conductance variation in the usual sense; excluded.

**Standard practice.** Bias-dependent maps in the same field: done.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: fig. S17; fig. S4

### C-09: Higher harmonics "should be much weaker"

**Claim (verbatim).** "This is inconsistent with the characteristic of higher harmonic modulations which should be much weaker than the basic frequency modulations." (SM p. 24)

**Internal evidence.** As a general rule this is not true: a nonlinear function of a modulation can have a dominant second harmonic (|cos|² has no fundamental at all), and the paper's own d-wave model gives an Ic² whose dominant component is 2Q. What does argue against a topography-harmonic origin is that gJ is near zero on the atomic sites where the topograph is maximal (top Te/Se) and at sites where it is not (Fe, bottom Te/Se), and the absence of 2Q in finite-bias maps (fig. S17).

**Alternatives.** Harmonics of an atomic-scale tunneling matrix element: not excluded by this argument; addressed only indirectly by C-08.

**Standard practice.** An explicit test (e.g. gJ against topographic height at each pixel) would settle it; optional.

**Strongest reading.** The gJ pattern is not a harmonic of the topography; the general rule given is not a sound reason.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM p. 24; Fig. 3; fig. S17
- **Would settle it:** a pixel-by-pixel scatter of gJ against topographic height and against g(r, 6 mV) in the same field.

### C-10: Minima near zero after subtracting g0

**Check.** Fig. S18A shows a linear I–V background giving g0 ≈ 0.064 µS (slope ≈ 20 pA per 300 µV ≈ 0.067 µS, consistent); fig. S18B shows gJ − g0 with minima at 0–0.1 µS against maxima of 0.85–1.35 µS. The subtraction assumes one uniform background for all positions; one red line is drawn for many curves. The step is described and is small, so the observation (minima close to zero) holds without it to within ≈0.06 µS.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-11: Change over 0.14 nm much shorter than ξ, unlike bulk inhomogeneity

**Claim (verbatim).** "Such a huge difference occurs when the tip position changes by a distance (around 0.14 nm) that is much smaller than the superconducting coherence length (around 1.7 nm) (39), suggesting a different physical origin other than the inhomogeneous superfluid reported in bulk FeTe0.55Se0.45 (37)." (pp. 3–4)

**Internal evidence.** 0.14 nm recomputed as aFe/2 ≈ 0.134 nm (C-01); ratio to ξ ≈ 0.08.

**Literature.** Ref. 39 [C-002] gives ξ ≈ 1.7 nm from the vortex core in the same films; ref. 37 [C-005] reports non-periodic superfluid inhomogeneity on the scale of a few nanometres in bulk FeTe0.55Se0.45.

**Alternatives.** None that would make a ~100% change over 0.13 nm a superfluid-density inhomogeneity of the ref. 37 kind.

**Strongest reading.** As written ("suggesting").

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1G; C-002; C-005

### C-12: Superfluid density unlikely to modulate ~100% on 0.19 nm

**Claim (verbatim).** "In contrast, in our measurements, the superfluid density is unlikely to have such large modulations (close to 100%) with a period (aTe/Se/2 ≈ 0.19 nm) much shorter than the superconducting coherence length (around 1.7 nm) (39)." (pp. 7–8)

**Internal evidence.** 0.19 nm = 0.38/2 nm, consistent with the lattice; modulation depth near 100% (Fig. 2D, fig. S18B).

**Literature.** The same group's ref. 39 [C-002] reports intra-unit-cell modulation of the single-particle gap in these films, with Fe-site gaps about 20% larger than top-Te/Se-site gaps; that is a modest modulation and does not conflict with the argument that a near-100% superfluid modulation is implausible.

**Alternatives.** A strongly orbital-selective pair-tunneling matrix element would make gJ vary strongly without the superfluid density doing so, which is consistent with, not against, this claim.

**Strongest reading.** As written (a plausibility argument, stated as "unlikely").

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2D; fig. S18B; C-002

## Group C summary

- Verdicts: 10 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-06, C-07 (D-01, D-02, D-05, D-06, D-09)
- Registry changes made in this phase: none
