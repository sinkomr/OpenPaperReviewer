# Group C: Site-dependent Josephson observations

Passages re-read: pp. 5–7; Fig. 3 (page 6, also rendered at 300 dpi for panel a); Fig. 4 (page 7, rendered at 300 dpi and pixel pitch measured); ED Figs 3–4 (pages 16–17).

### C-01: Pronounced intra-unit-cell modulation of the Josephson signal

**Claim (verbatim).** "Measurements at ultra-low temperatures reveal a pronounced modulation of the Josephson tunneling signal at different locations inside the crystallographic unit cell." (Abstract)

**Internal evidence.** Fig. 3b shows six spectra with a zero-bias peak of ~10–13 nS and seven spectra with no visible peak (noise ~±1 nS), all at the same setpoint (−7 mV, 4 nA); Fig. 3c the corresponding I-V curves (Im ~0.7–1 pA against near zero). ED Figs 3–4 repeat this in two further fields (85 and 106 mK). Fig. 4b–d maps Im on a ~0.038 nm grid (I counted ~40 map pixels across the 1.51 nm field, matching the stated 703 pixels/nm²) and shows spots of ~0.3–0.5 pA separated by near-zero regions on the sub-0.4 nm scale. The contrast is large compared with the visible noise.

**Literature.** Ref. 23 (same group) reports sub-unit-cell Josephson modulation on Bi2Sr2CaCu2O8+x with an s-wave tip [C-002]; ref. 25 predicts such modulation [C-001].

**Alternatives.** (i) Tip change during acquisition: the alternation in Fig. 3b follows the site type rather than acquisition order (order not stated) and repeats in three fields and one map, which argues against a random tip change. (ii) Setpoint effect: all sites use the same constant-current setpoint; a setpoint effect would modulate the signal's magnitude but is not shown to produce near-zero values; it is not tested by changing the setpoint (P-27). (iii) Lock-in or feedback artefacts tied to the lattice: not plausible for a zero-bias peak absent at some sites at the same setpoint.

**Standard practice.** Atomic-scale modulation of a spectroscopic signal is normally shown in maps with the setpoint varied and with more than one tip (P-25, P-27). Here three point-spectrum fields and one 1.5 × 1.2 nm map are shown with one tip condition. For the observation as stated ("a pronounced modulation") this is sufficient; the gaps matter for the site assignment (C-02, C-03) and the interpretation (E-06).

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b–e; Fig. 4b–d; ED Figs 3–4

### C-02: Distinct signal above O sites

**Claim (verbatim).** "A distinct Josephson tunneling signal is detected above O sites in the underlying CuO2 plane" (Abstract)

**Internal evidence.** All 13 spectra marked as O sites in Fig. 3 and ED Figs 3–4 show a clear zero-bias peak (Fig. 3b, ED Fig. 3b, ED Fig. 4b). In Fig. 4b–d, measured on the 1.51 × 1.17 nm map, the bright spots fall on a square grid of ~0.27 nm spacing offset from the yellow Cu markers by half a Cu–Cu bond, i.e. on the O positions of the overlaid lattice (my reading of the 300 dpi rendering; several spots are displaced by up to ~0.1 nm from the nominal O position). The spot intensity varies by a factor of two or more between nominally equivalent O sites (Fig. 4b), which the paper does not discuss (P-20).

The assignment of positions rests on lattice overlays. The method of registration (lattice fit, drift correction, how markers were placed) is not described (P-30, P-35). In the −90 mV topograph of Fig. 3a the Bi lattice is not clearly resolved at the published resolution, and the marker positions there are not a regular lattice: nearest-neighbour Cu markers are ~0.42–0.49 nm apart and next-nearest ~0.60 nm, against 0.38 and 0.54 nm expected (measured on the 300 dpi rendering with the 0.5 nm scale bar). Positional errors of ~0.05–0.1 nm are small compared with the 0.19 nm O–Cu distance, so the assignment is probably right, but it is not documented. In Fig. 4, where the map and topograph are simultaneous, the overlay is better constrained.

**Literature.** The ref. 23 authors report the same O-site maximum on Bi-2212 [C-002]; ref. 25 predicts it [C-001].

**Alternatives.** (i) Site misregistration: mitigated by the simultaneous topograph in Fig. 4 and the fact that the bright spots form the full O sublattice (both Ox and Oy), which a lateral shift of a Cu-centred pattern would not produce. (ii) An offset between the tip atom carrying Josephson current and the one carrying quasiparticle current: the same geometric argument applies. Neither is formally excluded.

**Standard practice.** Lattice registration by fitting the topograph (for example Lawler–Fujita drift correction) and stating the registration uncertainty is standard in sublattice-resolved STM (P-35). This disclosure is needed for site-specific claims, but the observation itself is visible in the data.

**Strongest reading.** As written, with the assignment of "O sites" resting on an undocumented overlay.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a–b; Fig. 4a–d; ED Figs 3–4

### C-03: Signal nearly vanishes along the Cu-plaquette diagonals

**Claim (verbatim).** "whereas the signal nearly vanishes above the Cu-plaquette diagonals, including Cu sites and plaquette centers." (Abstract)

**Internal evidence.** At 7 Cu and 7 hollow positions (Fig. 3b: 4 + 3; ED Fig. 3b: 3 + 3; ED Fig. 4b: 1 + 1) no zero-bias peak is visible above noise of roughly ±1 nS, against 10–16 nS at O sites; I-V curves are flat. So at the sites probed the pair signal is below roughly a tenth of the O-site value in gJ (about a third in Ic, since gJ ∝ Ic²). The paper does not quantify this ratio or the noise floor ("almost vanishes") (P-18, P-34).

The claim extends from these sites to the diagonal lines. Only Fig. 4 tests lines, and only one diagonal is marked (blue dashed line). Along it the map is lower than at O sites, but in Fig. 4b there are pixels of moderate intensity within ~0.08 nm of the dashed line (lower right), at about two to three map pixels from the line. No line profile or statistics across all diagonals in the field are given. The map covers ~4 × 3 unit cells on one crystal.

**Literature.** Ref. 25 predicts exact zeros along the diagonals for an ideal tetragonal d-wave state with a point tip, and that impurities make Ic non-zero above nearby Cu sites, "comparable to its largest value near O sites" [C-001]. Real Bi-2223 is orthorhombic and supermodulated, so "nearly vanishes" (not exactly) is what one would expect even for d-wave; the paper's own wording is appropriate.

**Alternatives.** Constant-current setpoint: ref. 25 finds the quasiparticle LDOS largest near Cu sites [C-001], so the tip is likely farther from the surface above Cu at constant current, which would reduce the Josephson signal there for reasons other than symmetry. ED Fig. 6 (different tip, 150 mV setpoint) shows similar spectral shapes at the three site types, which limits but does not remove this concern for the −7 mV Pb-tip setpoint. A setpoint series (as ref. 23 shows for Fe(Te,Se)) is not given.

**Standard practice.** A quantified site contrast with noise floor, line profiles across several diagonals, and a setpoint or tip-height series would normally accompany a claim of near-zero signal (P-18, P-27, P-34, P-37).

**Strongest reading.** At the 14 Cu and hollow positions probed in three fields on one crystal, the Josephson signal is below the visible noise, roughly an order of magnitude lower in gJ than at O sites; along the one diagonal marked in a single ~1.5 nm map the signal is reduced. "Nearly vanishes along the diagonals" as a general property of the lattice is shown only in that one map and is not quantified.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b–e; Fig. 4b–d; ED Figs 3–4; C-001
- **Would settle it:** a larger Josephson map (several nm) with line profiles of gJ or Im along and across all diagonals and the O-site/Cu-site ratio with its noise floor, repeated at two setpoints.

### C-04: Projection of Cu and O sites onto the BiO surface

**Check.** In BSCCO the surface Bi atoms sit above the Cu atoms of the CuO2 plane, and planar O lies between nearest-neighbour Cu, so O projects to the midpoints of nearest-neighbour Bi; this is the standard assignment used in sublattice-resolved STM on BSCCO and in ref. 23's Bi-2212 data ("the visualized atoms are Bi atoms, which reside directly above the Cu atoms") [C-002]. The structural statement is correct; how it was applied to place the markers is addressed under C-02.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-05: Reproduced in different regions, "demonstrating that our observations are reliable"

**Claim (verbatim).** "The same site dependence can be reproduced in different sample regions (Extended Data Figs. 3-4), demonstrating that our observations are reliable." (p. 6)

**Internal evidence.** ED Fig. 3 (6 O, 3 Cu, 3 hollow sites, 85 mK) and ED Fig. 4 (one site of each type, 106 mK) show the same pattern; the topographs and spectra differ from Fig. 3, so they are separate data (P-6). Their size (1.61 nm) and whether they come from separated regions, the same cleave, or the same tip is not stated. ED Fig. 3a shows the markers clustered around a dark topographic depression, which may be a surface defect; the paper does not comment.

**Literature.** Ref. 23 supports its Fe(Te,Se) result with a second tip and different setpoints [C-002]; no equivalent is given here.

**Alternatives.** A tip-specific artefact would reproduce across regions if the same tip were used; the paper does not say whether more than one tip was used (P-25, P-33). ED Fig. 2 shows this kind of tip gives no atomic-scale contrast on Pb, which argues against a pure tip artefact.

**Standard practice.** Reliability of an STM observation is normally shown with several tips, cleaves or samples and stated counts (P-17, P-33). Three fields with one stated tip condition support reproducibility within a session, not "reliability" in general.

**Strongest reading.** The site dependence is repeated in two further small fields of view (with 1 and 3 positions per site type), apparently on the same crystal; reproducibility across tips, cleaves or samples is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Figs 3–4; p. 6
- **Would settle it:** the same site-resolved measurement with a second, independently prepared Pb tip, with the number of tips, cleaves and fields stated.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03 (E-05, E-06); C-04 (D-03)
- Registry changes made in this phase: none
