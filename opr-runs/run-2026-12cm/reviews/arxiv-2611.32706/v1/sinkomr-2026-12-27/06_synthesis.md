# Review of "Reversible Self-Assembly of a P-Ir(100)-P Trilayer on Ir(111)"

| | |
|---|---|
| Paper | arXiv:2611.32706v1 |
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

The paper reports that phosphorus on Ir(111) forms first a rectangular overlayer and then, with more P, a square incommensurate layer that it assigns to a P–Ir–P trilayer with an Ir(100)-like middle sheet, reversible by annealing, with a two-dimensional, semimetal-like, Ir 5d-dominated band structure. The diffraction patterns, the two P core-level environments, the stripe modulation, the thermal change in the P 2p spectrum and the photon-energy-independent hole bands are well shown. The headline statements go further than these: no measurement locates the Ir atoms or tests another structure, the return to the precursor is seen only in the P 2p line shape, and neither semimetallicity nor Ir 5d dominance is demonstrated. The most important single reason is that the trilayer is a plausible model, not yet a determined structure.

**In plain language.** The researchers grew a very thin phosphorus-containing layer on an iridium crystal and saw that its atoms arrange in squares although the crystal underneath is hexagonal. That much is visible in their data. Exactly where the iridium atoms sit, and some of the statements about how the layer conducts, are interpretations that need more tests.

## 2. What the paper establishes

- The precursor phase has a rectangular 2×√3 cell in three domains (A-01), and one dominant P 2p doublet (C-01).
- More P gives a square, incommensurate layer in three domains (B-01, B-02) with two P environments (C-02), a stripe modulation of about 1.7 nm (B-09) and sixfold moiré satellites (B-12).
- The model densities of the two phases differ by a factor 3.46 (C-04).
- The trilayer spectrum is stable to about 950 K in a 5 K/min ramp (C-06).
- Its upper bands show no k_z dispersion at three photon energies (D-02), and their polarization dependence is consistent with mainly even parity, cautiously stated (D-06).
- No earlier report of such an Ir–P layer was found, at low confidence (E-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The Ir sheet and layer order rest on one untested model (B-03, B-05)

LEED, XPS and STM are compatible with the proposed P–Ir–P structure but none locates the Ir atoms: there is no Ir 4f spectrum and no intensity-based structure analysis of the trilayer, and no competing structure is computed (pp. 3–6). The lattice parameter is given as "approximately 4 Å" without uncertainty, and the 3.85 Å of the model is an input. Fig. 1(a) radii give 4.1–4.2 Å if the panels share a geometry, while the moiré satellite ratio, under the proposed moiré model, gives 3.83 ± 0.04 Å. What survives: a square P-containing layer with a period near that of bulk Ir, for which the trilayer is a reasonable model. A related point that could help the authors: bulk Ir2P is reported as antifluorite, whose (001) planes would contain this motif; that source was not opened and is unverified [C-003]. Resolution: LEED I(V) or surface X-ray diffraction against alternatives, Ir 4f core levels with calculated shifts, and a calibrated lattice constant.

#### I-2: Reversibility is shown by the P 2p line shape only (C-07, C-08)

After one ramp to about 1030 K the P 2p line looks like the precursor's (Fig. S4), measured at another beamline. No LEED or STM of the annealed surface and no second deposition are reported (p. 6). The model trilayer has 0.87 Ir atoms per Ir(111) surface atom, so return requires Ir rearrangement that nothing images. What survives: annealing removes P and restores the precursor-like local P environment. Resolution: a deposit–anneal–deposit cycle with LEED at each step.

#### I-3: "Semimetal-like" is not demonstrated (D-03)

The paper's own top guide peaks near −0.15 eV (Fig. 3a), the apex in Fig. S5 is near −0.1 eV, the energy resolution is not given, and no EDC shows a crossing or an electron-like partner. The paper words this cautiously, and the E_F map in Fig. 3(b) does show a spot at Γ; a band top just below E_F, broadened, would give the same. What survives: hole-like states reach close to E_F. Resolution: fitted EDCs and MDCs, including of that map, with stated resolution.

#### I-4: The calculation's support for the bands and for Ir 5d dominance is incomplete (D-05; see also D-07)

Only Ir 5d projections are shown (Fig. 3c), so dominance over P states cannot be read. The paper states a rigid offset to ARPES but not its size (about 0.7 eV, read from Fig. 3), the guides drawn on the calculation are the experimental ones shifted, and the supercell bands are neither unfolded nor resolved by layer. What survives: Ir 5d states contribute, and the upper hole bands have calculated counterparts after the shift. Resolution: unfolded, species- and layer-resolved bands with the offset stated and explained.

#### I-5: General significance exceeds one example (E-02)

One adsorbate on one metal does not show a strategy, and no property is shown to be unobtainable by other growth. What survives: one likely example of an adsorbate-driven square layer on a hexagonal 5d metal. Resolution: word the statement to that, or show a second system.

## 4. Minor and cosmetic points

- A-02: the figure labels 0.5 ML and 1 ML do not match one P per precursor cell (0.25 ML) or the trilayer model (0.87 ML); ML is undefined.
- A-03: the PED comparison has no fit measure or competing model.
- A-04: the Introduction calls the precursor a "surface alloy"; the model is adatoms on Ir(111).
- B-06: the printed trilayer matrix (−0.42 1.58; 1.58 0.42) does not give a square cell; (1.58 0.42; 0.42 1.58) does, in the basis the precursor matrix uses.
- B-07: the listed supercell vectors give 0.05 % strain along one vector and −0.9 % along the other, not a uniform 0.5 %.
- B-08, B-10: the calculated 1.9 nm is set by the strained supercell; unstrained lattices give 1.75 nm, which agrees with STM without invoking drift.
- B-04: the P/Ir(100) pattern matches in period only.
- D-07: the offset the paper mentions should be quoted (about 0.7 eV), and the guides on the calculation labelled as shifted experimental ones; deeper matches are weak.
- B-11: the height profile mentioned in the text is not shown.
- C-03: a 0.5 eV shift does not show stronger P–Ir bonds.
- C-05: the intensity ratio test is loose; integrating Fig. 2(a) gives about 2.5 rather than 3.0 if both spectra share a normalization.
- C-09: the precursor's "stability" covers the last 40 K of one ramp.
- D-01 (cosmetic): "three" features, more marked in the figure.
- D-04: "cone-like dispersion reminiscent of graphene" is not shown.
- D-08, D-09: substrate origin of extra bands and a gap above the top band are not shown by any projection.
- E-03 (cosmetic): the source of [5] says "skewed-square".
- E-04: the cited sources could not be read. E-05: the abstract of [15] confirms the [Ir2P2] networks; squares and strong bonding need the full text.
- Reference [15] is printed with the older journal name (J. Chem. Soc. Dalton Trans.); the record is Dalton Transactions. The Acknowledgments section is empty.

## 6. References

All 19 records match by DOI. [5] supports its use in part (skewed-square) [C-002]. [6] and [7] could not be read; of [15] only the abstract was read [C-006]. The bulk Ir2P paper was not opened: a permission check refused the fetch, and by instruction it was not sought another way [C-003].

## 7. Methods

Sound: preparation conditions are reported in detail; core-level data are shown with fits and across the full temperature ramp; ARPES covers two polarizations and three photon energies, with the domain caveat stated. Gaps: structure determination relies on one model; no uncertainties or LEED calibration; no STM profile or drift assessment; no EDC analysis; supercell bands not unfolded; fit parameters, slab thickness, data and replication not reported.

## 8. What would settle the open questions

1. LEED I(V) or surface X-ray diffraction of the trilayer against competing models (I-1).
2. Ir 4f spectra with calculated core-level shifts (I-1).
3. A deposit–anneal–deposit cycle with LEED (I-2).
4. EDCs and MDCs with stated resolution, including of the E_F map (I-3).
5. Unfolded, layer- and species-resolved bands, with the energy offset (I-4).

No finding is Critical. Items 1 to 3 are the smallest set for the structural and reversibility claims.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: incommensurate P–Ir–P trilayer with Ir(100)-like lattice | established in part |
| B-05: Ir sheet with the bulk Ir lattice parameter | established in part |
| C-08: reversible switching by deposition and annealing | established in part |
| D-02: two-dimensional electronic structure | established |
| D-03: semimetal-like | established in part |
| D-05: dominated by Ir 5d states | established in part |
| E-02: a strategy giving otherwise inaccessible properties | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | precursor LEED cell | 1 | Supported | none | High |
| A-02 | precursor model | 2 | Partially Supported | Minor | Medium |
| A-03 | PED supports model | 2 | Unsupported | Minor | Medium |
| A-04 | precursor is a surface alloy | 2 | Contradicted | Minor | High |
| B-01 | square LEED pattern | 1 | Supported | none | High |
| B-02 | incommensurate | 1 | Supported | none | High |
| B-03 | P–Ir–P trilayer | 2 | Partially Supported | Major | Medium |
| B-04 | Ir(100) as support | 2 | Partially Supported | Minor | High |
| B-05 | bulk Ir lattice parameter | 2 | Partially Supported | Major | Medium |
| B-06 | trilayer matrix | 1 | Contradicted | Minor | High |
| B-07 | 0.5 % isotropic strain | 1 | Contradicted | Minor | High |
| B-08 | 1.9 nm calculated period | 2 | Partially Supported | Minor | High |
| B-09 | 1.7 nm STM period | 1 | Supported | none | Medium |
| B-10 | difference due to drift | 1 | Unsupported | Minor | High |
| B-11 | corrugation amplitude | 1 | Partially Supported | Minor | Medium |
| B-12 | moiré satellites | 1 | Supported | none | Medium |
| C-01 | precursor doublet | 1 | Supported | none | High |
| C-02 | two trilayer doublets | 1 | Supported | none | High |
| C-03 | stronger P–Ir bonds | 2 | Unsupported | Minor | Medium |
| C-04 | density ratio 3.5 | 1 | Supported | none | High |
| C-05 | intensity ratio supports model | 2 | Partially Supported | Minor | Medium |
| C-06 | stable to 950 K | 1 | Supported | none | High |
| C-07 | precursor recovered | 2 | Partially Supported | Major | Medium |
| C-08 | reversibility | 2 | Partially Supported | Major | Medium |
| C-09 | thermal stability of both | 1 | Partially Supported | Minor | High |
| D-01 | three hole-like features | 1 | Partially Supported | Cosmetic | Medium |
| D-02 | two-dimensional | 2 | Supported | none | Medium |
| D-03 | semimetal-like | 2 | Partially Supported | Major | Medium |
| D-04 | cone-like | 2 | Unsupported | Minor | Medium |
| D-05 | Ir 5d dominated | 2 | Partially Supported | Major | Medium |
| D-06 | parity from polarization | 1 | Supported | none | Medium |
| D-07 | calculation preserves separations | 2 | Partially Supported | Minor | Medium |
| D-08 | origin of extra bands | 1 | Unsupported | Minor | Medium |
| D-09 | gap above top band | 2 | Unsupported | Minor | Medium |
| E-01 | first realization | 1 | Supported | none | Low |
| E-02 | general strategy | 3 | Partially Supported | Major | Medium |
| E-03 | [5] on Cu(513) | 1 | Partially Supported | Cosmetic | Medium |
| E-04 | [6,7] on Ni(111) | 1 | Cannot Evaluate | Minor | Low |
| E-05 | [15] on REIr2P2 | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Damascelli et al., Rev. Mod. Phys. 75, 473 (2003) | full_text | confirmed |
| C-002 | Bassotti et al., P nanoarrays (ref. [5]) | abstract | confirmed |
| C-003 | Wang et al., Sci. Rep. 6, 21787 (2016), Ir2P | none | unverified |
| C-004 | McCarroll et al. 1969 (ref. [6]) | metadata | unverified |
| C-005 | Grossmann et al. 1995 (ref. [7]) | metadata | unverified |
| C-006 | Pfannenschmidt et al. 2012 (ref. [15]) | abstract | confirmed |
| C-007 | Hermann 2012, moiré geometry | abstract | confirmed |
| C-008 | Major et al. 2020, XPS fitting | abstract | unverified |
| C-009 | Popescu and Zunger 2012, band unfolding | abstract | confirmed |

## Appendix C: Limits of this review

- References [6], [7] were not read (no open copy found; publisher pages not tried); of [15] only the abstract was read. Most background references were checked for their record only.
- The Ir2P paper was not opened (permission check refused the fetch). Of C-007 to C-009 only the abstracts were read; C-008's does not state the requirement attached to it, so it stays unverified. They support checklist items and standard-practice notes only, and no verdict rests on them.
- [5] was read as a preprint.
- Values measured from figures (LEED radii, satellite ratio, energy offset, spectral areas) come from the PDF's raster images; raw data are not available.
- No structure files, raw spectra or calculation inputs were available; the supercell analysis uses the printed vectors.
- The run was interrupted and resumed once; see the prompt record.
