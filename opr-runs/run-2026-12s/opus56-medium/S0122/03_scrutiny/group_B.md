# Group B: Electron-beam exposure (TEM, SAED, EDS)

### B-01: Mass loss under the beam

**Claim (verbatim).** "significant mass loss was observed in the sample as shown in Fig. 4(a, b)" (Sec. IV.ii, p. 4)

**Check.** Fig. 4(a) and (b) show the same flake with lower contrast and a granular fringe after exposure, and the Ti and Te EDS signals fall (B-07). Image brightness is not normalized and no thickness or dose is given, so "significant" is unquantified; growth of a light, carbon-like deposit (B-08) also changes the contrast.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a, b), Fig. 5
- **Would settle it:** Thickness maps or calibrated EDS against dose.
- **Summary:** The same flake looks thinner and porous at its edges after exposure; the loss is qualitative.

### B-02: Inter-layer separation before exposure

**Claim (verbatim).** "The inter-layer separation before exposure is around 0.35 nm which is consistent throughout the sample" (Sec. IV.ii, p. 4)

**Internal evidence.** The paper itself gives c = 6.415 Å, and in 1T-TiTe2 c is the layer-to-layer distance, so 0.35 nm is not an inter-layer separation. A Fourier transform of the clear fringe areas of Fig. 4(c), scaled by its bar (205 px = 10 nm), gives 0.316 and 0.322 ± 0.006 nm, 8-10% below the label.

**Literature.** c = 6.495 Å, a = 3.777 Å [C-001]; (100) is then 0.327 nm and (002) 0.325 nm.

**Alternatives.** The fringes fit (100) seen near [001], or (002) seen edge-on. The first agrees with the geometry of a flake lying flat.

**Standard practice.** Fringe assignment with calibration (P-9).

**Strongest reading.** Uniform fringes of 0.32 nm that match a TiTe2 lattice plane.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c) and Sec. IV.i (c = 6.415 Å); C-001
- **Would settle it:** Fourier transforms of Fig. 4(c, d) with a calibrated scale.
- **Summary:** The TiTe2 layer spacing is c ≈ 0.65 nm; the fringes are another plane, and they measure about 0.32 nm, not 0.35 nm.

### B-03: Spacing range after exposure

**Claim (verbatim).** "the inter-layer spacing varies in the range 0.35 nm to 0.47 nm" (Sec. IV.ii, p. 4; Fig. 4(d))

**Internal evidence.** Fourier transforms of Fig. 4(d) (147 px = 10 nm): 0.394-0.397 nm where the label says 0.39; 0.33 nm where it says 0.35; in the small area labelled 0.47 the strongest periodicity is 0.33-0.34 ± 0.02 nm, at low contrast. They are not inter-layer spacings (B-02).

**Literature.** No outside source is needed for this point.

**Alternatives.** Domains of different orientation show different planes of one crystal without any change of composition.

**Standard practice.** Fourier transform or line profile for each spacing, with uncertainty (P-2, P-9).

**Strongest reading.** Domains with at least two fringe spacings, about 0.33 and 0.39 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d)
- **Would settle it:** Line profiles for the 0.47 nm area, and assignment of each spacing.
- **Summary:** One domain measures 0.39 nm as labelled; the 0.35 nm areas measure 0.33 nm and the 0.47 nm label is not reproduced.

### B-04: Monoclinic-like intermediate

**Claim (verbatim).** "transitions to a distorted monoclinic-like structure (Fig. 3(b)) upon ~ 1-2 min of exposure" (Sec. IV.ii, p. 4; Abstract)

**Internal evidence.** Measured in Fig. 3(b), 93 spots: the three shortest net vectors are 41.9, 42.5 and 37.4 px, with angles near 65°, 53° and 63°. A hexagonal projection would have three equal lengths at 60°, so one length differs by about 11%. No spots are indexed, no cell is given, and there is no scale bar.

**Literature.** Under pressure TiTe2 does go to a monoclinic C2/m phase, at about 5.4 or 8 GPa [C-005, C-006]. The specimen in the microscope is in vacuum, so that route does not apply.

**Alternatives.** Another zone axis after the flake bends or tilts, a different grain, an oxide or other reaction product, or a real distortion. A single zone-axis pattern cannot tell a monoclinic crystal from these; the paper tests none.

**Standard practice.** Indexing, simulation and a tilt series, with dose recorded (P-8, P-9).

**Strongest reading.** After 1-2 min the diffraction net is distorted from hexagonal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** A tilt series, or an indexed and simulated pattern, on the same area at a recorded dose.
- **Summary:** The pattern is measurably non-hexagonal, but nothing indexes it to a monoclinic cell, and Fig. 3(b) has no scale bar.

### B-05: Polycrystalline after 2 minutes

**Claim (verbatim).** "Irradiating with the high energy beam for more than 2 min turns the crystal polycrystalline (Fig. 3(c))." (Sec. IV.ii, p. 4)

**Internal evidence.** Fig. 3(c) shows a continuous, spotty inner ring, weaker outer spots and a diffuse halo in place of the net of Fig. 3(a). The caption says it is the same crystal.

**Literature.** Dose-dependent loss of crystal structure is documented in other materials [C-007, C-018].

**Alternatives.** A move to another area; the caption excludes it by statement.

**Standard practice.** Dose rate and beam conditions are missing (P-8), which limits reproduction, not the observation.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(c)
- **Summary:** Fig. 3(c) shows spotty rings on a diffuse background, stated to be from the same crystal.

### B-06: A phase transition

**Claim (verbatim).** "indicating a phase transition from a single-crystalline hexagonal phase to a polycrystalline state via a distorted monoclinic phase" (Abstract)

**Internal evidence.** The sequence net, distorted net, rings is shown (Fig. 3). Over the same exposure the Te and Ti peaks in Fig. 5 fall to 21% and 15% of their starting height, so the irradiated volume does not keep its composition. The rings are not indexed. XRD was taken only before exposure, so it is no evidence for the transition.

**Literature.** Beam-induced decomposition with dose is well known, as in the perovskite the paper cites [C-018].

**Alternatives.** Radiolysis or sputtering, oxidation by residual water or ethanol, and recrystallization into oxide or tellurium grains. Each gives rings without any TiTe2 phase transition.

**Standard practice.** Index the rings; show composition at each stage; vary dose rate (P-6, P-8, P-9).

**Strongest reading.** The beam destroys the single-crystal order within minutes and leaves a polycrystalline product of unidentified phase.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 5
- **Would settle it:** Indexed ring pattern of Fig. 3(c) with composition from the same area.
- **Summary:** Progressive loss of single-crystal order is shown; a phase transition of TiTe2 is not, because the material is also losing Ti and Te and the products are unidentified.

### B-07: EDS change

**Check.** Peak heights in Fig. 5 (px above baseline, before → after): Te 3.77 keV 307 → 66, Ti 4.51 keV 262 → 38, O 0.53 keV 40 → 81. Cu 8.04 keV also halves, 112 → 56, so absolute heights are not directly comparable, but the ratios move as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV.iii, p. 5
- **Summary:** Read from Fig. 5, Te falls to 21% and Ti to 15% while O doubles.

### B-08: EDS supports oxide and hydroxide

**Claim (verbatim).** "This supports our hypothesis of oxide and hydroxide formation after consistent e-beam exposure." (Sec. IV.iii, p. 5)

**Internal evidence.** After exposure four light-element peaks grow: 0.26 keV (31 → 179 px), O (40 → 81), Si 1.74 keV (13 → 92) and one at 1.25 keV (9 → 31). The paper labels the first Cu, but C K lies at 0.277 keV and the Cu L lines at 0.93-0.95 keV [C-003]; the Cu K line halves, so copper cannot explain a sixfold rise. The peak at 1.25 keV fits Mg K at 1.254 keV. Oxygen rises 2.0 to 2.6-fold, depending on how its overlap with the Ti L line is treated, silicon about 7-fold. The paper states that hydrogen cannot be detected.

**Literature.** Line energies from the XrayDB tables [C-003].

**Alternatives.** Beam-deposited hydrocarbon; silicate or other debris in the analysed area; a different area analysed the second time. None is excluded.

**Standard practice.** Quantified spectra from the same area, with an empty-film spectrum (P-5, P-6, P-10).

**Strongest reading.** The analysed area becomes poorer in Ti and Te and richer in C, O and Si.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5; C-003
- **Would settle it:** EELS or EDS maps showing oxygen with titanium and not with silicon or carbon.
- **Summary:** Carbon, silicon and a peak at the magnesium energy rise with oxygen after exposure, so the oxygen may belong to a contaminant; hydroxide cannot be seen by this EDS.

### B-09: Copper label

**Check.** Cu K at 8.04 and 8.90 keV is correctly assigned. The low-energy peak labelled Cu sits at 0.26 ± 0.02 keV: C K is 0.277 keV and Cu L is 0.93 keV [C-003]. A separate small peak at 0.93 keV is the real Cu L.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5; C-003
- **Would settle it:** Relabel the peak and discuss carbon deposition.
- **Summary:** True of the 8.04 keV line; the peak near 0.26 keV labelled Cu is carbon K.

### B-10: Silicon label

**Check.** Si at 1.74 keV is 13 px above baseline before exposure and 92 px after, while the Te, Ti and Cu lines fall by factors of 2 to 7. Internal fluorescence in the detector is driven by the incoming X-rays, so it should fall with them. Silicon is in, or near, the area analysed after exposure.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5 (Si peak before and after)
- **Would settle it:** A spectrum from bare support film at both sessions.
- **Summary:** The Si peak is almost absent before exposure and strong after, while the other high-energy signals fall; a detector artefact would follow the signal.

### B-11: Ethanol as the cause

**Claim (verbatim).** "We attribute it to the solvent used in the sample preparation process, ethanol." (Sec. IV.ii, p. 4)

**Internal evidence.** The text proposes that OH groups from ethanol recombine with the crystal, "potentially forming TiO2, Te(OH)6, or some combination thereof". No diffraction ring, fringe or spectrum is assigned to either.

**Literature.** Electron-beam vacancy production in tellurides needs no solvent; it is reported for MoTe2 [C-015].

**Alternatives.** Knock-on or radiolytic loss of atoms, heating, residual water in the column, and oxide formed in air before loading (the material oxidizes in minutes, C-04). None is excluded.

**Standard practice.** A dry-transferred flake at the same dose (P-6, P-8).

**Strongest reading.** Beam damage occurred in an ethanol-sonicated specimen.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV.ii, p. 4, no solvent-free control
- **Would settle it:** Irradiate a flake transferred dry, in the same session and at the same dose.
- **Summary:** No sample prepared without ethanol was irradiated, and no product (TiO2, Te(OH)6) is identified.

### B-12: Lobes as a super-periodic structure

**Claim (verbatim).** "shows multiple lobes at each diffraction spot reminiscent of a super periodic structure, confirmed as not relating to the aberration that the TEM setup has" (Sec. IV.ii, p. 4)

**Internal evidence.** In Fig. 3(b) many spots, mostly on the right, are elongated or have a weak companion to the upper left; others are single, so "each" is too strong. The inset marks three positions with drawn circles over one spot. No satellite vector or period is given. The aberration test is asserted.

**Literature.** In the cited Pb study the extra spots came from oxide domains [C-009], not a superlattice of the parent.

**Alternatives.** Slightly misoriented domains, bending, overlap with an oxide, or double diffraction all give split spots without a superlattice. The paper's next sentence itself reads them as "breaking down of the crystal into different diffraction planes", which is the domain explanation.

**Standard practice.** Satellites with a constant vector around every main spot (P-9).

**Strongest reading.** Spot splitting after 1-2 min of irradiation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** Line profiles through several spots showing one common satellite vector.
- **Summary:** Many spots are split or elongated, but satellites are not shown to be regular, and the check against aberration is not shown.

### B-13: Superlattice implies TixTey on the exposed layer

**Claim (verbatim).** "the presence of a possible superlattice suggests non-stoichiometric TixTey at the surface of the exposed layer" (Abstract)

**Internal evidence.** The only superlattice evidence is Fig. 3(b), taken after 1-2 min of 190 keV irradiation of an ethanol-sonicated flake. No diffraction was taken before and after a controlled air exposure. The flake had met air and ethanol during preparation, but the split spots are reported only after irradiation. SAED is transmitted through the whole flake; the paper says TEM "is not a surface sensitive technique". No Ti:Te ratio is reported anywhere. On the air-exposed surface XPS finds Ti-O and Te-O components beside the original telluride ones (Fig. 8(c, d)), with no third Ti-Te component.

**Literature.** None is cited for a TixTey superlattice.

**Alternatives.** Oxide domains, which the paper itself proposes in Sec. IV.v; rotated flakes; a pre-existing superstructure, since Fig. 3(a) already has extra spots (A-07); or bulk off-stoichiometry from the Ti-rich charge (A-04).

**Standard practice.** Composition with uncertainty and surface-sensitive diffraction on the exposed surface (P-6, P-9).

If "exposed" is read as exposed to the beam, the claim still lacks a Ti:Te ratio and an indexed satellite.

**Strongest reading.** Split diffraction spots in an irradiated flake, and separately an oxidized surface in an air-exposed one. The link between them is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-12
- **Basis:** paper: Fig. 3(b) caption; Sec. IV.ii, p. 4; Fig. 8(c, d)
- **Would settle it:** LEED or STM of the surface before and after air exposure, with quantified Ti:Te from the telluride XPS components.
- **Summary:** The split spots appear after electron irradiation, not after a controlled air exposure, come from the whole thickness, and carry no composition; XPS of the exposed surface shows oxides, not a new telluride.

### B-14: Pressure-induced monoclinic phase

**Check.** [34] reports a transition near 5.4 GPa to a mixture of P-3m1 and C2/m [C-005]; [35] puts it near 8 GPa, C2/m [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV.ii, p. 4
- **Summary:** Both sources report the transition at the stated pressures.

### B-15: Graphene damage and voltage

**Check.** [36] irradiated at 5 and 20 keV and reports that the peak evolution "with the increasing radiation dose follows the amorphization trajectory" [C-007]. Voltage is not the variable. The analogy survives with "dose".

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-007
- **Would settle it:** Replace "accelerating voltage" by "dose".
- **Summary:** The source reports the evolution with increasing dose, not voltage.

## Group B summary

- Verdicts: 3 Supported, 6 Partially Supported, 3 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-12, B-13
- Registry changes made in this phase: none
