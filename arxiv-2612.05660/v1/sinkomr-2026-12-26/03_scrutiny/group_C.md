# Phase 3: Group C, acoustic realization and bulk

### C-01: Tubes implement the couplings

**Check.** Fig. 3(b) shows the tube topology, and the measured bulk bands follow the full-wave simulation. Whether the structure maps onto Eq. (1) (coupling values, signs, on-site balance) depends on Supplemental S4, which is not available; no tight-binding fit to the full-wave bands is shown. The abstract of [75] [C-007] reports that waveguide length and number change the hopping and shift the on-site frequency; it does not give this design's couplings.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5, Fig. 3(b)
- **Would settle it:** Tight-binding parameters fitted to the full-wave bands, with the geometry.
- **Summary:** Coupling mapping is in the missing supplement.

### C-02: Four maxima at valley positions

**Check.** Fig. 3(c) shows four maxima in the first zone at both frequencies, with the simulated positions inside the bright spots. 'Excellent agreement' is not quantified; the spots are about 0.3 to 0.5 pi/a wide.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the measured maps.

### C-03: Bulk spin-polarized valleys observed

**Claim (verbatim).** "We experimentally validate this mechanism by observing bulk spin-polarized valleys" (Abstract)

**Internal evidence.** Fig. 3(c),(d) show intensity maps. The red and blue spin labels are the simulated positions (caption: "Red and blue circles mark the simulated positions of the spin-up and spin-down valleys"). No measured bulk polarization is shown anywhere in the main text, although a measured <s_y> is given for edge states (Fig. 4b,d).

**Literature.** [C-001] measured pseudospin polarization for boundary states from the two-layer pressure field.

**Alternatives.** The maxima would look the same in an intensity map whatever their pseudospin. Agreement of positions with simulation supports the assignment indirectly.

**Standard practice.** Report the layer-resolved amplitude and relative phase at each valley and the resulting <s_y> (P-11).

**Strongest reading.** Four bulk valleys are observed where simulation places spin-up and spin-down valleys.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(c),(d) and caption
- **Would settle it:** Measured <s_y> at the four valleys from data presumably already taken.
- **Summary:** Valleys are observed; their spin polarization is taken from simulation.

### C-04: Bulk gap

**Check.** Fig. 3(d) shows no measured intensity between the valley extrema near 4.32 and 4.49 kHz. No uncertainty or linewidth is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The gap is visible in the measured dispersion.

### C-05: Bulk-edge correspondence gives gapless states

**Claim (verbatim).** "By bulk-edge correspondence, the nontrivial topology of these spin-polarized valleys gives rise to the subsequent observation of gapless helical edge states within the bulk gap." (p.6)

**Internal evidence.** Asserted. The spin Chern number is the same at theta = 0, where the edge spectrum is gapped (B-05, B-08), so it cannot by itself account for gaplessness.

**Literature.** [C-001] and [C-004] show that nonzero spin Chern numbers without time reversal need not give gapless boundaries.

**Alternatives.** Gaplessness here comes from the momentum arrangement at this particular edge, not from a bulk theorem.

**Standard practice.** Separate what the invariant guarantees from what the boundary decides (P-8).

**Strongest reading.** The bulk topology is consistent with a counter-propagating pair on each edge; whether it is gapless depends on the boundary.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp.4-6; C-001; C-004; reviewer calculation
- **Would settle it:** Edge spectra for several terminations.
- **Summary:** Bulk topology gives the edge pair, not its gaplessness.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: C-04 text trimmed to the gap statement
