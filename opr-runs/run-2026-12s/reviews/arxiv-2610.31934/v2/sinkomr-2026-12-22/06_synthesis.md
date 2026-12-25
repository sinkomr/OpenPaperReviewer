# Review of "Structural characterization of the rutile-GeO2/TiO2 (001) heterointerface"

| | |
|---|---|
| Paper | arXiv:2610.31934, v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares cross-sectional electron microscopy of GeO2 grown on rutile TiO2(001) at 840 °C and 925 °C. The 925 °C lamella is an epitaxial rutile film with misfit dislocations on a boundary faceted on {101} planes, and these observations hold up. The main weakness is the step from one lamella per temperature to statements about growth temperature: the paper's own cited growth study shows rutile GeO2 diffraction from the same 840 °C sample that appears amorphous here. Dislocation types, interfacial intermixing and the thermal origin of the facets are each asserted more firmly than the data shown allow.

**In plain language.** The researchers looked at very thin slices of two samples under an electron microscope. One slice showed a disordered coating and the other a well-ordered crystal, both on a jagged surface. The jagged surface follows the crystal's natural planes. Two slices are not enough to say that temperature decided which coating formed.

## 2. What the paper establishes

- The boundary in the 840 °C lamella is faceted and the material next to it is disordered (B-01, B-02).
- The 925 °C lamella holds epitaxial r-GeO2 on TiO2(001) with lattice contact and no visible amorphous layer (C-02, C-06, F-02).
- Ti and Ge sit on opposite sides at the resolution of the maps (C-04).
- Misfit dislocations relieve most of the mismatch (D-01). The review's own measurement on the figures gives roughly 70–90 % relaxation, consistent with about 90 % from the X-ray maps in the cited growth study [C-003].
- The facets are {101} planes meeting at about 114°, which matches the rutile geometry, and they recur along the boundary (E-01, E-02).
- Growth conditions and lattice misfit are stated correctly (A-04, A-05).

The atomic-resolution HAADF images are clear enough for a reader to check lattice geometry directly.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: One lamella per temperature does not fix the phase or a temperature trend (B-05, C-01, F-01)

The paper assigns an amorphous overlayer to 840 °C and a fully crystalline film to 925 °C, and concludes that temperature correlates strongly with phase, morphology and relaxation. The growth study it cites, using the same sample names, shows a weak broad r-GeO2 (002) peak for T-23 (840 °C) and calls the film the onset of crystalline growth [C-003]. Its images of T-25 show square-patterned islands separated by smooth areas, and a study of a longer 925 °C run found such smooth areas amorphous or nanocrystalline [C-004]. Continuous 180 min growth at 925 °C has also been reported to give mostly amorphous and quartz material [C-005]. Both observations can be right locally; they are not properties of a temperature. These were read in preprint versions. Resolution: state where each lamella was cut, add lamellae and XRD of the same pieces, and report growth time and thickness.

#### I-2: The 840 °C overlayer's composition and interface abruptness were not measured (B-03)

Section III says EDXS was used on both samples, but only T-25 is shown. "GeOx" and chemical abruptness for T-23 therefore have no data. Resolution: show the T-23 maps and a line profile.

#### I-3: "Very limited intermixing" has no length scale (C-05)

The evidence is dot maps at a 250 nm bar, without profile, quantification or resolution. Section III words this conditionally ("within the spatial resolution"); the Abstract does not. Mixing over a few nanometres is neither shown nor excluded. Resolution: a calibrated line profile with a width.

#### I-4: Lomer and 60° dislocation types are not demonstrated (D-02)

No Burgers circuit, vector, count or proportion is shown, and the names come from cubic crystals without being defined for rutile. What stands is that dislocations with an in-plane edge component exist. Resolution: circuits on unfiltered images or phase analysis, a tally, and a second viewing direction.

#### I-5: Thermal origin of the facets is plausible but not isolated (E-03)

Faceting under a disordered overlayer argues against crystalline epitaxy being required. Bare TiO2(001) is known to facet on annealing at 850–900 °C in air [C-006]. But the 840 °C facets were not indexed and no substrate was heated without precursor, so reaction or etching is not excluded. Section III also attributes the facets to "preferential stabilization … during growth" of the heterosystem (E-04), which should be reconciled. Resolution: annealed controls with and without TEGe.

## 4. Minor and cosmetic points

- Scale bars in Figs. 4a–c and 5a disagree with the TiO2 lattice spacing by about 15–30 % (bars overstate length); see methods, Topic 4. Recalibrate.
- The angle drawn in Fig. 5b measures about 109° though labelled 114° (E-01).
- "Both samples" for EDXS (B-04).
- Non-uniform "compositional transitions" in the conclusion were not analysed (C-07).
- "Coherent" should be "semi-coherent" (D-04).
- Extra half-planes cannot be seen by eye at the arrows of Fig. 4b,c (D-03).
- The "closely aligned" spots are not resolvable in the Fig. 1f inset (C-02).
- Wavy versus faceted is not quantified and uses different magnifications (C-03).
- Mobilities and BFOM are predictions and should say so (A-01); 51 W/m·K is 1.9 times the best β-Ga2O3 direction (A-02).
- The sentence that the interface has had little attention should say what earlier studies of it found (A-03).
- Growth duration (90 min in the cited study) and film thickness should be stated. The film in Fig. 1d is about 0.6 µm thick, against about 0.11 µm from the cited X-ray-reflectivity growth rate [C-003]; the cited TEM study also shows films far thicker than that rate gives [C-004].
- Of the thermal conductivities quoted, the a- and c-axis values are calculations and 51 W/m·K was measured on polycrystalline pellets [C-012] (A-02).
- Panel (c) of Fig. 2 is headed "BF STEM" although it shows element maps.

## 5. Concerns raised at intake

None (standard review).

## 6. References

The cited growth study (ref. 37) supports the recipe but reports crystalline material in T-23 [C-003]. Ref. 36 supports the statement of competing phases [C-004]; ref. 39 shows that temperature alone does not set the phase [C-005]. Ref. 41 supports thermal faceting of TiO2(001) [C-006]. Ref. 40 could not be read (unverified) [C-009]. Refs. 21 and 23 report calculations [C-001, C-002]; ref. 22 reports calculated axis values and a measurement on polycrystals [C-012].

## 7. Methods

FIB preparation with low-energy finishing and two high-resolution microscopes give good images. Gaps: sampling of lamellae, no Burgers analysis shown, no chemical line profile, inconsistent scale bars, no bare-substrate control, filter settings and raw data not provided.

## 8. What would settle the open questions

No Critical findings were made. In order of weight:

1. XRD of the lamella source pieces, and lamellae from more than one morphology at each temperature.
2. EDXS or EELS line profiles for both samples.
3. TiO2(001) annealed under growth conditions with and without TEGe.
4. Burgers analysis with counts.
5. Recalibrated scale bars.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: faceted boundary at 840 °C | established |
| B-02: overlayer amorphous | established |
| B-03: GeOx with abrupt interface | established in part |
| B-05: 840 °C yields amorphous overlayer | established in part |
| C-01: fully crystalline film at 925 °C | established in part |
| C-05: very limited intermixing | established in part |
| D-01: dense misfit dislocations | established |
| D-02: Lomer and 60° types | established in part |
| E-01: {101} facets, 114° | established |
| E-03: thermal substrate faceting | established in part |
| F-01: correlation with temperature | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Electronic properties | 1 | Partially Supported | Minor | Medium |
| A-02 | Thermal conductivity | 1 | Partially Supported | Minor | Medium |
| A-03 | Interface little studied | 2 | Partially Supported | Minor | Medium |
| A-04 | Lattice misfit | 1 | Supported | none | High |
| A-05 | Growth conditions | 1 | Supported | none | High |
| B-01 | Faceted boundary at 840 °C | 2 | Supported | none | High |
| B-02 | Amorphous overlayer | 1 | Supported | none | Medium |
| B-03 | Amorphous GeOx and abrupt interface | 2 | Partially Supported | Major | Medium |
| B-04 | EDXS on both samples | 1 | Unsupported | Minor | High |
| B-05 | 840 °C gives an amorphous overlayer | 2 | Partially Supported | Major | High |
| C-01 | Fully crystalline film at 925 °C | 2 | Partially Supported | Major | Medium |
| C-02 | Epitaxial relationship | 1 | Supported | none | High |
| C-03 | Wavy against faceted | 2 | Partially Supported | Minor | Medium |
| C-04 | No extended interdiffusion | 1 | Supported | none | High |
| C-05 | Very limited intermixing | 2 | Partially Supported | Major | High |
| C-06 | No amorphous interlayer | 1 | Supported | none | High |
| C-07 | Non-uniform compositional transitions | 2 | Unsupported | Minor | Medium |
| D-01 | Dense misfit dislocations | 2 | Supported | none | Medium |
| D-02 | Lomer and 60° types | 2 | Partially Supported | Major | High |
| D-03 | Arrowed cores | 1 | Partially Supported | Minor | Medium |
| D-04 | Coherent over many nanometres | 2 | Partially Supported | Minor | Medium |
| E-01 | {101} facets at 114° | 2 | Supported | none | High |
| E-02 | Crystallographic origin | 1 | Supported | none | High |
| E-03 | Thermal substrate faceting | 2 | Partially Supported | Major | Medium |
| E-04 | Preferential stabilization during growth | 2 | Unsupported | Minor | Medium |
| F-01 | Correlation with growth temperature | 2 | Partially Supported | Major | High |
| F-02 | Potential for heteroepitaxy | 2 | Supported | none | High |
| F-03 | Further refinement | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bushick et al. 2020 (ref. 21) | abstract | confirmed |
| C-002 | Chae et al. 2019 (ref. 23) | abstract | confirmed |
| C-003 | Rahaman et al., growth study (ref. 37), preprint | full_text | corrected |
| C-004 | Rahaman et al., TEM study (ref. 36), preprint | full_text | corrected |
| C-005 | Rahaman et al., phase competition (ref. 39), preprint | full_text | confirmed |
| C-006 | Wang et al. (ref. 41), arXiv version | full_text | confirmed |
| C-007 | Guo et al., thermal conductivity of β-Ga2O3 | abstract | confirmed |
| C-008 | Chae et al. perspective (ref. 17), preprint | full_text | confirmed |
| C-009 | Firment 1982 (ref. 40) | metadata | unverified |
| C-011 | Hÿtch et al. 1998, geometric phase analysis | metadata | unverified |
| C-012 | Chae et al. 2020, thermal conductivity of r-GeO2 (ref. 22) | abstract | confirmed |

## Appendix C: Limits of this review

- Published versions of refs. 17, 36, 37, 39 and 41 were not read; preprints were.
- Ref. 40 and the geometric-phase reference were not read. Only the abstracts of refs. 21–23 were read. Most background references were not checked.
- Measurements on figures used the compressed images embedded in the PDF. Lattice ratios and phase residues are estimates, not an analysis of raw data; scan distortion was not corrected. The dislocation-residue (phase) analysis was not rerun in verification.
- TiO2 and GeO2 lattice constants are recalled standard values.
- Raw data were not available.
