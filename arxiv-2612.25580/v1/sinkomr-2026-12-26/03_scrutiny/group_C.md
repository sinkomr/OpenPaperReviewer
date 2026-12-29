# Group C

### C-01: Four particles at different depths

**Claim (verbatim).** "The MEP reconstruction (Figure 1c-g), reveals that this region actually contains four nanoparticles, rather than the two that appear in the conventional image." (p. 6)

**Internal evidence.** Fig. 1c renders four regions at different depths; Fig. 1d-g show lattice contrast distinct from plain Si in each. The text does not say which two are visible in Fig. 1b, or what quantity Fig. 1c renders. Volume 13.3 x 13.3 x 20 nm = 3538 nm^3 agrees with the text.

**Literature.** Depth separation by multislice ptychography is established [C-002]. Single-projection depth resolution is 2-3 nm [C-008], small against the spacing of these regions.

**Alternatives.** Regions d and g sit on the entrance and exit surfaces, where reconstructions can carry diffuse background (a simulation study cropped 4 nm from each surface [C-003]). The crystalline moiré patterns in Fig. 1d and 1g are not diffuse, which argues against this.

**Standard practice.** A spectroscopic or filtered confirmation that each region is SiC would help (optional).

**Strongest reading.** As written, with the two surface regions resting on somewhat weaker ground than the two interior ones.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Depth slices show four distinct regions of overlapping lattice that the single HAADF image does not separate.

### C-02: Resolved Si-C pairs in each particle

**Claim (verbatim).** "In each case, the depth-resolved MEP slices reveal the structure of each embedded nanoparticle, including pronounced contrast and resolved Si-C column pairs." (p. 6, Fig. 1d–g)

**Internal evidence.** In the embedded-resolution crops of Fig. 1d-g the particle regions are crisscross moiré patterns of two lattices; separate Si-C pairs (projected spacing about 0.11 nm) are not identifiable there. Pairs are visible after filtering in other particles (Figs. 3, 4).

**Literature.** No outside source needed.

**Alternatives.** Apparent pairs in an overlap image can be Si and SiC columns side by side.

**Standard practice.** Show the separated lattice before stating column pairs are resolved (P-3).

**Strongest reading.** Each slice shows crystalline particle contrast; Si-C pairs are demonstrated in filtered images of some particles.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d-g
- **Would settle it:** Fourier-separated SiC images of all four particles.
- **Summary:** Fig. 1d-g show particle contrast, but Si-C pairs cannot be picked out in these unfiltered overlap images.

### C-03: Depth range of the Fig. 2 particle

**Check.** Fig. 2b shows the Si stripe pattern weakening and modulated around 7-10 nm, consistent with Fig. 2a (1 nm) against 2d (9 nm). The stated partial overlap of Si and SiC in a slice is what finite depth resolution gives.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2b shows the extra modulation between the dashed markers.

### C-04: Simulation reproduces overlap contrast

**Check.** Fig. 2c shows an ordered inclusion giving a regular moiré with continuous fringes. The match to Fig. 2d is qualitative; dose and thickness of the simulation are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2c shows a similar moiré and continuous fringes for an ideal particle.

### C-05: Thermal-vibration-limited resolution

**Claim (verbatim).** "Further analysis is enabled by the thermal-vibration-limited lateral resolution of MEP26 that resolves individual atomic columns of both lattices." (p. 8)

**Internal evidence.** Figs. 2a and 3 show resolved columns. No column-width fit, information limit or dose per area is given; beam current 20 pA and 1 ms dwell give 1.25e5 electrons per probe position (calculation), and the scan step is in missing Table S1.

**Literature.** Ref. 26 [C-002] reached the thermal limit in PrScO3 under its own conditions, and reports that resolution depends on dose.

**Alternatives.** Resolution may be set by dose, probe positions or reconstruction settings.

**Standard practice.** Quantify resolution on the dataset used (P-12).

**Strongest reading.** Individual atomic columns of both lattices are resolved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-002
- **Would settle it:** Dose per area, a Fourier-space information limit and fitted column widths for these datasets.
- **Summary:** Columns of both lattices are imaged, but no resolution measurement shows the thermal limit was reached.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: headline flag set to no for C-02
