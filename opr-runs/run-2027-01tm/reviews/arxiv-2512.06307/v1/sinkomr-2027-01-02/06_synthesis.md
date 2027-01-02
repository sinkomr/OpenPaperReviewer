# Review of "Scale-robust Low Resistance Transport in Atomic Layer Deposited Topological Semimetal Wafers on Amorphous Substrate"

| | |
|---|---|
| Paper | arXiv:2512.06307 v1 |
| Notices on the paper | none found (arXiv abstract page, 2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports plasma-enhanced ALD of amorphous Ta–P films at 170 °C on oxidised silicon, and an inferred resistivity that falls from about 1000 µΩ·cm at 18 nm to 227 µΩ·cm at 2.3 nm, read as surface conduction in an amorphous topological semimetal. The deposition of a smooth amorphous Ta–P-containing film that coats a deep trench is supported. The falling trend holds in a narrower form: resistivity is obtained by subtracting a much larger bare-silicon value, given only as "~150 Ω/□", but the paper's multi-stack and 250 °C data argue against a common offset as its cause, if all wafers share that baseline. The size of the values is not secured: the paper's other figures give about 405, and apparently 690, µΩ·cm for the same nominal 2.3 nm film. No measurement probes topology or locates the current at surfaces.

**In plain language.** The authors grew very thin films and report that they conduct better as they get thinner, which would be useful for chip wiring. The paper's data make that trend believable, but not the exact numbers, and they do not show why it happens or that the material is "topological".

## 2. What the paper establishes

- As-deposited films are amorphous by TEM, FFT and GIXRD (B-01), and show local lattice fringes after 600 °C (B-04).
- Average P/Ta falls from about 1 to 0.5 as substrate temperature rises from 170 to 300 °C, with faster, non-saturating growth (A-02). The temperature study is a useful process result.
- At 170 °C growth levels off with exposure to one reactant at about 0.8 Å/cycle (A-01, in part).
- A 19:1 trench is coated over its full depth (A-05, in part).
- Under the paper's substrate subtraction, the 170 °C films' inferred resistivity falls as layers are made thinner (C-04, in part), and 2.3 nm films read a few hundred µΩ·cm (C-03, in part).
- Stacks of thin layers conduct more than single films of similar TaP thickness (D-04, D-05, in part). The 250 °C films read a rising resistivity on thinning (C-06).
- After a first anneal at 300 °C the inferred resistivity stays level to 600 °C (C-07, B-06, in part).
- The amorphous Bi2Se3 citation is accurate (E-05).

## 3. Main problems

### 3.1 Critical

#### I-1: Surface conduction is not shown (D-02, D-03)

The two-channel fit (constant term plus linear term) does follow from Fig. 1E (my fit: 0.81(4) mS + 0.055(4) mS/nm), but "surface" is the model's assumption for the constant term: an interface nitride, a graded composition or a substrate residue would give the same line. The 2.3 nm values of Figs. 3F and 3C (0.57 and 0.33 mS) fall below that "constant" term (figure under I-4). The stacks show that conductance adds with each layer, which ties the excess to the layers, but a thin layer that conducts well throughout would do the same.

**To resolve:** temperature- and field-dependent transport, and changed caps and insulating substrates.

#### I-2: Neither topology nor the "first realization of a topological semimetal" is shown (D-01, A-07)

No band, surface-state or magnetotransport result is given for the films. Weyl semimetal behaviour is established for crystals [C-014, C-011]; for amorphous Bi2Se3 surface states were shown directly [C-008]. Wafer-scale uniformity, the other half of the priority statement, is not shown either (I-7).

**To resolve:** photoemission on the actual films, or calculations for the measured composition including oxygen.

### 3.2 Major

#### I-3: The values rest on subtracting a much larger, loosely specified substrate signal (C-01, C-04)

The film sheet conductance implied by Fig. 1E is 0.9–1.8 mS; the silicon's is 6.7 mS (p. 8). A 1 % error in the silicon value changes the 2.3 nm resistivity from 227 to 243 µΩ·cm; a 6 % error gives 375 (Topic 1). No spread of R_Si, per-wafer baseline, temperature control or independent transport method is given; thickness studies elsewhere isolate the film with thick oxide [C-001].

The paper's data answer part of this, provided one baseline applies to all wafers. The 3.5 nm, 250 °C film reads only 0.12 mS (Fig. 2C), which caps any common over-attribution; removing that much leaves Fig. 1E running from 257 to 1070 µΩ·cm. Each added stack layer adds 0.64–0.71 mS (Fig. 3F), a difference in which a common term cancels. The trend therefore stands in a narrower form; the absolute values do not yet. Similar trends are reported in other amorphous and noncrystalline semimetals [C-007, C-003].

**To resolve:** the same thickness series on thick thermal SiO2 or quartz, measured by four-point probe or van der Pauw, with replicates.

#### I-4: The headline value disagrees with the paper's other figures (C-03)

227 ± 41 µΩ·cm (Fig. 1E) against about 405 µΩ·cm for the 2.3 nm single layer in Fig. 3F, and about 690 µΩ·cm as deposited in Fig. 3C, whose thickness is not stated on the panel (the text implies 2.3 nm). "A few hundred µΩ·cm" stands; 227 as the film's resistivity does not.

![Sheet conductance t/ρ from three figures of the paper](figures/sheet_conductance.png)

*Orange and green points lie below the dashed "thickness-independent surface conductance". Redrawn by this review from values read off Figs. 1E, 3C, 3D and 3F of Lim et al., arXiv:2512.06307v1, converted to t/ρ.*

**To resolve:** identify each sample, report replicates, and give one value with its spread.

#### I-5: The stacks do not show a surface channel at each interface (D-05)

The enhanced conductance of the stacks is real evidence against a substrate offset (I-3). It does not place the current at the TaP/SiNx interfaces: layers that conduct well throughout would add in the same way. The small further fall (405, 380, 360) has no error bars.

**To resolve:** fixed total TaP with varied layer number and thickness, with repeats.

#### I-6: Composition is not uniform 1:1 and oxygen is not reported (A-03, A-04)

Fig. 1D: P/Ta runs from about 1.2 to 0.6 through the layer marked TaP, with 12 at.% or more oxygen and some nitrogen and silicon. The profile may be distorted by Ar+ sputtering, which the paper does not assess. "Near 1:1 throughout" is contradicted by the figure.

#### I-7: Conformality and wafer-scale uniformity are not quantified (A-05, A-06)

One trench EDS map, no step-coverage number, no data at more than one wafer position.

#### I-8: Thermal "stability" includes a threefold change on the first anneal (B-06)

Resistivity goes from about 690 to 240 µΩ·cm at 300 °C, then holds. The text reports the drop, but the abstract's "thermal stability up to 600 °C" needs that qualification.

#### I-9: The dead-layer correction is asserted (C-02)

Removing 1.5 nm lowers the headline value from about 375 to 227 µΩ·cm. No measurement of that layer is shown. In the abstract of the cited work, 1.5 nm is the air oxide of epitaxial Nb [C-006]; its full text was not read. The trend itself survives without the correction.

#### I-10: The value is not among the lowest, and interconnect merit is not shown (E-01, E-02)

Ru and Ir films near 3 nm read about 22–24 µΩ·cm [C-001], and 1.5 nm NbP on Nb 34 µΩ·cm [C-003]. In sheet resistance, 227 µΩ·cm at 2.3 nm is about 990 Ω/□, about ten times the 100 Ω/□ of the NbP/Nb stack the paper compares with.

## 4. Minor and cosmetic points

- A-01: precursors, plasma gas, pulse and purge times are missing; only one saturation series.
- B-02: the Fig. 1B inset looks like an FFT, not SAED.
- B-03: no (110) peak is visible near 38° in the 600 °C trace.
- B-05: no compositional line profile supports "no interdiffusion".
- C-05: 1000/227 is 4.4, not "nearly an order of magnitude".
- C-06: no error bars; same substrate assumption.
- C-07: sample thickness not stated on Fig. 3C; no annealed bare-silicon control.
- D-04: the slight fall across stacks has no error bars.
- E-03: ALD of a phosphide semimetal (MoP) is already in the paper's ref 18 [C-002].
- E-04: refs 16 and 17, as preprints, do not report surface-dominated thickness scaling [C-005, C-004].
- E-06: ref 6 is a photoemission study, not of nanobelts [C-010].
- Fig. 1F caption names Bi2Se3, which is not plotted; Fig. 3D's axis unit "S·□" should read S (per square); "Si3Nx" on p. 4; ref 9 gives "12" for article 160.

## 6. References

Refs 13 and 19 support their use [C-007, C-008]. Ref 11 supplies the model in a related, seeded system [C-003]. Ref 7 supports in part (abstract only) [C-009]. Ref 18 supports the comparison and bears on the priority wording [C-002]. Refs 16 and 17 do not support the sentence citing them (preprint versions) [C-005, C-004]. Ref 12 could not be assessed beyond its abstract [C-006]. Earlier CVD of crystalline TaP films is known from its record only [C-012, unverified].

## 7. Methods

The temperature study of growth and composition, and the combination of TEM, HAADF and GIXRD for structure, are sound. The main gaps are the conducting substrate (Topic 1, limited but not removed by the internal checks), thickness and dead layer (Topic 2), an untestable two-channel analysis (Topic 3), an incomplete ALD recipe (Topic 4), and no sample counts or data statement (Topic 6). Saturation expectations for ALD are this review's judgement; the review cited for them was not read [C-013, unverified].

## 8. What would settle the open questions

Smallest set for the Critical findings: item 3, with item 1 to settle the values and the mechanism.

1. Thickness series on insulating substrates with four-point or van der Pauw transport, with replicates.
2. The sample identity and thickness for Figs. 3C, 3D and 3F, and raw R_Total and R_Si for every wafer.
3. A direct probe of surface states, or removal of the topological wording.
4. Composition with oxygen and nitrogen by a sputter-free method.
5. Measured interface-layer thickness; XRR or TEM thickness per sample.
6. Step coverage and wafer maps; full ALD recipe.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: stoichiometry control | established in part |
| A-05: excellent conformality | established in part |
| A-07: first wafer-scale amorphous topological semimetal | not established |
| B-06: thermal stability to 600 °C | established in part |
| C-03: 227 µΩ·cm at ~2.3 nm | established in part |
| C-04: resistivity decreases on thinning | established in part |
| D-01: topological semimetal | not established |
| D-02: dominant surface conduction | not established |
| D-03: two-channel model confirms it | not established |
| D-05: interfaces add surface channels | established in part |
| E-02: promising BEOL candidate | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Self-limiting growth at 170 °C | 2 | Partially Supported | Minor | Medium |
| A-02 | Higher temperature gives Ta-rich, non-saturating growth | 1 | Supported |  | Medium |
| A-03 | Uniform 1:1 composition through the film | 2 | Contradicted | Major | High |
| A-04 | Stoichiometry control (abstract) | 2 | Partially Supported | Major | Medium |
| A-05 | Conformality | 2 | Partially Supported | Major | Medium |
| A-06 | Wafer-scale uniform deposition | 2 | Unsupported | Major | High |
| A-07 | First wafer-scale realization on SiO2 without seed | 3 | Unsupported | Critical | Medium |
| B-01 | As-deposited films are amorphous | 1 | Supported |  | High |
| B-02 | Inset described as selected-area electron diffraction | 1 | Partially Supported | Cosmetic | Medium |
| B-03 | XRD: (110) peak at 600 °C | 1 | Partially Supported | Minor | Medium |
| B-04 | Nanocrystallization at 600 °C | 1 | Supported |  | Medium |
| B-05 | No interfacial reaction | 2 | Partially Supported | Minor | Medium |
| B-06 | Thermal stability to 600 °C | 2 | Partially Supported | Major | Medium |
| C-01 | Substrate subtraction yields the intrinsic TaP resistance | 2 | Unsupported | Major | Medium |
| C-02 | 1.5 nm interfacial layer excluded from thickness | 2 | Unsupported | Major | Medium |
| C-03 | 227 µΩ·cm at ~2.3 nm | 2 | Partially Supported | Major | Medium |
| C-04 | Resistivity decreases with decreasing thickness | 3 | Partially Supported | Major | Medium |
| C-05 | Nearly an order of magnitude decrease | 1 | Contradicted | Minor | High |
| C-06 | Conventional scaling in Ta-rich films | 2 | Partially Supported | Minor | Medium |
| C-07 | Resistivity drop on annealing | 2 | Partially Supported | Minor | Medium |
| D-01 | The films are a topological semimetal | 3 | Unsupported | Critical | High |
| D-02 | Behaviour indicates dominant surface conduction | 3 | Unsupported | Critical | Medium |
| D-03 | Two-channel model confirms surface-dominated transport | 3 | Unsupported | Critical | Medium |
| D-04 | Multi-stacks have lower resistivity than single layers | 2 | Partially Supported | Minor | Medium |
| D-05 | Each interface adds a surface channel | 3 | Partially Supported | Major | Medium |
| E-01 | Among the lowest sub-5 nm resistivities | 2 | Contradicted | Major | High |
| E-02 | Promising BEOL interconnect candidate | 2 | Partially Supported | Major | Medium |
| E-03 | ALD extended to phosphorus compounds | 2 | Partially Supported | Minor | High |
| E-04 | NbAs and NbP show surface-dominated conduction | 1 | Unsupported | Minor | High |
| E-05 | Disorder-tolerant surfaces in amorphous materials | 1 | Supported |  | High |
| E-06 | Crystalline NbAs nanostructures | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Dutta et al., Thickness dependence of the resistivity of platinum-group metal thin films (2017) | full_text | confirmed |
| C-002 | Browning et al., Thin Film Deposition of MoP, a Topological Semimetal, Appl. Nano 4, 38 (2023) | abstract | confirmed |
| C-003 | Khan et al., Surface conduction and reduced electrical resistivity in ultrathin noncrystalline NbP semimetal, Science 387, 62 (2025) | full_text | confirmed |
| C-004 | Bedoya-Pinto et al., Realization of Epitaxial NbP and TaP Weyl Semimetal Thin Films, ACS Nano 14, 4405 (2020) | full_text | confirmed |
| C-005 | Yánez-Parreño et al., Thin film growth of the Weyl semimetal NbAs, Phys. Rev. Mater. 8, 034204 (2024) | full_text | confirmed |
| C-006 | Milosevic et al., The Resistivity Size Effect in Epitaxial Nb(001) and Nb(011) Layers, IEEE Trans. Electron Devices 66, 3473 (2019) | abstract | confirmed |
| C-007 | Rocchino et al., Unconventional magnetoresistance and resistivity scaling in amorphous CoSi thin films, Sci. Rep. 14, 20608 (2024) | full_text | confirmed |
| C-008 | Corbae et al., Observation of spin-momentum locked surface states in amorphous Bi2Se3, Nat. Mater. 22, 200 (2023) | full_text | confirmed |
| C-009 | Zhang et al., Ultrahigh conductivity in Weyl semimetal NbAs nanobelts, Nat. Mater. 18, 482 (2019) | abstract | confirmed |
| C-010 | Xu et al., Discovery of a Weyl fermion state with Fermi arcs in niobium arsenide, Nat. Phys. 11, 748 (2015) | full_text | confirmed |
| C-011 | Xu et al., Observation of Weyl nodes and Fermi arcs in tantalum phosphide, Nat. Commun. 7, 11006 (2016) | full_text | confirmed |
| C-012 | Blackman et al., Chemical vapour deposition of crystalline thin films of tantalum phosphide, Mater. Lett. 57, 2634 (2003) | metadata | unverified |
| C-013 | S. M. George, Atomic Layer Deposition: An Overview, Chem. Rev. 110, 111 (2010) | metadata | unverified |
| C-014 | Armitage, Mele and Vishwanath, Weyl and Dirac semimetals in three-dimensional solids, Rev. Mod. Phys. 90, 015001 (2018) | abstract | confirmed |

## Appendix C: Limits of this review

- Values were read from figure images of about 190 ppi; reading errors are given in 00_extraction.md and are small beside the differences relied on.
- No raw data, supplementary material or data statement exists.
- Refs 7 and 12 read as abstracts only; ref 18 as an abstract; ref 10 and the ALD review as records only. Several publisher and repository hosts were blocked by the network policy.
- Refs 11, 16, 17, 19 and the metal-film study were read as arXiv preprints; published versions were not opened.
- The priority search was brief; absence of earlier ALD TaP is not established.
- Whether the 170 °C, 250 °C and multi-stack wafers shared one baseline is not reported; the reading of the trend in I-3 assumes they did.
