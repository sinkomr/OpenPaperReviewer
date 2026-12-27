# Review of "Femtosecond laser-controlled production of functional titanium niobate layers from TiO2/Nb2O5 powders"

| | |
|---|---|
| Paper | arXiv:2611.30549v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper irradiates ball-milled TiO2/Nb2O5 powder under a glass plate with femtosecond pulses and reports titanium niobate films whose phases depend on pulse energy, a resistivity for the 4 µJ films, and battery cycling of the 1 µJ material. The core demonstration holds: films form without a furnace, show titanium niobate diffraction peaks, and pulse energy changes their phases and morphology. The phase statements are stronger than the data: no refinement or full composition balance is given, the 4 µJ film appears to contain a large share of Nb2O5, and "phase-pure" TiNb2O7 has neither a composition measurement nor a detection limit. The main reason is that phase identity rests on overlaying one or two reference patterns.

**In plain language.** The authors make thin ceramic layers by scanning a fast-pulsed laser over mixed oxide powders. That works. What each layer is made of, and how pure it is, is less certain than the text says.

## 2. What the paper establishes

- The confined powder-bed method produces films from unfired oxide powder (A-01), with three visually distinct energy regimes (A-03) and stated, recomputable laser parameters (A-02).
- Melting and droplet transfer are evident, and the proposed melt-transfer-solidify picture is reasonable (B-01, D-01).
- The 4 µJ cross-section is about 8.5 µm thick with no visible Nb or Ti gradient (C-01, C-02, C-03).
- 6 µJ films are too resistive for the instrument, consistent with lower electron doping (E-03, E-04).
- The 1 µJ material cycles reversibly for about 700 cycles and recovers after high rates (F-02, F-03).
- Pulse energy changes transfer, morphology and phase mixture between 1 and 4 µJ at otherwise identical settings (G-01).
- The 4 µJ films conduct better than the as-prepared TiNb2O7 values they are compared with: even the most resistive of 20 areas (421 Ω·cm) is below the 909 Ω·cm of the vacuum-annealed report [C-002] (E-02). Some strongly reduced Nb oxides conduct far better [C-001], so the comparison class should be named.
- Every resistivity area is tabulated, which made the values checkable (Table SM1).

## 3. Main problems

### 3.1 Critical

No finding reaches Critical: each headline claim survives, as written or in a narrower form.

### 3.2 Major

#### I-1: Phase identity and proportion are overstated (B-04, B-05, C-04)

XRD at 1 µJ is matched to one titanium niobate reference. Positions, intensities and the 1:5 EDX ratio favour Ti2Nb10O29, but a share of H-Nb2O5 or TiNb2O7 is not excluded (the paper's own SM6 shows H-Nb2O5 lines in the same region). The 1:5 ratio equals that of Ti2Nb10O29 itself, leaving no Ti for the claimed TiO2 partner unless a Nb-richer phase is also present or the ratio is off (no uncertainty is given). At 4 µJ the two strongest reflections are TT-Nb2O5 (Fig. 9A). The paper states the Nb enrichment, but reads as if Nb2O5 were a residue. A 1:4 ratio with Ti only in TiNb2O7 would put half the niobium, about 43 % by mass, in Nb2O5. Rietveld fractions and a composition balance would resolve this.

#### I-2: "Phase-pure" TiNb2O7 at high energy is not shown (C-08)

No Ti:Nb value is given for any 6 µJ film. The XRD pattern is noisy, with small unlabelled peaks near 22.9° and 28.8° (about 1.5 to 2 times the noise) and no detection limit. They sit where TT-Nb2O5 has its strongest reflections, but their height order does not match, so they do not identify it (C-07, Minor). Raman of the inner and powder-facing parts does look TNO-like. This film also used half the scan speed and another focus than the 1 and 4 µJ films, which the paper states. The narrower statement that stands: TiNb2O7 is the main crystalline phase detected (the wording of pp. 18-19).

![XRD of the 6 microjoule film with small peaks near 22.9 and 28.8 degrees](figures/fig11a.png)

*What to look at: the small unlabelled peaks left of (-1 1 0), near 22.9°, and near 28.8°. From Fig. 11A of Gomez-Munoz et al., arXiv:2611.30549v1; cropped and enlarged.*

## 4. Minor and cosmetic points

- The layered structure rests on three Raman points, and the EDX maps show no composition step; the cited Raman source [29] concerns solutions as far as its abstract shows (C-05).
- "Complete Ti diffusion" at 4 µJ: no TiO2 is detected in the film, but the paper itself reports less complete reaction away from the glass, and temperatures are not measured (D-02).
- Energy efficiency is not measured. Per sample the laser route is plausibly cheaper than a day-long furnace run; per gram, under assumed powers and batch size, it is not clearly so (20-70 against 9-26 MJ/g for a 10 g batch) (D-05).
- About 80 mAh/g at 1C is roughly a fifth of the 387.7 mAh/g theoretical capacity of TiNb2O7 [C-004], with no mass loading or cell from unirradiated powder. The paper does say capacity is below optimised TNOs (F-06).
- The rutile assignment rests on a 236 cm-1 second-order band that also appears as a shoulder without TiO2 (B-07); the carried-over-anatase argument depends on it (B-06).
- Resistivity uncertainty and possible geometry correction: the quoted ±0.12 Ω·cm omits a factor-of-14 spread between areas; a centred probe array on a 6 mm square would need a factor of 1.33 (E-01).
- Table SM2 reports R3 only at 60 cycles, against the text and Fig. 12D (F-05).
- Impedance ageing is not separated from the lithium counter electrode (F-04).
- The CV cannot identify TNO without a precursor baseline (F-01).
- XRD widths are compared across two diffractometers (D-04).
- The 1:2 powder ratio is TiNb2O7's own, so the reason given for distrusting [3] does not follow (D-03).
- No data for the 1 µJ thickness (B-02), the failed large-area condition (C-06) or post-processing use (G-03).
- "Nb4+" and "always" for the blue colour are not shown (A-04); the Ti:Nb value at 1 µJ has no uncertainty (B-03).
- "< 1 kWh" should be a power in kW.

## 5. Concerns raised at intake

None: standard review.

## 6. References

All 40 records match. [33] supports its use; [36] and [18] support theirs at abstract level; [15] in part. [3], [27], [29], [30], [31], [32], [35] and [38] could not be read well enough to judge. [30], a paper on CVD silica film roughening, is an unusual source for fused silica Raman bands, and [29] appears to concern solutions, so both are worth checking.

## 7. Methods

Sound: stated laser settings, per-area resistivity table, long cycling with rate recovery, several techniques used together. Gaps: single-reference XRD matching, no composition balance, no precursor baselines, uncertainty without spread or geometry, inconsistent impedance table (R3 appears only at 60 cycles, F-05), no data availability statement.

## 8. What would settle the open questions

1. Rietveld refinement of 1, 4 and 6 µJ films, with candidate phases and detection limits.
2. Ti:Nb by ICP or standards-based EDX on each film and on the residual powder.
3. 4 and 6 µJ films at identical speed, focus and area.
4. CV and cycling of the unirradiated mixture, with mass loading and replicate cells.
5. Stated four-point-probe correction, per-area thickness.
6. Raman and EDX line scans across several cross-sections.

No Critical findings exist; items 1 and 2 would resolve the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: confined powder-bed fs technique sinters TNO films | established |
| B-04: 1 µJ product is Ti2Nb10O29 | established in part |
| B-05: Ti2Nb10O29:TiO2 composite | established in part |
| C-04: 4 µJ gives TiNb2O7 with Nb-enriched contribution | established in part |
| C-08: phase-pure TiNb2O7 at high energy | established in part |
| D-01: melt, transfer, re-solidification mechanism (proposed) | established |
| E-02: conductivity above literature values | established |
| F-02: reversible lithiation and long-term activity | established |
| G-01: phases and morphologies set by pulse energy | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | confined powder-bed fs-laser technique | 1 | Supported |  | High |
| A-02 | energies quoted before the lens | 1 | Supported |  | High |
| A-03 | three regimes by eye | 1 | Supported |  | High |
| A-04 | blue colour and reduced niobium | 1 | Partially Supported | Minor | Medium |
| B-01 | droplets indicate melting | 1 | Supported |  | High |
| B-02 | thickness below 20 µm | 1 | Unsupported | Minor | High |
| B-03 | Ti:Nb = 1:5 at 1 µJ | 2 | Partially Supported | Minor | Medium |
| B-04 | XRD identifies Ti2Nb10O29 | 2 | Partially Supported | Major | Medium |
| B-05 | Ti2Nb10O29:TiO2 composite formed by the laser | 2 | Partially Supported | Major | Medium |
| B-06 | anatase comes from recovery | 2 | Unsupported | Minor | Medium |
| B-07 | rutile in the 1 µJ material | 2 | Unsupported | Minor | High |
| B-08 | sharp reflections imply large grains | 1 | Supported |  | Medium |
| C-01 | 4 µJ thickness 8.5 ± 1.0 µm | 1 | Supported |  | High |
| C-02 | no Nb or Ti depth gradient | 1 | Supported |  | Medium |
| C-03 | Ti:Nb = 1:4 at 4 µJ | 2 | Supported |  | Medium |
| C-04 | TiNb2O7 layers with a Nb-enriched contribution | 2 | Partially Supported | Major | Medium |
| C-05 | layered structure | 2 | Partially Supported | Minor | Medium |
| C-06 | quality lost on enlarging the area | 1 | Unsupported | Minor | High |
| C-07 | no detectable secondary phases at 6 µJ | 2 | Partially Supported | Minor | Medium |
| C-08 | phase-pure TiNb2O7 | 2 | Partially Supported | Major | Medium |
| D-01 | melting, transfer, re-solidification | 2 | Supported |  | Medium |
| D-02 | complete Ti diffusion at 4 µJ | 2 | Partially Supported | Minor | Medium |
| D-03 | congruent temperatures and precursor ratio | 1 | Unsupported | Minor | Medium |
| D-04 | broader reflections mean smaller crystallites | 2 | Unsupported | Minor | High |
| D-05 | energy efficiency | 2 | Unsupported | Minor | Medium |
| E-01 | resistivity of the 4 µJ layers | 2 | Partially Supported | Minor | High |
| E-02 | conductivity above the literature | 2 | Supported |  | Medium |
| E-03 | 6 µJ films more resistive | 1 | Supported |  | High |
| E-04 | conductivity consistent with reduced species | 2 | Supported |  | Medium |
| F-01 | redox features consistent with TNO | 2 | Partially Supported | Minor | Low |
| F-02 | reversible lithiation and long-term activity | 1 | Supported |  | High |
| F-03 | rate losses are kinetic | 2 | Supported |  | High |
| F-04 | what governs ageing | 2 | Partially Supported | Minor | Medium |
| F-05 | R3 added after cycling | 1 | Contradicted | Minor | High |
| F-06 | sufficient performance as an electrode | 2 | Partially Supported | Minor | High |
| G-01 | phases and morphologies set by pulse energy | 2 | Supported |  | Medium |
| G-02 | potential as a rapid route | 2 | Supported |  | Medium |
| G-03 | usable for annealing or polishing | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Griffith et al., JACS 141, 16706 (2019), doi:10.1021/jacs.9b06669 | full_text | confirmed |
| C-002 | Inada et al. (2019), doi:10.1111/ijac.13058 | abstract | confirmed |
| C-003 | Napruszewska et al., Nanomaterials 14, 1130 (2024), doi:10.3390/nano14131130 | full_text | confirmed |
| C-004 | Griffith et al., Chem. Mater. 33, 4 (2021), doi:10.1021/acs.chemmater.0c02955 | full_text | confirmed |
| C-005 | Voskanyan et al. (2020), doi:10.1021/acs.chemmater.0c01553 | abstract | confirmed |
| C-006 | Lin et al. (2015), doi:10.1038/srep17836 | abstract | confirmed |
| C-007 | Sieffert et al. (2025), doi:10.1021/acs.chemmater.5c00387 | abstract | unverified |
| C-008 | Sotillo et al. (2022), doi:10.1016/j.matdes.2022.111346 | abstract | confirmed |
| C-009 | Choi et al. (2017), doi:10.1515/amm-2017-0152 | abstract | unverified |
| C-010 | Ojeda et al. (2003), doi:10.1103/PhysRevB.67.245416 | abstract | unverified |
| C-011 | Jehng and Wachs (1991), doi:10.1002/jrs.1250220207 | abstract | confirmed |
| C-012 | Ding et al. (2020), doi:10.1016/j.jmatprotec.2019.116357 | metadata | unverified |
| C-013 | Liu et al. (2023), doi:10.1016/j.ceramint.2023.06.311 | metadata | unverified |
| C-014 | Smits (1958), doi:10.1002/j.1538-7305.1958.tb03883.x | abstract | confirmed |
| C-015 | Toby (2006), doi:10.1154/1.2179804 | none | removed |
| C-016 | Escobar-Alarcón et al. (1999), doi:10.1016/S0169-4332(98)00486-3 | metadata | unverified |

## Appendix C: Limits of this review

- Publisher and many repository hosts were unreachable, so [3], [15], [18], [27], [29]-[32], [35], [36], [38] were read at abstract or metadata level or not at all.
- Smits (1958) on probe corrections was read as an abstract only; the 1.33 factor is this review's own calculation, for a centred array parallel to an edge.
- Peak positions and heights were read from figure images; raw data are not available.
- The reference patterns (PDF cards) were not opened; reference-line comparisons rely on the figures.
- Statements that rest on unverified judgement of field practice are marked as such in the methods file.
