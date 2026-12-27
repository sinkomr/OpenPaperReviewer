# Group B: Structure, thickness and morphology

### B-01: Total film thickness by XRR

**Claim (verbatim).** "The fitted thicknesses of the Nb and Nb2 O5 layers were 19.77±0.05 nm and 2.70±0.05 nm, respectively, yielding a total film thickness of 22.47±0.05 nm." (Results, p. 6; Fig. 1a; Abstract)

**Internal evidence.** Fig. 1a shows about nine fringe minima between 0.9° and 3.7° in 2θ, followed closely by the fit (the embedded image is 670 × 500 px, so details below about 0.03° cannot be read). Independent check from the fringe period: consecutive minima near 2.4°, 2.8°, 3.2° and 3.65° in 2θ are spaced by about 0.4° (± 0.03°), so Δθ ≈ 0.2° = 3.5 × 10^-3 rad and t ≈ λ/(2Δθ) = 0.15406 nm / (7.0 × 10^-3) ≈ 22 nm (reading uncertainty about ± 1.5 nm; no refraction correction). This agrees with 22.47 nm. The air/Nb2O5/Nb/sapphire model is simple; the oxide stoichiometry is assumed, since XRR measures density contrast and not composition. Sample B: 22.84 ± 0.07 nm (text only, no figure).

**Literature.** GenX (Ref. 29) is standard fitting software; the record matches (checked in Phase 1; the paper was not opened).

**Alternatives.** An interfacial Nb-O or intermixed layer at the sapphire interface is not in the model; it would be lumped into the fitted Nb or oxide layer.

**Standard practice.** XRR fitting with a stated layer model and a figure of merit is standard (P-24).

**Strongest reading.** The film is about 22.5 nm thick including a 2.7 nm surface oxide, with a metallic Nb layer of about 19.8 nm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a; p. 6
- **Summary:** Fringes and fit are consistent with 22.5 nm; the ±0.05 nm is a fit-range uncertainty (see B-02).

### B-02: Thickness uncertainty procedure

**Check.** The sentence describes the procedure accurately as far as can be seen. It yields a fit-parameter range only; it carries no wavelength, angle-offset, density or model uncertainty, so ±0.05 nm (0.2%) is a lower bound on the true uncertainty (probably a few tenths of a nm). Conclusions drawn from thickness (ρ, Tc versus thickness) change little over that range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Procedure is described; it is a fit-range uncertainty only.

### B-03: AFM roughness

**Claim (verbatim).** "The film exhibits a smooth and uniform surface within the scanned region, with an RMS roughness, Rq = 0.23 ± 0.02 nm." (Results, p. 8; Fig. 2; Abstract)

**Internal evidence.** A single 500 × 500 nm image; Rq = 0.23 nm; the ± is the standard deviation of per-line roughnesses within that one image, so it is not a repeatability or sample-to-sample uncertainty. Sample B gives 0.28 ± 0.03 nm. The claim is explicitly confined to "the scanned region". A 0.2-0.3 nm Rq on a 500 nm scan is ordinary for a 20 nm metal film.

**Literature.** None needed.

**Alternatives.** Scan size biases Rq (larger scans show more roughness); first-order flattening is the only processing, so it does not hide features.

**Standard practice.** Several positions and a larger scan area are normal; one 500 nm scan is minimal but adequate for the claim as scoped.

**Strongest reading.** Within a 500 nm square on sample A the RMS roughness is about 0.23 nm; sample B is about 0.28 nm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; p. 8
- **Summary:** True for the scanned region as the claim itself says; the ± is intra-image.

### B-04: AFM and XRR show uniformity

**Claim (verbatim).** "The AFM and XRR data therefore provide complementary evidence for the smoothness and uniformity of the film." (Results, p. 8)

**Internal evidence.** XRR fringes (Fig. 1a) average over the beam footprint on the substrate (millimetres) and support smooth, parallel interfaces. AFM covers 0.25 µm². Neither maps thickness or properties across the 10 × 10 mm substrate, where there is no rotation (p. 4). Estimate of the thickness spread for a point source on axis at 8 cm (assumption): half-diagonal 7.1 mm gives a flux ratio of about 0.98, so about 2% (uncertainty: a more forward-peaked emission distribution or a tilted source would increase it). Where on the substrate XRR, XRD, AFM and transport were taken is not stated.

**Literature.** None needed.

**Alternatives.** Smoothness at nm scale and fringe visibility are compatible with a thickness gradient of a few percent across the substrate.

**Standard practice.** Uniformity across the substrate is normally shown by measuring at more than one position.

**Strongest reading.** The XRR fringes and AFM show smooth surfaces and interfaces over the sampled areas; uniformity across the substrate is expected to be a few percent but was not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, Fig. 2; p. 4 (no rotation)
- **Would settle it:** XRR or sheet resistance at several positions on the substrate.
- **Summary:** Smoothness is shown; uniformity across the substrate is inferred, not measured.

### B-05: XRD peak assignment

**Claim (verbatim).** "peaks assigned to bcc Nb(110) and Nb(222) are observed at 2θ = 38.553 ± 0.003◦ and 111.494 ± 0.005◦ , respectively." (Results, p. 7; Fig. 1b,c)

**Internal evidence.** The Nb(110) peak at 38.553° (bulk 38.545°) is within 0.01° of bulk. The second peak at 111.494° is assigned to (222) from its position alone, and this requires a lattice spacing 2.2% smaller than bulk (recomputed: d = 0.9319 Å against 0.9528 Å from the stated bulk 2θ of 107.897°; ratio 0.978). The two orientations would give very different strains in the same film, although elastic anisotropy of Nb is small. The paper says the shift "remains unexplained, and further structural characterization is needed to confirm the origin of the peak shift" (p. 7). The (111) reflection is forbidden for bcc, so there is no second order to cross-check; no rocking curve, pole figure or asymmetric scan is shown. Sapphire reflections sit at their nominal positions in Fig. 1b,c (≈ 41.7° and ≈ 90.8°, read ± 0.1°), so a sample-height offset does not explain it.

**Literature.** Drimmer et al. (Ref. 31, arXiv v1 opened, C-004) report that on sapphire a Nb [111] orientation at 975 K appears as the 222 peak "the only visible peak associated with Nb" because 111 is forbidden; this supports the idea that a (222) peak marks [111] grains, but the source does not report a −2% strain.

**Alternatives.** Another phase or reflection (for instance a suboxide, or an Nb(110)-unrelated reflection) at 111.5°, or a real large strain or lattice change of the [111] grains from impurities (H, O, N); out-of-plane compression of 2% is large for ordinary biaxial stress.

**Standard practice.** An assignment resting on one reflection and an implausible strain is normally supported by a rocking curve and an off-axis scan.

**Strongest reading.** A peak near 38.55° matches Nb(110). A broad peak at 111.49° is probably Nb(222) from [111]-oriented grains, but its position implies a 2% lattice contraction that is not explained, so the assignment is not confirmed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7 (limitation stated); Fig. 1b,c; C-004
- **Would settle it:** A (222) rocking curve and an asymmetric or off-axis scan of the same film.
- **Summary:** Nb(110) is secure; the (222) assignment rests on position alone and implies an unexplained 2% contraction, which the paper admits.

### B-06: Strains from Bragg's law

**Check.** Recomputed with d = λ/(2 sin θ), λ = 1.5406 Å: (110): θ from 19.2725° to 19.2765° gives Δd/d = −0.020%; (222): sin 53.9485° / sin 55.747° = 0.80849/0.82656 = 0.9781, i.e. −2.19%. Sample B (110) +0.082% and (222) −1.88% also reproduce (paper: −1.881%). The arithmetic is right; its meaning depends on the assignment (B-05) and, as the paper says, treats the bulk reference as exact.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Calculation reproduces; interpretation is judged in B-05.

### B-07: Scherrer domain sizes

**Check.** Back-calculating from Eq. (1) (K = 0.9, λ = 0.15406 nm): D = 18.77 nm needs a FWHM of 0.448° at 38.55°; D = 8.70 nm needs 1.62° at 111.5°. The enlarged Fig. 1b gives 0.5° ± 0.1° for the (110) peak, consistent. Uncorrected instrument broadening and strain broadening make these lower bounds on grain size, as the Methods state (p. 5). The (110) size is close to the 19.77 nm Nb thickness, which fits a film whose [110] grains span its thickness.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced from Eq. (1); stated to be uncorrected for instrument width.

### B-08: No rotation as cause of (222) texture

**Claim (verbatim).** "A possible contributor to the observed Nb(222) reflection is the absence of substrate rotation during deposition." (Results, p. 8)

**Internal evidence.** The text says the local incidence angle "varies across the substrate". With the stated 8 cm throw and 10 mm substrate, the arrival angle changes by at most atan(7.1 mm / 80 mm) ≈ 5° from centre to corner (assuming a source centred on the substrate normal; a tilted source gives a uniform offset, not a variation). A 5° spread is small against the tens of degrees that change orientation in oblique deposition, and no deposition was done with rotation or at several positions.

**Literature.** Only Ref. 31 was read (C-004) and it concerns substrate temperature, not rotation; the paper describes Refs. 31 and 32 as temperature studies, and the title of Ref. 33 names substrate and growth pressure (not opened, C-006); Ref. 34 was not opened (C-027).

**Alternatives.** Residual gases (H2 above 5 × 10^-7 Torr, p. 4), oxygen at the interface, kinetic energy of the arriving atoms, and low adatom mobility without heating.

**Standard practice.** A texture claim from geometry is usually tested by a position-dependent or rotated-substrate growth.

**Strongest reading.** Absence of rotation is one of several untested possibilities; by the stated geometry it is a weak candidate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8, p. 4 (geometry)
- **Would settle it:** Growth with rotation, or XRD at several positions on one substrate.
- **Summary:** Untested, and the stated geometry gives only about 5° variation of arrival angle.

### B-09: Extra XRD peak from the sample plate

**Claim (verbatim).** "A separate XRD scan of the bare aluminum sample plate confirmed that this peak originates from the sample plate." (Results, p. 8)

**Internal evidence.** The plate scan is not shown or supplied. The peak is at 44.343 ± 0.008° (Fig. 1b shows it at ≈ 30 counts). I recall Al(200) near 44.7° for Cu Kα1 (unverified recollection), about 0.4° higher, which would need an offset not discussed. A film on 0.5 mm sapphire at 38-45° 2θ is expected to hide the plate; the plate peak shows only if the beam spills past the substrate edge.

**Literature.** None opened.

**Alternatives.** A Nb-related or substrate-related phase at 44.3°.

**Standard practice.** A mentioned control scan is normally shown, in the main text or supplement.

**Strongest reading.** The authors state that a plate scan reproduces the 44.3° peak; this cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 8, scan not shown
- **Would settle it:** The bare-plate scan, overlaid on Fig. 1b.
- **Summary:** Plausible, but the control scan is not shown and the position offset is unexplained.

### B-10: Well-defined crystalline textures (conclusion)

**Claim (verbatim).** "The films exhibited smooth surfaces, well-defined crystalline textures" (Conclusion, p. 15)

**Internal evidence.** Only symmetric θ-2θ scans were taken, so out-of-plane texture is shown and in-plane order is not. Two orientations coexist ([110] and the unexpected [111]), the (222) peak is broad (≈ 1.6°) and its position unexplained, and the body calls the (222) strength "unexpected" (p. 8). "Well-defined" is therefore a stronger word than the data support.

**Literature.** Drimmer et al. (C-004) show that on sapphire one orientation can be selected at high temperature; here the films are mixed-orientation.

**Alternatives.** Polycrystalline film with mixed fibre texture.

**Standard practice.** Texture is described with rocking curves and pole figures.

**Strongest reading.** The films are textured polycrystals with [110] and [111] components and smooth surfaces.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b,c; pp. 7-8
- **Would settle it:** Rocking curves and a pole figure.
- **Summary:** Textured, with two orientations and an unexplained peak; "well-defined" overstates.

## Group B summary

- Verdicts: 5 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03
- Registry changes made in this phase: none
