# Review of "Ultrastrong Au-Te bonding drives disorder in monolayer ZrTe5 on gold"

| | |
|---|---|
| Paper | arXiv:2609.12836v1 |
| Notices on the paper | none found on the arXiv listing; also published as doi:10.1038/s41598-026-71902-7 [C-023] |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that ZrTe5 monolayers exfoliated onto gold are mostly disordered in STM, and uses DFT to explain this by Te–Au chemisorption breaking Te–Te links. The computed result that adsorption on Au(111) strongly distorts the monolayer holds up, and most bond statistics reproduce exactly from the authors' deposited structures. The weaker parts are the framing and the comparison: the gold-free reference behind the numbers is itself distorted and is not what Fig. 3b plots; dimer bonds break as well as zigzag bonds; the adhesion is ordinary among tellurides; the experimental proportions and thick-flake images are not shown; and the loss of the quantum spin Hall phase is argued, not computed. No headline claim fails outright; several hold only in a narrower form.

**In plain language.** The authors peeled a one-layer-thick crystal onto gold and usually saw a messy surface, not a neat lattice. Computer simulations show gold can pull the layer out of shape, which is a believable cause. The paper does not count how often this happens, and does not test whether the same handling without gold gives neat layers. Some of the wording is stronger than the evidence.

## 2. What the paper establishes

- Disordered material is seen by STM on optically identified thin regions, and an ordered monolayer can also occur (B-03, B-05, B-06).
- On Au(111) the computed monolayer loses its periodicity far more than without gold (C-08), with 23 interface Te atoms bonded to gold (C-07), Zr coordination intact (C-05) and the Zr–Te spread doubled (C-04). These reproduce from the deposited structures.
- In the computed bilayer the distortion stays mainly in the contact layer (C-09), and the far layer is nearly undoped (D-04).
- The Te–Au interaction has covalent character and hole-dopes the layer modestly (D-01 to D-03).
- Computed adhesion is about 2.2 times the interlayer cohesion, in agreement with an earlier independent calculation (D-05, D-07).
- Gold itself does not disorder every layer: other monolayers on gold are ordered (A-01, E-04).
- Sound practice: inert handling and vacuum transfer, TMD controls with atomic resolution, and public raw STM files and structures.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The gold-free reference and Fig. 3b (C-02, C-03)

Fig. 3b top shows sharp distance peaks labelled the relaxed freestanding monolayer. Their positions match the periodic starting structure of the relaxation, as do the lines in the authors' own data file for that curve. The numbers quoted in the text and SI (2.975 ± 0.024 Å, range 0.102 Å, 32 short Te–Te contacts) come from a different, relaxed gold-free supercell, which is already broadened: Zr–Te spread continuously over 2.93–3.03 Å, 10 of 42 short contacts already longer than 3.0 Å, rms departure from periodicity 0.11 Å [C-002]. So the spectrum is not discrete before gold and continuous after; gold broadens it further (0.46 Å rms). The plot may be a relaxed unit cell, which the paper does not say, and then the gold-free distortion of the supercell needs explaining (strain from the commensurate cell or convergence are candidates, both untested). Resolution: one stated, stable reference for figure and numbers.

![Pair distances in the starting, freestanding and gold-supported structures](figures/bond_distances.png)

*What to look at: the top row has the sharp lines of Fig. 3b's upper panel; the middle row, source of the quoted statistics, is already broad. Reviewer's histograms computed from the structure files of doi:10.5281/zenodo.22709167 (Nemes-Incze; CC BY 4.0).*

#### I-2: Which bonds break (C-01)

The abstract says the zigzag Te–Te bonds rupture. From the deposited structures, 9 of the 14 contacts lost relative to the gold-free layer are zigzag and 5 are dimer; 5 new contacts form; and most Te atoms bonded to gold are dimer and apical, with 3 zigzag [C-002]. The narrower statement, that zigzag links are disrupted more often than dimers, stands. Resolution: a site-resolved table.

#### I-3: The experimental contrast is not documented (B-01, B-02)

No counts support "overwhelming majority", and no image of a thicker flake from these samples is shown. Earlier work supports order on flakes several nanometres thick [C-003], not on 2–4 layers. Resolution: a classification table and thick-flake images with heights.

#### I-4: Cause not isolated experimentally (E-02)

Gold is a computed and plausible cause. No ZrTe5 monolayer prepared the same way without gold is shown, so damage or reaction specific to this monolayer is not excluded; the multilayer and TMD controls address only part of it. Epitaxial monolayers show the layer is not intrinsically unstable [C-006], which helps the authors. Resolution: same-process monolayer on hBN or graphite, or core-level spectroscopy.

#### I-5: "Ultrastrong" (E-01)

An earlier table gives ZrTe5 on Au(111) 43 meV/Å², close to the paper's 44, and below MoTe2 (46), WTe2 (47), ZrTe3 (55), PtTe2 (63) and IrTe2 (68); MoS2 is 40 [C-001]. The bond is strong compared with ZrTe5's own interlayer cohesion, not exceptional among tellurides. This fits the paper's own conclusion that the weak intralayer network is what makes ZrTe5 differ.

#### I-6: Quantum spin Hall phase (E-03)

No band structure, invariant or spectrum of the adsorbed or distorted layer is given. A metal-contacted, disordered, doped layer is an unpromising platform; that either effect alone removes the phase is not shown.

## 4. Minor and cosmetic points

- A-02: experiments cited for S < Se < Te cover S and Se only.
- A-03: gold-type and annealing independence stated with no data.
- A-04, A-05: controls address oxidation and handling only in part.
- B-04: "roughly 10%" has no counts; FFT features are faint.
- B-07: 0.47 nm rests on a shoulder in a broad histogram (two Au(111) steps are 0.47 nm).
- B-08 (Contradicted): the 0.15–0.2 nm pull-down compares a 1.92 Å minimum vertical gap with a 3.72 Å atom–atom distance; the mean contact-Te height above gold is 2.65 Å, and the Te–Au bonds themselves (mean 2.89 Å) are only 0.08 nm shorter than 3.72 Å [C-002].
- B-09: dense steps as the cause of the ordered flake is untested.
- C-10: one local minimum is not a lower bound on disorder.
- D-08: bulk formation enthalpies do not compare Au–Te with Te–Te bonds.
- E-05: HfTe5 and ZrTe3 are suggested without calculation.
- E-06: Ref. 7's abstract shows no topological phase.
- Table S1 charges of the neutral cell sum to −0.046 e per cell.
- The data DOI (…19680005) is the older record without structure files; use …22709167.
- Fig. 1b has no lateral scale bar. Ref. 38's DOI does not resolve; the book is doi:10.1017/9781108555586.
- Refs 20–21 are a phase diagram and thermochemistry, cited for a statement about natural minerals; not confirmed [C-016, C-008].
- An earlier preprint by overlapping authors reporting the same observation is not cited [C-022]; it also said no monolayer gave clear atomic resolution, so the date of the ordered flake is worth stating.

## 6. References

Ref. 8 supports its use. Ref. 1 supports the prediction. Ref. 11 supports the telluride monolayers and the MoS2 value. Refs 3 and 15–19 support narrower statements than written. Ref. 10 was read as an abstract (exfoliation supported; its MoS2 ratio not checked). Ref. 7 was read as an abstract. Ref. 32 was not opened.

## 7. Methods

STM sampling is not quantified; heights are sound for the ordered flake and weak for the disordered layer. The handling and TMD controls are good but there is no non-gold ZrTe5 control. The DFT energies are consistent and independently corroborated; the reference structure is the main methodological gap; one registry was tested; no electronic bands support the topology statement. Data are public.

## 8. What would settle the open questions

1. A stable, stated gold-free reference and a site-resolved bond table (I-1, I-2).
2. Same-process ZrTe5 monolayer on a non-gold support, or XPS on the disordered layer (I-4).
3. Counts per class and thick-flake images (I-3).
4. Band structure with SOC and STS (I-6).
5. Adhesion compared with other tellurides at one level of theory (I-5).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: monolayers on gold mostly disordered | established in part |
| B-02: thicker flakes keep the chains | established in part |
| C-01: zigzag bonds rupture | established in part |
| C-02: discrete spectrum becomes continuous | established in part |
| D-01: covalent Te–Au bonding | established |
| E-01: ultrastrong Au–Te bonding | established in part |
| E-02: Au–Te bonding drives the disorder | established in part |
| E-03: chemisorption and disorder each preclude QSH | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Gold exfoliation gives monolayers | 1 | Supported | none | High |
| A-02 | Te binds gold most strongly | 1 | Partially Supported | Minor | Medium |
| A-03 | Gold film type and annealing | 1 | Unsupported | Minor | High |
| A-04 | Oxidation excluded | 2 | Partially Supported | Minor | Medium |
| A-05 | Protocol control | 2 | Partially Supported | Minor | Medium |
| B-01 | Monolayers mostly disordered | 2 | Partially Supported | Major | Medium |
| B-02 | Thicker flakes stay crystalline | 1 | Partially Supported | Major | Medium |
| B-03 | Disorder at low magnification | 1 | Supported | none | High |
| B-04 | Quasi-ordered fraction | 1 | Partially Supported | Minor | Medium |
| B-05 | A crystalline monolayer exists | 1 | Supported | none | High |
| B-06 | Crystalline flake is one layer | 1 | Supported | none | Medium |
| B-07 | Disordered layer height | 1 | Partially Supported | Minor | Medium |
| B-08 | Chemisorption pulls layer down | 2 | Contradicted | Minor | High |
| B-09 | Stepped gold explains survival | 2 | Unsupported | Minor | Medium |
| C-01 | Zigzag bonds are what rupture | 2 | Partially Supported | Major | High |
| C-02 | Discrete spectrum becomes continuous | 2 | Partially Supported | Major | High |
| C-03 | Fig. 3b reference | 2 | Partially Supported | Major | High |
| C-04 | Zr–Te statistics | 1 | Supported | none | High |
| C-05 | Zr coordination survives | 1 | Supported | none | High |
| C-06 | Short contacts stretched | 1 | Supported | none | High |
| C-07 | Interface Te chemisorbs | 1 | Supported | none | High |
| C-08 | Layer strongly disordered in cell | 2 | Supported | none | High |
| C-09 | Bilayer confines distortion | 2 | Supported | none | High |
| C-10 | Disorder is a lower bound | 2 | Unsupported | Minor | High |
| D-01 | Covalent Te–Au bond | 1 | Supported | none | Medium |
| D-02 | Hole doping | 1 | Supported | none | Medium |
| D-03 | Te donate, Zr unchanged | 1 | Supported | none | Medium |
| D-04 | Second layer undoped | 1 | Supported | none | Medium |
| D-05 | Adhesion exceeds cohesion | 1 | Supported | none | High |
| D-06 | MoS2 ratio | 1 | Supported | none | Medium |
| D-07 | Gold peels one layer | 1 | Supported | none | High |
| D-08 | Thermochemistry argument | 2 | Unsupported | Minor | Medium |
| E-01 | Au–Te bonding is ultrastrong | 2 | Partially Supported | Major | Medium |
| E-02 | Au–Te bonding drives the disorder | 2 | Partially Supported | Major | Medium |
| E-03 | QSH phase precluded | 2 | Partially Supported | Major | Medium |
| E-04 | Te–Au bond alone is not enough | 1 | Supported | none | High |
| E-05 | Other crystals may behave alike | 2 | Unsupported | Minor | Medium |
| E-06 | Weak supports are required | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Huang (doi:10.1038/s41467-020-16266-w) | full_text | confirmed |
| C-002 | Nemes-Incze (doi:10.5281/zenodo.22709167) | full_text | confirmed |
| C-003 | Tajkov (doi:10.1038/s41524-022-00854-z) | full_text | confirmed |
| C-004 | Weng (doi:10.1103/PhysRevX.4.011002) | full_text | confirmed |
| C-005 | Velický (doi:10.1021/acsnano.8b06101) | abstract | confirmed |
| C-006 | Xu (doi:10.1038/s41467-024-49197-x) | full_text | confirmed |
| C-007 | Zhuo (doi:10.1103/PhysRevB.106.085428) | abstract | confirmed |
| C-008 | Andon (doi:10.1039/J19710001788) | abstract | confirmed |
| C-009 | Johnson (doi:10.1016/0021-9614(85)90105-3) | metadata | unverified |
| C-010 | Ossowski (doi:10.1021/acsnano.5b01109) | abstract | confirmed |
| C-011 | Szelągowska-Kunstman (doi:10.1039/b923274p) | abstract | confirmed |
| C-012 | Miranda-Rojas (doi:10.3390/nano10061237) | abstract | confirmed |
| C-013 | Garzón (doi:10.1039/d5ra08118a) | abstract | confirmed |
| C-014 | Miranda-Rojas (doi:10.1039/c5ra21964g) | abstract | confirmed |
| C-015 | Asikainen (arXiv:2512.05616) | full_text | confirmed |
| C-016 | Okamoto (doi:10.1007/BF02868955) | metadata | unverified |
| C-017 | Bouaziz (doi:10.1088/2053-1583/abc7f9) | abstract | confirmed |
| C-021 | Mutch (doi:10.1126/sciadv.aav9771) | abstract | confirmed |
| C-022 | Tajkov (arXiv:2311.04721v1) | full_text | confirmed |
| C-023 | Kandrai (doi:10.1038/s41598-026-71902-7) | full_text | confirmed |
| C-024 | Martin (doi:10.1017/9781108555586) | metadata | unverified |
| C-026 | Huang, author correction (doi:10.1038/s41467-020-16733-4) | full_text | confirmed |
| C-027 | Tersoff (doi:10.1103/PhysRevB.31.805) | abstract | confirmed |

## Appendix C: Limits of this review

- Refs 10 and 7 were read as abstracts only; Refs 20 and 32 records only; background references were not read. Ref. 11's tables were read from its preprint.
- Raw STM files were not re-analysed; heights and FFTs were judged from the figures.
- No DFT was rerun; structural numbers come from the deposited coordinates. Bond angles and Bader charges were not recomputed.
- The published version was only searched for key passages.
