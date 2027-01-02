# Phase 3: Group D, edge-state measurements

### D-01: Counter-propagating pair on each edge

**Check.** Fig. 4(a),(c) show two ridges of opposite slope on each zigzag edge lying on the simulated lines. Measured intensity is strong for roughly 4.33 to 4.47 kHz and fades toward the bulk bands. Processing of the maps is not described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both branches are visible on both edges.

### D-02: Branches separated in momentum

**Check.** The branches occupy separate kx ranges inside the bulk gap. In the simulation they meet at kx = 0 (lower edge) or pi/a (upper edge) at about 4.30 kHz, just below the gap.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Separated within the gap.

### D-03: Opposite spin polarization

**Check.** Fig. 4(b),(d) triangles on both edges have opposite, near-saturated colours on the two branches, following the simulated sign. Triangle frequencies lie slightly below the lines (up to about 0.03 kHz). How <s_y> was extracted from measured pressures is not described (P-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown, though the extraction is undocumented.

### D-04: Gapless helical edge states observed

**Claim (verbatim).** "These features collectively establish the observed states as gapless helical edge states with opposite spin polarizations." (p.6)

**Internal evidence.** Fig. 4 shows both branches on both edges; measured triangles span about 4.33 to 4.49 kHz, the simulated bulk gap being about 4.32 to 4.49 kHz. One sample, no uncertainties.

**Literature.** [C-001] reported comparable data for another acoustic bilayer.

**Alternatives.** A small gap below the loss linewidth could not be resolved; the quality factor is not given. A finite-width or edge-coupling gap is not expected for a sample many cells wide.

**Standard practice.** State linewidth and the smallest resolvable gap (P-2).

**Strongest reading.** The two zigzag edges of this sample carry counter-propagating, oppositely polarized branches that together cross the bulk gap within the resolution of the measurement.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** Data match simulation across the gap, within unstated resolution.

### D-05: Isolation forbids inter-branch scattering

**Claim (verbatim).** "This momentum-space isolation forbids inter-branch scattering and protects the gapless nature of the edge spectrum." (p.6)

**Internal evidence.** Momentum separation forbids coupling only for perturbations that conserve kx, and even these can open a gap when strong (B-09). Point-like or random perturbations carry all momenta. In my model, one-layer random on-site disorder of half-width 0.28 |t0| over 40 cells reduces the mean one-edge transmission to 0.04-0.09 (Topic 3).

**Literature.** [C-002] requires translation symmetry. [C-005], which the paper cites on p.2, found strong backscattering and Anderson localization in valley-Hall waveguides, whose counter-propagating modes are also separated in momentum.

**Alternatives.** Weak or smooth disorder scatters little between distant momenta; that is suppression, not prohibition.

**Standard practice.** Test short-range, layer-asymmetric disorder over increasing length (P-9, P-10).

**Strongest reading.** For a perfectly periodic edge the two branches do not mix; smooth perturbations mix them weakly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.6-7; C-002; C-005; reviewer calculation
- **Would settle it:** Transmission against edge length with sharp one-layer disorder.
- **Summary:** Disorder breaks momentum conservation and can backscatter.

### D-06: Armchair edge results

**Check.** Only in Supplemental S5, not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.6
- **Would settle it:** Supplemental S5.
- **Summary:** Supplement unavailable.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
