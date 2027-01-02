# Review of "Atomic-scale assembly of sulfur vacancy complexes for tailored in-gap states in monolayer WS2"

| | |
|---|---|
| Paper | arXiv:2611.24754, v1 |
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

The paper builds sulfur vacancy monomers, dimers, trimers and tetramers in monolayer WS2 on graphene/Ir(111) with an STM tip, measures their empty in-gap states, compares them with DFT, and names the nearest-neighbour dimer and the hollow-centred trimer as candidates for bright single-photon emitters. The structures, spectra, orbital maps, their dependence on geometry, and the three-state rotation of the dimer are well supported. The weak point is the energy reference: the highest states of the two named complexes (1.09 and 1.11 V) lie above the paper's own conduction band edge (1.01 or 1.05 V), while three trimers not named have states just below it. The named states are the highest measured, but that they lie inside the gap rests on DFT and the choice of edge, not on a precise measurement. The cited theory [18] computes deep states and weak optical transitions for three-vacancy clusters, which the paper does not discuss. The experimental rotation barrier also depends on an untested assumption, and no optical measurement is made.

**In plain language.** The authors made tiny clusters of missing atoms in an atom-thick crystal and measured the energy levels they create. Those measurements and the shapes of the levels look convincing. Whether two particular clusters have a level in exactly the right place to emit light brightly is less certain than the paper says, and no light was measured.

## 2. What the paper establishes

- Tip-made vacancy complexes of several sizes and shapes (A-01, E-05), and the sulfur vacancy fingerprint of the monomer (A-04, A-05).
- A weak dimer state near the band onset, with matching orbital maps for all four dimer states (B-02, B-03). Pristine references, maps and line scans are shown together.
- Level splitting depends on lattice direction as well as distance (B-06, B-07), and geometry, symmetry and spin-orbit coupling shape the levels (E-06).
- Three-state switching of the nearest-neighbour dimer is rotation within a sulfur triangle, with a rate rising with current (C-01, C-02), and DFT finds a low hollow-site barrier (C-05).
- In the calculations as described, the dimer and hollow trimer have a near-edge state with a strong matrix element (B-04, D-05), though [18] finds otherwise for three-vacancy clusters.
- No earlier measurement contradicting the stated gap in the literature was found (E-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The measured energies do not show that the two named clusters have a state inside the gap (E-01, D-04, E-04)

The paper's edge is 1.01 ± 0.02 V (Supplementary Note 2) or 1.05 V (Fig. S13). Highest states: dimer 1.09 V and hollow triangle 1.11 V (above the edge by 0.04 to 0.10 eV); metal triangle 1.00 V, straight line 0.975 V, kinked line 0.97 V (below it by 0.01 to 0.08 eV). No state-to-edge separation is quoted. The linear-scale onset is nearer 1.15-1.2 V, and Schuler et al. [C-002], on a different substrate, place the monomer states 0.52 and 0.77 eV below the edge where this paper's numbers give 0.27 and 0.54 eV. In the authors' favour, the named states are 0.09-0.14 V higher than the other trimers' highest states, lie below the visible onset of the pristine spectra, and DFT puts them nearest the edge. An edge about 0.25 V higher would put them below it, near the DFT value. So the classification may well be right, but the paper's own edge values do not show it. What would resolve it: state and edge energies with one tip and setpoint, a band-bending estimate and a stated systematic uncertainty.

#### I-2: For the trimer, the cited theory does not support the "confirmed prediction" or the emitter candidacy (E-02, E-03)

No optical data are taken. Sun et al. [C-001] predict a state 0.11 eV below the edge for an adjacent vacancy pair and report bright, stable emission for pairs, which supports the dimer as a candidate (their photon statistics, g2(0) = 1, do not show single-photon emission). For clusters of three or more vacancies, including triangles, the same work computes multiple deep trap states and weak transitions, and reports blinking and bleaching with triads; the paper does not mention this. Which lattice triangle it computed was not checked against its figure. The calculations are independent-particle and omit substrate and excitons. What would resolve it: luminescence with antibunching on identified complexes, or excitonic calculations and discussion of the triad report.

## 4. Minor and cosmetic points

- "Deterministically" and the success-rate comparison have no counts (A-02, A-03); switching off at low bias has no data (C-03).
- **I-3, the experimental rotation barrier is conditional** (C-04). The one-electron threshold lies between 2.0 and 2.3 V; 1.14 ± 0.15 eV follows only if electrons end at the band edge, as the paper states without testing. Ending in the dimer's lowest empty state (0.27 V) would give 1.88 ± 0.15 eV. The DFT barrier of 1.19 eV agrees with the paper's choice.
- Zenodo deposit has no identifier (A-06).
- DFT-experiment residuals reach 0.15-0.2 eV despite "agrees well" and "excellent" (B-01, D-03, D-06); Fig. 3c uses a zero about 0.23 eV from Fig. 2b.
- The strain calculation does not isolate the energy separation as the cause (B-05).
- Optical inactivity of other dimers is an expectation; features near 1.0-1.15 V are unassigned (B-08).
- The lowered trimer barriers are assumed (D-01); all five states below the edge is not shown for the hollow trimer (D-02).
- Tetramer delocalization has no quantitative measure (D-07).
- The agreement of calculated and measured barriers inherits I-3, and [33] could not be read (C-06).
- Wording: "R = I^N" for R ∝ I^N; "1 ≤ N ≥ 2" (Fig. 4 caption); Supplementary Notes 2 and 3 cite Fig. 3c-e for what is Fig. 4c-e; weight formula S2 conflicts with S4.

## 6. References

[28] supports the monomer assignment, and its energies relative to the edge differ from this paper's. [18] supports the dimer prediction only and computes otherwise for three-vacancy clusters. [20] is chiefly a stability study of a vertical divacancy; it reports the emitter proposal (E-07). [17] and [24] support their use. [35] is a MoS2 study, used for lattice geometry. [33] could not be accessed. [30], [31] and [21] were not opened.

## 7. Methods

Spectra, maps and line scans with pristine references are a sound basis for identifying states, and the switching analysis is described in enough detail to follow. The band-edge referencing lacks a systematic uncertainty and band-bending estimate. DFT is adequate for symmetry and maps, not for energies at the 0.1 eV level or for brightness. Numbers of complexes and tips are not given.

## 8. What would settle the open questions

The first two settle I-1 and most of I-2.

1. State and band-edge energies for all trimers and the 1a dimer with one tip and setpoint, with tip-height dependence.
2. Each state-to-edge separation with systematic uncertainty, and a criterion for "shallow".
3. Luminescence with antibunching from identified complexes on a decoupling layer, or GW-BSE calculations.
4. Switching rates at finer bias steps, a low-bias trace and the relaxation channel.
5. Counts of complexes and attempts, and the Zenodo DOI.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: complexes assembled by tip | established |
| B-04: strong calculated dipole for dimer LUDO+3 | established |
| B-07: separation and orientation set the splitting | established |
| E-01: shallow state for two clusters | established in part |
| E-02: predictions confirmed | established in part |
| E-03: two bright emitter candidates | established in part |
| E-04: precise position relative to band edge | established in part |
| E-05: method for engineering states | established |
| E-06: geometry, symmetry, SOC effects | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | assembly of complexes | 2 | Supported | none | High |
| A-02 | deterministic creation | 2 | Partially Supported | Minor | High |
| A-03 | success rate of adatom method | 1 | Unsupported | Minor | High |
| A-04 | monomer state assignment | 1 | Supported | none | High |
| A-05 | vibronic satellites | 1 | Supported | none | Medium |
| A-06 | data availability | 1 | Cannot Evaluate | Minor | High |
| B-01 | dimer level energies | 1 | Partially Supported | Minor | High |
| B-02 | dimer orbital maps | 1 | Supported | none | Medium |
| B-03 | weak fourth peak near the band edge | 2 | Supported | none | Medium |
| B-04 | calculated dipole of LUDO+3 | 2 | Supported | none | Medium |
| B-05 | strain test of the mechanism | 2 | Partially Supported | Minor | Medium |
| B-06 | spacing trend | 1 | Supported | none | High |
| B-07 | separation and orientation | 1 | Supported | none | Medium |
| B-08 | only nearest-neighbour dimers are shallow | 2 | Partially Supported | Minor | Medium |
| C-01 | rotation within a triangle | 2 | Supported | none | High |
| C-02 | rate rises with current | 1 | Supported | none | High |
| C-03 | switching off at low bias | 1 | Unsupported | Minor | High |
| C-04 | rotation barrier from experiment | 2 | Partially Supported | Minor | Medium |
| C-05 | DFT barrier | 1 | Supported | none | Medium |
| C-06 | agreement of barriers | 2 | Partially Supported | Minor | Medium |
| D-01 | trimer reconfiguration | 2 | Partially Supported | Minor | Medium |
| D-02 | five states within the gap | 2 | Partially Supported | Minor | Medium |
| D-03 | hollow trimer agreement | 1 | Partially Supported | Minor | High |
| D-04 | hollow trimer shallow state | 2 | Partially Supported | Major | Medium |
| D-05 | hollow trimer dipole | 2 | Supported | none | Medium |
| D-06 | metal-centred trimer agreement | 1 | Partially Supported | Minor | High |
| D-07 | tetramer delocalization | 2 | Unsupported | Minor | Medium |
| E-01 | which complexes have shallow states | 2 | Partially Supported | Major | Medium |
| E-02 | confirmation of predictions | 2 | Partially Supported | Major | Medium |
| E-03 | bright emitter candidates | 2 | Partially Supported | Major | Medium |
| E-04 | precise position relative to the band edge | 2 | Partially Supported | Major | Medium |
| E-05 | method for engineering states | 2 | Supported | none | High |
| E-06 | geometry, symmetry and spin-orbit | 1 | Supported | none | High |
| E-07 | complexes proposed as emitters | 1 | Supported | none | Medium |
| E-08 | gap in experimental proof | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sun et al., Unveiling sulfur vacancy pairs as bright and stable color centers in monolayer WS2, Nat. Commun. 15, 9476 (2024) | full_text | corrected |
| C-002 | Schuler et al., Large spin-orbit splitting of deep in-gap defect states of engineered sulfur vacancies in monolayer WS2, Phys. Rev. Lett. 123, 076801 (2019) | full_text | confirmed |
| C-003 | Chen et al., Evidence for Thermodynamically Stable "On-Top" Sulfur Divacancy in Monolayer WS2, ACS Nanosci. Au 6, 517 (2026) | full_text | confirmed |
| C-004 | Huberich et al., Atomically-resolved exciton emission from single defects in MoS2, preprint (2025) | full_text | confirmed |
| C-005 | Jansen et al., Tip-induced creation and Jahn-Teller distortions of sulfur vacancies in single-layer MoS2, Phys. Rev. B 109, 195430 (2024) | full_text | confirmed |
| C-006 | Flötotto et al., Large-Scale Cooperative Sulfur Vacancy Dynamics in Two-Dimensional MoS2 From Machine Learning Interatomic Potentials, Small 22, e10679 (2026) | full_text | confirmed |
| C-007 | Stipe, Rezaei and Ho, Inducing and viewing the rotational motion of a single molecule, Science 279, 1907 (1998) | metadata | unverified |
| C-008 | Stipe, Rezaei and Ho, Coupling of vibrational excitation to the rotational motion of a single adsorbed molecule, Phys. Rev. Lett. 81, 1263 (1998) | metadata | unverified |
| C-009 | Wang et al., A comparative study on the linear scaling relations for the diffusion of S-vacancies on MoS2 and WS2, Phys. Chem. Chem. Phys. 26, 5070 (2024) | metadata | unverified |
| C-010 | Wilkinson et al., The FAIR Guiding Principles for scientific data management and stewardship, Sci. Data 3, 160018 (2016) | metadata | unverified |
| C-011 | Hernández López et al., Strain control of hybridization between dark and localized excitons in a 2D semiconductor, Nat. Commun. 13, 7691 (2022) | metadata | unverified |
| C-012 | Cochrane et al., Spin-dependent vibronic response of a carbon radical ion in two-dimensional WS2, Nat. Commun. 12, 7287 (2021) | metadata | unverified |
| C-013 | Gavin et al., The Role of Defect Geometry in Localized Emission from Monolayer Tungsten Dichalcogenides, ACS Nano 20, 20252 (2026) | metadata | unverified |

## Appendix C: Limits of this review

- [33] not readable (publisher 403, no open copy); [30], [31], [21], [29], [19] not opened; background references checked by record only or not at all.
- [28] and [24] read as preprints. Supplement and figures of [18] not seen.
- Raw data not available. Energies read from figures carry about ±0.02 V.
- Supplementary information was supplied with the PDF.
