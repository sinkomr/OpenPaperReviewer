# Group B: Electron-beam exposure (TEM, SAED, EDS)

### B-01: Mass loss under the beam

**Check.** Fig. 4(a,b) shows one flake before and after exposure; the edge and contrast change, so some loss of material or thinning is plausible, but no thickness, area or intensity measurement is given, and the images are not marked for equal exposure and conditions. "Significant mass loss" is a visual impression.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a,b), p. 12
- **Would settle it:** a before/after integrated image intensity or EELS thickness measurement.
- **Summary:** Morphology changes; the amount of mass lost is not measured.

### B-02: Fig. 3(a) is a "perfectly ordered" hexagonal pattern

**Check.** Fig. 3(a) is a spot pattern from a crystalline region (scale bar 0.2 1/Å, ≈ 145 px). The spots are not indexed, no in-plane spacing is quoted (for P-3m1 TiTe2 with a = 3.774 Å, d(100) is 3.27 Å, g ≈ 0.31 1/Å, which could be compared with the bar), and weak intermediate spots are visible between the strong ones even before exposure, so "perfectly ordered" is not demonstrated. The pattern is consistent with a crystalline hexagonal-type region, which is as much as the figure shows.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), p. 12
- **Would settle it:** an indexed pattern with measured d-spacings and the camera-length calibration.
- **Summary:** A crystalline spot pattern is shown; it is not indexed and has weak extra spots.

### B-03: Hexagonal to "distorted monoclinic-like" to polycrystalline

**Claim (verbatim).** "transitions to a distorted monoclinic-like structure (Fig. 3(b)) upon ~ 1-2 min of exposure" (Sec. IV.ii, p. 4; Abstract)

**Internal evidence.** Fig. 3(b) is a spot pattern in a different colour map, without a scale bar, whose spots are elongated and one of which (inset) shows three lobes. No reflection is indexed to a monoclinic cell, no lattice parameters are given, and no simulation or comparison with the high-pressure monoclinic C2/m phase is made. Exposure is given in minutes ("~ 1-2 min"); beam current, current density and dose are not stated, and the same crystal's orientation and thickness during the sequence are not stated. The "distorted monoclinic-like" label is therefore a description of an unindexed pattern. The text hedges with "-like" and "potentially" (Sec. IV.ii, p. 4), but the Abstract states the sequence "via a distorted monoclinic phase" without a hedge. The abstract adds "X-ray Diffraction (XRD) and Transmission Electron Microscopy (TEM), indicating a phase transition", but XRD (Fig. 2) was taken once, on the as-grown crystal, and no XRD was taken on a beam-exposed or air-exposed sample.

**Literature.** The paper supports the plausibility of a monoclinic phase by the pressure-induced hexagonal-to-monoclinic transition at 5.4 GPa [34] and 8 GPa [35]. The accessible preprint version of [35] reports the trigonal-to-monoclinic (C2/m) transition starting at about 8 GPa [C-002]; [34] could not be opened [C-003]. A pressure-induced transition in a bulk crystal says nothing about what a 190 kV electron beam does to an ethanol-treated flake, and the paper itself states the preparation is "clearly different from our method" (p. 4).

**Alternatives.** (1) Bending, tilt or thickness changes of the flake under the beam, which elongate and split spots; (2) rotated grains or twins (the three lobes could be three crystallites); (3) multiple scattering or double diffraction; (4) beam-induced amorphisation and nanocrystallisation (Fig. 3(c)), a common outcome for layered chalcogenides; (5) oxidation or hydrocarbon contamination of the ethanol-sonicated flake. Nothing in the paper excludes any of them.

**Standard practice.** Identification of a new phase by TEM normally includes an indexed pattern, a calibrated camera length, a simulated pattern of the proposed structure, and the dose (P-23, P-12).

**Strongest reading.** With prolonged beam exposure of an ethanol-treated flake, the SAED pattern changes from sharp spots to elongated or split spots and then to diffuse rings, which shows loss of long-range order (cf. B-04); a monoclinic phase is not identified.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Fig. 3(b), Sec. IV.ii p. 4, Fig. 2; C-002
- **Would settle it:** an indexed dose series of SAED with calibrated camera length, compared with simulated C2/m and trigonal patterns, on a crystal prepared without ethanol.
- **Summary:** A change in the pattern is shown; the monoclinic phase is not indexed or distinguished from damage artefacts.

### B-04: More than 2 min makes the crystal polycrystalline

**Claim (verbatim).** "Irradiating with the high energy beam for more than 2 min turns the crystal polycrystalline (Fig. 3(c))." (Sec. IV.ii, p. 4)

**Internal evidence.** Fig. 3(c) shows a diffuse halo with faint rings and a few faint spots, in a pattern without a scale bar. This is the usual signature of beam-induced amorphisation with nanocrystalline remnants, and the paper's caption says "nanocrystallinity". The dose is not given.

**Literature.** Beam damage to layered materials is well known; the paper cites graphene [36] and perovskite [37] analogies (not opened; background).

**Alternatives.** Amorphous plus nanocrystalline regions rather than a polycrystal; the difference is a matter of wording.

**Standard practice.** Beam damage is normally given with a dose. This is a gap but does not alter the observation (P-23).

**Strongest reading.** Beam exposure beyond about 2 min removes the single-crystal spots and leaves diffuse rings with a few faint spots.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), p. 12
- **Summary:** The ring and halo pattern shows loss of single-crystal order, as written.

### B-05: Pressure-induced hexagonal to monoclinic at 5.4 and 8 GPa

**Check.** The arXiv version of [35] states "We estimate the start of this structural phase transition to be 8 GPa and the symmetric of the new high-pressure phase to be monoclinic (C2/m)" [C-002], which supports the 8 GPa value (the preprint title differs from the published title of [35], so the published version was not compared). The 5.4 GPa value attributed to [34] could not be checked because the publisher's page was inaccessible [C-003].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** the full text of [34].
- **Summary:** The 8 GPa value is confirmed from an accessible preprint of [35]; the 5.4 GPa value is not opened.

### B-06: Multiple lobes at each diffraction spot

**Check.** The Fig. 3(b) inset magnifies one spot and shows three lobes (three circled maxima); the main panel shows elongated spots. "At each diffraction spot" is not shown for the others, and no spacing or scale is given for the inset. The paper says the lobes were "confirmed as not relating to the aberration that the TEM setup has", but no such test is shown (B-07).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b) inset, p. 12
- **Would settle it:** a measurement of the lobe spacing for several spots, with a scale.
- **Summary:** One spot with three lobes is shown; "each spot" is not shown.

### B-07: The lobes indicate a super-periodic structure, not aberration

**Claim (verbatim).** "reminiscent of a super periodic structure, confirmed as not relating to the aberration that the TEM setup has" (Sec. IV.ii, p. 4)

**Internal evidence.** No test is shown. A superlattice would give extra reflections at fractional positions of the lattice of the matrix reflections, with spacings that can be measured and indexed; here the lobes sit around the matrix spots with no spacing given. In addition, Fig. 3(a), before the exposure, already shows weak intermediate spots.

**Literature.** [38] (LEED on Pb surfaces) is cited as an analogy for extra spots caused by surface oxide; it concerns a different technique and material (background; not opened).

**Alternatives.** Rotated grains or twin domains, bending, defocus or astigmatism of the diffraction pattern, multiple scattering. Nothing in the paper excludes them.

**Standard practice.** A superlattice claim shows the extra spots in a calibrated pattern with a proposed cell, and excludes double diffraction (P-23, P-8).

**Strongest reading.** One spot in one pattern shows three lobes; whether they come from a super-periodicity, several grains or an imaging effect is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: Fig. 3(b), p. 12, Sec. IV.ii p. 4
- **Would settle it:** calibrated patterns showing the lobe spacings, a no-aberration test pattern from the same camera settings, and indexing against matrix reflections.
- **Summary:** "Confirmed as not relating to the aberration" is asserted and nothing in the paper separates a superlattice from grains or imaging effects.

### B-08: Ethanol hydroxyl forms TiO2 / Te(OH)6 under the beam

**Claim (verbatim).** "We attribute it to the solvent used in the sample preparation process, ethanol." (Sec. IV.ii, p. 4)

**Internal evidence.** The evidence is the O peak in the post-exposure EDS (Fig. 5) and the argument that -OH from ethanol "recombine with the sample potentially forming TiO2, Te(OH)6, or some combination". EDS cannot detect H and cannot say which species carry the O. No sample prepared without ethanol, and no unexposed region, is compared; the "initial" spectrum comes from the same ethanol-treated flake, so the baseline already includes whatever ethanol left. The strongest peak that changes in Fig. 5, at ≈ 0.25-0.28 keV, is labelled "Cu" but is at the carbon K energy (0.277 keV); Cu L lines are at ≈ 0.93 keV (not opened in this run; standard energies, from recollection, unverified). If the peak is carbon, it indicates beam-induced deposition of hydrocarbon, which is the ordinary result of exposing a solvent-wetted sample. The paper hedges the mechanism ("potentially forming", "the solvent and/or air", Sec. IV.ii p. 4; "-OH, O2, -H, H2O ad-atoms", Sec. V p. 7), but its Summary still lists "exposure to solvents" among the sensitivities it observed, so the attribution is carried into a conclusion.

**Literature.** [36], [37] are cited only as analogies for beam damage.

**Alternatives.** (1) Radiolysis or sputtering of Te, giving Ti-rich domains and oxidation on later air exposure; (2) beam-induced carbon deposition; (3) oxidation of the flake during sonication and grid preparation in air, before the beam; (4) residual water and oxygen in the TEM column. Nothing in the paper separates ethanol from these.

**Standard practice.** An attribution to the solvent would include a flake prepared without it, or a dose-resolved EDS or EELS series with the O, C and Ti/Te quantified (P-6, P-23).

**Strongest reading.** After long exposure the EDS shows lower Ti and Te counts and an O peak; the origin of the O is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-09
- **Basis:** paper: Fig. 5, p. 13; Sec. IV.ii p. 4
- **Would settle it:** the same dose series on a flake prepared without ethanol and with quantified O, C, Ti, Te.
- **Summary:** The ethanol origin is argued, not tested; beam-induced carbon, oxidation in air and column residual gas are not excluded.

### B-09: Ti and Te reduce in favour of O

**Check.** Fig. 5 (read at 300 dpi): heights Te 3.77 keV ≈ 420 → 89, Ti 4.51 keV ≈ 358 → 51 (arb., ± 10); the Ti/Te height ratio is 0.85 before and 0.57 after. The Cu K peak at 8.05 keV also falls from ≈ 152 to ≈ 75, so the two spectra are not on a common normalisation and "relative intensities" cannot be read from them. An O peak at ≈ 0.52 keV and a larger low-energy peak appear after exposure. The change of O and of the metals is qualitatively visible; its size is not quantified, and the Ti/Te ratio shifts by a third.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, p. 13
- **Would settle it:** normalised, quantified EDS (atomic %) for matched regions.
- **Summary:** An O peak appears and Ti and Te peaks fall, but the spectra are not normalised or quantified.

### B-10: Inter-layer separation is about 0.35 nm

**Claim (verbatim).** "The inter-layer separation before exposure is around 0.35 nm which is consistent throughout the sample (Fig. 4(c))." (Sec. IV.ii, p. 4)

**Internal evidence.** The paper's own lattice parameter is c = 6.415 Å (p. 3), so the layer repeat is 0.64 nm and the (002) spacing is 0.321 nm. A fringe spacing of 0.35 nm is 9.1 % above the (002) spacing and 45 % below the layer repeat. The Fig. 4(c) labels (0.35 nm at three places) are printed; no FFT, line profile or uncertainty is given. Phase 7 check against the figure's own scale bar (10 nm = 205 px in the embedded image): the Fourier peak of six windows of Fig. 4(c) gives a fringe period of 0.309-0.321 nm (mean 0.318 nm), equal to d(002) and about 9 % below the printed label. The fringes are therefore consistent with the TiTe2 (002) spacing and the printed 0.35 nm is a mismeasurement; they are not shown to be another phase.

**Literature.** None needed; the check uses the paper's own values.

**Alternatives.** A hand-measured spacing read about 9 % high (the most likely reading after the scale-bar check); a different plane family.

**Standard practice.** HR-TEM spacings come with an FFT indexed to the structure and a calibrated pixel size (P-5, P-17).

**Strongest reading.** Fringes with a period of about 0.32 nm, the (002) spacing of TiTe2, are seen in Fig. 4(c) and are labelled 0.35 nm; the printed value is about 9 % too large. The label is corrected without changing the observation that the fringes are uniform before exposure.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** A-04
- **Basis:** paper: Sec. IV.i p. 3 (c = 6.415 Å), Fig. 4(c) p. 13 (scale bar), Sec. IV.ii p. 4
- **Would settle it:** an FFT of the lattice image indexed to the structure, with the calibrated pixel size.
- **Summary:** The printed 0.35 nm is about 9 % above both d(002) from the paper's own c and the fringe period measured against the figure's scale bar.

### B-11: Spacing varies from 0.35 to 0.47 nm after exposure

**Check.** Fig. 4(d) labels 0.39, 0.47 and 0.35 nm on three regions, so the stated range matches the figure; but each value is a single reading without uncertainty, the regions are fringe packets of a few periods, and the identification of these as inter-layer spacings fails with B-10. A 34 % change from 0.35 to 0.47 nm is large for a single-phase lattice and, as read, is evidence of structural change in the beam; it does not identify the new phases.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-10
- **Basis:** paper: Fig. 4(d), p. 13
- **Would settle it:** FFTs of several regions with the calibrated pixel size and an uncertainty.
- **Summary:** The printed values match the text; no uncertainty, and the identification fails with B-10.

### B-12: Domains with different chemical composition

**Check.** The only evidence is the fringe spacings in Fig. 4(d) and the bulk EDS in Fig. 5; no domain-resolved composition (EDS or EELS map) is shown, so "domains with different chemical composition" is inferred from spacing alone.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-10
- **Basis:** paper: Fig. 4(d), Fig. 5
- **Would settle it:** an EDS or EELS map of the exposed flake.
- **Summary:** Composition differences between domains are inferred from fringe spacings, not mapped.

## Group B summary

- Verdicts: 1 Supported, 7 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-07 (D-09), B-09 (B-08)
- Registry changes made in this phase: none
