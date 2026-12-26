# Phase 3: Group C, Zone-dependent extinction

### C-01: 2DEG pockets alternate with zone

**Claim (verbatim).** "2DEG subband pockets visible in zones (0, 0, 8), (0, 0, 12), and (0, 0, 16), but suppressed in zones (0, 0, 10) and (0, 0, 14)." (Sec. IV, p. 6; Fig. 2)

**Internal evidence.** Fig. 2a has five peaks (about 380, 620, 820, 1145, 1400 eV) and baseline-level signal through zones 10 and 14. In zone 8 only +k0 is in range.

**Literature.** The authors' 2023 study [18] [C-010] maps the pockets in zone (0,0,12) only in its Fig. 2.

**Alternatives.** Photon flux and attenuation vary smoothly with hν (C-012) and cannot make two nulls between strong peaks. The reviewer's calculation gives an exact zero in zones 10 and 14 for this state.

**Standard practice.** Checklist P-4: the nulls themselves act as the control.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b
- **Summary:** Fig. 2a shows peaks only in the 4n zones, matching the symmetry selection rule.

### C-02: VB features strongest in zones 10 and 14

**Claim (verbatim).** "intense valence-band features appear in zones (0, 0, 10) and (0, 0, 14), while they are strongly attenuated in the neighboring zones" (Sec. IV, p. 6; Fig. 2d)

**Internal evidence.** Fig. 2d shows bright band tops at Γ in zones 10 and 14. Zone 12 still shows a dispersing band away from the zone centre, and zone 16 is noisy because the overall signal is low there.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** The decay with hν would explain zone 16 but not zone 12 lying below zone 14.

**Standard practice.** No zone-integrated numbers are given (P-14).

**Strongest reading.** As written for the region near Γ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Summary:** Near Γ the valence bands are bright in zones 10 and 14 and weak in 12 and 16.

### C-03: VB suppressed in the central zone at −3 and −6 eV

**Claim (verbatim).** "the valence-band (the −3 and −6 eV panels of Fig. 3b) is suppressed in the central zone (0, 0, 12), while the nearest-neighbor zones to the left and right, (−2, 0, 12), (+2, 0, 12), and to its top and bottom, (0, 0, 14) and (0, 0, 10), exhibit high valence-band intensity." (Sec. IV, pp. 7-8; Fig. 3b)

**Internal evidence.** At −6 eV the large ring of zones 10 and 14 is absent in zone 12, leaving diffuse spots near the corners. At −3 eV zone 12 shows a clear diamond-shaped contour, and the paper's own simulation (Fig. 3c) also shows a ring there. The reviewer mapped the Fig. 3b raster back through its colour bar: mean level inside radius 0.75·2π/a of each Γ at −3 eV is about 0.11 (zone 12), 0.13 (zone 14) and 0.17 (zone 10); at −6 eV about 0.05, 0.09 and 0.10. This is a rough measure from a rendered image with no error bar.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** Different bands cross −3 eV in different zones. The extinction is band-specific, not a suppression of all valence-band emission in the zone.

**Standard practice.** Checklist P-14: no intensity ratio is given anywhere.

**Strongest reading.** Specific valence-band sheets vanish or weaken in zone (0,0,12) while others remain; the zone mean is lower than above and below at both energies, clearly at −6 eV and weakly at −3 eV. The complementarity rests on Fig. 2 and the −6 eV panel, so no conclusion changes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c, p. 7
- **Would settle it:** Publish zone-resolved, band-resolved intensities (EDC or MDC fits) for Fig. 3b with their ratios.
- **Summary:** Suppression is clear at −6 eV; at −3 eV the central zone is weaker but still carries a clear contour.

### C-04: Complementary extinction between band-edge states

**Claim (verbatim).** "we report the first experimental observation and theoretical identification of complementary zone-dependent extinction between band-edge states of distinct orbital symmetry in silicon" (Abstract)

**Internal evidence.** This claim is judged for the effect itself; priority is judged in F-01. Fig. 2 shows it clearly for zones 10-14 at k∥=0. Eq. (6) with A2 = ±A1 gives |S|² = 4, 0 for even h+k+l but 2 for both bands when h+k+l is odd, so no complementarity exists in odd zones (the paper uses this in F-02). The heavy/light-hole weights are not extinct away from Γ: the reviewer finds sublattice factors of 1.16 and 0.84 at kz = 0.74·2π/a and equal at X (05_methods.md).

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** Flux or geometry cannot produce opposite alternation for two bands measured in the same scan.

**Standard practice.** Checklist P-7.

**Strongest reading.** As written: the claim is limited to band-edge states and to a zone-dependent effect. The paper gives the zones itself (Eqs. 7-8, pp. 8-9) and says the (110) geometry lifts the selection rules (p. 10), so odd zones and valence states far from the edge lie outside the claim.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. (6)-(8), Fig. 2; reviewer calculation
- **Summary:** Fig. 2 and Eqs. (6)-(8) show the 2DEG and near-Γ valence states selected in opposite even-index zones.

### C-05: Extinction extends across 3D momentum space

**Claim (verbatim).** "extending across the full three-dimensional momentum space" (Abstract)

**Internal evidence.** Data cover the (100) and (110) planes. In Fig. 3 the 2DEG in the neighbouring zones (±2,0,12) is outside the field of view (p. 8). In Fig. 4 the caption states that at −6 eV the predicted inversion is less evident in the data. In odd-index zones Eq. (6) gives equal factors for both bands.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** No competing explanation applies to this statement.

**Standard practice.** Checklist P-7.

**Strongest reading.** Both bands alternate along k⊥; in-plane, the valence-band alternation is seen in two vertical planes and the rest rests on the model. The paper reports the (±2,0,12) field-of-view gap and the Fig. 4 caveat, but its closing sentence of Sec. IV does not carry them.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3-4 and captions
- **Would settle it:** Maps on a third, non-equivalent plane or a constant-energy volume, with zone-integrated ratios for both bands.
- **Summary:** The complementarity is measured along k⊥; in-plane it is measured mainly for the valence bands, and odd zones are not complementary.

### C-06: Fig. 4 data separate inversion from a G-shift

**Claim (verbatim).** "The (Γ̄–X̄, Γ̄–K̄) data in Fig. 4 exhibit a more complex modulation pattern than the simple checkerboard; because of this richer structure, they resolve the question and confirm that the 2DEG and valence-band patterns are related by a shift of one Brillouin zone along k⊥" (Sec. IV, p. 8)

**Internal evidence.** With θ = π(h+k+l)/2, |1+e^{iθ}|² = 4 − |1−e^{iθ}|², and |1−e^{i(θ+π)}|² = |1+e^{iθ}|². So 'intensity inversion' and 'shift by G002' are the same function in every zone, odd ones included. They differ only if inversion means swapping extinct and non-extinct zones. The 2DEG pockets seen at |k∥| ≈ 1.4·2π/a in Fig. 4b (odd zones) do exclude that binary swap.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** No competing explanation applies to this statement.

**Standard practice.** No further step is required for the claim as judged.

**Strongest reading.** The data exclude a binary swap of extinct and non-extinct zones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (6), Fig. 4
- **Would settle it:** Say which operation is meant and show the odd-zone intensities of both bands.
- **Summary:** Only a binary bright/dark swap is excluded; an intensity inversion is identical to the shift under Eq. (6).

### C-07: Model accounts quantitatively for the extinction

**Claim (verbatim).** "quantitatively accounts for the extinction patterns" (Abstract)

**Internal evidence.** No ratio, residual or goodness-of-fit compares model and data. The one numerical overlay, Fig. 2a (2DEG line), shows the predicted nulls of zones 10 and 14 at the data baseline, after a k⊥ rescaling. The valence-band comparison is by eye: Fig. 3b at −6 eV has diffuse spots in zone 12 absent from the simulation, and the Fig. 4 caption says the −6 eV inversion is less evident in data.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** Agreement in which zones are bright follows from symmetry alone and does not test the model's quantitative parts.

**Standard practice.** Checklist P-14.

**Strongest reading.** The model reproduces which zones are bright or dark, including the 2DEG nulls of Fig. 2a; for the valence-band maps the agreement is visual.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-4, captions
- **Would settle it:** Report measured and simulated zone-intensity ratios with uncertainties and a goodness-of-fit.
- **Summary:** The 2DEG nulls match in Fig. 2a; the valence-band comparison is visual and partly disagrees.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
