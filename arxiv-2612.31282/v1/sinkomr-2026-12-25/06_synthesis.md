# Review of "Multimodal Characterization of Interfacial Niobium Silicide in Niobium Superconducting Quantum Devices"

| | |
|---|---|
| Paper | arXiv:2612.31282v1 |
| Notices on the paper | none found in the supplied PDF; the listing page was not opened |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper anneals sputtered Nb films on Si, or deposits them hot, and follows the buried silicide and the loss of resonators made from the films. The structural result holds: a two-layer silicide grows from about 2 nm to about 37 nm, and NbSi2 crystallites appear in the layer next to Si after 3 and 6 hours. Two-level-system (TLS) loss does not rise measurably up to 3 hours and rises about 1.7-fold at 6 hours. The broader statements go further than this. The paper does not show how strongly its resonators sense a layer of this kind, reads a non-significant test on uneven and unexplained subsets as "no effect" on power-independent loss, and extends resonator results to coherence and to Nb devices generally. Its conclusion also calls the bilayer "Si-rich and Nb-rich", while its own table shows both annealed layers Si-rich.

**In plain language.** Heating a niobium film on silicon makes a new compound layer grow between them, and the paper shows this convincingly. Test circuits made from the films lose about the same amount of microwave energy except after the longest heating. That is encouraging, but it does not yet show that the new layer is harmless in quantum computer chips.

## 2. What the paper establishes

- Growth and layering of the silicide (A-01 to A-04, A-06), from STEM, EDS, ToF-SIMS and diffraction together.
- Crystalline NbSi2 in the 3 h and 6 h bottom layers, amorphous order elsewhere (B-06, B-07, B-08).
- Surface, strain and oxide changes are modest (A-08, C-01 to C-05, C-08).
- TLS loss differs significantly only for the 6 h film (D-02, D-03, D-04); this reproduces from the plotted points.
- In these resonators, a 2 to 33 nm growth of the interface region leaves mean TLS loss unchanged within scatter. This is a useful result.

Annealing in vacuum before air exposure isolates the buried interface from surface oxidation, and showing every resonator point and power sweep lets a reader check the analysis.

## 3. Main problems

### 3.1 Critical

No finding is Critical: each affected headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Sensitivity of the resonators to the silicide is not shown (D-01, E-01)

The argument that silicide is not a dominant loss source needs to know how much of the resonator's field or current the layer sees. No geometry or participation ratio is printed. The cited mask paper [C-001] supports a high metal-substrate participation for a thin interface, not for this layer. The measured loss itself changes little while the layer grows more than tenfold, so in these devices it adds little, whatever its participation. Carrying that to other geometries needs a participation value, and that depends on whether the silicide conducts (the electric field then does not enter it) or is insulating. A participation simulation of the measured stack and a conductivity measurement would decide. What stands: in these resonators, silicide growth up to 33 nm does not measurably raise TLS loss.

#### I-2: "No effect" on power-independent loss, and the processing advice built on it (D-05, E-02)

Points read from Fig. 5b give mean QPI of 3.46 × 10⁶ for the control and 2.2–2.4 × 10⁶ for the 3 h, 6 h and hot-deposited films, with Welch ANOVA p ≈ 0.05 to 0.06 (reading-dependent) and no significant pair. The 6 h group has 6 QPI points against 15 TLS-loss points, the 0.5 h group 10 against 15, and no exclusion rule is stated. Median loss differences are small (about 0.15 to 0.25 × 10⁻⁶), so a large effect is unlikely, but "no observable effect" and "without compromising quantum coherence" are not shown: no interval is given and no coherence time was measured. All fit results with uncertainties, exclusion rules, chip identities and qubit data would resolve it.

## 4. Minor and cosmetic points

- B-09: the conclusion (p. 13) calls the bilayer "Si-rich and Nb-rich", but Fig. S2 and p. 7–8 give Nb:Si of 32:68 in every annealed top layer and 12–18 at.% Nb in the bottom layers, so both are Si-rich (contradicted; the wording needs correcting).
- B-02: the bottom-layer ratio of about 1:5 is far from NbSi2 (33 at.% Nb), the phase identified there; the paper does not discuss this. A two-phase mixture or a quantification offset could explain it; the EDS needs calibrating.
- A-05, A-07, B-10: kinetic and diffusion-front interpretations rest on one film per time and no marker.
- A-09: two ToF-SIMS regions are clear at 6 h, weak at 3 h, not visible at 0.5 h. The control's Si onset is about 300 s later than the treated films', without comment.
- B-04: the 400 °C EDS profile is still graded.
- C-06: rocking-curve width drops from control to annealed, with no resolved progression.
- C-07: the Tc depression recomputes to 90–140 mK, not 100–150 mK.
- The text on p. 9 cites Fig. 3e for GIXRD patterns shown in Fig. 3d.
- C-05: the strain is out-of-plane; the text could say so.
- Reference [6] is cited under a title that differs from the current arXiv record [C-012]; [40] carries a correction notice [C-013].

## 6. References

All 40 records match by identifier. [6] is cited under a title that differs from its current arXiv record [C-012], and [40] carries a correction notice [C-013]. [26] and [27] support their use; [27] already reported an amorphous bilayer silicide that thickens on heating. [34] and [38] support the method. [35] and [31] and [33] support their use in part. Only the abstract of [32] was read; it does not show the morphology comparison.

## 7. Methods

Sound: in-vacuum annealing with a room-temperature control; several independent structural probes; diffraction indexing; raw loss curves and all points shown. Gaps: EDS quantification undescribed; no participation ratios; unit of replication, chips, cooldowns and exclusions unstated; one film per condition; data only on request.

## 8. What would settle the open questions

No finding is Critical; in order of weight:

1. Participation simulation for the measured stack with the silicide as conductor and as dielectric, and a conductivity measurement of the silicide.
2. A per-resonator table with chips, cooldowns, fit uncertainties and exclusions, and confidence intervals on 1/QPI and TLS differences.
3. Calibrated EDS or EELS separating crystallites from matrix.
4. Replicate depositions, and qubit relaxation times on control and annealed films.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: bilayer silicide in the 0.5 h film | established |
| A-03: region grows to about 33 nm by 3 h | established |
| B-07: crystallites are NbSi2 | established |
| D-04: only modest TLS increase at 6 h | established |
| D-05: no effect on power-independent loss | established in part |
| E-01: silicide not a dominant loss source | established in part |
| E-02: thermal processing without concern | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Control interface of about 2 nm | 1 | Supported | none | High |
| A-02 | Bilayer in the 0.5 h film | 2 | Supported | none | Medium |
| A-03 | Growth of both layers by 3 h | 2 | Supported | none | High |
| A-04 | Little change from 3 h to 6 h | 1 | Supported | none | Medium |
| A-05 | Different interdiffusion dynamics | 2 | Partially Supported | Minor | Medium |
| A-06 | 400 °C deposition gives about 5 + 5 nm | 1 | Supported | none | High |
| A-07 | Where the silicide grows | 2 | Partially Supported | Minor | Medium |
| A-08 | Native oxide unchanged | 1 | Supported | none | Medium |
| A-09 | ToF-SIMS confirms bilayer growth | 1 | Partially Supported | Minor | High |
| A-10 | Prior work: amorphous intermixing and thermal growth | 1 | Supported | none | High |
| B-01 | Control composition | 1 | Supported | none | Medium |
| B-02 | Bottom layer Nb:Si of about 1:5 | 2 | Partially Supported | Minor | Medium |
| B-03 | Top layer about 1:2 and graded | 1 | Supported | none | Medium |
| B-04 | 400 °C layers more uniform | 1 | Partially Supported | Minor | Medium |
| B-05 | 400 °C average compositions | 1 | Supported | none | Medium |
| B-06 | Crystallites only in 3 h and 6 h bottom layers | 2 | Supported | none | High |
| B-07 | The crystallites are NbSi2 | 2 | Supported | none | Medium |
| B-08 | Nb-adjacent layer remains amorphous | 1 | Supported | none | High |
| B-09 | Bilayer of Si-rich and Nb-rich silicides | 2 | Contradicted | Minor | High |
| B-10 | Opposing diffusion fronts | 2 | Partially Supported | Minor | Medium |
| C-01 | Control morphology | 1 | Supported | none | High |
| C-02 | Particles on annealed films | 1 | Supported | none | Medium |
| C-03 | Roughness and waviness trend | 1 | Supported | none | Medium |
| C-04 | 400 °C film morphology | 1 | Supported | none | Medium |
| C-05 | Strain evolution | 1 | Supported | none | High |
| C-06 | Rocking curves narrow progressively | 1 | Partially Supported | Minor | Medium |
| C-07 | Tc depression of 100–150 mK | 1 | Partially Supported | Cosmetic | High |
| C-08 | Film otherwise largely unaffected | 1 | Supported | none | Medium |
| D-01 | Design is sensitive to the MS interface | 2 | Partially Supported | Major | Medium |
| D-02 | TLS-loss ANOVA and pairs | 1 | Supported | none | High |
| D-03 | Only the 6 h anneal raises TLS loss | 2 | Supported | none | Medium |
| D-04 | Only modest TLS increase at the most extreme anneal | 2 | Supported | none | Medium |
| D-05 | No effect on power-independent loss | 2 | Partially Supported | Major | Medium |
| D-06 | Sixth condition is consistent | 1 | Supported | none | Medium |
| E-01 | Silicide is not a dominant loss source | 2 | Partially Supported | Major | Medium |
| E-02 | Processing can proceed without concern | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kopas et al., arXiv:2204.07202 | full_text | confirmed |
| C-002 | Lu et al., Phys. Rev. Materials 6, 064402 (2022), doi:10.1103/physrevmaterials.6.064402 | full_text | confirmed |
| C-003 | Oh et al., arXiv:2204.06041 | full_text | confirmed |
| C-004 | Woods et al., Phys. Rev. Applied 12, 014012 (2019), doi:10.1103/physrevapplied.12.014012 (read as arXiv:1808.10347) | full_text | confirmed |
| C-005 | McRae et al., Rev. Sci. Instrum. 91, 091101 (2020), doi:10.1063/5.0017378 (read as arXiv:2006.04718) | full_text | confirmed |
| C-006 | Vallières et al., Appl. Phys. Lett. 126, 124001 (2025), doi:10.1063/5.0253375 (read as arXiv:2412.05482) | full_text | confirmed |
| C-007 | Torres-Castanedo et al., Adv. Funct. Mater. 34, 2401365 (2024), doi:10.1002/adfm.202401365 (read as arXiv:2404.04489) | full_text | confirmed |
| C-008 | Tanaka et al., MRS Proc. 646, N4.3.1 (2000), doi:10.1557/proc-646-n4.3.1 | abstract | confirmed |
| C-009 | Nava et al., J. Mater. Res. 1, 327 (1986), doi:10.1557/jmr.1986.0327 | abstract | confirmed |
| C-010 | Watanabe and Williams, J. Microscopy 221, 89 (2006), doi:10.1111/j.1365-2818.2006.01549.x | abstract | confirmed |
| C-011 | Berti et al., Appl. Phys. Lett. 122, 192605 (2023), doi:10.1063/5.0145090 | abstract | unverified |
| C-012 | Charpentier et al., arXiv:2507.08953 | abstract | confirmed |
| C-013 | Baity et al., Phys. Rev. Research 6, 013329 (2024), doi:10.1103/physrevresearch.6.013329 | abstract | confirmed |

## Appendix C: Limits of this review

- Values from Figs. 5, S2, S7 and S9 were read from the plots; overlapping markers make point counts uncertain by about one. Recomputed statistics use these readings and are approximate.
- The per-resonator data, S21 traces and EDS spectra are not available.
- Only the abstract of [32] was read, and the morphology comparison was not checked; [31], [22] and the EDS benchmark were read as abstracts only. Long sources ([34], [33]) were read in the relevant parts.
- References not on the reading list were checked for their records only.
- The arXiv listing page of the paper was not opened.
