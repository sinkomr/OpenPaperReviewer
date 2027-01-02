# Review of "NbCl₅-Mediated Native Oxide Etching and In Situ ALD Capping of Niobium Thin Films for Superconducting Quantum Devices"

| | |
|---|---|
| Paper | arXiv:2612.25369v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that pulsing NbCl₅ vapour over niobium and capping it with about 25 cycles of Al₂O₃ in the same reactor leaves a surface with little Nb₂O₅ after air exposure. The XPS evidence for this is direct and partly replicated, and at 180 °C the superconducting transition falls only from 9.18 to 9.00 K. No claim is judged Critical. One point needs to be narrowed. The "optimal combination" is a good condition among those tried: pulse number was set at another temperature and protocol (I-1). A smaller point: the oxygen depth profile shows more oxygen in a treated film, but its levels are too high to be read as dissolved oxygen concentrations.

**In plain language.** The authors found a way to strip most of the lossy oxide from niobium and cover the metal before air reaches it. The surface measurements support that. Whether the recipe is the best one, and whether it makes quantum circuits lose less energy, has not been shown.

## 2. What the paper establishes

- At 250 °C, NbCl₅ exposure raises the metallic share of the Nb 3d signal well beyond what heating and Al₂O₃ growth alone give (A-01, A-02, A-03, A-06).
- Across five temperatures, the change from pentoxide-dominated to metal-dominated spectra happens between 150 and 180 °C, with two samples on each side (B-01, B-02, B-05).
- Tc and RRR fall as the process temperature rises above 150 °C, and text, figures and Table S2 agree (C-01, C-02). At 180 °C the film keeps a Tc of 9.00 K (C-04, F-04).
- Out-of-plane lattice expansion at 250 °C is clear (D-01). Oxygen is a plausible cause: the Tc and residual-resistivity changes both correspond to about 2 at.% O, about what one native oxide layer can supply (D-04).
- Fit constraints, line shapes, process sequences and sample counts for the main XPS series are reported in detail.
- The treatment also lowers pentoxide on bulk Nb and, with long purges, on bulk Ta, with chlorine retention stated as a problem on Ta (E-01, E-03, E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The recommended condition is not shown to be an optimum (F-02)

Pulse number was chosen at 250 °C with a 60 min thermalisation and slow cooling. Temperature was then varied at fixed 50 pulses with a 15 min thermalisation and immediate venting (Sec. 3.2). Tc was measured on one film per temperature. No chlorine value is given for any sample of the temperature series, although the introduction names limiting chlorine at the interface as part of the challenge; the representative 180 °C spectrum (Fig. 3b) spans the Cl 2p window and shows no visible chlorine peak. The cap thickness is not shown (B-03, F-03). The supported statement is that, of five temperatures at 50 pulses, 180 °C is the lowest giving a metal-dominated spectrum, with Tc 9.00 K. A pulse series at 180 °C with chlorine, Tc, XRR and a 0-pulse control would settle it.

## 4. Minor and cosmetic points

- D-03: Fig. 7b shows about 3–14 at.% oxygen through the niobium of the 10-pulse, 250 °C film, against none in the reference. That film's Tc is 0.95 K below the reference, which for dissolved oxygen (0.93 K per at.%, DeSorbo 1963, abstract) corresponds to about 1 at.%. The levels are therefore not quantitative dissolved-oxygen contents; no O 1s spectra or detection limit are given. The qualitative excess over the reference is what the paper claims, and its conclusion only says oxygen "may contribute". SIMS on treated, heated-only and untreated films would settle it.
- A-04: between samples at 50 pulses, metal ranges 65–77% and NbO 17–32%; "good reproducibility" needs a number.
- A-08: the HCl signal persists over about eight H₂O pulses, and the reactor walls saw the same 300 NbCl₅ pulses; a sample-free blank is needed before assigning it to the sample.
- A-10: the purge comparison also differs by 83 min at 250 °C. The 10 s spectrum (Fig. S3a: metal 45.0%, Cl 24.2%) matches none of the four 100-pulse areas in Fig. 2.
- B-03, F-03: no XRR data or thickness values are shown.
- C-03: ρ(300 K)−ρ(10 K) varies from 13 to 22 µΩ·cm in pieces of one film.
- C-06: the "broadly similar features" of Figs. 1c–e are the low pentoxide; the metal and NbO shares differ (10 pulses about 40% and 43%, 50 pulses about 73% and 22%).
- C-07: heating alone dissolves native oxide into niobium, so the role of etching in the transport loss at 250 °C needs a 0-pulse film.
- E-02: Ta₂O₅ stays low only with 60 s purges; there is no untreated or uncapped Ta control.
- Wording: S3.2 refers to "These observations" before stating any; "9.2 k"; "oxidation sates"; "cycles, To limit"; a sentence starting "such preferential etching"; "NNbCL5" in S1.2; Fig. 4 legend calls thermalisation time a "hold".
- No data availability statement.

## 6. References

The records of the DOI references match what is cited. Reference [22] has a corrigendum that does not affect its use here. Delheusy [6], Prudnikava [22], Zheng [13], Koch [26] and Liu [27] support their use (Liu's abstract does not mention RRR). Knapas [20] supports NbCl₅ etching of Nb₂O₅ to NbOCl₃; other details attributed to it were not accessible. Ham [23] could not be read. Delheusy and Prudnikava also report that oxygen from the oxide moves into niobium on heating, which bears on the 250 °C transport results.

## 7. Methods

XPS fitting is disclosed and adequate for the large contrasts, without a component for Cl-bonded Nb. Controls are good for the 250 °C pulse series and missing for the temperature series, transport, XRD, depth profiling and RGA. Tc and RRR are sound; absolute resistivity is not. The depth profile lacks quantification details (D-03). XRD shifts at 250 °C are clear; peak fitting is not described. Sample counts are stated; many conditions rest on one sample.

## 8. What would settle the open questions

1. At 180 °C: 0-pulse control and a small pulse series, with Cl, XRR thickness and Tc (smallest set for I-1; quantify Cl).
2. SIMS depth profiles of treated, heated-only and untreated films (D-03, C-07).
3. 0-pulse films with the same thermal history for Tc, RRR and XRD.
4. A sample-free RGA run after 300 pulses.
5. Coupon thickness and geometry for resistivity; replicate 180 °C films.
6. Resonator loss measurements against untreated and heated-only references.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: metal-dominated spectrum at 180 °C | established |
| C-01: Tc 9.18 to 9.00 K at 180 °C | established |
| C-04: 180 °C the best balance among those tested | established |
| F-01: chemistry depends on pulses, purge, temperature | established |
| F-02: optimal combination | established in part |
| F-04: pentoxide suppressed with Tc close to untreated | established |
| F-05: promising route (hedged prospect) | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Air-exposed reference | 1 | Supported |  | High |
| A-02 | Thermal and ALD control at 250 °C | 1 | Supported |  | High |
| A-03 | Window of strongest suppression | 1 | Supported |  | High |
| A-04 | Reproducibility | 1 | Partially Supported | Minor | High |
| A-05 | Oxychloride retention at 100 pulses | 2 | Supported |  | Medium |
| A-06 | Favourable 250 °C condition | 1 | Supported |  | High |
| A-07 | Thicker cap at 300 pulses | 1 | Supported |  | High |
| A-08 | Source of the HCl response | 2 | Unsupported | Minor | Medium |
| A-09 | 25-cycle cap limits reoxidation | 1 | Supported |  | Medium |
| A-10 | Longer purge lowers Cl and Nb(+V) | 1 | Partially Supported | Minor | Medium |
| B-01 | Step between 150 and 180 °C | 1 | Supported |  | High |
| B-02 | Metal-dominated spectrum at 180 °C | 2 | Supported |  | High |
| B-03 | XRR cap thickness | 1 | Unsupported | Minor | High |
| B-04 | Attenuation does not explain the step | 1 | Supported |  | Medium |
| B-05 | Lowest suitable temperature | 1 | Supported |  | High |
| B-06 | Two protocols at 250 °C | 1 | Supported |  | High |
| C-01 | Tc across the temperature series | 1 | Supported |  | High |
| C-02 | RRR across the temperature series | 1 | Supported |  | High |
| C-03 | Room-temperature resistivity | 1 | Partially Supported | Minor | Medium |
| C-04 | 180 °C as best balance | 2 | Supported |  | Medium |
| C-05 | Tc and microwave loss | 1 | Supported |  | High |
| C-06 | Similar spectra at 10, 25, 50 pulses | 1 | Partially Supported | Minor | High |
| C-07 | Etching facilitates impurity uptake | 2 | Unsupported | Minor | Medium |
| D-01 | Out-of-plane expansion | 1 | Supported |  | High |
| D-02 | In-plane lattice parameter | 1 | Supported |  | Medium |
| D-03 | Oxygen enrichment in the 10-pulse film | 2 | Partially Supported | Minor | Medium |
| D-04 | Oxygen as contributor | 2 | Supported |  | Medium |
| D-05 | 180–200 °C keeps changes small | 1 | Supported |  | High |
| E-01 | Bulk Nb trend | 1 | Supported |  | Medium |
| E-02 | Ta pentoxide stays low | 1 | Partially Supported | Minor | High |
| E-03 | Purge effect on Ta | 1 | Supported |  | High |
| E-04 | Starting point for bulk Ta | 1 | Supported |  | Medium |
| F-01 | Parameter dependence | 1 | Supported |  | High |
| F-02 | Optimal combination | 2 | Partially Supported | Major | Medium |
| F-03 | Cap about 2 nm | 1 | Partially Supported | Minor | Medium |
| F-04 | Suppression with Tc preserved | 2 | Supported |  | High |
| F-05 | Promising route | 2 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lechner et al., arXiv:2106.06647 | full_text | confirmed |
| C-002 | DeSorbo, doi:10.1103/PhysRev.132.107 | abstract | confirmed |
| C-003 | Koch et al., doi:10.1103/PhysRevB.9.888 | abstract | confirmed |
| C-004 | Delheusy et al., doi:10.1063/1.2889474 | abstract | confirmed |
| C-005 | Prudnikava et al., doi:10.1088/1361-6668/ad4825 | full_text | confirmed |
| C-006 | Zheng et al., doi:10.1063/5.0082755 | full_text | confirmed |
| C-007 | Knapas et al., doi:10.1002/cvde.200906795 | abstract | confirmed |
| C-008 | Ham et al., doi:10.1016/j.apsusc.2021.151282 | metadata | unverified |
| C-009 | Liu et al., doi:10.1088/1674-1056/adb26c | abstract | confirmed |
| C-010 | Verjauw et al., doi:10.1103/PhysRevApplied.16.014018 | full_text | confirmed |
| C-011 | Major et al., doi:10.1116/6.0000377 | abstract | confirmed |
| C-012 | Welzel et al., doi:10.1107/S0021889804029516 | abstract | corrected |
| C-013 | Ciovati, doi:10.1063/1.2220059 | abstract | confirmed |
| C-014 | Corrigendum, doi:10.1088/1361-6668/adbce1 | abstract | confirmed |
| C-015 | Kalboussi et al., doi:10.1063/5.0202214 | full_text | confirmed |
| C-016 | Ojala et al., doi:10.1039/D4TC03488K | abstract | confirmed |
| C-017 | Mahuli et al., doi:10.1021/acsnano.5c14022 | full_text | confirmed |

## Appendix C: Limits of this review

- Full texts of Knapas, Ojala, Koch, DeSorbo, Delheusy, Liu, Major and Welzel were not read; Ham was not reached beyond its record. Some publisher and repository hosts were blocked by the network.
- Values from figures were read from rendered panels (about ±1–2 points).
- Raw spectra, XRR data, rocking curves and R(T) files are not available.
- The oxygen diffusion estimate uses a coefficient fitted at higher temperatures than 180 °C and a nominal 5 nm oxide; it is an order of magnitude.
