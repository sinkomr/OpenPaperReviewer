# Group C: Intra-unit-cell observations

Common to this group: all map data come from one field of view of about 1.6 nm × 1.4 nm (≈ 4 × 4 unit cells, Fig. 1(b) dashed box), one setpoint (30 mV, 85 nA) and, as far as the paper says, one tip and one crystal (P-11, P-15, P-17). The assignment of Cu and O positions is overlaid on the simultaneous topography; the method of assignment and any drift correction are not described (P-9, P-16, P-23), and the overlaid lattice is visibly non-orthogonal. The 2 Å scale bars in Fig. 2(a,b) imply a Cu–Cu spacing of about 3.2 Å for the overlaid lattice, while Fig. 2(c) gives about 0.37 nm and Fig. 4 uses 3.83 Å (P-3, P-22); the distance axis of Fig. 2(c) is consistent with a0, so the scale bars look mis-sized. None of these alters the site pattern, which is read against the overlaid lattice.

### C-01: pronounced intra-unit-cell modulation of g0

**Claim (verbatim).** "Remarkably, the zero-bias conductance exhibits a pronounced intra-unit-cell modulation" (p3 R – p4 L)

**Internal evidence.** Fig. 2(b) shows a periodic pattern of bright spots on the a0 scale; along path A (Fig. 2(c)) g0 swings between ~2 nS and 5.6–10 nS, a contrast of 3–5, well above the pixel-to-pixel noise visible in Fig. 2(d) (~0.5 nS). The same modulation appears in the line spectra of Fig. 3(c,d,f,g), which were recorded as separate measurements along A and B, so it is not a single-map artefact.

**Literature.** The independent study [46] reports sub-unit-cell modulation of the zero-bias Josephson conductance on Bi2212 with a different tip, temperature and setpoint, and a uniform map on s-wave Pb [C-004]; [38] predicted such modulation [C-001].

**Alternatives.** Topographic crosstalk (a constant-current setpoint artefact) would make g0 track the corrugation; here g0 is low both at Cu sites (topographic maxima) and at plaquette centres (topographic minima) and high at the bridge positions in between, so it does not simply track height. Scanner noise or drift would not produce a lattice-periodic pattern repeated in independent line scans.

**Standard practice.** A second field of view, a second tip or a second setpoint would be expected for a careful demonstration (P-11, P-15, P-17); the observation itself is shown clearly.

**Strongest reading.** As written, for the field of view shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b,c), Fig. 3(c,d,f,g); C-004

### C-02: maxima near O sites

**Claim (verbatim).** "The conductance maxima are predominantly located near the O sites" (p4 L)

**Internal evidence.** Along path A the four maxima fall on the marked O positions (0.07, 0.44, 0.82, 1.17 nm); along path B the maxima at 0.6 and 0.97 nm fall on the marked O positions of the other sublattice. Fig. 3(d) shows the same alignment. However, the two O sublattices are not equivalent: path A (bond-direction O between Cu along x) peaks at 5.6–10 nS, path B (O on the perpendicular bonds) at ~3.6–6.4 nS, and in Fig. 2(b) the brightest spots sit mainly on the first sublattice, so the map looks closer to one bright spot per unit cell than to two. The claim as written ("near the O sites") is still met. The site assignment depends on the unstated registration procedure; Bi atoms of the BiO surface lie above Cu, which the overlay follows, the same convention used in [46] [C-004].

**Literature.** O-site maxima for an s-wave tip on d-wave Bi2212 were predicted in [38] [C-001] and reported independently in [46] [C-004].

**Alternatives.** A half-lattice registration error would swap Cu with one O sublattice; the simultaneous topography with Bi maxima at the assigned Cu sites, and the independent line scans, argue against it.

**Standard practice.** A described registration procedure and statistics over all O and Cu sites in the map, with their spread, would be expected (P-12, P-16, P-23).

**Strongest reading.** As written, with the note that the two O sublattices differ by a factor of about 1.5 in peak height.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b,c), Fig. 3(d,g); C-001; C-004

### C-03: suppression near Cu sites

**Claim (verbatim).** "whereas the response is suppressed near the Cu sites." (p4 L)

**Internal evidence.** g0 at the four Cu positions on path A is 1.9–2.6 nS against 5.6–10 nS at neighbouring O sites (Fig. 2(c)); the four Cu-site spectra in Fig. 3(b) show no zero-bias bump (≈0.5 a.u. at zero bias), unlike the O-site spectra.

**Literature.** Predicted by [38] (Ic vanishes above Cu) [C-001]; reported by [46] [C-004].

**Alternatives.** Same as C-02 (registration). A low tunnelling matrix element at Cu in general would also lower the quasiparticle conductance there, but the wide-bias spectra along A (Fig. 3(e)) show no comparable modulation.

**Standard practice.** As for C-02.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c), Fig. 3(b,c,d); C-001; C-004

### C-04: weaker response along the diagonals

**Check.** Fig. 2(d) shows g0 of ~1–4.5 nS along C and D with no peaks comparable to path A, matching the claim as written. Note that diagonals through Cu pass only through Cu sites and plaquette centres, never through O sites, so the absence of "the prominent maxima observed near the O sites" follows from the paths' geometry (see C-06). Path D reaches 4–4.5 nS near 1.1–1.3 nm, comparable to the weaker path-B maxima; the paper does not comment.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-05: finite diagonal signal from quasiparticle background

**Check.** The hedged attribution ("may be attributed") is consistent with the Cu-site spectra (Cu sites lie on the diagonals), which show finite zero-bias conductance and no zero-bias peak (Fig. 3(b)). The background is not measured separately (P-28).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-06: strong directional dependence

**Claim (verbatim).** "The contrast between the bond-direction and diagonal profiles reveals a strong directional dependence of the intra-unit-cell zero-bias conductance." (p4 L)

**Internal evidence.** The contrast exists (C-02, C-04). But O sites lie a0/(2√2) ≈ 1.35 Å from the nearest Cu–Cu diagonal, and the bond-direction paths pass through O sites while the diagonal paths cannot. Any signal concentrated on O sites (for example an isotropic spot narrower than ~1.35 Å in radius) would give the same bond/diagonal contrast. The data therefore show low g0 everywhere along the diagonals (Cu sites, plaquette centres and points in between), which is consistent with diagonal nodal lines, but do not separate a directional (nodal-line) property from simple O-site localization. The map pixel size (~0.4 Å) would allow a test, for example of the shape of the bright spots (diamond-like in the model of Fig. 4(b)), but none is reported.

**Literature.** The model of [38] and of Fig. 4 predicts zero lines exactly along the diagonals [C-001]; [46] describes zero lines along the next-nearest-neighbour Cu lines [C-004].

**Alternatives.** O-site-localized enhancement without nodal lines, as above; not excluded.

**Standard practice.** P-6, P-13: a comparison that could tell the two apart (spot shape, or g0 along a line parallel to the diagonal through O sites) would be needed for "directional dependence" as a distinct finding.

**Strongest reading.** g0 is low along the Cu–Cu diagonals and high near O sites on the bonds; this is consistent with, but does not on its own demonstrate, diagonal nodal lines.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a–d); geometry of paths C and D
- **Would settle it:** a g0 profile along a line parallel to the diagonal passing through O sites, or a quantitative comparison of the measured spot shape with the diamond-shaped maxima of Fig. 4(b).

### C-07: zero-bias peak at O sites, suppressed at Cu sites (site spectra)

**Claim (verbatim).** "As highlighted in the insets, a pronounced zero-bias conductance peak is observed at the selected O sites, whereas the corresponding feature is strongly suppressed at the Cu sites." (p4 L)

**Internal evidence.** Fig. 3(a): zero-bias values about 1.9 (O-2), 1.3 (O-3), 1.2 (O-4) and 1.0 (O-1) a.u. against ~0.5 a.u. at all four Cu sites (Fig. 3(b)); the peak is clear at O-2 and weak at O-1. The contrast with Cu holds at every site shown. The sites are four of each kind, chosen as "representative" with no stated rule (P-13). The modulation amplitude for these spectra is not stated (P-18).

**Literature.** Consistent with [38] and [46] [C-001, C-004].

**Alternatives.** As for C-02 and C-03.

**Standard practice.** Averages over all O and Cu sites in the map, with spread, would make the contrast quantitative (P-12).

**Strongest reading.** As written; "pronounced" fits O-2 best.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a,b)

### C-08: line-scan maxima coincide with O sites

**Check.** In Fig. 3(c,d) the zero-bias maxima at ~0.05, 0.43, 0.8 and 1.15 nm align with the O labels and agree with Fig. 2(c) along the same path; Fig. 3(f,g) shows the same along B. Registration caveat as in the group note.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-09: reproducible across multiple lattice periods

**Check.** Four O maxima along A and three to four along B within the one field of view show the contrast repeating over several periods, as claimed. Peak heights along A vary by a factor of ~1.8 (5.6–10 nS), unexplained. The claim is limited to repetition within the map; reproducibility across regions, tips or crystals is not claimed and not shown (P-11).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-10: site-dependent Josephson contribution

**Claim (verbatim).** "the oxygen-centered enhancement and copper-site suppression are associated with the spatial evolution of the narrow zero-bias peak, consistent with a strongly site-dependent Josephson contribution." (p4 L)

**Internal evidence.** In Fig. 3(c,f) the narrow zero-bias peak itself appears at O positions and vanishes at Cu positions, while the wide-bias spectra (Fig. 3(e)) and the ±1 mV quasiparticle background (Fig. 3(a,b)) change little. So the map contrast sits in the narrow peak, which Group B ties to pair tunnelling.

**Literature.** [38] predicts exactly this distinction between the Josephson and LDOS patterns [C-001].

**Alternatives.** (i) Setpoint normalization: at constant 30 mV/85 nA the tip height follows the integrated LDOS; if the pair and quasiparticle channels decay differently with height, g0 could acquire sub-unit-cell contrast not present in Ic at fixed height. The paper does not vary the setpoint (P-17). The independent observation of the same pattern at −5 mV/8 nA in [46] makes a pure setpoint artefact less likely [C-004]. (ii) Quasiparticle background: excluded for the contrast by the spectra above.

**Standard practice.** P-17, P-27: a map at a second setpoint, or an IcRN-type normalization as in [34] [C-008].

**Strongest reading.** As written ("consistent with").

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a–g); C-001; C-004

## Group C summary

- Verdicts: 9 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-04, C-10 (for D-05, D-06, E-01)
- Registry changes made in this phase: none
