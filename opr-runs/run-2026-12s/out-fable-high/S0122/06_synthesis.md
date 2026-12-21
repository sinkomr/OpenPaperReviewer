# Review of "Crystallographic and Electronic Phase Changes in TiTe2 via Atmospheric and Electron Beam Exposure"

| | |
|---|---|
| Paper | arXiv:2609.11992, version v1 (submitted 9 Sep 2026) |
| Notices on the paper | none found on the arXiv listing (https://arxiv.org/abs/2609.11992v1, opened 2026-12-20) |
| Review | standard; 2026-12-20 to 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Limits that a reader should know first: web access was partial. arXiv, Crossref and OpenAlex were reachable; publisher sites, PubMed Central and reference tables were not. Every outside source this review relies on was opened, six as full text and ten as indexed abstracts; statements made from the reviewer's recollection of the field are marked as such where they occur and carry no negative verdict. Values described as "read" were measured by the reviewer from the figure images in the PDF.

## 1. Summary

The paper reports crystals of TiTe2 grown in a sealed ampoule "at high pressure", and claims that they are unusually reactive: an electron beam converts the hexagonal crystal to a polycrystalline state through a "distorted monoclinic" phase, and air exposure produces an adlayer, a metal-to-semiconductor transition at the surface with a gap of 8.22 meV, and possibly a non-stoichiometric "TixTey" surface with a superlattice. What holds is narrower and still worth having: the crystals are a layered Ti-Te compound with the layer period of 1T-TiTe2; a 190 kV beam destroys the single-crystal diffraction pattern of a particle within minutes; and XPS shows the surface oxidising within minutes in air, titanium more than tellurium. What does not hold as written is each of the six headline claims, all of which are established only in part, for one recurring reason: the measurement that would turn an observation into the stated conclusion was not made or not shown. The growth pressure was never measured; the composition was never quantified; no diffraction pattern is indexed, and the "monoclinic" pattern has the geometry of the same lattice seen along another direction; no STM image is shown; and the 8.22 meV gap is quoted from a measurement at 298 K, where the thermal resolution of tunnelling spectroscopy is about 90 meV. No comparison with conventionally grown TiTe2 exists, so "against convention" is not shown either.

**In plain language.** The authors made crystals of a layered metal, titanium ditelluride, and found that their surface tarnishes within minutes in air and that the crystals fall apart under an electron microscope beam. Those two observations are supported by their data. The more striking statements built on them, that the material was grown at high pressure, passes through a new crystal structure, turns from a metal into a semiconductor and is unusually sensitive compared with ordinary crystals of the same compound, are not yet backed by measurements that would rule out simpler explanations. The most important single problem is that the "semiconductor" energy gap they quote is far too small to be seen at room temperature with their method.

## 2. What the paper establishes

- **A layered crystal with the layer period of 1T-TiTe2 (A-05, A-07, A-03).** Four sharp (00n) reflections of one period of 6.4-6.5 A are shown; the stated peak angles agree with the figure, and the stated charge masses do give a ratio that is "not 1:2" (Te/Ti = 1.47). With a fitted zero offset the listed angles give c = 6.50 A, the literature value of reference [5].
- **A single hexagonal diffraction net from the unexposed particle (A-08, in part).** Most of the 200 strongest spots in Fig. 3(a) lie on one net with equal vectors at about 60 degrees (187 in the first reading, 137 within 4 px in the verification reading; about 3 % would by chance).
- **Beam damage within minutes (B-01, B-08; B-02, B-04, B-10 in part).** Diffraction, images and EDS all change; after more than 2 min the pattern is that of a polycrystalline area; Ti and Te lines fall by factors of 2.4 to 3.4 relative to the grid line.
- **Surface oxidation in air, titanium more than tellurium (C-08, C-09, C-10, C-11; C-12 and C-06 in part).** This is the paper's best-supported result. Telluride-like and oxidised components of Ti 2p and Te 3d sit at sensible positions with doublet splittings of 6.07 and 10.39 eV; after more than ten minutes in air the oxidised Ti components dominate the Ti spectrum while oxidised Te stays minor, at similar probing depth. The paper states openly that its "initial" surface had already been in air.
- **No nitrogen uptake at survey sensitivity (C-03)**, and a reasonable assignment of the carbon signal to tape and adventitious carbon (C-05).
- **A changed tunnelling characteristic after exposure (D-03, in part).** One I-V curve on the freshly cleaved surface is linear (about 300 megaohm); one on the exposed surface has a plateau of suppressed current 13-15 mV wide.
- **An intact bulk under a thin altered layer (D-08, in part).** XRD taken in air shows the crystal, and the telluride Te 3d doublet still dominates after exposure.
- **Accurate use of several references (B-13, B-15, E-04, E-09).** The pressure-induced monoclinic transition at 5.4 and 8 GPa, the LEED study of Pb oxidation, the -0.8 eV band overlap and the air instability of SnSe2 are reported as their sources give them.
- **Design choices that are sound.** Cleaving inside the STM chamber and then exposing through the load lock isolates the effect of air; comparing Ti 2p with Te 3d in one spectrum makes the preferential-oxidation result independent of intensity calibration.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form: each survives in a narrower statement that the paper's own data support.

### 3.2 Major

#### I-1: The 8.22 meV gap and the metal-to-semiconductor transition cannot be resolved at the stated temperature (D-04, D-05)

The abstract's "metal-to-semiconductor transition at the surface" rests on Fig. 9: one linear I-V curve before exposure and one with a low-bias plateau after, from which a "bandgap of around 8.22 meV" is quoted. The paper states that all STM measurements were made at 298 K. There kB T is 25.7 meV and the thermal broadening of a tunnelling spectrum is 3.5 kB T = 90 meV [C-014], eleven times the quoted gap. A density-of-states gap of 8 meV would be smeared out, and a semiconductor with a gap of a third of kB T would conduct at zero bias. The plateau in Fig. 9(b), with onsets about 2 mV sharp, therefore has another origin: tunnelling through or contact with a poorly conducting oxide layer, a changed tip, a different set point (curve (b) reaches the 1 nA set-point current at 22-24 mV, which a junction stabilised at the stated 1.1 V and 1 nA would not do), or a temperature other than the one stated. None is tested. The number itself has no extraction method or uncertainty and does not match the figure, where the plateau is 12.9 mV wide at a 5 pA threshold and 15.5 mV at 10 pA. No dI/dV spectrum is shown and the window is +/-25 mV. What stands: the surface I-V curve changes from linear to strongly non-linear after air exposure, consistent with a less conducting oxidised layer. Resolved by: dI/dV over a volt-scale range at many points on both surfaces, the set point of each curve, a tip check on a clean metal, and confirmation of the measurement temperature.

#### I-2: The STM evidence for an adlayer is not shown (D-01, D-02)

The abstract says STM "shows a clear change in surface roughness which indicates the formation of an adlayer". The evidence is two numbers, 27.23 nm and 12.52 nm, with no image, scan size, number of areas or uncertainty; no STM image appears anywhere in the paper. RMS roughness depends on scan size and on steps in the frame, a different area is imaged after re-insertion, and 27 nm is some forty layer heights, so it describes steps or folds and not a cleaved terrace. The conclusion itself, an altered surface layer after air exposure, is shown by XPS (section 2), which the abstract does not mention. Resolved by: the images, their scan sizes, and terrace roughness or step heights from several areas.

#### I-3: The "distorted monoclinic" intermediate is not shown (B-06, B-07)

No diffraction pattern in the paper is indexed, and no camera constant, tilt or dose is given. Measured in this review, the oblique net of Fig. 3(b) has one short and two long vectors in ratios 1.13 and 1.15 with angles of 63, 64 and 52 degrees (+/-1.5). An undistorted trigonal cell with the paper's own a and c, viewed along a <011>-type direction, gives 1.12 and 63.5, 63.5 and 52.9 degrees. So the pattern is consistent with the original lattice after a rotation of about 30 degrees, by bending of the particle under the beam (Fig. 4(b) shows it deformed) or by the aperture selecting another grain of the aggregate, and a new phase is not needed to explain it. Fig. 3(b) has no scale bar, so the absolute spacings cannot be compared. Separately, with the scale bar printed on Fig. 3(a), the "pristine" net has a spacing of 0.090 per angstrom, 3.4 times smaller than the 0.306 per angstrom of the quoted cell, which leaves either the bar or the identification of the pattern in doubt (A-08). XRD contributes one pattern of the unexposed crystal and says nothing about a transition. What stands: beam-driven conversion from a single hexagonal spot pattern to a polycrystalline one within minutes, with loss of Ti and Te. The analogies offered, monoclinic TiTe2 at 5.4-8 GPa [C-002, C-003], are accurate citations of a regime about 5e4 times higher in pressure than anything asserted for this growth. Resolved by: indexed patterns from one area at fixed tilt through a dose series, on more than one particle.

#### I-4: The superlattice and the "TixTey" surface are not measured (E-01, E-02, E-03)

The chain from "possible superlattice" to "non-stoichiometric TixTey at the surface" has three open links. The superlattice is three lobes at one enlarged spot in Fig. 3(b), which the paper itself reads in the next sentence as the crystal breaking into grains (B-09). The diffraction is a transmission pattern of a sonicated, beam-exposed particle, while the surface in question is an air-exposed cleaved crystal; the sentence joining them, that adlayers give "additional diffraction spots corresponding to the diffraction planes of Ti and Te oxides and hydroxides", has no indexed spot behind it. And no Ti:Te ratio is reported anywhere, although EDS and XPS spectra were recorded. The body's stronger statement, that the surface "is no longer a dichalcogenide", follows in the text from the 8.22 meV gap (I-1) and sits beside XPS data in which the telluride Te 3d doublet is still the largest Te feature after exposure. What stands: the exposed surface region is a mixture of telluride and Ti and Te oxides. Preferential oxidation of Ti would leave Ti-poor telluride beneath, so a departure from TiTe2 composition is plausible; it has not been measured. Resolved by: Ti:Te and oxide fractions from the existing XPS peak areas, at two emission angles if possible, and a surface-sensitive diffraction measurement.

#### I-5: "Against convention": no control and no source for the stability of ordinary TiTe2 (B-16, E-08)

The paper's framing is that this material, unlike conventional TiTe2, decomposes in air. No conventionally grown TiTe2 was measured. The statements that conventional TiTe2 is "very stable in air" and shows no degradation "for several days" carry no reference; the nearest references are [22]-[24], of which [24], by its abstract, studied WSe2, MoS2 and SnSe2 and not TiTe2 [C-005], [23] is a band-structure paper [C-007] and [22] was not opened. Other metallic ditellurides, TaTe2 and NbTe2, are reported to oxidise within an hour in air [C-016], so fast oxidation of a ditelluride surface is not in itself unconventional. What stands: these crystals oxidise at the surface within minutes. Whether ordinary TiTe2 does the same is open. Resolved by: the same XPS sequence on a conventionally grown crystal.

#### I-6: Growth "at high pressure" was not measured (A-01, A-02)

The ampoule was sealed with 0.5-5 Torr of nitrogen, "such that pressure inside the ampule is above 1 atm during the heating procedures". By the ideal-gas law that fill gives 2.1-21 Torr at 1000 C. Anything more must be tellurium vapour, which depends on the ampoule volume (not given) and falls as Te reacts. No pressure was measured or calculated, and the stated fill range spans a factor of ten. "High pressure" in the abstract and "higher pressure, unlike conventional vapor transport" in the summary rest on this one sentence. What stands: a sealed-tube vapour growth from a Te-poor charge with a nitrogen back-fill and repeated cycling; any of these, not only pressure, could make the product differ from conventional crystals. Resolved by: the ampoule volume and a pressure estimate, or a measurement.

#### I-7: The product is named TiTe2 without a composition measurement (A-09)

The layer period and hexagonal symmetry match 1T-TiTe2. But the charge had Te/Ti = 1.47, the paper says other Ti-Te products form under nearby conditions and cites several Ti-Te phases as hexagonal, a is not measured, the one in-plane diffraction pattern is not indexed and its printed scale does not fit the cell, and neither the EDS nor the XPS spectra are quantified. A Ti-rich layered telluride with a similar layer period is not excluded. What stands: a layered Ti-Te compound with the c period of 1T-TiTe2. Resolved by: Ti:Te from the unexposed EDS spectrum or the XPS areas.

#### I-8: The attribution of beam damage to ethanol has no control (B-05)

The paper attributes the beam-induced change to hydroxyl groups from the ethanol used to disperse the sample, and its summary lists sensitivity "upon exposure to solvents" as a finding. No sample was prepared without ethanol, and the oxygen content before exposure is not given. The paper's own XPS shows oxide after a few minutes in air, and the TEM sample was handled in air. Oxide already present, residual gas in the column, beam-driven loss of Te and Ti, and beam-deposited contamination (the EDS spectrum after exposure gains most at 0.25 keV and at Si) each explain the observation. Resolved by: a dry-transferred flake through the same exposure, with EDS before exposure.

## 4. Minor and cosmetic points

- **A-06.** a and the space group cannot come from (00n) reflections; the listed angles give c = 6.28-6.45 A uncorrected and 6.50 A with a fitted 0.48 degree offset, not 6.415 A. Reference [5] gives 6.495 A.
- **A-08.** With the printed scale bar the net of Fig. 3(a) is 3.4 times finer than the quoted cell requires; the pattern is not indexed.
- **A-04.** Fig. 1(a) does not show a silver mirror surface, and the colour of conventional TiTe2 is unreferenced.
- **B-03, B-04.** The "inter-layer separation" of 0.35 nm is half the 0.64 nm layer period; read by Fourier transform it is 0.32 +/- 0.02 nm. After exposure the fringes read 0.33, 0.40-0.41 and 0.62-0.68 nm; the labelled 0.47 nm was not reproduced, and (c) and (d) are not said to be the same area.
- **B-02, B-10, B-11.** Mass loss and the oxygen increase are qualitative; the largest EDS gains are at 0.25 keV and Si.
- **B-12 (Contradicted).** The Si peak is assigned to detector fluorescence, yet it grows from absent to 92 px while every exciting line falls two- to seven-fold. The "Cu" label on the 0.25 keV peak appears misplaced (flagged for an expert; line energies not opened in this run).
- **B-09.** Split lobes are shown at one spot; the check against lens aberration is asserted.
- **B-14 (Cosmetic).** Reference [36] reports evolution with dose at 5 and 20 keV, not with accelerating voltage.
- **C-02, C-07.** The Auger triplet near 742-772 eV in the "after" survey appears near 979-1005 eV in the "before" survey, 233 eV higher, while core lines coincide; 233.0 eV is the Al-Mg anode difference [C-015]. The surveys were taken at different photon energies, so these peaks are not new on exposure and carry no information on oxygen bonding.
- **C-01.** 0.02 eV is not the resolution of spectra whose narrowest line is about 2 eV wide.
- **C-04.** The quoted sensitivity factors predict a Te/Ti signal ratio of 5.7 for TiTe2; the survey shows more than 10 by peak height; no quantification is made.
- **C-06, C-12.** Most O 1s intensity lies at 536-537.5 eV and the C 1s maximum at 288 eV, consistent with a charging mount in the analysed area; hydroxides are assigned by position only.
- **D-03.** One curve per state; set points differ.
- **D-06.** The curves carry no carrier-type information; the plateau's small offset does not indicate p-type.
- **D-07, D-08.** The re-exfoliation data and the repeats are not shown; the depth of the altered layer is not measured.
- **E-05.** A semiconducting phase below 1.5 K is not in the full texts of [42] or [5]; the 92 K transition is from [5].
- **E-06.** A curve 25 mV wide cannot be compared with 3 eV oxide gaps.
- **E-07.** The logic-gate and sensing statements have no data; the change is removed only by cleaving.
- **E-10 (Cannot Evaluate).** The abstracts of [25] and [33] do not state a crystal system for TiTe3; full texts not reached.
- **Wording.** "Glass" and "quartz" ampoule; "satellite peaks" for chemically shifted components; tellurium called a transition metal; reference [41] has a garbled entry; "mono to few-layer" and "bulk" are both used for the STM sample.

## 5. Concerns raised at intake

Not applicable: this is a standard review and no concerns were given.

## 6. References

Deep-dives are in `04_references/`.

- **Support their use:** [34] (transition from 5.4 GPa; abstract) and [35] (onset near 8 GPa; full text), for the citation B-13. Both concern applied pressures about 5e4 times above anything asserted for this growth.
- **Support in part:** [5] (gives the -0.8 eV overlap and the 92 K single-layer transition, but a bulk c of 6.495 A, not 6.415 A); [24] (supports the SnSe2 statement; by its abstract it does not study TiTe2); [36] (evolution with dose, not voltage); [42] (2 x 2 single-layer order, but no semiconducting phase below 1.5 K).
- **Read as abstract only, consistent with their use:** [38], [44], [26]; [23] (does not belong among the air-stability references).
- **Could not be judged:** [25], [33] (abstracts silent on the TiTe3 structure); [45] (abstract gives no gap value); [31], [32] (not reachable, so whether either reports c = 6.415 A is unknown); [41] (handbook).
- **Record checks:** 16 of the 17 references checked match their records; [42] differs only in the form of the first author's name. The other references are background and were not checked.
- **Brought in by the review:** C-014 (thermal resolution of tunnelling spectroscopy), C-015 (anode energies), C-016 (oxidation of other ditellurides).

## 7. Methods

From `05_methods.md`.

1. **Growth and identity: gap.** Detailed recipe, but pressure unmeasured and composition unquantified.
2. **XRD: sound for what it shows.** Clean (00n) pattern; quoted a, space group and c = 6.415 A do not follow from it.
3. **TEM and diffraction: gap.** Beam damage is well shown; no pattern is indexed, no dose is given, and scale information is missing or inconsistent.
4. **EDS: gap.** Qualitative trend present; Si assignment contradicted by the figure; no quantification.
5. **XPS: sound at its core.** The oxidation result is robust. The surveys differ in photon energy, the mount charges, and fit and reference details are missing.
6. **STM/STS: gap.** Good experimental design; no images, one curve per state, and a gap below the thermal resolution at the stated temperature.
7. **Controls and replication: gap.** No conventional TiTe2, no solvent-free TEM sample, no sample numbers.
8. **Availability: gap.** No data statement; raw files would answer several questions directly.

## 8. What would settle the open questions

Most decisive first. Items marked (*) form the smallest set that would resolve the Major findings; there are no Critical findings.

1. (*) dI/dV spectra over a volt-scale range at many points on fresh and exposed surfaces, with set points, a tip check and the confirmed temperature (I-1).
2. (*) Ti:Te and oxide fractions from the existing XPS and EDS spectra, before and after exposure (I-4, I-7).
3. (*) The same XPS and STM sequence on a conventionally grown TiTe2 crystal (I-5).
4. (*) Indexed SAED patterns with camera constant, tilt and dose, from one area through the exposure and from a second particle (I-3; also A-08).
5. (*) The STM images with scan sizes (I-2).
6. (*) The ampoule volume and a pressure estimate (I-6).
7. (*) A TEM sample transferred without ethanol (I-8).
8. The anode used for each XPS spectrum, and spectra from a tape-free conductive mount.
9. A refinement of c with an offset term, and an in-plane reflection.
10. The raw data files.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: TiTe2 grown by CVT "at high pressure" | established in part: a sealed-ampoule vapour growth is described; the pressure was not measured |
| A-09: "the grown material is indeed TiTe2" | established in part: layer period and symmetry of 1T-TiTe2; composition not measured |
| B-07: phase transition from hexagonal single crystal to polycrystalline via a distorted monoclinic phase | established in part: beam-driven loss of single-crystal order is shown; the monoclinic intermediate is not |
| D-02: a change in STM roughness indicates an adlayer | established in part: an oxidised surface layer is shown by XPS; the STM evidence is not shown |
| D-04: a metal-to-semiconductor transition at the surface | established in part: the I-V curve becomes non-linear after exposure; a semiconducting state with a meV gap is not shown at 298 K |
| E-01: a possible superlattice suggests non-stoichiometric TixTey at the exposed surface | established in part: the surface departs from pure TiTe2 by oxidation; neither a superlattice nor a Ti:Te ratio is measured |

Verdict counts over all 55 claims: 15 Supported, 24 Partially Supported, 14 Unsupported, 1 Contradicted, 1 Cannot Evaluate.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Growth by CVT "at high pressure" | 2 | Partially Supported | Major | High |
| A-02 | Ampoule pressure above 1 atm during heating | 2 | Unsupported | Major | High |
| A-03 | Charge masses and Ti:Te ratio | 1 | Supported | none | High |
| A-04 | Silver mirror-like appearance, unlike conventional TiTe2 | 1 | Partially Supported | Minor | Medium |
| A-05 | XRD shows (00n) reflections of a c-oriented crystal | 1 | Supported | none | High |
| A-06 | Symmetry, space group and lattice parameters | 1 | Partially Supported | Minor | High |
| A-07 | The four peak angles | 1 | Supported | none | High |
| A-08 | SAED confirms a hexagonal single crystal along [001] | 1 | Partially Supported | Minor | Medium |
| A-09 | "the grown material is indeed TiTe2" | 2 | Partially Supported | Major | Medium |
| B-01 | The sample changes under the beam within 1-2 min | 1 | Supported | none | High |
| B-02 | Significant mass loss | 1 | Partially Supported | Minor | Medium |
| B-03 | "inter-layer separation" of 0.35 nm before exposure | 1 | Partially Supported | Minor | High |
| B-04 | Spacings of 0.35-0.47 nm and domains after exposure | 1 | Partially Supported | Minor | Medium |
| B-05 | Ethanol hydroxyl groups as the cause | 2 | Unsupported | Major | High |
| B-06 | Hexagonal pattern becomes "distorted monoclinic-like" | 2 | Unsupported | Major | Medium |
| B-07 | Phase transition hexagonal to polycrystalline via a monoclinic phase | 2 | Partially Supported | Major | Medium |
| B-08 | Polycrystalline after more than 2 min | 1 | Supported | none | High |
| B-09 | Lobes at each spot, "reminiscent of a super periodic structure" | 2 | Partially Supported | Minor | Medium |
| B-10 | EDS before and after exposure | 1 | Partially Supported | Minor | High |
| B-11 | EDS supports oxide and hydroxide formation | 2 | Partially Supported | Minor | Medium |
| B-12 | Cu from the grid, Si from detector fluorescence | 1 | Contradicted | Minor | Medium |
| B-13 | Pressure-induced hexagonal-to-monoclinic transition in TiTe2 | 1 | Supported | none | High |
| B-14 | Beam damage in graphene, reference [36] | 1 | Partially Supported | Cosmetic | High |
| B-15 | Extra LEED spots from oxide and sulphide on Pb, reference [38] | 1 | Supported | none | Medium |
| B-16 | Conventional TiTe2 is stable in air for days | 2 | Unsupported | Major | Medium |
| C-01 | Analyser resolution of 0.02 eV | 1 | Unsupported | Minor | Medium |
| C-02 | New Auger peaks above 750 eV after air exposure | 1 | Partially Supported | Minor | High |
| C-03 | No nitrogen in the survey | 1 | Supported | none | Medium |
| C-04 | Ti peaks weaker than Te because of sensitivity factors | 1 | Partially Supported | Minor | Low |
| C-05 | C 1s components from tape and adventitious carbon | 1 | Supported | none | Medium |
| C-06 | O 1s peaks at 530-533 eV from metal oxides and hydroxides | 1 | Partially Supported | Minor | Medium |
| C-07 | Auger lines, oxygen bonding and the O 1s splitting | 2 | Unsupported | Minor | High |
| C-08 | Ti 2p peak positions and oxide components | 1 | Supported | none | Medium |
| C-09 | Ti core-level intensity falls in favour of TiO2 after exposure | 2 | Supported | none | Medium |
| C-10 | Te 3d peak positions and oxide components | 1 | Supported | none | Medium |
| C-11 | Oxygen bonds preferentially to Ti | 2 | Supported | none | Medium |
| C-12 | The surface is not pure TiTe2 | 1 | Partially Supported | Minor | Medium |
| D-01 | RMS roughness falls from 27.23 nm to 12.52 nm | 2 | Unsupported | Major | High |
| D-02 | Roughness change indicates an adlayer | 2 | Partially Supported | Major | High |
| D-03 | I-V curves: ohmic when fresh, "semiconducting pattern" after exposure | 1 | Partially Supported | Minor | High |
| D-04 | A metal-to-semiconductor transition at the surface | 2 | Partially Supported | Major | Medium |
| D-05 | A band gap of about 8.22 meV | 2 | Unsupported | Major | High |
| D-06 | n-type in vacuum, p-type after exposure | 2 | Unsupported | Minor | High |
| D-07 | Metallic behaviour returns on re-exfoliation | 1 | Unsupported | Minor | High |
| D-08 | The change is confined to the surface | 1 | Partially Supported | Minor | Medium |
| E-01 | A possible superlattice suggests non-stoichiometric TixTey at the surface | 2 | Partially Supported | Major | Medium |
| E-02 | The surface "is no longer a dichalcogenide" | 2 | Unsupported | Major | Medium |
| E-03 | Adlayers produce the extra SAED spots | 2 | Unsupported | Major | High |
| E-04 | TiTe2 is a semimetal with a band gap of -0.8 eV | 1 | Supported | none | High |
| E-05 | A semiconducting phase below 1.5 K from a charge density wave | 1 | Partially Supported | Minor | Medium |
| E-06 | The low gap shows non-uniform oxidation | 2 | Unsupported | Minor | High |
| E-07 | A logic gate from the metallic-semiconducting transition | 2 | Unsupported | Minor | High |
| E-08 | The surface rapidly decomposes in air, "against convention" | 2 | Partially Supported | Major | Medium |
| E-09 | SnSe2 unstable in air, single-layer MoS2 susceptible to oxidation | 1 | Supported | none | Low |
| E-10 | TiTe3 predicted to be monoclinic | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chen et al., Emergence of charge density waves and a pseudogap in single-layer TiTe2, Nat. Commun. 8, 516 (2017); read as arXiv:1805.05275 | full_text | confirmed |
| C-002 | Rajaji et al., Structural, vibrational, and electrical properties of 1T-TiTe2 under hydrostatic pressure, Phys. Rev. B 97, 085107 (2018); read as arXiv:1709.00815 | full_text | confirmed |
| C-003 | Zhou et al., Pressure-induced evolution of structural and electronic properties in TiTe2, Phys. Rev. B 99, 125104 (2019) | abstract | confirmed |
| C-004 | Teweldebrhan and Balandin, Modification of graphene properties due to electron-beam irradiation, Appl. Phys. Lett. 94, 013101 (2009); read as arXiv:0812.0571 | full_text | corrected |
| C-005 | Park et al., Selective chemical response of transition metal dichalcogenides and metal dichalcogenides in ambient conditions, ACS Appl. Mater. Interfaces 9, 29255 (2017) | abstract | confirmed |
| C-006 | Zhou et al., Theory of the thickness dependence of the charge density wave transition in 1T-TiTe2, 2D Mater. 7, 045032 (2020); read as arXiv:2007.06515 | full_text | confirmed |
| C-007 | Claessen et al., Complete band-structure determination of the quasi-two-dimensional Fermi-liquid reference compound TiTe2, Phys. Rev. B 54, 2453 (1996) | abstract | confirmed |
| C-008 | Joyner, Kishi and Roberts, Low energy electron diffraction and electron spectroscopic studies of the oxidation and sulphidation of Pb(100) and Pb(110) surfaces, Proc. R. Soc. Lond. A 358, 223 (1978) | abstract | confirmed |
| C-009 | Dette et al., TiO2 anatase with a bandgap in the visible region, Nano Lett. 14, 6533 (2014) | abstract | confirmed |
| C-010 | Al-Kuhaili et al., Effects of preparation conditions on the optical properties of thin films of tellurium oxide, J. Phys. D: Appl. Phys. 35, 910 (2002) | abstract | confirmed |
| C-011 | Randle et al., Collective states and charge density waves in the group IV transition metal trichalcogenides, Appl. Phys. Lett. 118, 210502 (2021) | abstract | confirmed |
| C-012 | Chen et al., Quasi-one-dimensional van der Waals transition metal trichalcogenides, Research 6, 0066 (2023) | abstract | confirmed |
| C-013 | Stonemeyer et al., Stabilization of NbTe3, VTe3, and TiTe3 via nanotube encapsulation, J. Am. Chem. Soc. 143, 4563 (2021) | abstract | confirmed |
| C-014 | Ast et al., The energy resolution function of a tunnel junction, arXiv:1510.08449 (2015) | full_text | confirmed |
| C-015 | Allgeyer, X-ray photoelectron spectroscopy characterization of semiconductor thin films using simultaneous Mg/Zr excitation, J. Vac. Sci. Technol. A 15, 3050 (1997) | abstract | confirmed |
| C-016 | Sheraz et al., High elasticity and strength of ultra-thin metallic transition metal dichalcogenides, arXiv:2103.03524 (2021) | full_text | confirmed |

For C-010, C-011 and C-012 the statement confirmed is what the abstract does and does not contain; the numbers or structures the paper cites them for could not be checked (E-06, E-10). C-004 is marked corrected because one statement first attached to it (that the beam-damage comparisons involved no solvent, B-05) is not in the source and was rewritten in verification; its other uses stand.

## Appendix C: Limits of this review

- **Sources not reachable.** Publisher sites, PubMed Central, institutional repositories and reference tables were blocked in this environment. Not opened at all: references [31], [32] (lattice parameters), [41] (XPS handbook), [22], and the background references. Opened as abstract only: [23], [24], [25], [26], [33], [34], [38], [44], [45], and C-015.
- **Statements from recollection, not from a source opened in this run.** The energies of the carbon K and copper L X-ray lines (B-12); the width of an unmonochromated Mg line (C-01); the usual position of adventitious carbon and of oxide and hydroxide O 1s lines (C-05, C-06, C-07); ordinary Ti 2p and Te 3d doublet splittings (C-08, C-10). Each is marked where it is used, and no Contradicted verdict or Major severity rests on any of them.
- **Figure readings.** Values marked "read" come from the images embedded in the PDF (about 220 dpi) by pixel measurement and Fourier analysis done for this review, with the uncertainties stated. The raw data were not available. The lattice analysis of Fig. 3 assumes square pixels and an undistorted reproduction. The readings behind the Major findings and B-12 (Figs. 3(a), 3(b), 5 and 9) were repeated with separate scripts in verification and agree within the stated uncertainties, with one exception: the number of spots of Fig. 3(a) lying on the net (187 of 200 at first, 137 of 200 within 4 px on the second reading).
- **What could not be evaluated.** The STM topography (no image in the paper); the composition of the crystals (spectra not quantified); whether Figs. 3(a)-(c) and 4(c)-(d) show the same area; claim E-10.
- **No supplementary material** is referred to in the paper, and none was found on the listing.
- **Not done.** No search was made for information about the authors or for other assessments of this paper.
- **Human check.** None. This is an AI-assisted draft for a qualified person to check.
