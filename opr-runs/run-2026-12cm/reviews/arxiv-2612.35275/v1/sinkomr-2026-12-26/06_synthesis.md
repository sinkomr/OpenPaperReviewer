# Review of "Architecting water into silicon and silica"

| | |
|---|---|
| Paper | arXiv:2612.35275v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper prints Al-Si trees, dealloys and oxidizes or mesostructures them, and reports fast capillary filling, self-cooling and rapid swelling. The fabrication, the imbibition rates and the contrast with a single-scale nanoporous glass largely stand. The most important problem is that the densities of the oxidized and mesostructured specimens do not conserve silicon under the paper's own assumption of constant external dimensions. The mesostructured density doubles with no silica source. The "80 times" and "seven times beyond the limit" figures rest on it: with mass conserved at constant volume they become roughly 40-55 times and 2.6-3.9 times. The limit is still exceeded. Smaller points: bath-fed grooves add to the causes named for the sixfold wiring effect, and the role of wall mesopores in swelling lacks its direct control.

**In plain language.** The authors 3D-print branching structures, etch them into sponge-like silicon or glass, and watch water climb them. Water does move far faster than through ordinary nanoporous glass. But the figures for how quickly the inner surface gets wet appear to be about twice too large, unless the sample shrank a lot, which the paper says it did not. Weighing and measuring the samples would settle this.

## 2. What the paper establishes

- A printing, dealloying, oxidation and mesostructuring route giving liquid-connected pores from about 4 nm to centimetres (A-01 to A-06, A-09).
- Trunk imbibition rates of 0.5-2.1 mm2/s with an error budget, a half-depth thermal front criterion tested on simulated records, and a balance measurement on another tree that agrees (B-02, B-07).
- Rates 25 times or more above Vycor, and 3 cm in about 9 min against many hours (B-05, B-06).
- About sixfold change in filling time between trunk and root feeding, with a joint network fit (C-01, C-03, C-04).
- Area decoupled from delivery: 18-fold more area per gram at 50-70 % of the delivery rate (D-04).
- Evaporative self-cooling without a pump (E-01, E-03) and a 0.26 % swelling in 206 s of one mesostructured rod, about three times that of Vycor (F-01, F-11).
- The surface-stress analysis of the dilatometry, within its stated assumptions (F-09, F-10).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Densities of the oxidized and mesostructured specimens do not conserve silicon (A-07, A-08, A-10, D-02, D-03, E-04)

**What is wrong.** Under "constant external dimensions" (Methods, p.10):

- Silica10Meso goes from 0.41 to 0.825 g/cm3 (Supp. Note 1). The synthesis contains no silica source, so this needs the external volume to halve, while the paper says the external form is retained.
- Silica40: 56.3 % porous Si oxidized to 72.2 % should have porosity 0.16; the paper lists 0.47 (it would need about 16 % linear expansion).
- Silica10: expected 0.74, listed 0.813 (a weaker discrepancy, about 1.8 combined standard uncertainties).

**Consequences.** av of the mesostructured rod is about 250-340, not 500 m2/cm3; the interface factor over Vycor is about 41-56, not 82; the excess over φσ/η is 2.6-3.9, not 6.8; the 37-fold area gain becomes about 18-fold; the supply-ceiling range of 56-119 W/cm2 becomes about 41-103, and the 26-56 times film ratios about 19-47. Per-gram BET results are unaffected.

**The authors' possible reply.** The body may have swollen on oxidation or shrunk on mesostructuring. That would rescue the porosities, but not the stated assumption of constant dimensions, and no dimensions are reported. For Silica10 alone, the agreement of the balance fit (porosity 0.81) with thermography favours the listed value.

**What would resolve it.** Mass, external dimensions and envelope density of the same specimens at each step. If the rod did shrink to half its volume, the numbers stand and the shape-retention statements need correction instead.

## 4. Minor and cosmetic points

- A-11 (Minor, Partially Supported): Parent and product are different specimens read by different methods.
- B-01 (Minor, Partially Supported): Holds on selected plateaus; near the reservoir the apparent rate is up to twice higher.
- B-03 (Minor, Partially Supported): The Si40 increase is 1.4 ± 0.3 from one tree each.
- B-08 (Minor, Cannot Evaluate): The more than 40 further runs are not shown.
- C-02 (Minor, Partially Supported): "access area and path length alone" leaves out the bath-fed surface grooves that Supp. Note 4 fits (g = 2.0 in root feeding; trunk feeding has dry grooves). Geometry without grooves still gives at least about 2.8 of the 5.6-fold.
- C-05 (Minor, Partially Supported): Branch Γ is not readable from thermography; the statement rests on the balance experiment on another tree.
- E-02 (Minor, Partially Supported): Apparent temperatures; the front is itself defined by the cooling.
- E-05 (Minor, Unsupported): A computed supply bound is compared with device fluxes; the cited source does not give the range.
- F-02 (Minor, Partially Supported): The Vycor time used is about twice what the Vycor rate used elsewhere gives.
- F-03 (Minor, Partially Supported): The swelling repeats, but the rod does not return to its starting length within the records.
- F-05 (Minor, Unsupported): No drying record is shown.
- F-06 (Minor, Partially Supported): One water and one salt run six days apart; a hydration difference is not excluded.
- F-07 (Minor, Unsupported): No wettability measurement; drop-fed outer surface or grooves could give the same excess.
- F-08 (Minor, Partially Supported): No unmodified Silica10 rod; Si10 differs in material. The paper's own strain law makes a small Silica10 stroke likely.
- G-03 (Minor, Partially Supported): Batch steps are shown at small scale; shape retention needs mitigation and is not quantified.
- G-04 (Cosmetic, Unsupported): An outlook analogy that cannot be tested as worded.

## 5. Concerns raised at intake

None: standard review.

## 6. References

Refs. 27 and 7 support their use. Ref. 57 (abstract) supports the method and reports preserved macroporosity. Ref. 9 supports the Vycor strain, modulus and surface stress; its completion time could not be fixed from the preprint. Ref. 8 supports the imbibition law but its Fig. 2a suggests a slower Vycor fill (about 16.5 h) than the 12 h quoted, which does not weaken the paper's contrast. Ref. 120 (abstract) supports the 120 W/cm2 figure. Ref. 40 (abstract) does not show the stated wick range. Ref. 34 could not be read. Ref. 99 (preprint) showed no rate value to compare. 117 of 118 records with identifiers matched; the other was a parsing artefact.

## 7. Methods

Front extraction is carefully tested and the network model is dimensionally consistent. Gaps: no mass and volume budget; apparent temperatures without emissivity treatment; no Silica10 dilatometry control (minor); one specimen per material in the main comparisons (stated); residual strain after drying; data deposit not yet available.

## 8. What would settle the open questions

1. Mass, dimensions and envelope density per specimen and step (smallest set for I-1; there are no Critical findings).
2. Dilatometry of an unmodified Silica10 rod.
3. Network model with grooves switched off, or a sealed-groove experiment.
4. The Vycor run behind 1.34e4 s and its humidity.
5. Drying records to stationary length.
6. Simultaneous visible and infrared front on a silica tree, and an emissivity calibration.
7. The further imbibition runs.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: vascularized monoliths across seven orders | established |
| D-04: delivery decoupled from interfacial area | established |
| B-06: 3 cm in 9 min against 12 h | established |
| C-01: rewiring changes filling time sixfold | established |
| D-02: interface activated about 80 times faster | established in part |
| D-03: seven times beyond the capillary-bundle limit | established in part |
| E-01: pump-free cooling | established |
| F-01: three times the expansion, in minutes | established |
| G-02: architecture as design principle | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Printing and batch steps | 1 | Supported | none | High |
| A-02 | Vascularized monoliths across seven orders | 2 | Supported | none | Medium |
| A-03 | Dealloying keeps the printed shape | 1 | Supported | none | Medium |
| A-04 | Cavities and ligaments | 1 | Supported | none | Medium |
| A-05 | Oxidation to silica | 1 | Supported | none | Medium |
| A-06 | Anodic etching adds area | 1 | Supported | none | Medium |
| A-07 | Gravimetric porosities of the oxidized materials | 1 | Contradicted | Major | Medium |
| A-08 | Silica10Meso porosity and density | 2 | Contradicted | Major | High |
| A-09 | BET area after mesostructuring | 1 | Supported | none | Medium |
| A-10 | 37-fold volumetric interface | 2 | Contradicted | Major | High |
| A-11 | 70 % of delivery rate retained | 2 | Partially Supported | Minor | Medium |
| B-01 | Lucas-Washburn in uniform sections | 1 | Partially Supported | Minor | Medium |
| B-02 | Trunk imbibition rates | 1 | Supported | none | Medium |
| B-03 | Oxidation increases Γ | 1 | Partially Supported | Minor | Medium |
| B-04 | Gravity negligible | 1 | Supported | none | High |
| B-05 | 25-99 times faster than Vycor | 2 | Supported | none | Medium |
| B-06 | 3 cm in 9 min against 12 h | 2 | Supported | none | Medium |
| B-07 | Balance and thermography agree | 1 | Supported | none | Medium |
| B-08 | Further specimens | 1 | Cannot Evaluate | Minor | High |
| C-01 | Sixfold change by rewiring | 1 | Supported | none | High |
| C-02 | Cause of the sixfold difference | 2 | Partially Supported | Minor | High |
| C-03 | One parameter set for three wirings | 1 | Supported | none | Medium |
| C-04 | Rate step at the junction | 1 | Supported | none | Medium |
| C-05 | Γ unchanged across the node | 1 | Partially Supported | Minor | Medium |
| D-01 | Trees stay in Vycor's band | 1 | Supported | none | Medium |
| D-02 | 80 times faster interface activation | 3 | Partially Supported | Major | Medium |
| D-03 | Seven times the capillary-bundle limit | 3 | Partially Supported | Major | Medium |
| D-04 | Delivery decoupled from area | 2 | Supported | none | Medium |
| E-01 | Pump-free cooling | 1 | Supported | none | Medium |
| E-02 | Cooling magnitude and coincidence with the front | 1 | Partially Supported | Minor | Medium |
| E-03 | Consistent with ordinary air | 1 | Supported | none | Medium |
| E-04 | Dry-out ceiling and ratios | 2 | Partially Supported | Major | Medium |
| E-05 | Comparison with heat-pipe wicks | 2 | Unsupported | Minor | Medium |
| F-01 | Three times the benchmark's expansion, in minutes | 2 | Supported | none | Medium |
| F-02 | 65 times sooner and 190-fold strain rate | 2 | Partially Supported | Minor | Medium |
| F-03 | Reversibility over cycles | 1 | Partially Supported | Minor | High |
| F-04 | Si10 rod stroke | 1 | Supported | none | Medium |
| F-05 | Si10 rod recovers on drying | 1 | Unsupported | Minor | High |
| F-06 | Liquid dependence of the response | 1 | Partially Supported | Minor | Medium |
| F-07 | Rod faster than tree from wettability | 2 | Unsupported | Minor | Medium |
| F-08 | Wall pores needed for a large stroke | 2 | Partially Supported | Minor | Medium |
| F-09 | Surface-stress change similar to Vycor | 2 | Supported | none | Medium |
| F-10 | Small Laplace step | 2 | Supported | none | Low |
| F-11 | Expansion complete at front arrival | 1 | Supported | none | Medium |
| G-01 | Gap in prior work | 2 | Supported | none | Low |
| G-02 | Architecture as design principle | 2 | Supported | none | Medium |
| G-03 | Scale-up | 2 | Partially Supported | Minor | Medium |
| G-04 | Water as electrons | 2 | Unsupported | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Gruener, T. Hofmann, D. Wallacher, A. V. Kityk, P. Huber, Capillary rise of water in hydrophilic nanopores, Phys. Rev. E 79, 067301 (2009) | full_text | confirmed |
| C-002 | J. Sanchez et al., Deformation dynamics of nanopores upon water imbibition, PNAS 121, e2318386121 (2024) | full_text | confirmed |
| C-003 | J. Babin et al., MCM-41 silica monoliths with independent control of meso- and macroporosity, New J. Chem. 31, 1907 (2007) | abstract | confirmed |
| C-004 | Y.-N. Li et al., Hierarchically biporous wick vapor chamber with micro/nano condenser for exceeding 600 W cm-2 heat dissipation, Small 22, e09482 (2026) | abstract | confirmed |
| C-005 | D. Ćoso et al., Enhanced heat transfer in biporous wicks in the thin liquid film evaporation and boiling regimes, J. Heat Transfer 134, 101501 (2012) | abstract | confirmed |
| C-006 | S. Gries et al., Wafer-scale fabrication of hierarchically porous silicon and silica, Small 19, 2206842 (2023) | full_text | confirmed |
| C-007 | O. Vincent, T. Tassin, E. J. Huber, A. D. Stroock, Tunable transport in bidisperse porous materials with vascular structure, Phys. Rev. Fluids 9, 064202 (2024) | full_text | confirmed |
| C-008 | J.-U. Jeong et al., Formation of Si-based nanoporous structures on AlSi10Mg manufactured by selective laser melting, Surf. Coat. Technol. 497, 131789 (2025) | metadata | unverified |
| C-009 | S. Gruener et al., Anomalous front broadening during spontaneous imbibition in a matrix with elongated pores, PNAS 109, 10245 (2012) | full_text | confirmed |

## Appendix C: Limits of this review

- The data deposit does not exist yet, so raw thermograms, further runs and scripts were not checked.
- Refs. 40, 57 and 120 were read as abstracts only; ref. 34 was not read. Refs. 7, 8, 9, 27 and 99 were read as arXiv versions.
- The amorphous-silica density (2.20 g/cm3) and molar masses used in I-1 are standard values recalled, not sourced; the conclusion does not change within 2.1-2.3 g/cm3 (the paper's own numbers imply 2.2).
- Images were judged from the rendered preprint; values read from plots carry the stated reading uncertainties.
- The literature search for novelty was limited.
