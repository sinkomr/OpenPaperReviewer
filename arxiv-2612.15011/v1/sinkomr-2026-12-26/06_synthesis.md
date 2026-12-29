# Review of "Linking Nanoscale Interlayer Structure to Macroscopic Adhesion for Metal–Polymer Interface Design"

| | |
|---|---|
| Paper | arXiv:2612.15011v1 |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper inserts 0–25 nm of room-temperature ALD AlOxHy between 140 nm sputtered Al and polyimide and relates interface structure to tensile cracking, buckling and adhesion. The main mechanical contrast holds: one ALD cycle, 5 nm and 10 nm delay electrical failure and give smaller buckles than the bare-polyimide reference, 0 nm fails first, and continuous interlayers are visible from 5 nm. Much of the quantitative and mechanistic layer does not hold as written. The shear-strength gain depends on an unstated film thickness and is within the quoted spread; the 2.7-fold adhesion energy is a hand-set envelope fit with inconsistent parameters and a fracture path inside polyimide; the p = 0.02 buckle test cannot occur as described; the literature comparison in Fig. 11 does not show the ductile films as a group below the literature Al/PI; and the atom-probe "oxide islands" contain mostly Al and little O. The single most important reason is that headline numbers and mechanisms are stated with more precision and certainty than the data shown can carry.

**In plain language.** The authors put a very thin oxide layer between an aluminium film and a plastic sheet and then stretched it. Some thicknesses clearly make the film survive more stretching. How much stronger the bond becomes, and why, is much less certain than the paper says.

## 2. What the paper establishes

- Continuous amorphous interlayers of about the nominal thickness at 5, 10 and 25 nm (A-03 in part), which separate the sputtered Al from the polyimide (A-04; inferred from geometry, not bonding measurements).
- A clear buckling contrast: large triangular buckles at 0, 1 and 25 nm, small ones at 0.14 and 5 nm, 10 nm in between (B-01).
- The reference loses electrical integrity first and fastest (B-02); cracks are mostly through-thickness at 0, 1 and 25 nm (B-05).
- Two cylinders of one APT tip differ strongly in measured O (A-09); RBS/ERDA gives a hydrated-alumina composition (A-07).
- Measured shear-strength estimates are of the order of the polymer's shear strength (C-08).

Methods done well include replicated in-situ resistance against a constant-volume baseline, AFM depth profiling to separate cracks from necks, plotting all buckle points under the TID envelope, a per-run deposition table, and an inverted APT lift-out of a polymer interface.

## 3. Main problems

### 3.1 Critical

None. Every headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Shear-strength gain and "substantial" adhesion improvement (C-06, C-07, C-09)

Table 2 gives +36 % (5 nm) and +45 % (10 nm), but Eq. 3 with h = 140 nm and the tabulated λ and σmax gives 42.0, 51.2, 48.2, 55.1, 55.9 and 42.5 MPa against printed 42, 54, 47, 57, 61 and 43. For 5 and 10 nm the gain is +31/+33 % at nominal h, +33/+38 % with Table S1 Al thicknesses and +38/+47 % if h includes the interlayer; h is not stated and none of these reproduces the whole column. The quoted 42±14, 57±21 and 61±18 MPa overlap widely, and neither N nor the meaning of ± is given. For 0.14, 5 and 10 nm, λ includes partial-depth features, whereas the model is introduced for through-thickness cracks. 1 and 25 nm show +12 % and +2 % in τ (though their electrical response and Γ do improve), so "substantially improves adhesive characteristics" is clear only at some thicknesses and against a reference deposited under non-ideal conditions. Resolution: per-sample spacings, N, h, and saturation curves.

#### I-2: Adhesion energy ratio and its "lower bound" (C-01, C-02, C-03)

The SI text says α = 6.5e-4 and 9.0e-4 were used; Fig. S2 shows 7.0e-4 to 1.7e-3, and its boxed Γ differ from Table 2 (12.7 against 13.4 J/m² for the reference). The figure's α roughly reproduce the reported Γ; the text's would give a 10 nm to reference ratio near 1.6. Fracture at 10 nm runs inside polyimide over a plastically curved substrate (Fig. 6), so the number is not a pure interface property, and substrate uplift can raise δ and hence Γ: the sign of the bias is not established. Resolution: one consistent parameter set, a stated envelope rule, an independent adhesion test.

#### I-3: Buckle statistics as independent proof (D-02, D-03, D-07)

The methods reassign six conditions into two groups of three. There are only C(6,3)/2 = 10 such partitions, so p cannot be below 0.1; p = 0.02 is not obtainable from the test as described. The grouping also came partly from crack patterns in the same images, and buckle size does not follow the paper's own Γ at 25 nm. Resolution: report the exact condition-level p, release code, calibrate the descriptor.

#### I-4: Comparison with literature buckles (D-05, D-06)

![Crop of Fig. 11](figures/fig11_crop.png)

*What to look at: the dark "Al/PI" literature ellipse against the 10 nm (purple), 5 nm (orange) and 0.14 nm (red) ellipses. From Fig. 11 of Byloff et al., arXiv:2612.15011v1; cropped.*

0.14 nm sits at clearly larger b/h than literature Al/PI, and 10 nm overlaps it or lies above. Only 5 nm is lower, and only in δ/h. "Smaller than any conventional system" holds against the other systems plotted but not against Al/PI.

#### I-5: Oxide islands at 1 nm (A-08, A-10, A-11, E-02)

![Crop of Fig. 4E and 4F](figures/fig4EF_crop.png)

*What to look at: in F, the island interior has about 60 at.% Al and at most about 10 at.% O; in E, the green cylinder reads below 1 at.% O even deep in polyimide. From Fig. 4 of Byloff et al., arXiv:2612.15011v1; cropped.*

An O/Al of about 0.1–0.35 does not identify an oxide or hydroxide (the paper's RBS/ERDA ALD value is 2.65). Oxygen loss in APT is known, and O is evidently under-detected even in polyimide here; in iron oxides the loss was about 5 at.% at the best settings tested [C-007]. The authors' best support is EELS: the islands show no metallic Al plasmon and O is concentrated nearby (A-08). That argues against metallic Al, but without a polyimide reference it does not show AlOxHy. Shielding and stress concentration by islands are not measured. What stands: the 1 nm interface is chemically heterogeneous, with non-metallic Al-rich patches, and behaves in a brittle way.

#### I-6: Interface chemistry of the low-thickness regimes (A-05, E-01, E-08)

One ALD cycle clearly changes the mechanics. The structural difference from 0 nm is visible in one EDS profile each (narrower O peak, narrower oxidized band), within profiles broadened by tilt and beam spread, and the –OH/Al–O–C route is called a hypothesis in the Discussion but stated as a result in the Conclusion. Resolution: bonding-sensitive spectroscopy at 0, 0.14 and 1 nm.

#### I-7: Optimal window, its bounds and the design framework (E-03, E-05, E-06, E-07)

0.14 nm has the highest crack-onset strain and buckles as small as or smaller than 10 nm, so the data do not single out 5–10 nm. Nothing between 1 and 5 nm or between 10 and 25 nm was made, the ∼3 nm coalescence threshold is not measured, and the oxide's ductility is not probed; a cited study, while speaking of considerable plasticity of ALD Al2O3, saw layers of 5 nm and thicker fracture under compression [C-004, abstract]. Resolution: 2, 3, 15 and 20 nm samples, and post-strain sections of the interlayer.

## 4. Minor and cosmetic points

- Stated rate 0.11–0.16 nm/s against about 0.07–0.08 nm/s from Table S1 (A-02).
- 1 and 25 nm peak gauge factors swapped between Fig. 8B and Table 2 (B-03).
- The statement that Γ increases with thickness holds up to 10 nm; 25 nm is not higher (C-04).
- "40 buckles": Fig. S2 plots about 70–150 per condition (D-08).
- "Self-similar" groups: 0.14 nm is closer to 1 and 25 nm than to 5 and 10 nm (D-04).
- Buckle-area p = 3.1e-70 pseudo-replicates buckles (D-01).
- GPC source not stated (A-03); oxidized-band widths drawn by eye (A-06).
- "∼9 %" rests on an undefined "EFS" (B-04); failure locus not examined at 5 nm (B-06).
- Unverified literature comparisons: oxygen content against ref. 68 (A-12), Γ against ref. 35 (C-05), priority claim (A-13).
- Infiltration (A-14), "≥10 nm" wording (E-04) and transferability (E-09).
- Editorial: the SI cites a "Figure S4" that does not exist; the text cites ref. 46 for Al/PI buckle data while Fig. 11 cites refs. 39, 87, 88; Villani is dated 1973, record says 2003 [C-013]; refs. 12, 24, 45, 95 are incomplete; the listing abstract lacks the "≥" of the PDF.

## 6. References

Abstracts of the authors' two earlier papers support the 5–10 nm electrical optimum, embrittlement beyond it [C-001] and a doubled adhesion energy in the earlier study [C-011]; the latter does not say at which thickness or by what method, while the present paper finds Γ undefined at 5 nm. Ref. 61 confirms island growth on polyimide and reports no sub-surface growth [C-003], which bears on the infiltration hypothesis; its 20-cycle figure could not be checked. Refs. 35 and 68 could not be checked for the numbers attributed to them. Ref. 85 reports considerable plasticity of ALD Al2O3 and fracture of ≥5 nm oxide layers under compression [C-004].

## 7. Methods

TEM shows the layers well but cannot resolve few-nm chemistry at the thinnest interfaces. APT and EELS lack reference measurements. Fragmentation analysis mixes feature types and omits N. The TID analysis needs a consistent, stated fit. Resistance data are the most robust. Statistics treat buckles as replicates. No data or code statement is given.

## 8. What would settle the open questions

1. Release per-sample crack spacings, buckle tables, α fits and code, with one consistent set of h, α, E′ and Γ. This alone settles most of I-1 to I-3.
2. Report the exact condition-level permutation p and tabulated literature comparisons (I-3, I-4).
3. APT and EELS on reference polyimide and thick ALD under identical settings (I-5).
4. XPS or core-loss EELS at 0, 0.14 and 1 nm (I-6).
5. Replicate batches at 2, 3, 15, 20 nm; an independent adhesion test at 0, 0.14, 5 and 10 nm (I-2, I-7).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: continuous ALD replaces intermixing from 5 nm | established |
| A-10: discrete oxide islands with native intermixing at 1 nm | established in part |
| B-01: large buckles at 0, 1, 25 nm | established |
| C-02: 2.7-fold adhesion energy at 10 nm | established in part |
| C-06: ≥35 % higher shear strength | established in part |
| C-09: ALD layer substantially improves adhesion | established in part |
| D-06: smaller features than any conventional system | established in part |
| E-05: 5–10 nm window breaks the tradeoff | established in part |
| E-07: mechanistic framework with guidelines | established in part |
| E-08: four distinct regimes | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | interface determines adhesion | 1 | Supported | none | Medium |
| A-02 | deposition rate | 1 | Contradicted | Minor | High |
| A-03 | thickness matches GPC | 1 | Partially Supported | Minor | Medium |
| A-04 | continuous layer replaces intermixing | 2 | Supported | none | Medium |
| A-05 | one-cycle interface sharper | 2 | Partially Supported | Major | Medium |
| A-06 | oxidized region thickness | 2 | Partially Supported | Minor | Medium |
| A-07 | RBS/ERDA composition | 1 | Supported | none | Medium |
| A-08 | EELS identifies oxide islands | 2 | Partially Supported | Major | Medium |
| A-09 | APT two-region profiles | 2 | Supported | none | Medium |
| A-10 | islands coexist with native intermixing | 2 | Partially Supported | Major | Medium |
| A-11 | proxigram consistent with oxide island | 2 | Partially Supported | Major | Medium |
| A-12 | O content agrees with literature | 1 | Cannot Evaluate | Minor | Low |
| A-13 | first correlative identification | 2 | Cannot Evaluate | Minor | Low |
| A-14 | infiltration small but relevant | 2 | Unsupported | Minor | Medium |
| B-01 | buckling contrast | 1 | Supported | none | High |
| B-02 | reference fails first | 1 | Supported | none | High |
| B-03 | peak gauge factors | 1 | Contradicted | Minor | High |
| B-04 | conductivity to 9 percent | 1 | Partially Supported | Minor | Medium |
| B-05 | crack types by group | 1 | Supported | none | Medium |
| B-06 | cohesive failure locus | 2 | Partially Supported | Minor | Medium |
| C-01 | TID adhesion energies | 2 | Partially Supported | Major | Medium |
| C-02 | 2.7-fold adhesion energy | 2 | Partially Supported | Major | Medium |
| C-03 | Γ is a lower bound | 2 | Unsupported | Major | Medium |
| C-04 | Γ increases with thickness | 1 | Partially Supported | Minor | High |
| C-05 | reference matches literature | 1 | Cannot Evaluate | Minor | Low |
| C-06 | 35 percent higher shear strength | 2 | Partially Supported | Major | Medium |
| C-07 | shear strength for all systems | 2 | Partially Supported | Major | Medium |
| C-08 | shear strength near polyimide yield | 1 | Supported | none | Medium |
| C-09 | ALD layer improves adhesion | 2 | Partially Supported | Major | Medium |
| D-01 | delaminated area difference | 1 | Partially Supported | Minor | High |
| D-02 | permutation p of 0.02 | 2 | Contradicted | Major | High |
| D-03 | independent signature of failure mode | 2 | Unsupported | Major | Medium |
| D-04 | self-similar regimes | 2 | Partially Supported | Minor | High |
| D-05 | ductile systems lowest in literature comparison | 2 | Contradicted | Major | High |
| D-06 | smaller than any conventional system | 2 | Partially Supported | Major | High |
| D-07 | buckle geometry as fingerprint | 2 | Partially Supported | Major | Medium |
| D-08 | forty buckles | 1 | Contradicted | Minor | High |
| E-01 | one cycle enhances native complex | 2 | Unsupported | Major | High |
| E-02 | islands shield and concentrate stress | 2 | Unsupported | Major | Medium |
| E-03 | oxide ductile at 5 to 10 nm | 2 | Unsupported | Major | Medium |
| E-04 | embrittlement above 10 nm | 2 | Partially Supported | Minor | Medium |
| E-05 | optimal window breaks tradeoff | 2 | Partially Supported | Major | Medium |
| E-06 | coalescence sets lower bound | 2 | Unsupported | Major | Medium |
| E-07 | framework and design guidelines | 2 | Partially Supported | Major | Medium |
| E-08 | four regimes | 2 | Partially Supported | Major | Medium |
| E-09 | mechanisms transfer | 3 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Byloff et al., From Mechanics to Electronics: Influence of ALD Interlayers on the Multiaxial Electro-Mechanical Behavior of Metal-Oxide Bilayers, Adv. Funct. Mater. 36, e26343 (2025) | abstract | confirmed |
| C-002 | Szmyt and Utke, Analytical model for island growth mode in thin film deposition (SSRN preprint, 2025) | abstract | confirmed |
| C-003 | Astoreca et al., Investigating the Nucleation of AlOx and HfOx ALD on Polyimide: Influence of Plasma Activation, Coatings 11, 1352 (2021) | abstract | confirmed |
| C-004 | Edwards et al., On the thinnest Al2O3 interlayers in Al-based nanolaminates to enhance strength, and the role of constraint, Acta Mater. 240, 118345 (2022) | abstract | confirmed |
| C-005 | Jansen et al., Nanolaminated Al100-zNiz/AlOxHy thin films by hybrid PVD/ALD (SSRN preprint, 2025) | abstract | unverified |
| C-006 | Putz et al., Interfacial mutations in the Al-polyimide system, Surf. Interface Anal. 50, 579 (2018) | abstract | unverified |
| C-007 | Kim et al., Understanding atom probe's analytical performance for iron oxides using correlation histograms and ab initio calculations, arXiv (2024) | full_text | confirmed |
| C-008 | Cordill et al., Adhesion energies of Cr thin films on polyimide determined from buckling: Experiment and model, Acta Mater. 58, 5520 (2010) | metadata | unverified |
| C-009 | Agrawal and Raj, Measurement of the ultimate shear strength of a metal-ceramic interface, Acta Metall. 37, 1265 (1989) | metadata | unverified |
| C-010 | Cordill and Marx, Fragmentation testing for ductile thin films on polymer substrates, Philos. Mag. Lett. 93, 618 (2013) | abstract | confirmed |
| C-011 | Byloff et al., Atomic Layer-Deposited Interlayers for Robust Metal-Polymer Interfaces, ACS Appl. Mater. Interfaces 17, 41224 (2025) | abstract | confirmed |
| C-012 | Zhang et al., Tensile Properties and Viscoelastic Model of a Polyimide Film, J. Solid Mech. Mater. Eng. 6, 668 (2012) | abstract | unverified |
| C-013 | Villani, Topics in Optimal Transportation, Graduate Studies in Mathematics 58, American Mathematical Society (2003) | metadata | unverified |

## Appendix C: Limits of this review

- Publisher pages refused requests and several repository hosts were blocked by the session's network settings, so no journal article cited by the paper was read in full; checks used abstracts or metadata.
- Cordill 2010 (TID model) and Agrawal and Raj (shear-lag) were not read; the equations are taken as printed.
- The polyimide plasmon point (A-08) is the reviewer's recollection, not a verified source.
- Values read from figures carry the reading uncertainties given in the extraction and blocks. The reviewer's Γ re-evaluation assumes nominal h and a Voigt modulus.
- Raw data and code were not available.
- Most background references were not record-checked (no identifiers printed).
