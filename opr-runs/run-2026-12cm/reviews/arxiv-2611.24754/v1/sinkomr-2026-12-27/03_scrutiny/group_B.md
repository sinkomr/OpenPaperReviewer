# Group B: vacancy dimers

### B-01: dimer level energies

**Claim (verbatim).** "…the energy position of all four LUDOs in the computed total LDOS agrees well with our spectroscopic findings." (p. 6)

**Internal evidence.** Read from Fig. 2b (±0.02 eV): 0.26, 0.45, 0.61, 0.94 eV. Spectrum (Fig. 2c bias values): 0.27, 0.53, 0.73, 1.09 V. The DFT zero is shifted to fit the experiment, so LUDO agrees by construction. Residuals for the other three are -0.08, -0.12 and -0.15 eV, and the total spread is 0.68 eV calculated against 0.82 eV measured. Fig. 3c shows the same level spacings about 0.23 eV higher without saying that its zero differs from Fig. 2b.

**Literature.** No reference is cited for this.

**Alternatives.** The ordering and spacing pattern (small, small, large) is reproduced, which a wrong configuration would be unlikely to do together with the maps.

**Standard practice.** The alignment should be stated (P-6). Differences of 0.1 eV are usual for PBE without substrate screening.

**Strongest reading.** DFT reproduces the number, order and approximate spacing of the four states, to about 0.15 eV after one rigid shift.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 2c, 3c
- **Would settle it:** A table of measured and calculated level positions with the applied shift.
- **Summary:** Agreement is qualitative: up to 0.15 eV residual after fitting the zero.

### B-02: dimer orbital maps

**Check.** The four measured maps and simulations share nodal structure and mirror symmetry (Fig. 2c); line scans (S4) agree on the energies.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, S4
- **Summary:** The measured patterns resemble the simulated ones for all four states.

### B-03: weak fourth peak near the band edge

**Claim (verbatim).** "The dimer spectrum shows three pronounced peaks deep in the band gap, together with a weak peak close to the onset of the CBM" (p. 5)

**Internal evidence.** Fig. 2a shows three strong peaks and a weak maximum at about 1.08 V. The map at 1090 mV has a distinct nodal pattern (Fig. 2c), and S4 marks the same energy. The weak maximum sits beside regions of negative differential conductance.

**Literature.** DFT predicts a fourth state below the band edge (Fig. 3c); Sun et al. calculate a shallowest pair state 0.11 eV below the conduction band [C-001].

**Alternatives.** A feature from negative differential conductance or setpoint normalisation is possible for the point spectrum (P-13); the spatial map with its own pattern argues for a real state.

**Standard practice.** A spectrum series with tip height would separate the state from setpoint effects; optional given the map.

**Strongest reading.** A weak state exists at about 1.09 V, near the onset of the conduction band.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 2c, S4
- **Summary:** The spectrum and map show a weak state near the band onset, as written.

### B-04: calculated dipole of LUDO+3

**Claim (verbatim).** "The shallow state LUDO+3, on the other hand, gives rise to a transition dipole with comparable intensity to the direct band-to-band transition." (p. 6)

**Internal evidence.** Fig. 2d: the LUDO+3 peak is about 2.6e4 D2/eV2 against about 2.9e4 for the band-edge peak. S7a shows the LUDO+3 feature beside the conduction band.

**Literature.** Sun et al. report that the valence band to shallowest-state transition probability of a vacancy pair is much higher than to the other three states [C-001].

**Alternatives.** The result is for independent-particle PBE matrix elements in a periodic 10x10 cell without substrate, excitons or GW levels (P-15).

**Standard practice.** The claim is stated as a calculation and is consistent with the earlier calculation; the limits bear on what it implies for emission (E-03).

**Strongest reading.** Within the calculation as described, LUDO+3 carries a matrix element comparable to the band edge.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, S7a; C-001
- **Summary:** The calculation shows it, and an independent calculation agrees qualitatively.

### B-05: strain test of the mechanism

**Claim (verbatim).** "Introducing strain shifts the relative energies of CBM and LUDO+3 and simultaneously reduces its transition dipole, confirming the small energy separation…as the decisive factor" (p. 6)

**Internal evidence.** Note 1 and Fig. S7: under 2% tensile strain LUDO+3 moves into the conduction band and the note says a clear distinction between band and defect contributions is not possible. Under 2% compressive strain the K point moves above Q and LUDO+3 mixes with Q states. So one strain sign does not give a readable reduction, and the other changes two things at once (separation and which valley LUDO+3 mixes with). The three colour scales differ (maxima about 5.5, 7.5 and 4.3e4). No integrated LUDO+3 matrix element is tabulated.

**Literature.** Strain control of defect-exciton hybridization is reported by reference [19], which was not opened.

**Alternatives.** The reduction can come from the valley change (momentum selection with the K-point valence band) and not from the energy separation alone.

**Standard practice.** A plot of the LUDO+3 matrix element and its separation from the K-valley edge against strain would test it (P-15).

**Strongest reading.** Strain changes the LUDO+3 matrix element; the calculation as shown does not isolate energy separation as the decisive factor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7, Supplementary Note 1
- **Would settle it:** LUDO+3 matrix element against K-valley separation at several small strains.
- **Summary:** The strain calculation changes several things at once and one case cannot be read.

### B-06: spacing trend

**Check.** Spread of the four peaks (Fig. 3b): 1a 0.82, √3a 0.42, 2a 0.47, 3a 0.35 V; monomer splitting 0.27 V. DFT (Fig. 3c) gives the same ordering. Separation √3a is smaller than 2a, yet its spread is smaller, as stated. One complex per geometry is shown (P-11).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b,c
- **Summary:** The measured spreads follow the stated trend and exception.

### B-07: separation and orientation

**Check.** The non-monotonic √3a case (B-06), reproduced by DFT, shows that distance alone does not set the splitting. A shift from local environment or charge is not excluded for one example per geometry, but the DFT agreement makes it an unlikely cause.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Data and DFT show that lattice direction matters as well as distance.

### B-08: only nearest-neighbour dimers are shallow

**Claim (verbatim).** "Only nearest neighbor dimers have a shallow in-gap state and are thus expected to be optically active." (p. 7)

**Internal evidence.** Fig. 3c shows a split-off state below the conduction band only for 1a. In Fig. 3b the √3a and 3a spectra also have broad features near 1.0-1.15 V, which the paper neither assigns nor rules out. Transition dipoles are calculated for no other dimer.

**Literature.** Sun et al. place the states of two discrete vacancies 0.43-0.48 eV below the conduction band, against 0.11 eV for a pair [C-001], which supports the contrast.

**Alternatives.** The broad features in other dimers may be band-edge or negative-conductance structure; no map of them is shown.

**Standard practice.** Maps at the energies of those features, or dipoles for one other dimer (P-7).

**Strongest reading.** In DFT only the 1a dimer has a shallow state; optical inactivity of the others is an expectation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c; C-001
- **Would settle it:** Maps of the 1.0-1.15 V features of the √3a and 3a dimers.
- **Summary:** DFT supports it; experiment leaves features near the edge in other dimers unassigned.

## Group B summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
