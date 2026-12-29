# Scrutiny: group A, Experiments

### A-01: Polar streams observed

**Claim (verbatim).** "Our experiments show that the colloidal dimers organize into polar streams: elongated high-density clusters with collective motion of dimers along the long axis of the stream" (Sec. II, p. 2; Fig. 1d; Extended Data Fig. 1)

**Internal evidence.** Fig. 1d shows a dense band; the PIV field (Fig. 1f) has large, nearly parallel vectors along it; the area-fraction map (Fig. 1g) and the bimodal distributions (Fig. 1h,i; peaks at about 0.17 and 0.38 in area fraction) show two populations. Extended Data Fig. 1 gives three further streams. The paper states 4 streams were analysed.

**Literature.** Chains and strings of dipolar Janus colloids are known; that does not bear against the observation.

**Alternatives.** A dense moving region could follow a cell-scale flow or an electrode inhomogeneity; this bears on the cause (A-10), not on the existence of the structure.

**Standard practice.** How the four streams were chosen and from how many cells is not stated (P-12).

**Strongest reading.** Dense elongated regions with flow along their long axis occur in this suspension, in at least four instances.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Images, flow and density maps show dense elongated clusters with flow along the long axis.

### A-02: Dimer formation and geometry

**Check.** Fig. 1b,c show pairs with one lighter and one darker lobe, consistent with a stacked dimer. The attribution to induced-dipole attraction and the vertical geometry are a model; no side view or field-off control is shown. It is a routine assignment for this class of system and nothing in the paper argues against it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Top-view images and dipolar physics are consistent with field-induced stacked dimers.

### A-03: Speed ratio

**Claim (verbatim).** "The colloids move faster by a factor of 1.95 ± 0.07 inside streams compared to the dilute phase" (Sec. II, p. 3; Fig. 1h)

**Internal evidence.** Fig. 1h: speed peaks at about 6.5 and 14.5 µm/s (ratio about 2.2), consistent with a ratio of means near 1.95. The speeds are magnitudes of the PIV field (Methods), not particle velocities. The PIV window, overlap and vector validation are not given, and the meaning of ±0.07 is not stated.

**Literature.** The paper relies on [13] for PIV as a proxy for orientation.

**Alternatives.** PIV averages displacements inside a window. Where neighbouring dimers move in different directions, as in the dilute phase, the averaged vector is shorter than the particle speed; this inflates an in-to-out ratio. Nothing in the paper (no single-particle tracking in the resolvable dilute phase) excludes it.

**Standard practice.** Tracking a sample of particles in the dilute phase, or showing window-size independence (P-13, benchmark unverified).

**Strongest reading.** The coarse-grained PIV speed is about 1.95 times higher inside the analysed streams than outside.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1h; Methods p. 11
- **Would settle it:** Single-dimer tracking outside and inside a stream (20× movies).
- **Summary:** The ratio is of PIV flow speeds; a particle-speed ratio is not established.

### A-04: Area-fraction ratio

**Check.** Fig. 1i gives peaks near 0.17 and 0.38 (ratio about 2.2), consistent with 2.33 as a ratio of means. The distribution of all pixels is bimodal before masking, so the contrast is not only a product of the 1.5× threshold. The ± is undefined and the algorithm is described incompletely (A-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The bimodal area-fraction distribution supports a contrast of roughly 2.3.

### A-05: Why dense streams are fast

**Claim (verbatim).** "The high speeds at high densities are enabled by the strong alignment of particles in the streams, which favors a fast and smooth flow." (Sec. II, p. 3)

**Internal evidence.** Asserted; no measurement of collisions or of speed against local order. Movie 1's listing gives v0 = 8.44 ± 0.02 µm/s as the self-propulsion speed, while the in-stream peak in Fig. 1h is about 14.5 ± 0.5 µm/s. How v0 was measured is not stated. It is close to the mean speed of the whole field as read from Fig. 1h (about 8.1 to 8.5 µm/s, depending on whether the black curve or the two partial curves are integrated), so it may not be the speed of a free dimer, and the comparison with 14.5 µm/s does not by itself show a speed above the free value.

**Literature.** [19] reports speeds that differ between field strengths and, for monomers, speeds quoted within clusters [C-004]; it does not show that alignment raises speed above the free value.

**Alternatives.** The paper's account works if the free speed is near or above the in-stream speed and collisions slow the dilute phase; the free speed is not reported in a form that shows this. If instead 8.44 µm/s is the free speed, fewer collisions cannot by themselves raise a dimer above it. Other candidates: collective hydrodynamic or electrohydrodynamic flow (neglected in the model), a large-scale background flow, or PIV bias in the dilute phase (A-03). None is excluded.

**Standard practice.** Free single-dimer speed at low density in the same cell and voltage (P-4, P-5).

**Strongest reading.** Flow is faster inside streams; the reason is not measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1h; S5 Movie 1; Sec. II
- **Would settle it:** Measure the free dimer speed in the same cell and track dimers inside streams; add tracer particles to map background flow.
- **Summary:** The explanation is not tested, and no free single-dimer speed is established to compare with.

### A-06: Stream angle and distinction from bands

**Claim (verbatim).** "We find ψs = 6.7◦ ±1.1◦ , indicating that our experiments exhibit streams — a phenomenon distinct from traveling bands." (Sec. II, p. 3; Fig. 1l)

**Internal evidence.** Fig. 1l shows the fitted axis and mean velocity; 6.7 ± 1.1° is far from the 90° of a band. The statistic behind ±1.1° (frames or streams, standard deviation or error) is not stated, and only 4 streams enter. Streams cross the field of view, so the ellipse axis is that of the visible segment; this does not change a 7° versus 90° distinction.

**Literature.** Bands with motion across the long axis near the flocking onset are well documented in the paper's cited work [10, 32, 33].

**Alternatives.** A mask that follows the flow would give a small angle by construction only if the mask used velocity; it uses area fraction (Methods), so it does not.

**Standard practice.** Number of frames and per-stream values would be expected (P-3); optional for this conclusion.

**Strongest reading.** As written: the analysed structures move along, not across, their long axis.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A stream angle near 7° clearly separates these structures from transverse bands.

### A-07: Long single-file chains

**Claim (verbatim).** "In streams, Janus dimers frequently form single-file chains which can be tens of dimers long" (Sec. II, p. 3; Fig. 1e)

**Internal evidence.** Fig. 1e is a crop about 100 µm wide showing chains of roughly 5 to 10 bodies, which leave the crop. No chain-length measurement from experiment is given; the Methods say single particles cannot be resolved inside very dense streams at 10×.

**Literature.** Transient chains also occur in uniform high-density phases of the monomer system [C-004], so chains alone do not mark streams.

**Alternatives.** Not applicable to existence; the quantity "tens of dimers" is what is unshown.

**Strongest reading.** Chains of at least several dimers occur in dense regions.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; Methods p. 11; C-004
- **Would settle it:** A chain-length histogram from 20× experimental images.
- **Summary:** The figure shows short chain segments; lengths of tens of dimers rest on material not available.

### A-08: Lifetime and size

**Claim (verbatim).** "In our experiments, streams persist over a timescale of minutes and can be up to ∼1 mm in length and 100 µm wide." (Sec. II, p. 3)

**Internal evidence.** Persistence over minutes rests on movies that were not obtained (no ancillary files; the data DOI does not resolve). On size: by the 100 µm bar in Fig. 1d the stream is about 120 ± 20 µm wide (read at 600 dpi), slightly more than the stated maximum of 100 µm; the bar also implies a field about 650 µm wide against 768 µm stated for the 10× objective, which a crop could explain.

**Alternatives.** None bear on a descriptive statement.

**Strongest reading.** Streams of order 100 µm width and up to the field size in length.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; Methods p. 11
- **Would settle it:** The movies, with time stamps, and a statement of the image crop.
- **Summary:** Lifetime is not shown in the paper; the width in Fig. 1d is near or slightly above the stated maximum.

### A-09: Dilute flocking surroundings

**Claim (verbatim).** "A dense stream is surrounded by a dilute flocking phase, with which it exchanges particles." (Sec. II, p. 3)

**Internal evidence.** Fig. 1d and 1f show a sparse surrounding with PIV vectors that are locally coherent but turn across the frame: above the stream they point in several directions, partly against the stream, and below it upward. No polar order parameter or correlation length is given outside the stream. Exchange of particles rests on Movie 1 or 2, not obtained.

**Literature.** Flocking of the monomer system at higher area fraction and speed is reported [C-005], for a different particle type.

**Alternatives.** A vortical, locally ordered state, or flow dragged by the stream (electrohydrodynamic or viscous), would look similar.

**Standard practice.** Polarity and its spatial correlation in the dilute phase (P-14).

**Strongest reading.** The stream sits in a dilute surrounding with local collective motion and vortices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d,f
- **Would settle it:** Polar order and velocity correlations of the dilute phase, from single-dimer orientations.
- **Summary:** The surroundings show local, turning flows; a flocking dilute phase is not quantified.

### A-10: Flocks phase separate into streams (experiment)

**Claim (verbatim).** "Here, using experiments on self-propelled Janus colloid dimers, we show that flocks can phase separate to form polar streams." (Abstract, p. 1)

**Internal evidence.** The data are steady-state images of streams (Fig. 1; Extended Data Fig. 1). No onset, no time evolution from a uniform flock, and no variation of density or field are shown, although the text says streams "emerge from flocks" in experiment. One area-fraction range (0.17 to 0.22) and one voltage appear. Coexistence of two densities is shown (Fig. 1i).

**Literature.** Flocking-induced instabilities toward structures parallel to the motion are predicted [C-001]. Electrohydrodynamic flow around colloids near an electrode under AC fields gives long-range attraction and aggregation [C-007], a route to dense regions that needs no flock.

**Alternatives.** (i) Electrohydrodynamic attraction [C-007]; (ii) electrode or spacer inhomogeneity fixing a dense lane; (iii) large-scale flow sweeping particles together; (iv) dense aggregate forming first and polarizing afterwards, the inverse order the paper itself names in Sec. VIII. None is tested by a measurement (P-6).

**Standard practice.** Time-lapse from switch-on, density or voltage series showing onset, repetition across cells (P-5, P-14).

**Strongest reading.** Dense polar streams coexist, in steady state, with a dilute moving surrounding. That a flock underwent phase separation to make them is not observed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1; Sec. II; C-007
- **Would settle it:** Time-resolved imaging from field switch-on and a density series showing a uniform flock becoming unstable above a threshold.
- **Summary:** Streams are observed, but no experiment shows a flock separating into them or excludes other routes.

### A-11: Area-fraction algorithm

**Check.** As written, pixels occupied in a cell divided by the pixel count of one dimer is a number of dimers per cell, not an area fraction; a 159 × 119 grid over 768 × 576 µm gives cells of about 23 µm², about two dimer areas. A further normalization must have been applied to reach values near 0.4. The text should state it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 11
- **Would settle it:** The formula actually used, including the cell area.
- **Summary:** The stated recipe yields a dimer count per cell, not an area fraction.

## Group A summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-01, A-10
- Registry changes made in this phase: none
