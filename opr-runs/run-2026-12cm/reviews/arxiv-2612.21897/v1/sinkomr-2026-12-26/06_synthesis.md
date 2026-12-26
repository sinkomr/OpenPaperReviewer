# Review of "Confined Space Annealing for high grade epitaxial MoSe$_2$ grown on hBN"

| | |
|---|---|
| Paper | arXiv:2612.21897v1 |
| Notices on the paper | none found on https://arxiv.org/abs/2612.21897v1 |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares post-growth treatments of MBE-grown MoSe2 on hBN and proposes confined-space annealing (CSA): two Se-capped pieces face to face, 5 minutes at 800 °C in a tube furnace. The data show that CSA gives much brighter 10 K photoluminescence than the as-grown, open-annealed or crucible-annealed pieces, with resolved lines and best spots near 12 meV. They do not show that CSA matches annealing in Se flux (linewidths are about 1.5 times broader in the direct comparison), that it forms continuous layers, or that it removes chalcogen vacancies, which were never measured. The most important limitation is that each condition is one piece: two CSA pieces made with the same stated recipe differ threefold in mean intensity (the paper does not say whether the two series were measured with the same settings).

**In plain language.** The authors found a short, simple heating step that makes their atom-thin films glow much more strongly than without it. The older, longer method still gives sharper light. The claims about removing missing-atom defects and saving resources are reasonable ideas that were not directly measured.

## 2. What the paper establishes

- CSA is an ex situ anneal with no external chalcogen flux (A-01).
- Treatments of pieces from one growth give the mean PL ordering as grown ≈ open < crucible < CSA < in flux (C-03); CSA is about nine times brighter than open annealing.
- Exciton and trion assignment is standard (C-01), and intensity depends strongly on the hBN flake (C-02).
- CSA on hBN yields bright monolayers with best-spot linewidths near 12 meV (F-01, D-04).
- Among five temperatures, both 800 °C CSA pieces are the brightest (D-07).
- Grain structure looks similar for unannealed, crucible and in-flux pieces (B-02), with about 30 % bare hBN (B-01).
- The design is a clear strength: a ladder of increasing confinement, a temperature series, and every measured spot plotted rather than only the best.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Comparable to in situ annealing" goes further than the comparison (C-06)

In Fig. 3, the one direct comparison, CSA has 0.67 times the mean intensity of the in-flux (WAF) piece and a mean FWHM of 15.7 meV against 10.3 meV. Sec. 4.1 itself says CSA "has not yet reached the performance" of WAF; the Conclusions call the two comparable. The supported statement is: same order of intensity, broader lines. Replicate CSA and WAF pieces measured in one run would settle it.

#### I-2: Vacancy mitigation and elimination are inferred from brightness alone (F-05, F-06, A-02)

No vacancy density, stoichiometry, pressure or Se loss is measured. PL can also rise with larger islands, fewer boundaries, a different doping level or a more favourable hBN thickness; the ninefold gain over open annealing suggests a real material change without identifying it. The PL–vacancy link in the cited work is qualitative and for different crystals [C-004]. STM/STEM or XPS on the same set of pieces would decide it.

#### I-3: Merging is seen in one image, and the layer is not continuous (B-05)

Fig. 2a shows larger, partly joined islands than the other panels, with bare hBN still visible (about 17–31 % by reviewer thresholds). There is one image per condition, no open-annealed image and no size statistics. A reviewer estimate of mean chord length is 1.2–1.4 times longer for CSA than for the next panel at thresholds of 0.9–1.3 nm. Island statistics from several images and pieces are needed.

#### I-4: Time and resource savings are not accounted like for like (E-01, E-02)

Five minutes is the dwell at temperature. The ramp alone at 50 °C/min is about 16 minutes, and pump-down, cooling and handling are not given; nor are the WAF overheads. The reference step is 1.5 h in Sec. 2.2.1 and Sec. 5 but "roughly two hours" in the Conclusions. No Se or liquid-nitrogen consumption is reported. From the recipes, the 0.55 µm cap is about 5.5 times less Se than the ≈3 µm equivalent supplied during WAF at the sample (about 5 times if the flux is taken as 4.5 × 400 nm/h); what the cell consumes is not given. A table of total time and consumables would close this.

#### I-5: Trion strength is read as crystalline quality (C-07)

Sec. 5 takes the strong CSA trion line as a sign of low defect density, comparable to WAF. The trion-to-neutral weight is set largely by carrier density [C-002], and the group's earlier study ties it to doping that grows with air exposure [C-001]. In Fig. 4a3, also a CSA 800 °C piece, the neutral peak is the higher one, unlike Fig. 3b4. The argument needs controlled doping, or lifetime and quantum-yield data.

## 4. Minor and cosmetic points

- **Reproducibility (D-01).** 800 °C means are 4168 (Fig. 3c) and 12605 (Fig. 4b). The "nearly an order of magnitude" advantage (6–8 times) falls to 2–3 times with the first piece.
- **Ramp rate (D-06).** "Approximately an order of magnitude" is 12605/2970 = 4.2 in the paper's own Fig. 5.

![Peak intensity and linewidth for 20 and 50 °C/min ramps](figures/fig5_ramp.png)

*Compare the two printed intensity means, 2970 and 12605. From Fig. 5 of Knap et al., arXiv:2612.21897v1; CC BY 4.0; the embedded image, unchanged.*

- **FWHM versus temperature (D-02, D-03).** 800 °C (15.1 meV) is narrower than 750 °C (16.1 meV). The brightness–linewidth trend is shown only through point opacity.
- **WAF optimum (D-05).** WAF temperature was not varied here.
- **Linewidth (C-05).** Crucible annealing (13.5 meV) is narrower than CSA (15.7 meV).
- **PL as vacancy indicator (C-08); annealing alone (C-04).** Open annealing and as-grown ranges overlap.
- **Intensity processing.** Background handling is not stated; in Fig. 4a the example neutral peaks at 700, 750, 850 and 900 °C exceed the largest plotted spot by 300–500 counts.
- **Mechanisms (A-03, B-04, E-03, F-02, F-04, F-07).** Sub-micrometre gap, decoration transport, minute-scale optimum, inversion domains, Se droplets and unusual thermal robustness are not tested. Two 550 nm caps start about 1.1 µm apart.
- **Heights (B-03).** The AFM colour scale clips the tallest features, so "no third layer" cannot be checked.
- **Microscopy (F-03).** [45] and [34] used scanning tunneling, not transmission, microscopy.
- **References (F-09).** [31] concerns ion-bombarded PtTe2 and PdTe2; [33]'s abstract concerns transistor doping.
- **Wording.** CSA pressure lacks a unit; "Fig. 3c" is cited for FWHM shown in Fig. 3d.

## 5. Concerns raised at intake

None: standard review.

## 6. References

[38], [39] and [40] were read in full as preprint or manuscript; [34] as a preprint. [38] supports the interference statement and also reports that the trion ratio signals doping. [35] supports the confinement principle (abstract). [47] supports a defect dependence of trion quantum yield, not of the trion/exciton ratio. [31] does not support its use; [33] could not be judged; [26] could not be read beyond its abstract; [36] supports the principle in a different material.

## 7. Methods

The treatment ladder and the plotting of all spots are sound. Gaps: one piece per condition; no interference or coverage correction; undescribed intensity extraction; one AFM image per condition; confinement, Se inventory and contact not separated; no doping control; no time or consumption accounting; no data statement.

## 8. What would settle the open questions

1. Two or three independent pieces each of as-grown, open, CSA and WAF, measured in one run with background subtraction and interference correction.
2. Vacancy and composition measurement (STM/STEM or XPS) on the same set.
3. AFM island statistics over several areas.
4. CSA dwell-time series, CSA with an uncapped partner, WAF temperature and time series.
5. Total process time, Se mass and liquid-nitrogen volume for both routes.

No finding is Critical; items 1 and 2 address most of the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: bright monolayers, FWHM down to ≈12 meV | established |
| B-05: merging into continuous monolayers | established in part |
| C-06: comparable to in situ annealing | established in part |
| D-07: optimum near 800 °C | established |
| E-01: two hours to five minutes | established in part |
| E-02: much less Se and liquid nitrogen | established in part |
| F-05: mitigates missing chalcogen | established in part |
| F-06: route to eliminate vacancies | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | CSA is ex situ without chalcogen flux | 1 | Supported | — | High |
| A-02 | Confinement builds a Se vapour pressure that fills vacancies | 2 | Partially Supported | Major | Medium |
| A-03 | Sub-micrometre gap | 1 | Unsupported | Minor | Medium |
| B-01 | Area fractions | 1 | Supported | — | Medium |
| B-02 | AG, LV and WAF grain structure similar | 1 | Supported | — | Medium |
| B-03 | No third layer | 1 | Cannot Evaluate | Minor | Medium |
| B-04 | Decorations come from material removed from grains | 2 | Partially Supported | Minor | Medium |
| B-05 | CSA merges grains into continuous monolayers | 2 | Partially Supported | Major | High |
| C-01 | Exciton and trion assignment | 1 | Supported | — | High |
| C-02 | Interference changes PL intensity | 1 | Supported | — | Medium |
| C-03 | PL ordering of the methods | 2 | Supported | — | Medium |
| C-04 | Annealing and Se vapour both instrumental | 2 | Partially Supported | Minor | Medium |
| C-05 | CSA improves on unannealed and vacuum-annealed | 2 | Partially Supported | Minor | High |
| C-06 | CSA quality comparable to in situ annealing | 2 | Partially Supported | Major | High |
| C-07 | Trion strength shows crystalline quality | 2 | Unsupported | Major | High |
| C-08 | PL intensity indicates vacancy density | 2 | Partially Supported | Minor | Medium |
| D-01 | Intensity maximum at 800 °C | 2 | Partially Supported | Minor | High |
| D-02 | FWHM broader at 800 °C | 1 | Partially Supported | Minor | High |
| D-03 | Brighter points are narrower | 1 | Partially Supported | Minor | Medium |
| D-04 | About 12 meV at 800 °C | 1 | Supported | — | High |
| D-05 | Same optimum for CSA and WAF | 2 | Unsupported | Minor | High |
| D-06 | Order-of-magnitude ramp effect | 2 | Contradicted | Minor | High |
| D-07 | Optimum near 800 °C | 2 | Supported | — | Medium |
| E-01 | Processing time cut from two hours to five minutes | 2 | Partially Supported | Major | High |
| E-02 | Vastly less Se and liquid nitrogen | 2 | Partially Supported | Major | Medium |
| E-03 | CSA duration should be minutes | 2 | Unsupported | Minor | High |
| F-01 | Bright, narrow MoSe2 by CSA on hBN | 2 | Supported | — | High |
| F-02 | Unannealed layers dominated by inversion domains | 2 | Unsupported | Minor | High |
| F-03 | Microscopy support from [45], [34] | 1 | Partially Supported | Cosmetic | Medium |
| F-04 | Se droplets enhance mobility | 2 | Unsupported | Minor | Medium |
| F-05 | CSA mitigates missing chalcogen | 3 | Partially Supported | Major | High |
| F-06 | Route to definitively eliminate vacancies | 3 | Partially Supported | Major | High |
| F-07 | More temperature resistant than thought | 2 | Partially Supported | Minor | Medium |
| F-08 | CSA suppresses material loss (citation) | 1 | Supported | — | Medium |
| F-09 | Se-flux annealing references | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Raczyński et al., Photoluminescence efficiency of MBE-grown MoSe2 monolayers featuring narrow excitonic lines and diverse grain structures, J. Lumin. 288, 121576 (2025) | full_text | confirmed |
| C-002 | J. S. Ross et al., Electrical control of neutral and charged excitons in a monolayer semiconductor, Nat. Commun. 4, 1474 (2013) | full_text | confirmed |
| C-003 | B. Kim et al., Free trions with near-unity quantum yield in monolayer MoSe2, ACS Nano 16, 140 (2022) | abstract | confirmed |
| C-004 | M. Mahjouri-Samani et al., Tailoring vacancies far beyond intrinsic levels changes the carrier type and optical response in monolayer MoSe2-x crystals, Nano Lett. 16, 5213 (2016) | full_text | confirmed |
| C-005 | Y. Ma et al., Metallic twin grain boundaries embedded in MoSe2 monolayers grown by molecular beam epitaxy, ACS Nano 11, 5130 (2017) | abstract | confirmed |
| C-006 | J. Kucharek, R. Bożek, W. Pacuski, Molecular beam epitaxy growth of transition metal dichalcogenide (Mo,Mn)Se2 on 2D, 3D and polycrystalline substrates, Mater. Sci. Semicond. Process. 163, 107550 (2023) | full_text | confirmed |
| C-007 | C. Tessarek et al., Confined-space annealing of 2D transition metal dichalcogenides, APL Mater. 13, 061105 (2025) | abstract | confirmed |
| C-008 | L.-M. Lin et al., Ambient confined-space annealing for crystallization enhancement and defect passivation in Sb2S3 thin-film solar cells, Nano-Micro Lett. 18, 359 (2026) | abstract | confirmed |
| C-009 | W.-H. Chen et al., Toward perfect surfaces of transition metal dichalcogenides with ion bombardment and annealing treatment, ACS Appl. Mater. Interfaces 15, 16153 (2023) | abstract | confirmed |
| C-010 | R. Wang et al., Recrystallization of MBE-grown MoS2 monolayers induced by annealing in a chemical vapor deposition furnace, Phys. Status Solidi RRL 17, 2200476 (2023) | abstract | confirmed |
| C-011 | S. Kim, S. Hong, H. Yoo, Control of charge transport properties in molybdenum diselenide field-effect transistors for enhanced noise-margin and inverter characteristics, IEEE Trans. Nanotechnol. 21, 266 (2022) | abstract | confirmed |
| C-012 | W. Pacuski et al., Narrow excitonic lines and large-scale homogeneity of transition-metal dichalcogenide monolayers grown by molecular beam epitaxy on hexagonal boron nitride, Nano Lett. 20, 3058 (2020) | abstract | confirmed |
| C-013 | J. Wierzbowski et al., Direct exciton emission from atomically thin transition metal dichalcogenide heterostructures near the lifetime limit, Sci. Rep. 7, 12383 (2017) | full_text | confirmed |
| C-014 | Correction for "Atomic layer deposition of a MoS2 film" (L. K. Tan et al.), Nanoscale 6, 14002 (2014) | abstract | confirmed |

## Appendix C: Limits of this review

- [26], [31], [32], [33], [35], [36], [45] and [47] were read only as abstracts (publisher pages refused or unreachable; some repository hosts blocked). Findings on [31] rest on its abstract.
- Preprint or manuscript versions were read for [34], [38], [39], [40] and the gate-dependence benchmark.
- Values were read from figures; spot values carry about ±100 counts or ±0.3 meV. AFM coverage and chord lengths are rough estimates from the rendered colour scale, not from raw height data.
- No raw data were available. No supplementary material exists for this paper.
- The core checklist cards are cited by id only; their own sources support no finding here and were not reopened.
- "Citation verification: all" means each source in Appendix B was opened at the access level shown and supports what it is cited for; several were read only as abstracts.
