# Group A: Samples and structure

### A-01: Growth optimisation

**Check.** Substrate temperature, Sr and Ru fluxes, oxidant and rate are given (pp. 4-5), and Fig. 6(b) shows the RRR. The optimisation history is not shown; that does not affect the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II; paper: Fig. 6(b)
- **Summary:** Conditions are stated and the resulting RRR is measured; the optimisation itself is described only by citation.

### A-02: 20 nm film coherent

**Check.** In Fig. 1(b) the (114) film peak sits at the substrate qx (about 6.268 1/nm). The peak is at q111 about 8.77, giving d111 = 2/q111 = 2.281 Å, against 2.269 Å x 1.0063 = 2.283 Å expected for a coherent film. The horizontal axis is labelled q(-5 -2 7); the in-plane component of (114) is along (-1 -1 2), 14 degrees away, although the plotted value 6.27 1/nm equals sqrt(6)/a_STO. This is a labelling point only. The substrate peak in Fig. 1(b) sits at (6.268, 8.882), slightly off its position in Fig. 1(a) (6.273, 8.870), so each map is best read relative to its own substrate: the film lies 0.106-0.108 1/nm below it in q111, against 0.111 expected for a coherent film.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(b); paper: Fig. 3
- **Summary:** Film and substrate share qx; out-of-plane spacing matches the elastic prediction.

### A-03: 10 nm film coherent

**Claim (verbatim).** "High-resolution X-ray diffraction reciprocal space mapping (HRXRD-RSM) and cross-sectional scanning transmission microscopy (STEM) confirmed epitaxy with in-plane coherent strain for t = 10 and 20 nm" (Sec. I, p. 4)

**Internal evidence.** Fig. 1 shows 60 and 20 nm; Figs. 2 and 3 show 20 nm. Nothing shown is from the 10 nm film.

**Alternatives.** A 10 nm film grown under the same conditions is very likely coherent if the 20 nm one is, but that is an inference, not the stated confirmation.

**Standard practice.** Show the map for each sample whose strain state enters a comparison (P-3).

**Strongest reading.** The 20 nm film is coherent, and the 10 nm film is presumably so.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1 and Fig. 3 show no 10 nm data
- **Would settle it:** The 10 nm reciprocal space map.
- **Summary:** No 10 nm RSM or STEM is shown; the 20 nm half is covered by A-02.

### A-04: 60 nm film called strain-relaxed

**Claim (verbatim).** "at t = 60 nm, the SRO peak splits into two; the film peaks are displaced from the substrate peak along qx, indicating lattice relaxation and the formation of two distinct domains" (Sec. III.A, p. 6, Fig. 1(a))

**Internal evidence.** Read from Fig. 1(a) at 600 dpi: substrate at qx = 6.273 1/nm; film peaks at (qx, q111) = (6.268, 8.741) and (6.279, 8.783), each ±0.002 in qx and ±0.005 in q111. Mean: (6.2735, 8.762).

A film relaxed to bulk (a_pc = 3.93 Å, the value implied by the paper's -0.64% mismatch) would sit at qx = sqrt(6)/0.393 nm = 6.233 1/nm and q111 = 6/(sqrt(3) x 0.393 nm) = 8.814 1/nm. The coherent prediction is qx = 6.273 and q111 = 2/0.2283 nm = 8.760 1/nm. The mean of the two peaks matches the coherent values to within reading error and is 0.040 1/nm (0.6%) from bulk in qx and 0.052 1/nm in q111. Even with a_pc = 3.922 Å, bulk qx is 6.246, well outside both peaks. The 20 nm film in Fig. 1(b) has q111 about 8.77, the same within reading error.

**Literature.** [39] (Ayers et al., on tilting) was not opened; nothing here depends on it. Rastogi et al. report a coherently strained (111) film at about 45 nm [C-007].

**Alternatives.** (1) Two structural variants (rotational or monoclinic-like twins) of a still coherent film, giving qx offsets of ±0.1% and two d111 values: consistent with everything shown, and nothing excludes it. (2) Relaxation only along the other in-plane direction, not probed by this azimuth: it would move q111 part of the way to 8.814, and the mean q111 shows no such move.

**Standard practice.** A statement of relaxation quotes the in-plane lattice parameter and the degree of relaxation, ideally from two azimuths (P-4). Neither is given.

**Authors' best reply.** The film peaks do leave the substrate qx, by about ±0.1%, which can be read as the film no longer following the substrate exactly, with relaxation-induced tilts (p. 6). Such local departures do not relieve the average strain, which is what "strain-relaxed" and the later strained/relaxed comparison need.

**Strongest reading.** The 60 nm film has a split film reflection, so it differs structurally from the 20 nm film (two variants or tilted domains), but its average lattice is still that of a coherently strained film.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a); paper: Fig. 1(b); paper: Sec. III.A lattice constants
- **Would settle it:** Fit the two peaks, quote a_in and a_out for each, and add maps at a second azimuth and an asymmetric reflection; state the degree of relaxation.
- **Summary:** The two 60 nm peaks straddle the substrate qx and their mean position equals the coherent film, not bulk SrRuO3.

### A-05: Surface morphology

**Check.** Fig. 2 shows terraces with molecular steps; the quoted 0.45 nm step matches 2 x 0.2269 nm. The growth mode is worded as "consistent with".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** AFM shows terraces and steps; 0.45 nm equals 2 d111 = 0.454 nm.

### A-06: STEM structure

**Claim (verbatim).** "In the inset of Fig. 3(c), the Sr zigzag pattern characteristic of the orthorhombic Pbnm structure with a⁻a⁻c⁺ rotation in Glazer notation42 is observed" (Sec. III.A, p. 6, Fig. 3)

**Internal evidence.** The inset shows alternating Sr displacements; no displacement amplitude or uncertainty is given.

**Literature.** The paper cites [43] and [44] here; neither was used for this verdict.

**Alternatives.** Other tilt systems with antiphase and in-phase rotations can give related zigzags in one projection; scan distortion can also. Neither is addressed.

**Standard practice.** Electron or X-ray diffraction of half-order reflections (P-5).

**Strongest reading.** The Sr column positions are consistent with an orthorhombic, Pbnm-like tilted structure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c)
- **Would settle it:** Half-order reflections measured by X-ray or electron diffraction.
- **Summary:** A Sr zigzag is visible; one projection does not by itself fix the space group.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04
- Registry changes made in this phase: none
