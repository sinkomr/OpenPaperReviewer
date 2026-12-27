# Review of "Self-Assembled Triangular Sc-rich Nanodomains: The Orign of Anomalous Alloy Scattering in ScAlN/GaN Heterostructures"

| | |
|---|---|
| Paper | arXiv:2611.33868v1 |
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

The paper reports triangular Sc-rich regions in plan-view EDS maps of a ScAlGaN/GaN HEMT stack, and compares a high-dislocation sample (A, 10 K mobility about 1800 cm^2/Vs) with a low-dislocation one (B, about 12000), concluding that dislocation-driven Sc domains cause anomalous alloy scattering. The Hall data are internally consistent and the triangles are visible. The causal chain is not established. The alloy potential is a free fit (30 eV, 10 eV) across a 2 nm AlN plus 1.5 nm GaN spacer that should nearly remove alloy scattering, as the paper's own main reference found for a 2 nm AlN interlayer. No scattering from 40 nm domains is calculated, the two samples differ in template and buffer, and the strain correlation is not quantified. Several numbers also disagree with one another, including the domain density of Sample B.

**In plain language.** The authors grew two versions of a transistor material, one with many crystal defects and one with few. The better one carries electrons much more easily and shows far fewer scandium-rich triangles. That does not show the triangles are what slows the electrons, because other things differ between the two pieces and the calculation linking them is a fit.

## 2. What the paper establishes

- Sample A: mobility 922 to 1800 cm^2/Vs on cooling with near-constant density (B-01). Sample B: Hall mobility about 12000 cm^2/Vs below 20 K (E-06), above the Sc-barrier values checked here (6980 and 4223); which channel carries it is open (E-07).
- A sharp-looking layered stack and a smooth surface, 0.43 nm RMS (A-04).
- Triangular Sc-enriched, Al-depleted regions in plan-view maps, about 3e10 cm^-2 in Sample A (C-01 in part, C-03). If they are confirmed to lie in the barrier, this is an interesting and unusual observation.
- Far fewer such regions, and far fewer dislocations, in Sample B (E-02, A-05 in part).
- Atomic-resolution images of edge-dislocation cores (Fig. 3q-t).
- The interlayer result and the Sc-clustering result are cited correctly (F-01, F-03).

## 3. Main problems

### 3.1 Critical

#### I-1: Alloy scattering is fitted, not shown (B-03, B-05, F-07)

The AD curve matches the plateau because its potential was chosen to (30 eV, about 15 times a 2 eV band offset). The stack puts 2 nm AlN and 1.5 nm GaN between the channel and the Sc-containing layer. An estimate (m* = 0.3 m0, offset 2 eV, both assumed) gives a probability decay of about 1e-7 across the AlN. Casamento et al. [C-001] report that a 2 nm AlN interlayer minimises alloy scattering in this system. A potential above the band offset says the model does not describe the sample; it does not identify inhomogeneity. The Fermi wavelength, about 5 nm, is far below the 40 nm domain size, so a short-range alloy formula is not the scattering rate of these domains. The authors could answer that the AlN is imperfect or that carriers sit in the 1.5 nm GaN layer next to the barrier; the paper claims and calculates neither. A Schrodinger-Poisson calculation and a spacer series would decide this.

#### I-2: The dislocation-to-domain-to-mobility chain is not established (D-01, D-03, E-10, F-06)

The GPA maps (Fig. 3o,p) show point-like cores and no pattern following the triangles; no correlation statistic is given (D-01). No adatom diffusion or growth-front strain is observed or calculated, and Sc clustering has a thermodynamic route that needs no dislocations [C-002] (D-03). The samples differ in template and buffer (E-01), and the third "coordinated" quantity, the alloy potential, is derived from the mobility itself (E-10). The "resolved bottleneck" claim rests on these links and on one unmatched pair of samples (F-06).

### 3.2 Major

#### I-3: Domain counting for Sample B is not consistent (E-02, E-03)

The Table II density, 2.84e8 cm^-2 (ratio 116), matches the one triangle found in four to five STEM fields, so it rests on a single count (95 % Poisson ratio from about 20 upward). The Fig. 4c bars for B sum to 7.0e7 (ratio about 470) and contain at least 23 entries, and the text cites "dozens" inspected; no larger survey is described. A large reduction is visible; the factor is not established.

#### I-4: Origin, depth and composition of the triangles (C-01, C-02)

At the stated size and density the triangles cover about 23 % of the area. With 55 % Sc inside and 16 % outside, the barrier average would be about 25 %, against 14 % measured in cross-section. No cross-section shows a domain, the plan-view preparation is not described, and Al is nearly absent inside triangles although an AlN interlayer lies below the barrier. Fig. S4 was not supplied.

#### I-5: Proximity of dislocations to edges is expected by chance (D-02)

The marked dislocations in Fig. 3m,n do lie near outlines. Mean spacing is 60 nm against 40 nm sides, so about half of triangles would have a dislocation within 10 nm of an edge at random.

#### I-6: Unsupplied or unstated model inputs (B-02, B-04, E-09)

Section S2 is missing. Roughness parameters are assumed; the AD expression and inputs are not given.

#### I-7: Sample B is not a matched control and may have a second conduction path (E-01, E-07)

Different template and buffer, and B is not characterised; density falls from 2.75e13 to 1.60e13 on cooling and no multi-carrier measurement says where the carriers are.

#### I-8: General statement on what governs domain statistics (E-05)

Two unmatched samples with sparse counting in one cannot show it.

## 4. Minor and cosmetic points

- Tabulated XRD dislocation densities do not follow from the plotted widths: screw ratio 6.1 against 10.2, edge values 2.3 times higher than GaN lattice parameters give. The STEM counts keep the large A-to-B contrast (A-05).
- The 50 eV figure is quoted correctly but belongs to the source's sample without an AlN interlayer (F-02, Supported).
- Interdiffusion called negligible although the thin layers carry 15-20 % of the other cation (A-01).
- Stated composition ranges differ from Fig. 1c (A-02).
- In-plane lock asserted from a symmetric scan of a different film (A-03).
- Weak cross-section contrast explained by projection only (C-05).
- Diffraction overlay: scale bars 50 vs 80 nm for one region (C-06).
- Edge directions given as <1-100> and <11-20> (D-04).
- Room-temperature projection of 1860-2070 needs a 2DEG density below the measured one; with 1.60e13 it is about 1600-1650 (E-08).
- Fig. 7 caption temperatures appear swapped; six "this work" points, one described (F-05).
- Title on arXiv reads "Orign"; introduction gives 4.8e8 where the abstract has 4.4e8; Fig. 6 caption lists DIS but no curve is visible; p. 13 cites Fig. 1c for a statistic in Fig. 4c.
- Items that could not be assessed: diffraction patterns (C-04), orientation analysis (D-05), the Ga-rich-domain citation (F-04).

## 6. References

[18] supports the interlayer and 50 eV sentences as written; it reads 50 eV as a model limitation. [43] (read as arXiv:2512.19599v1) supports its sentence. [30] (arXiv) supports an AlGaN potential of 1.8 eV. [45] (arXiv) supports A/B step asymmetry, not Sc-domain formation. [44] and [35] were reached only as abstracts. [28], [29], [39]-[41], [53] were read as abstracts only. The abstract of [42] does not settle the statement it is cited for (unverified).

## 7. Methods

Hall data are consistent. The scattering model is not reproducible from the text. XRD densities need their formula. EDS maps are qualitatively clear but lack depth, quantification and counting information. The strain correlation is visual only. The comparison is one unmatched sample per condition.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) Schrodinger-Poisson for the actual stacks and a forward scattering calculation from the measured domain statistics; (2) a growth pair or series with identical template and buffer and different domain density, or an AlN-thickness series; (3) cross-section STEM-EDS or atom-probe tomography through a domain, to fix its depth and composition.

Then: raw domain counts and areas; a randomised-position test for dislocation and strain correlation; field-dependent Hall or SdH on B; the XRD formulas; the supplement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-07: new scattering mechanism from correlated disorder | not established |
| B-03: alloy disorder limits Sample A | not established |
| C-01: triangular Sc-rich domains in the barrier | established in part |
| D-01: correlation with dislocation strain | not established |
| D-03: strain-driven Sc diffusion | not established |
| E-02: domain density falls over 100x | established in part |
| B-01: Sample A mobility | established |
| E-06: Sample B mobility | established |
| E-10: mechanism established by coordinated trend | not established |
| F-06: mobility bottleneck resolved | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Interfaces | 1 | Partially Supported | Minor | Medium |
| A-02 | Barrier composition | 1 | Partially Supported | Minor | Medium |
| A-03 | In-plane lock | 1 | Unsupported | Minor | Medium |
| A-04 | Surface quality | 1 | Supported | none | Medium |
| A-05 | Dislocation densities | 1 | Partially Supported | Minor | High |
| B-01 | Sample A transport | 2 | Supported | none | High |
| B-02 | IR and DIS excluded | 2 | Cannot Evaluate | Major | Medium |
| B-03 | Alloy scattering dominates | 2 | Unsupported | Critical | Medium |
| B-04 | 30 eV potential | 2 | Cannot Evaluate | Major | Medium |
| B-05 | V0 implies inhomogeneity | 2 | Unsupported | Major | Medium |
| C-01 | Triangular Sc-rich domains | 2 | Partially Supported | Major | Medium |
| C-02 | Local Sc above 55 % | 2 | Cannot Evaluate | Major | Medium |
| C-03 | Density in A | 2 | Supported | none | Medium |
| C-04 | Coherent wurtzite | 1 | Cannot Evaluate | Minor | Medium |
| C-05 | Cross-section absence | 2 | Partially Supported | Minor | Medium |
| C-06 | Fringes from Sc segregation | 2 | Partially Supported | Minor | Medium |
| D-01 | GPA strain correlation | 2 | Unsupported | Critical | Medium |
| D-02 | Dislocations at vertices | 2 | Partially Supported | Major | Medium |
| D-03 | Strain-driven diffusion | 3 | Unsupported | Critical | High |
| D-04 | Facet kinetics | 2 | Partially Supported | Minor | Medium |
| D-05 | Orientation partitioning | 2 | Cannot Evaluate | Minor | Medium |
| E-01 | Matched Sample B | 1 | Partially Supported | Major | High |
| E-02 | Density falls over 100x | 2 | Partially Supported | Major | Medium |
| E-03 | B domain count | 2 | Partially Supported | Major | Medium |
| E-04 | Same size and Sc contrast | 2 | Partially Supported | Minor | Medium |
| E-05 | Population governs statistics | 3 | Unsupported | Major | High |
| E-06 | Sample B mobility | 2 | Supported | none | Medium |
| E-07 | Parallel conduction | 2 | Partially Supported | Major | Medium |
| E-08 | Corrected room-temperature mobility | 2 | Unsupported | Minor | High |
| E-09 | 10 eV potential | 2 | Cannot Evaluate | Major | Medium |
| E-10 | Mechanism established | 3 | Unsupported | Critical | High |
| F-01 | Interlayer literature | 1 | Supported | none | High |
| F-02 | 50 eV literature | 1 | Supported | none | High |
| F-03 | Sc clustering literature | 1 | Supported | none | High |
| F-04 | Ga-rich domain analogy | 1 | Cannot Evaluate | Minor | Medium |
| F-05 | Benchmark | 2 | Partially Supported | Minor | High |
| F-06 | Bottleneck resolved | 3 | Unsupported | Critical | High |
| F-07 | New scattering mechanism | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Casamento et al. 2022 | full_text | confirmed |
| C-002 | Hart et al. (arXiv:2512.19599v1) | full_text | confirmed |
| C-003 | Jena et al. 2003 (arXiv) | full_text | confirmed |
| C-004 | Ju et al. 2021 (arXiv) | full_text | confirmed |
| C-005 | Jena and Mishra 2002 | abstract | confirmed |
| C-006 | Wang et al. 2022 | abstract | confirmed |
| C-007 | Fan et al. 2022 | abstract | confirmed |
| C-008 | Bellotti et al. 2007 | abstract | confirmed |
| C-009 | Simon et al. 2006 | abstract | confirmed |
| C-010 | Cherkashin et al. 2017 | abstract | confirmed |
| C-011 | Yang 2025 (review) | abstract | unverified |
| C-012 | Streicher et al. 2024 | abstract | confirmed |
| C-013 | Liu et al. 2025 | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Section S2 and Figs. S3, S4 were not supplied; there are no arXiv ancillary files.
- Several sources were read as abstracts only (above); publisher and repository hosts for some open copies were blocked by the network settings. Preprint versions were read for [43], [30], [45].
- References [14], [21], [24], [52] were not record-checked.
- The penetration and chance-proximity numbers are order-of-magnitude estimates with assumed inputs; no Schrodinger-Poisson calculation was run.
- Values read from figures carry reading uncertainties of a few percent; image-based observations were made from the embedded 200 ppi figures.
