# Review of "Accessing Electrode Edges: Upright Mounting for Site-Specific Cryogenic Atom Probe Tomography of Lithium-Ion Batteries"

| | |
|---|---|
| Paper | arXiv:2611.21357v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper presents a folded-Cu-tape mount that holds a battery electrode upright so that cryo-PFIB lift-outs can be taken from its edge, and shows it on an electrolyte-wetted graphite electrode and on a cycled electrode with edge plating. The preparation route is demonstrated: both edge specimens were made and both gave atom probe data. The finer chemical and structural reading of those data holds only in weaker form. Electrolyte-derived species are probably present and the cycled specimen is Li-rich, but the identification of graphite and copper foil, an electrolyte deposit carrying salt at the top, the absence of segregation on freezing and the absence of electrolyte species in the dendrite data are not borne out by what is shown. The most important reason is that peak assignments and phase identifications are not tested against blanks, overlaps, composition or imaging.

**In plain language.** The authors show a simple way to stand a battery electrode on its edge so that a tiny needle-shaped sample can be cut from that edge. That part works. What the atom-by-atom analysis of those needles says about which materials are where is less certain than the text states. The samples were also frozen outside the protective gas, so some of what is measured may be ice.

## 2. What the paper establishes

- Upright mounting with Cu tape on a standard cryo-puck, holding through transfer to the atom probe (A-01, A-04, A-05, A-06).
- Edge lift-out, localised Cr deposition and needle preparation, with FIB parameters given in useful detail (A-09, C-03, D-01).
- Deposits concentrated at the perimeter of the cycled electrode (C-01) and a Li-dominated dataset from a needle cut there, consistent with dendrite material (C-06, C-07, C-08). This does not show that the Li is metallic.
- A continuous detector map for the wetted specimen (B-10) and a modest, hedged statement of wider use (D-02); the cryogenic GIS and rotation constraints that motivate the geometry (A-08).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives at least in a narrower form.

### 3.2 Major

#### I-1: The frozen specimens were exposed to room air, and the effect is not measured (A-03)

The paper says the electrode was taken out of the glovebox and frozen without inert gas (p. 5-6), for about 15-30 s, and expects little effect. (Its sentence that the atmosphere was controlled from retrieval onwards therefore needs correcting, A-02.) Ref. 4, the same method, notes added frost [C-003]. Water-type ions are about 40 % of the ionic species (Fig. S7b). Elemental counts give C:O of about 0.48 against 1.13 expected from the solvent mixture, and Li:P of about 50 against 1 for LiPF6 (methods Topic 2; bar-chart readings). These numbers do not prove frost, since APT can bias such ratios, but they need an explanation. Freezing under Ar, or a matched blank, would settle it.

#### I-2: Phases are not sequential in the way claimed (A-07)

The needle axis runs out of the electrode's top edge. An edge deposit is crossed before what lies under it, so for that pair the claim holds. The Cu foil and graphite coating are stacked through the electrode thickness, so they sit side by side along the needle, as the paper's own Fig. 7d draws them.

#### I-3: Electrolyte assignments are partly ambiguous (B-01)

Li and HF signals support retained electrolyte. But 29 and 41-43 Da, assigned to electrolyte organics, also occur in the dry pristine reference (Fig. S6b); P+ at 31 Da is not separated from CH3O+; the reference was prepared warm and in air. The paper's exclusion of CxHy peaks, and its listing of higher-mass organics (45-47, 85-88 Da), support the narrower statement. A ranged spectrum with overlap analysis and a cryo blank would resolve the rest.

#### I-4: The dendrite spectrum has unexplained peaks at "electrolyte" masses (C-04)

Fig. 9a shows peaks at 29, 31, 33 and 45 Da. Table S1 assigns these masses to CxHyOz and P in the other dataset. The text says no such species were detected and gives no assignments for them. They may be something else, such as Li-oxide clusters or water clusters, but that needs showing.

![Mass spectrum of the dendrite specimen with unlabelled peaks near 29, 31, 33 and 45 Da](figures/fig9a_crop.png)

*What to look at: the peaks between 28 and 46 Da. From Fig. 9a of Jannat et al., arXiv:2611.21357v1; cropped and enlarged, not otherwise changed.*

#### I-5: The electrolyte deposit at the top, and freezing without segregation (B-04, B-05, B-06)

The text argues for a discrete electrolyte deposit from the greater concentration of electrolyte species towards the top, with Li co-localised with CxHyOz, HF and P there. In Fig. 7b, HF and P are nearly absent from the top 10-15 nm. A Cr-free cap with Li and organic ions does exist and is consistent with a deposit, but the salt's F and P are not shown in it. Li itself is richest in a band along the Cr boundary (Fig. 7a; B-03, minor). Overlap of Li with organics also cannot show that nothing segregated on slow freezing; frozen raw electrolyte has been reported to segregate Li salt [C-001].

#### I-6: Graphite and copper foil are not identified (B-07, B-08)

The C map reaches about 0.2 and Cu about 0.4 on "relative concentration" scales that are not defined; C atomic ions are about 3 % of ionic species. Graphite particles and a 12 um foil are far larger than the roughly 23 x 48 nm volume, so their interiors should read nearly pure, unless the needle happens to lie on an interface. Cu could be redeposited while milling (the Cu side faces the beam) or come from the tape. The narrower statement that C- and Cu-bearing material shares a volume with electrolyte-derived ions stands. The size argument assumes the colour scale is a concentration fraction; if it is normalised some other way, it weakens.

## 4. Minor and cosmetic points

- A-02: "controlled-atmosphere from retrieval" should read from freezing onwards; the paper states the exception itself.
- A-10: Cr coating's benefit is taken from the literature, not measured here.
- A-11: the "<2 minutes" air-exposure statement could not be checked; the abstract of ref. 6 reports important changes on air exposure [C-005].
- B-02: the graphite reference was prepared warm in air and is not a matched blank.
- B-03: the highest Li is along the Cr boundary, not at the top of the wetted specimen.
- B-09, C-05: the Cr-rich region is called the fill-in weld, but the weld is micrometres below the apex, far more than the tens of nanometres analysed (Fig. 4i, 5j-k). Protective, coating or redeposited Cr are nearer candidates.
- C-02: ref. 57 concerns anode overhang, not a side-by-side cell.
- The 14 Da "Si" label in Fig. 9a fails a weak isotope check (no 14.5 Da peak) and Si would be micrometres away; N+ or CH2+ are alternatives (methods Topic 3).
- Fig. 1b says "Freezing in LN2" while the text describes a cold block; one sentence on formation (p. 18) is incomplete.
- References 26 and 60 carry years that differ from the registry records.
- A relevant frozen-electrolyte APT study is not cited [C-001].

## 6. References

Refs. 39 and 4 were read as arXiv preprints and support the methods taken from them; ref. 4 also reports the frost that this paper does not mention. Refs. 6, 33, 53, 48, 57, 20 and 40 were read as abstracts only. The full texts of 6, 33 and 53 could not be reached, so the air-exposure statement and the organic-ion assignments were not checked against them.

## 7. Methods

Sound: detailed FIB parameters, a complete vacuum-cryo chain after freezing, honest statements that freezing was not inert, that shank-angle reconstruction is for visualisation and that the dendrite needle had shouldering. Gaps: freezing in air; no reconstruction parameters; undefined concentration scale; incomplete ranging; no matched blanks; one specimen per case; no raw data.

## 8. What would settle the open questions

No finding is Critical. The smallest set that would resolve most Major findings:

1. Deposit raw files and range files, with labelled spectra and overlap checks for all datasets (I-3, I-4, I-6).
2. SEM of each needle before and after APT, with the Cr, Cu and C sources identified, or TEM/EDS of a sister needle (I-6, B-09).
3. A specimen frozen under Ar and a bulk-electrolyte cryo blank (I-1, I-3, I-5).
4. 1D composition profiles with counting uncertainties (I-5).
5. State which interfaces the geometry makes axial (I-2).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Upright mounting enables targeted cryo-PFIB preparation | established |
| A-05: No special hardware needed | established |
| A-07: Phases lie along the evaporation axis | established in part |
| B-01: Electrolyte species identified | established in part |
| B-07: Deposit plus graphite and Cu in one volume | established in part |
| C-07: Targeted Li-rich region prepared and analysed | established |
| C-08: Data consistent with targeted Li dendrites | established |
| D-01: Feasibility for edge features | established |
| D-02: Potential for other materials | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Upright mounting enables targeted cryo-PFIB preparation | 1 | Supported | none | High |
| A-02 | Controlled atmosphere from retrieval to analysis | 1 | Partially Supported | Minor | High |
| A-03 | Short air exposure is harmless | 2 | Unsupported | Major | Medium |
| A-04 | Mount stays upright through transfers | 1 | Supported | none | Medium |
| A-05 | No special hardware needed | 1 | Supported | none | High |
| A-06 | Cu tape stays ductile when cold | 1 | Supported | none | Medium |
| A-07 | Phases lie along the evaporation axis | 1 | Partially Supported | Major | High |
| A-08 | Advantage under cryogenic constraints | 1 | Supported | none | Medium |
| A-09 | Localised Cr deposition from the manipulator | 1 | Supported | none | Medium |
| A-10 | Cr coating improves conduction and limits Li migration | 2 | Partially Supported | Minor | Medium |
| A-11 | Literature: under 2 minutes of air changes little | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Electrolyte species identified | 2 | Partially Supported | Major | Medium |
| B-02 | Pristine graphite as reference | 1 | Partially Supported | Minor | High |
| B-03 | Li-rich region at the top | 1 | Partially Supported | Minor | Medium |
| B-04 | Discrete electrolyte deposit at the edge | 2 | Partially Supported | Major | Medium |
| B-05 | Li co-localises with organic, F and P species | 2 | Partially Supported | Major | Medium |
| B-06 | Freezing caused no substantial segregation | 2 | Unsupported | Major | Medium |
| B-07 | Deposit plus graphite and Cu in one volume | 2 | Partially Supported | Major | Medium |
| B-08 | C region is graphite and Cu region is the foil | 2 | Unsupported | Major | Medium |
| B-09 | Cr region is the fill-in weld | 1 | Unsupported | Minor | Medium |
| B-10 | Detector map is continuous | 1 | Supported | none | High |
| C-01 | Deposits concentrated at the perimeter | 1 | Supported | none | High |
| C-02 | Edge plating due to current distribution | 1 | Partially Supported | Minor | Medium |
| C-03 | Direct access to the dendrite-bearing edge | 1 | Supported | none | High |
| C-04 | No electrolyte species in the dendrite data | 2 | Unsupported | Major | Medium |
| C-05 | Li region above the Cr fill-in | 2 | Partially Supported | Minor | Medium |
| C-06 | Spectrum dominated by Li | 1 | Supported | none | High |
| C-07 | Targeted Li-rich region prepared and analysed | 2 | Supported | none | Medium |
| C-08 | Data consistent with targeted Li dendrites | 2 | Supported | none | Medium |
| D-01 | Feasibility for edge features | 1 | Supported | none | High |
| D-02 | Potential for other materials | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kim et al., arXiv:2207.08154 (2022) | full_text | confirmed |
| C-002 | Douglas et al. 2023 [39] | full_text | confirmed |
| C-003 | Mulcahy et al. 2025 [4] | full_text | confirmed |
| C-004 | Woods et al. 2023 [40] | abstract | confirmed |
| C-005 | Malmgren et al. 2013 [6] | abstract | confirmed |
| C-006 | Sahraeian et al. 2022 [33] | abstract | unverified |
| C-007 | Johansen et al. 2024 [48] | abstract | confirmed |
| C-008 | Takahashi and Kawakami 2021 [20] | abstract | confirmed |
| C-009 | Oehler et al. 2025 [57] | abstract | confirmed |
| C-010 | Pantenburg et al. 2023 [53] | abstract | unverified |

## Appendix C: Limits of this review

- No raw APT data; all peak heights, map values and bar values were read from figure images.
- Full texts of refs. 6, 33 and 53 were not reached; refs. 4 and 39 were read as preprints.
- Ref. 25 and most background references were checked for their record only.
- Densities, molar masses, isotope abundances, the atomic density and detector efficiency used for the depth estimate, and the ductility of copper are from reviewer knowledge.
- Colour-map values were decoded from the figure images and are approximate.
- No person has checked this review.
