# Review of "Crystallographic and Electronic Phase Changes in TiTe2 via Atmospheric and Electron Beam Exposure"

| | |
|---|---|
| Paper | arXiv:2609.11992, version v1 (submitted 9 Sep 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 (skill, unmodified, commit 1fbbf50) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high (phases 0–6). Phase 7 sub-agent: claude-opus-5-5; effort: 15 (numeric reasoning-effort value shown in the sub-agent's context; no named level shown) |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports TiTe2 crystals grown in a sealed ampule described as "high pressure" CVT. It then reports three sets of findings. Under air exposure, STS shows a metal-to-semiconductor transition with an 8.22 meV gap, STM shows a change in roughness, and XPS shows oxidation. Under a 190 keV electron beam, diffraction shows a hexagonal → "distorted monoclinic" → polycrystalline sequence with a "possible superlattice". Finally, the paper infers a non-stoichiometric TixTey surface.

What holds: the flakes are c-oriented with a c spacing consistent with 1T-TiTe2. XPS shows the surface oxidising in air, with Ti oxidised preferentially. The beam turns a single-crystal pattern into a measurably distorted and then a polycrystalline one. The tunnelling I–V changes from linear to strongly non-linear after exposure.

What does not hold as written: the STM roughness result has no STM data anywhere in the paper (Critical). The STS cannot establish a semiconductor or an 8.22 meV gap: the bias window is ±22 mV at 298 K, where thermal broadening is ≈ 90 meV. The monoclinic phase and the superlattice rest on unindexed patterns. TixTey has no compositional measurement behind it. The "high-pressure" growth and the "against convention" air instability are neither calculated nor compared with a conventionally grown crystal. The single most important reason is that the central interpretive claims rest on one measurement each, with no control and no quantification. The claims involved are the electronic transition, the phase changes and the novelty of the growth route.

**In plain language.** The authors grew crystals of a layered material, titanium ditelluride, and looked at what air and an electron microscope's beam do to them. Their data do show that the surface oxidises in air and that the beam damages the crystal structure within minutes. Their bolder claims are not supported by the measurements shown: that the surface turns from a metal into a semiconductor, that the crystal passes through a specific "monoclinic" structure, that the surface becomes a new titanium–tellurium compound, and that the special growth method causes all this. Some of those measurements are too coarse for the claim; some data are not shown at all.

## 2. What the paper establishes

- **Structure of the as-grown flakes (A-07, A-08, A-09, A-10).** XRD shows only sharp (00l) reflections. Their positions (A-08, recomputed) give c ≈ 6.40–6.45 Å from (002)–(004) (6.28 Å from the low-angle (001) peak), and ≈ 6.49 Å after a Nelson–Riley extrapolation, consistent with bulk 1T-TiTe2 (6.495 Å [C-001]). SAED of a flake (Fig. 3(a)) is a single-crystal pattern with hexagonal symmetry. Together these establish a c-oriented layered Ti–Te crystal consistent with 1T-TiTe2, though not its stoichiometry (A-11).
- **Air oxidation of the surface (C-09, C-10, C-11, C-13, D-09, A-05).** On one sample, before/after XPS shows the Ti 2p telluride component replaced by a Ti–O component as the main one. Te–O grows only modestly. Oxygen therefore binds preferentially to Ti, as standard thermochemistry would predict (C-12). Photographs show darkening.
- **Beam damage within minutes (B-01, B-04, B-06 in its narrower form, B-07, B-09 in its narrower form, B-10).** The pattern sequence is documented. Fig. 3(a) is hexagonal. Fig. 3(b) is measurably distorted: lattice vectors of 33.5, 36.8 and 41.0 px against one length in 3(a), measured in this review, with split spots. Fig. 3(c) is polycrystalline. HR-TEM shows domains with differing fringe orientation and spacing after exposure. EDS shows Ti and Te falling and O rising.
- **A change in the tunnel junction on air exposure (D-03, D-04 in its narrower form).** The fresh surface gives an ohmic I–V over ±25 mV. The exposed one gives a strongly non-linear I–V with current suppressed within about ±8 mV.
- **Correctly used sources.** The −0.8 eV negative band overlap of TiTe2 [5] (E-08), the oxide and sulphide LEED domains on Pb [38] (E-04) and the 8 GPa trigonal→monoclinic transition [35] (E-01, in part) are reported in the sources as cited.
- **Methods done well.** The paper gives masses, temperatures and times for the growth, which let this review recompute the stoichiometry and pressure. It compares the same XPS sample before and after exposure. It documents the diffraction pattern at three beam-exposure stages. The XPS spin–orbit splittings are internally consistent (Ti 2p 6.07 eV, Te 3d 10.39 eV).

## 3. Main problems

### 3.1 Critical

#### I-1: STM roughness and the adlayer inference have no STM data behind them (D-01, D-02)

The abstract states that "The STM analysis shows a clear change in surface roughness which indicates the formation of an adlayer". The only support is two numbers in the text: RMS 27.23 nm (fresh) and 12.52 nm (exposed) (Sec. IV.v, p. 8). None of Figs. 1–9 is an STM topograph. No scan size, frame count, levelling or uncertainty is given. 27 nm RMS on a freshly cleaved van der Waals surface is about 40 layers (c ≈ 0.65 nm [C-001]). Without the scan size and image, a reader cannot tell a surface change from a difference in the areas scanned. The roughness finding therefore does not stand in any form (D-01, Critical). The adlayer itself is supported by other means: XPS shows an oxidised surface (C-13). So D-02 survives in that narrower form (Major). *Resolve by* showing the topographs, with scan sizes, roughness on several areas of equal size, and ideally the same area before and after.

### 3.2 Major

#### I-2: The STS does not establish a semiconducting surface or an 8.22 meV gap (D-04, D-05)

The evidence is one I–V curve per state over ±22 mV at 298 K (Fig. 9). By derivation from the Fermi function, the thermal resolution of STS at 298 K is 3.53 kBT ≈ 90 meV. That is wider than the whole bias window, and eleven times the claimed 8.22 meV gap (= 0.32 kBT). The plateau in Fig. 9(b) is ≈ 16 mV wide, matching neither 8.22 meV nor its double, and the extraction is not described.

The stated set point (1 nA at 1.1 V) is incompatible with both curves: 80 pA and ≈ 1 nA at 22 mV. The real set points are unknown, so the two curves cannot be compared in magnitude (D-10). On Fig. 9(b)'s ±1 nA axis, a residual conductance equal to the fresh surface's would be about one line width. Step-like structure with a ≈ 3–4 mV period appears in both curves.

Alternatives that the data do not exclude: an insulating oxide adlayer acting as a second tunnel barrier; blockade-type behaviour; tip changes. What stands is a change from a linear to a strongly non-linear junction after exposure. *Resolve by* dI/dV over ±0.5–1 V at stated set points, averaged over many sites, preferably at low temperature, plus the re-cleave spectra (D-07, not shown).

#### I-3: The "high-pressure" growth and the contrast with conventional TiTe2 are not established (A-01, A-02, E-05, E-14)

The ampule is back-filled with N2 and sealed at 0.5–5 Torr. At 900–1000 °C that gives at most 0.026–0.028 atm (ideal-gas calculation, A-01), not "above 1 atm". Pressure above 1 atm could only come from Te vapour, which the charge consumes by reaction. The paper states neither the Te pressure nor the ampule volume. Conventional CVT of TiTe2 uses iodine [C-005] and also operates near atmospheric pressure (this last point is judgement, not verified). So the "unlike conventional" difference (A-02) is not shown. The air instability is called "against convention" (E-14) on the strength of an uncited statement, made three times (pp. 2, 4, 6), that conventionally grown TiTe2 is stable for days (E-05). No conventionally grown crystal is measured. What stands is that these crystals oxidise within tens of minutes in air. Whether this is unusual, and whether it is due to the growth, is open. *Resolve by* measuring an iodine-CVT TiTe2 crystal through the same XPS/STS exposure sequence, and stating the growth pressure with its derivation.

#### I-4: The composition of the studied material is not measured (A-11)

The charge is Te-deficient: 0.0528 g Ti = 1.103 mmol and 0.2071 g Te = 1.623 mmol, giving Te/Ti = 1.47 against 2 for TiTe2 (A-03). At most 74% of the Ti can form TiTe2. No quantitative EDS, WDS or XPS composition is reported. The paper itself notes that other layered Ti–Te phases exist (p. 2; [27], C-008). The SAED of Fig. 3(a), with its printed scale bar, gives a spot spacing of 0.089 Å⁻¹. That is 3.4 times smaller than the 0.306 Å⁻¹ expected for TiTe2 [001] (A-10). So either the bar is wrong or the pattern is not the 1×1 TiTe2 lattice. The structure is consistent with 1T-TiTe2, but "This confirms that the grown material is indeed TiTe2" is not shown. Since the paper attributes the material's unusual appearance and reactivity to its growth, composition is the main competing explanation. *Resolve by* quantitative composition of the studied flakes and a full powder pattern of the product.

#### I-5: The monoclinic phase and the superlattice rest on unindexed diffraction (B-06, B-09)

Fig. 3(b) is measurably non-hexagonal (B-06). No spot is indexed, there is no scale bar, and no tilt control is reported. A tilted or bent hexagonal crystal gives a distorted 2D section, so "monoclinic" is not established. The abstract credits XRD with indicating this transition, but no XRD after exposure is shown. The "possible superlattice" (B-09) is a fundamental spot split into three lobes, which the paper itself relates to grain boundaries and domains. A superlattice would add fractional-order spots, and none is shown. The "confirmed" exclusion of instrumental causes is not described. *Resolve by* indexed SAED at two zone axes with a calibrated camera length, and dark-field imaging of the lobes.

#### I-6: The ethanol/–OH mechanism and the oxide/hydroxide formation under the beam are untested (B-05, B-11)

No solvent-free control, dose, dose rate or product identification is given. EDS cannot show chemical bonding. In Fig. 5 the O rise comes with larger rises of a line at ≈ 0.26 keV and of Si (≈ 1.74 keV). The paper labels the ≈ 0.26 keV line "Cu", but it sits at the C Kα energy (line energy recalled, not verified in this run). The Si peak appears essentially only after exposure, which contradicts the paper's detector attribution (B-12). C, O and Si rising together is the signature of beam-induced contamination. A knock-on estimate gives a maximum transfer to Te of 3.9 eV at 190 keV, below the 5–7 eV displacement thresholds computed for TMDs including TiTe2 [C-004]. Radiolysis, heating or contamination are therefore the ordinary candidates, and the paper excludes none of them. What stands is that the beam changes the specimen within minutes and the O signal rises. *Resolve by* irradiating a dry-transferred flake identically, with dose recorded, and identifying products by EELS or indexed diffraction.

#### I-7: The "non-stoichiometric TixTey" surface links different specimens and has no compositional data (E-06, E-07, E-13)

The abstract's final claim joins a split-spot pattern from an ethanol-sonicated, beam-irradiated TEM specimen to air-formed adlayers on load-lock-exposed STM samples. It asserts that the SAED spots correspond to "Ti and Te oxides and hydroxides" (E-07), but none is indexed and no specimen links the two treatments. No surface Ti:Te ratio is measured (C-11). The text reaches TixTey by elimination from the unresolvable 8.22 meV gap (E-12). What XPS does show is a partially oxidised surface: TiO2 and TeOx alongside the telluride. *Resolve by* quantified (angle-resolved) XPS of the telluride component and LEED or RHEED of an air-exposed, solvent-free surface.

## 4. Minor and cosmetic points

- B-02 (Contradicted): FFT of Fig. 4(c) gives fringes of 0.32 ± 0.01 nm, not 0.35 nm. In a flake viewed along [001], these are in-plane {100} fringes, not the 0.65 nm "inter-layer separation".
- B-03: no 0.47 nm periodicity is found at its label in Fig. 4(d) (0.33–0.37 nm by FFT). The 0.39 nm label agrees (0.40 nm).
- B-12 (Contradicted): the Si EDS peak cannot be a detector artefact if it appears only in the spectrum with fewer counts.
- A-09: a = 3.774 Å cannot be obtained from (00l) reflections. The quoted c (6.415 Å) is 1.2% below the cited bulk value (6.495 Å in [5]). Extrapolation brings the paper's own peaks to ≈ 6.49 Å.
- A-07: (00l)-only θ–2θ shows c-orientation, not single-crystallinity.
- A-03, A-04, A-05, A-06: the Te-deficient charge, the uncited colour comparison, an undocumented darkening time and the uncharacterised whiskers.
- C-01, C-02: Te MNN Auger lines appear in only one survey although Te 3d is strong in both, so they cannot be "new" through air exposure. The two surveys may differ in excitation or calibration. Auger decay is not a changed "relaxation process".
- C-05, C-07, C-08: no XPS charge reference. The C 1s maximum is at ≈ 288 eV, and the dominant O 1s at 535.8 and 537.5 eV is attributed to charging that leaves Te 3d unshifted. The Ti–O component moves 0.6 eV between Fig. 8(a) and 8(c). Chemically shifted components are called "satellites". The "resolution of 0.02 eV" is an analyser figure, not the overall resolution with an unmonochromated Mg Kα source.
- C-03, C-04: XPS shows no N at the surface, but does not probe the bulk. The ASF values are unsourced.
- D-03, D-06, D-07, D-08, D-10, D-11: no dI/dV or DOS shown. Carrier type cannot be read from Fig. 9. The re-cleave data are not shown. STS does not probe bulk crystallinity. Conductivities at unknown set points cannot be compared. No image shows the claimed loss of atomic resolution.
- E-02, E-03, E-09, E-10: 8 GPa results are four orders of magnitude from the growth pressures. [36] reports evolution with dose, not accelerating voltage. The 92 K CDW is from [5], not [23,42], and a "< 1.5 K" semiconducting phase has no support found. The statement that normal-pressure TiTe2 shows no transitions conflicts with the paper's own citations unless limited to bulk at ambient pressure.
- E-11 (Cannot Evaluate): [44] and [45] could not be read; the title of [44] suggests a gap below 3.2 eV.
- E-12, E-15, E-16, E-17: inferences from the 8.22 meV value; sensing and logic-gate applications with no device data; an undocumented novelty statement.
- Consistency: "mono to few-layer" (p. 4) against "bulk … single crystals" (p. 8) for the STM sample; "glass" (p. 3) against "quartz" (p. 7) ampule. The range "[22-24]" for air-unstable SnSe2/MoS2 includes [23], a TiTe2 band-structure paper.

## 6. References

- Read and supporting their use: [5] Chen et al. 2017 (−0.8 eV, bulk lattice constants; also the actual source of the 92 K CDW) [C-001]; [35] Rajaji et al. (≈ 8 GPa → C2/m, preprint) [C-003]; [38] Joyner et al. (oxide and sulphide domains in LEED, abstract) [C-007].
- Supporting in part: [36] (dose, not voltage) [C-002]; [42] (single-layer 2×2 CDW, no bulk CDW; nothing on a < 1.5 K semiconducting phase) [C-006]; [32] (iodine CVT and compositional analysis as standard) [C-005]; [27] (other Ti–Te phases exist) [C-008].
- Not read beyond the record: [34], [43], [23], [44], [45]; [41] not checked (no identifier) [C-011–C-016]. No negative verdict rests on them.
- Brought in by the review: Komsa et al. 2012 (TMD displacement thresholds including TiTe2) [C-004]. Feenstra et al. 1987 [C-009] and Egerton et al. 2004 [C-010] were reached as records only and are used only as practice benchmarks.
- Records: all 47 references with identifiers match their Crossref records ([47] by search after a rate-limit failure); none carries a notice.

## 7. Methods

Growth (Topic 1): reproducible charge description, but pressure, transport agent and product composition are missing. STS (Topic 2): the bias window and temperature cannot resolve the claimed gap, and set points are inconsistent. STM (Topic 3): no images. TEM/SAED (Topic 4): a well-documented time sequence, but no dose, an inconsistent scale bar, unindexed patterns and annotated spacings not reproduced by FFT. EDS (Topic 5): mislabelled or misattributed lines suggest contamination. XPS (Topic 6): a sound before/after comparison and consistent spin–orbit splittings, but no charge reference, no quantification and no unexposed reference. XRD (Topic 7): sound for orientation and c. Cross-specimen inference (Topic 8): TEM and air-exposure results are combined without a common specimen. Replication and uncertainty (Topic 9): no uncertainties or replicate counts anywhere, and no data statement.

## 8. What would settle the open questions

1. **(Resolves the Critical finding I-1.)** The STM topographs behind the roughness values, with scan sizes and roughness from several equal-size areas.
2. dI/dV (or normalised conductance) over ±0.5–1 V at stated set points, averaged over sites, at low temperature, with the re-cleave spectra (I-2).
3. The same air-exposure XPS/STS sequence on a conventionally grown (iodine-CVT) TiTe2 crystal (I-3).
4. Quantitative Ti:Te composition of the studied flakes and powder XRD of the product (I-4).
5. Indexed SAED at two zone axes with calibrated camera length, and dark-field images of the split spots (I-5).
6. Irradiation of a solvent-free flake with dose recorded, and EELS of the products (I-6).
7. Angle-resolved, quantified XPS and LEED of an air-exposed, solvent-free surface (I-7).
8. The growth-pressure derivation (ampule volume, Te loading) (I-3).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: TiTe2 grown at higher pressure, unlike conventional CVT | established in part |
| A-11: the grown material is indeed TiTe2 | established in part |
| B-06: hexagonal → distorted monoclinic-like after 1–2 min of beam | established in part |
| B-07: polycrystalline after > 2 min of beam | established |
| B-09: split spots reminiscent of a super-periodic structure | established in part |
| D-01: STM RMS roughness 27.23 → 12.52 nm | not established |
| D-02: roughness change indicates an adlayer | established in part |
| D-04: metal-to-semiconductor transition at the surface | established in part |
| E-13: possible superlattice suggests non-stoichiometric TixTey | established in part |
| E-14: surface rapidly decomposes in air, against convention | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ampule pressure above 1 atm | 2 | Unsupported | Major | High |
| A-02 | Growth "at higher pressure, unlike conventional" | 2 | Partially Supported | Major | Medium |
| A-03 | Complete reaction to the desired compound | 1 | Unsupported | Minor | High |
| A-04 | Silver colour atypical of conventional TiTe2 | 1 | Partially Supported | Minor | Medium |
| A-05 | Blackening after t > 10 min | 1 | Partially Supported | Minor | Medium |
| A-06 | Nanowhiskers "of the same material" | 1 | Unsupported | Minor | Medium |
| A-07 | (00n) peaks indicate single crystals along c | 1 | Partially Supported | Minor | High |
| A-08 | 2θ values | 1 | Supported | none | High |
| A-09 | Lattice parameters a = 3.774 Å, c = 6.415 Å | 1 | Partially Supported | Minor | High |
| A-10 | SAED confirms hexagonal [001] single crystal | 1 | Partially Supported | Minor | Medium |
| A-11 | "This confirms that the grown material is indeed TiTe2" | 1 | Partially Supported | Major | Medium |
| B-01 | Mass loss in Fig. 4(a,b) | 1 | Partially Supported | Minor | Medium |
| B-02 | 0.35 nm "inter-layer separation" before exposure | 1 | Contradicted | Minor | Medium |
| B-03 | Spacing "varies in the range 0.35 nm to 0.47 nm" after exposure | 2 | Unsupported | Minor | Medium |
| B-04 | Distinct domains in HR-TEM | 1 | Supported | none | Medium |
| B-05 | Ethanol –OH as the cause of the beam-induced change | 2 | Unsupported | Major | Medium |
| B-06 | Hexagonal → "distorted monoclinic-like" after 1–2 min | 2 | Partially Supported | Major | Medium |
| B-07 | Polycrystalline after > 2 min | 1 | Supported | none | Medium |
| B-08 | Further exposure will make it amorphous | 1 | Unsupported | Minor | Medium |
| B-09 | Split spots "reminiscent of a super periodic structure" | 2 | Partially Supported | Major | Medium |
| B-10 | Ti and Te lines fall relative to O | 1 | Supported | none | Medium |
| B-11 | EDS supports oxide and hydroxide formation | 2 | Partially Supported | Major | Medium |
| B-12 | Si peak from detector internal fluorescence | 1 | Contradicted | Minor | Medium |
| C-01 | New Auger peaks above ≈ 750 eV after air exposure | 1 | Unsupported | Minor | Medium |
| C-02 | Auger emission plays a significant role in relaxation | 1 | Unsupported | Minor | Medium |
| C-03 | No nitrogen incorporated | 1 | Partially Supported | Minor | High |
| C-04 | Ti peaks weaker because of sensitivity factors | 1 | Partially Supported | Minor | Medium |
| C-05 | C 1s from carbon tape and adventitious carbon | 1 | Partially Supported | Minor | Medium |
| C-06 | O 1s components at 530–533 eV; 530.50 eV is TiO2 | 1 | Partially Supported | Minor | Medium |
| C-07 | O 1s shift and splitting at 535.76 and 537.51 eV due to charging | 1 | Unsupported | Minor | Medium |
| C-08 | Ti 2p positions and TiO2 "satellite" peaks | 1 | Partially Supported | Minor | Medium |
| C-09 | Ti core-level intensity falls in favour of TiO2 | 1 | Supported | none | Medium |
| C-10 | Te–O/Te–OH grows but does not dominate | 1 | Supported | none | Medium |
| C-11 | Oxygen favours Ti; TiO2-rich surface | 1 | Partially Supported | Minor | Medium |
| C-12 | TiO2 more stable than TeO2 | 1 | Supported | none | Low |
| C-13 | Surface not pure TiTe2; oxides and hydroxides present | 1 | Partially Supported | Minor | Medium |
| D-01 | RMS roughness 27.23 nm → 12.52 nm | 1 | Unsupported | Critical | High |
| D-02 | Roughness change indicates an adlayer | 2 | Partially Supported | Major | Medium |
| D-03 | Fresh surface metallic, "flat band conditions" | 1 | Partially Supported | Minor | Medium |
| D-04 | Metal-to-semiconductor transition at the surface | 2 | Partially Supported | Major | High |
| D-05 | Band gap ≈ 8.22 meV | 3 | Unsupported | Major | High |
| D-06 | n-type in vacuum, p-type after exposure | 2 | Unsupported | Minor | High |
| D-07 | Re-exfoliation restores metallic behaviour | 1 | Unsupported | Minor | High |
| D-08 | Change only at the surface; bulk crystallinity preserved | 2 | Unsupported | Minor | Medium |
| D-09 | Highly chemically sensitive to –OH, H2O, O2 | 1 | Partially Supported | Minor | Medium |
| D-10 | Adlayers decrease conductivity, giving a semiconducting DOS | 2 | Unsupported | Minor | Medium |
| D-11 | Reconstruction prevents atomic resolution | 1 | Unsupported | Minor | Medium |
| E-01 | Hexagonal → monoclinic at 5.4 GPa [34] and 8 GPa [35] | 1 | Partially Supported | Minor | Medium |
| E-02 | High-pressure transitions give "relevant insight" | 1 | Unsupported | Minor | High |
| E-03 | Graphene damage evolving "as the accelerating voltage is increased" | 1 | Partially Supported | Minor | High |
| E-04 | Joyner et al.: multiple LEED spots from oxide and sulphide | 1 | Supported | none | Medium |
| E-05 | Conventionally grown TiTe2 is stable in air for days | 2 | Unsupported | Major | High |
| E-06 | Superlattice plus air instability indicate surface reconstruction from hydroxyl contamination | 2 | Unsupported | Major | Medium |
| E-07 | Air-formed adlayers contribute to the SAED super-periodic structure | 2 | Unsupported | Major | High |
| E-08 | TiTe2 semimetal with −0.8 eV gap [5] | 1 | Supported | none | High |
| E-09 | Semiconducting phase < 1.5 K; single-layer 2×2 CDW at 92 K [23,42] | 1 | Partially Supported | Minor | High |
| E-10 | Normal-pressure TiTe2 shows no electronic or structural transitions [43] | 1 | Partially Supported | Minor | Medium |
| E-11 | TiO2 gap ≈ 3.2 eV [44]; tellurium oxide 3.5–3.75 eV [45] | 1 | Cannot Evaluate | Minor | Low |
| E-12 | Lower gap means non-uniform oxidation and other adsorbates | 2 | Unsupported | Minor | Medium |
| E-13 | Superlattice suggests non-stoichiometric TixTey at the surface | 2 | Partially Supported | Major | Medium |
| E-14 | Surface "rapidly decomposes … against convention" | 2 | Partially Supported | Major | Medium |
| E-15 | Use for chemical sensing | 1 | Unsupported | Minor | Medium |
| E-16 | Logic gate from the metal/semiconductor transition | 1 | Unsupported | Minor | High |
| E-17 | High-pressure growth of TMDs is "relatively unexplored" | 1 | Unsupported | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chen et al., Nat. Commun. 8, 516 (2017) [5] | full_text | confirmed |
| C-002 | Teweldebrhan & Balandin, Appl. Phys. Lett. 94, 013101 (2009) [36], arXiv:0812.0571 | full_text | confirmed |
| C-003 | Rajaji et al., Phys. Rev. B 97, 085107 (2018) [35], read as arXiv:1709.00815 | full_text | confirmed |
| C-004 | Komsa et al., Phys. Rev. Lett. 109, 035503 (2012), arXiv:1206.4407 | full_text | confirmed |
| C-005 | Tang et al., Chin. Phys. B 31, 037103 (2022) [32] | abstract | confirmed |
| C-006 | Zhou et al., 2D Mater. 7, 045032 (2020) [42] | abstract | confirmed |
| C-007 | Joyner, Kishi & Roberts, Proc. R. Soc. Lond. A 358, 223 (1978) [38] | abstract | confirmed |
| C-008 | McTaggart & Wadsley, Aust. J. Chem. 11, 445 (1958) [27] | abstract | confirmed |
| C-009 | Feenstra, Stroscio & Fein, Surf. Sci. 181, 295 (1987) | metadata | unverified |
| C-010 | Egerton, Li & Malac, Micron 35, 399 (2004) | metadata | unverified |
| C-011 | Rossnagel et al., Phys. Rev. B 63, 125104 (2001) [43] | metadata | unverified |
| C-012 | Zhou et al., Phys. Rev. B 99, 125104 (2019) [34] | metadata | unverified |
| C-013 | Claessen et al., Phys. Rev. B 54, 2453 (1996) [23] | metadata | unverified |
| C-014 | Dette et al., Nano Lett. 14, 6533 (2014) [44] | metadata | unverified |
| C-015 | Al-Kuhaili et al., J. Phys. D 35, 910 (2002) [45] | metadata | unverified |
| C-016 | Chastain & King, Handbook of X-ray Photoelectron Spectroscopy (1992) [41] | none | unverified |

## Appendix C: Limits of this review

- No supplementary material exists. The STM topographs and the re-cleave STS data are referred to but not shown, so they could not be assessed (D-01, D-07).
- Six references on the reading list ([34], [43], [23], [44], [45], [41]) and two practice benchmarks (C-009, C-010) were reached only as bibliographic records or not at all. The publisher sites were outside this session's network settings. Statements resting on them are marked unverified, and no negative verdict rests on them.
- Values read from figures come from the published (JPEG-compressed, 457–656 px) images, by autocorrelation and FFT. The reading uncertainties are stated where used (A-10, B-02, B-03, B-06). Raw image files would allow a sharper check.
- Several reference values were used from general knowledge, not from a source opened in this run, and are flagged where used: X-ray line energies (C Kα 0.277 keV, Cu L 0.93 keV), XPS reference energies (adventitious C 284.8 eV, TiO2, telluride Te 3d), Auger kinetic energies, formation enthalpies, typical iodine loading in CVT. None is the sole basis of a Critical finding.
- No assessment of the authors was made or intended.
