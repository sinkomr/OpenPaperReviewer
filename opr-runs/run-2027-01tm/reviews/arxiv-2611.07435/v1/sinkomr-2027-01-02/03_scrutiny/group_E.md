# Scrutiny, group E: Sublattice polarization

### E-01: Sublattice contrast reverses across a wall

**Claim (verbatim).** "their flat-band differential conductance maps select complementary carbon sites: the dominant signal lies on the A sublattice in h̄-HTG and on the B sublattice in h-HTG" (p. 5, Fig. 4d,f)

**Internal evidence.** Fig. 4d,f look noisy by eye, so this review tested the embedded raster. (1) Fitting each zoom with the three first-order lattice harmonics, the fitted value at one honeycomb vertex minus the opposite one is about +0.04 to +0.05 nS in d and −0.06 to −0.08 nS in f, for the drawn and a topograph-based registration. (2) Demodulating strips a and b (3 nm Gaussian window) against the topograph, the summed odd component is about +8 pS (colour-bar units) on the left and −3 to −9 pS on the right, changing sign near mid-strip. In (2) only one of the three lattice directions clearly changes sign; the other two keep theirs, which points to a direction-dependent offset (tip shape or drift) comparable to the signal. These are estimates from a rendered figure, not the raw data.

**Literature.** None cited.

**Alternatives.** Tip change between the two regions is unlikely since one scan covers both; tip asymmetry gives a constant offset and cannot by itself reverse the net sign.

**Standard practice.** One region per side, one wall, one energy; no repeat, no statistics across AAB sites and no registration procedure. (P-9, P-14, P-15, P-18)

**Strongest reading.** Within this scan the net sublattice asymmetry of the dI/dV relative to the topograph reverses between the two sides.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 4d,f
- **Summary:** Noisy, but an independent demodulation of the figure raster finds the net sign reversal.

### E-02: Topological change revealed

**Claim (verbatim).** "we reveal the topological change across a domain boundary by imaging the reversal of sublattice polarization." (Abstract)

**Internal evidence.** What is imaged is a change of which top-layer sublattice carries more dI/dV weight. That follows from the C2z relation of the two local registries (B-01), whatever the band topology. The step from there to opposite valley Chern numbers uses the model; no calculated sublattice-resolved LDOS is shown.

**Literature.** In [25] the Chern basis is sublattice polarized in the chiral limit [C-002], a theoretical link.

**Alternatives.** A topologically trivial system with two C2z-related registries would show the same reversal.

**Standard practice.** An invariant-sensitive measurement, such as a Landau-fan or field response per domain. (P-10, P-11)

**Strongest reading.** The sublattice asymmetry reverses across the wall, consistent with C2z-related domains that theory assigns opposite valley Chern numbers.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4, p. 5; C-002
- **Would settle it:** Show calculated sublattice LDOS for both registries and measure a topological response domain by domain.
- **Summary:** Images a symmetry reversal; the topological change is inferred from the model.

### E-03: Topology tied to sublattice

**Claim (verbatim).** "The topological character of the flat bands is intimately tied to wavefunction localization on a graphene sublattice" (Abstract)

**Internal evidence.** No calculation of sublattice weight is shown.

**Literature.** [25] constructs sublattice-polarized Chern bands (A: +1, B: −2) in the chiral limit [C-002]; the realistic parameters used in S1.1 (w_AA/w_AB = 0.68) are away from that limit, and the summed flat-band LDOS contains both.

**Alternatives.** Partial polarization from C2z breaking without a one-to-one link to Chern number.

**Standard practice.** Plot the model's sublattice weights. (P-19)

**Strongest reading.** In an idealized limit the Chern basis is sublattice polarized; for the realistic model the degree of polarization is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S1.1; C-002
- **Would settle it:** Report sublattice polarization of the two flat bands with the paper's parameters.
- **Summary:** Holds as a chiral-limit statement; not quantified for this model.

### E-04: Similar topography in both domains

**Check.** Fig. 4c and e show the same honeycomb; this review's harmonic fits give similar amplitudes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5
- **Summary:** Directly visible.

### E-05: Reversal between energies

**Claim (verbatim).** "The preferred sublattice reverses between the two energies while the honeycomb reference remains fixed." (p. 5, Fig. 4h,i)

**Internal evidence.** No topograph for h and i is shown, so the fixed reference cannot be checked. The caption calls the maps registered, and the drawn honeycombs sit at the same positions in the two frames with the other sublattice marked; how the registration was made is not described. The two maps' lattice contrasts do differ strongly (the three harmonics are shifted by about 120-180° in frame coordinates; estimate of this review).

**Literature.** None.

**Alternatives.** Drift between the two maps would imitate a change of sublattice.

**Standard practice.** Show the simultaneous topograph for each map and the registration. (P-8, P-18)

**Strongest reading.** The two energies give clearly different lattice-scale patterns.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4h,i
- **Would settle it:** Publish the topographs acquired with h and i and the registration used.
- **Summary:** The common topographic reference is not shown.

### E-06: Contrast is electronic

**Claim (verbatim).** "This energy dependence supports an electronic wavefunction origin for the contrast." (p. 5)

**Internal evidence.** A purely geometric or tip-shape contrast would keep the same pattern at both energies under one setpoint; the two maps differ in pattern and amplitude. This holds without deciding which sublattice is preferred.

**Literature.** None.

**Alternatives.** Setpoint effects vary with energy but not enough to move the maxima.

**Standard practice.** Adequate as a supporting statement. (P-7)

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4h,i
- **Summary:** Energy-dependent pattern is not expected from geometry alone.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
