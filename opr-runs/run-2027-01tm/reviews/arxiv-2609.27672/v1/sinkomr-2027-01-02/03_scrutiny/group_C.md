# Phase 3: Group C, Monolayer electronic structure

### C-01: Monolayer pockets and replicas

**Claim (verbatim).** "With this calibration, the monolayer map in Fig. 3(b) shows a set of SnTe-derived hole pockets in addition to the graphene-derived replica features." (p.3, Fig. 3(b))

**Internal evidence.** The reviewer sampled the embedded Fig. 3(a) and 3(b) images azimuthally. At the six angles where bare graphene has replica spots (30° + 60n), the monolayer peaks sit at the same radius as the replicas (81–89 px in (b), 79–89 px in (a)) and are the brightest features. At the other six angles (60n), bare graphene has little structure (local excess 4–12 grey levels) while the monolayer shows peaks (excess 37–76) at a smaller radius, about 73 px, roughly 0.57 Å⁻¹. That matches the calculated valence-band maximum near 0.8 ΓX = 0.56 Å⁻¹.

**Literature.** Replica assignment follows [26]–[28], not opened.

**Alternatives.** All twelve features being replicas is excluded by the six positions where graphene has none.

**Standard practice.** Marking the replica positions on Fig. 3(b), or showing a difference map, would separate them. The "Y" arrow points at a position that coincides with a replica.

**Strongest reading.** SnTe pockets are present; half of the apparent twelvefold set overlaps graphene replicas.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b
- **Summary:** SnTe pockets show up at six angles free of replicas; the other six overlap replicas.

### C-02: Monolayer valence-band width

**Claim (verbatim).** "Since the valence-band maximum remains near the Fermi level, the experimental valence-band width is about 1.0 eV" (p.3)

**Internal evidence.** The flat band is at 0.95 ± 0.05 eV (Fig. 3e, reviewer's reading). In the same panel the dispersing arms fade above about 0.4 eV and no band is seen reaching E_F, although the thick film's bands do (Fig. 3f). The authors' best reply is the map of Fig. 3(b), near E_F, which shows SnTe pockets (C-01); but it comes from the other growth system and a 10.9 eV laser, with no energy window or resolution stated. No uncertainty, EDC or definition of the width is given.

**Literature.** STM standing-wave spectroscopy of a SnTe monolayer on graphene places the valence-band edge at −0.15 eV [C-004]. A STM review gives a Sn-vacancy density in the layered phase several orders of magnitude below that of bulk [C-001]. Growth conditions differ, so this need not apply to the present film.

**Alternatives.** If the maximum is 0.15 eV below E_F, the width is about 0.95 − 0.15 = 0.80 eV. Nothing shown excludes this.

**Standard practice.** EDCs or a curvature plot through the maximum along the domain-averaged cut, with the extracted energy and its uncertainty (P-18, P-21).

**Strongest reading.** The flat band lies near 0.95 eV; a width of 1.0 eV assumes the maximum is at E_F, which the thin-film spectrum does not show.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e; C-004
- **Would settle it:** EDCs locating the monolayer valence-band maximum, at the calculated maximum near 0.56 Å⁻¹ along a domain axis.
- **Summary:** The band maximum at E_F is assumed more than shown.

### C-03: Flat band and V-shaped band

**Check.** A flat segment at 0.95 eV and a separate feature near 1.2 eV with V-shaped continuation are visible in Fig. 3(e) and 3(h).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Directly visible.

### C-04: Best-match buckling

**Check.** Of the four calculated points, 0.13 Å (0.98 eV) is closest to the 0.99 eV line; linear interpolation gives 0.135 Å. The slope is about 2.7 eV/Å between 0.10 and 0.13 Å, so an error of ±0.1 eV in the width is ±0.04 Å in Δz. The SM calls the value semi-quantitative, which covers this. Its dependence on the assumed width is judged under C-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct as a statement about the fit to the stated width.

### C-05: Dispersion reproduced by the fitted model

**Claim (verbatim).** "The observed band dispersion and its polarization dependence are reproduced by a puckered structure with a substrate-renormalized buckling amplitude." (Abstract)

**Internal evidence.** Fig. 3(d) has the flat band near 1.0 eV, the anticrossing, and a V bottom at about 1.8 eV. The last agrees with the ≈1.75 eV bottom in Fig. 3(h) and was not fitted, which is the strongest part of the comparison. The width, however, agrees by construction (Δz was chosen for it), the calculation is shifted to align the flat band, and the top of the dispersing band is not observed (C-02). No overlay of theory on data is shown. "Substrate-renormalized" is a label on a fitted number: the calculation has no substrate (C-09).

**Literature.** None needed beyond C-02.

**Alternatives.** A non-puckered model also has a flat band, an anticrossing and a V (Fig. 1e); see C-08.

**Standard practice.** Overlay with extracted peak positions and a measure of agreement (P-18).

**Strongest reading.** With one parameter tuned and one energy alignment, a puckered 1UC model matches the observed features between about 0.9 and 1.8 eV. The paper states the alignment (p.3) and calls Δz semi-quantitative (SM Sec. III); the abstract carries neither caveat.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,e,h; Fig. S1
- **Would settle it:** Overlay of calculated bands on EDC/MDC peak positions, including the region near E_F.
- **Summary:** Match covers about 0.9–1.8 eV, after tuning Δz and aligning energy.

### C-06: Polarization dependence

**Claim (verbatim).** "This agreement is not limited to the overall bandwidth. The constrained calculation with a buckling amplitude of 0.13 Å also reproduces the observed polarization dependence" (p.3)

**Internal evidence.** The flat p_z band is strong in p and absent in s polarization, as expected. For the dispersing band, the cut Γ–X of an unrotated domain lies in the mirror plane of Fig. 3(g), where s light excites only odd states [C-005], so the p_x band of Fig. S2 would be suppressed. The authors can answer this from the paper: domains rotated by 30° and 60° (p.3), mixed within the beam spot (p.4), have no mirror along this cut, and spin–orbit mixing also relaxes the rule, so s intensity is expected. What remains is that only orbital weights are calculated, with no matrix elements and no projection for a flat model.

**Literature.** Selection rule as in [C-005].

**Alternatives.** The s-polarized intensity may come from rotated domains or from p_y states of other domains; a non-puckered model was not projected, so the polarization dependence does not discriminate between structures.

**Standard practice.** Matrix-element (one-step or dipole) simulation summed over domains (P-25).

**Strongest reading.** The polarization dependence is consistent with the calculated orbital characters; it is not a simulated reproduction and does not test the structure.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e,g,h; Fig. S2; C-005
- **Would settle it:** Polarization-dependent intensity simulation averaged over the 0°, 30°, 60° and 90° domains, for puckered and non-puckered models.
- **Summary:** Consistent with the orbital assignment, but not simulated and not a test of puckered against flat.

### C-07: Orbital character and SOC gap

**Check.** Fig. S2 shows a crossing without spin–orbit coupling and Fig. 3(d) an avoided crossing with it; Fig. 3(e) shows separate features near 0.95 and 1.2 eV. As a statement about the calculation and the observed gap this holds. It is not specific to puckering (C-08).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Calculation shows it and the spectrum is consistent.

### C-08: Puckered rather than non-puckered

**Claim (verbatim).** "we show that the observed monolayer-limit electronic structure is consistent with a puckered even-layer biatomic-layer building block rather than a nonpuckered square-flat structure." (Abstract)

**Internal evidence.** The one quantitative discriminator is the width: about 1.0 eV measured against 0.590 eV for the non-puckered model. That model was computed freestanding at a = b = 4.545 Å (Table I), while the puckered model was re-run at 4.49 Å with Δz free to fit. The non-puckered model was not calculated at 4.49 Å, and Fig. S1 contains only puckered points. The non-puckered bands in Fig. 1(e) already show the topology that Fig. 3(d) matches to data: a flat-topped band at Γ near 0.9 eV, a second band with its bottom near 1.8 eV and an avoided crossing between them. The width also depends on where the maximum lies (C-02). The authors can answer the lattice-constant point in part: extrapolating Fig. S1 linearly to Δz = 0 at 4.49 Å gives about 0.63 eV (reviewer's estimate), close to 0.590 eV. The weak point is then the measured width: a flat layer would fit if the maximum lay about 0.35 eV below E_F, near where the arms fade, although STM (−0.15 eV) and the pockets of Fig. 3(b) argue for a shallower one.

**Literature.** STM studies report rhombic distortion and in-plane ferroelectricity in 1UC SnTe on graphene up to 270 K [C-003], [C-004]. That independently supports the structural conclusion, given that the film is 1UC.

**Alternatives.** A square-flat layer at the measured lattice constant with PBE bandwidth error has not been ruled out by a calculation.

**Standard practice.** Rejected and accepted models run under identical constraints and compared with the same extracted peaks (P-28).

**Strongest reading.** The data are consistent with a puckered 1UC layer, and prior STM indicates that is the structure. The ARPES comparison disfavours the flat model only through a width whose upper edge is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 1e; Fig. 3d; Fig. S1; C-004
- **Would settle it:** Non-puckered 1UC bands at a = b = 4.49 Å overlaid on the same data as the puckered ones.
- **Summary:** Rejecting the flat structure rests on a width whose upper edge is not seen; no like-for-like flat calculation is shown.

### C-09: Substrate-reduced buckling

**Claim (verbatim).** "therefore conclude that the monolayer film realizes the band structure of a 1UC puckered SnTe layer with a buckling amplitude reduced from the freestanding value, likely due to the substrate effect." (p.4; abstract "renormalizing the buckling amplitude")

**Internal evidence.** The relaxed freestanding Δz is 0.29 Å at a = 4.56/4.53 Å; relaxing at 4.49 Å increases it; the width fit gives 0.13 Å. The direction of this difference survives a smaller width (C-02), which would push Δz lower still. No calculation includes graphene, so nothing tests that the substrate causes it. The paper itself argues graphene interacts weakly (p.1) and finds no clear charge transfer (p.4), which makes a halving of Δz something to show.

**Literature.** STM work treats the bonding to graphene as van der Waals [C-001].

**Alternatives.** PBE error in the bandwidth (the fit absorbs it entirely into Δz); Sn vacancies, which reduce the distortion in this material [C-002]; an incorrect width; mixed thickness.

**Standard practice.** Slab calculation with graphene, or an independent structural measurement of Δz (LEED I–V, X-ray standing wave, STM) (P-11).

**Strongest reading.** Within constrained PBE, an effective Δz smaller than the freestanding value fits the measured width. Its cause is not identified.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. S1; p.4
- **Would settle it:** Structural measurement of Δz, or DFT including graphene that reproduces the reduction.
- **Summary:** The reduction is a fitted effective value; attribution to graphene is untested.

## Group C summary

- Verdicts: 4 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
