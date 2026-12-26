# Review of "Vanadium superconducting microwave resonators on silicon wafers"

| | |
|---|---|
| Paper | arXiv:2607.00809v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares four sputtered vanadium film stacks on silicon, with and without a 5 nm Nb buffer and a 5 nm Ta cap, through structure, transport, surface chemistry and 16 coplanar-waveguide resonators at 10 mK. The central experimental results hold: the Nb buffer improves orientation uniformity yet raises the photon-number-independent loss, and the Ta cap lowers it, consistently in both wafer pairs. What is not shown is where that loss sits and what causes it. Attributing it to the V surface assumes the cap does nothing but cover that surface, and the oxide account goes further than the data for grain boundaries in the bulk.

**In plain language.** The authors built microwave circuits from vanadium in four slightly different ways and measured how much energy each loses. Adding a thin tantalum layer on top reduces the loss, and adding a thin niobium layer underneath increases it, even though the crystals look better ordered. These comparisons are solid for the chips made. The explanation in terms of vanadium oxides or hydrogen is a reasonable guess that has not been tested.

## 2. What the paper establishes

- The Nb buffer narrows the V 011 rocking curve from 13.24 to 4.25 deg and gives visibly finer grains (A-01, A-02), with lower Tc and RRR (B-02).
- With the same capping, the buffered devices have lower Qint at every power and larger δother in all four resonators (D-03); the better-ordered film is lossier (E-02).
- The Ta cap lowers δother in all eight resonator pairs (D-02): 2.03 to 0.77e-6 without buffer, 2.74 to 1.94e-6 with it.
- The V devices show much weaker power dependence than α-Ta and Nb resonators of the same design (D-06), and far larger δother than α-Ta (D-10); both comparisons match the source.
- Exposed V carries mixed oxides; Ta surfaces are mainly Ta2O5; BHF removes the Si oxide (C-04 to C-06).

Methods done well: one resonator design and package across all stacks, four resonators per chip with repeated sweeps, a full table of fit parameters, and XPS timed to the air exposure of a cooldown.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The loss removed by the Ta cap is not localised to the V surface (D-01)

Uncapped devices are about 93–95 % non-TLS at single photons, and the cap removes 0.8–1.3e-6 of δother, more than the whole fitted TLS term (0.16–0.25e-6). If the cap only replaces the surface, the claim follows. But a cap can also block hydrogen or oxygen from entering the film during BHF and processing, a bulk effect, and the paper itself proposes hydrides from BHF as a loss source. No geometry series, hydrogen profile or other measurement separates the two. That the cap, deposited without breaking vacuum, changes only the top surface is the strongest reply; it does not cover species that enter through an exposed surface and act inside the film. Established: uncapped V resonators lose mainly through a power-independent channel that a Ta cap reduces.

#### I-2: Oxides at grain boundaries in the bulk are not shown (C-03, E-05)

XPS sees only the outer few nm. EDS (Fig. 5, capped devices only) shows oxygen decaying from the surface, with no chemical state and no visible grain-boundary decoration. The profile indicates entry from the top but cannot tell grain-boundary from lattice diffusion, or oxide from dissolved oxygen. The Nb precedent the paper cites saw boundary oxide by EELS in one HiPIMS film with gaps at its boundaries, not in its sputtered film [C-012, preprint]. Surface oxides stand as a candidate loss source; the abstract's statement that the measurements suggest oxides at "grain boundaries in bulk regions" does not.

## 4. Minor and cosmetic points

- C-02: oxygen is enriched below the capped surface, but falls to about 2–5 at.% by 50 nm and near zero deeper, so "substantial" oxygen beyond 50 nm is not shown; no detection limit is given.
- E-01, E-04: "in the bulk" and grain boundaries as dominant contributor are untested.
- E-06: hydrides are untested; hydrogen uptake in Ta was reported after 3 min or more in 10 vol% HF, harsher than used here [C-003], and Nb resonators etched 20 min in BOE showed no added power-independent loss [C-002]; ref. [71] concerns high-pressure phases [C-006].
- D-05: the TLS increase with the cap is consistent in sign but loosely fitted; same-design α-Ta with Ta oxide had far larger FδTLS [C-001].
- D-08, D-09: fit errors exceed 3 % for some resonators; averaged errors omit resonator spread; (0.249 ± 0.156)e-6 computes to ± 0.136 by the rule that gives the other three.
- D-11, B-03: kinetic-inductance and scattering explanations are plausible, not isolated.
- C-01: "no significant interdiffusion" needs metal maps. C-07: "completely useless" is stronger than unchanged area fractions show.
- D-04 (note): in loss units the cap's effect on power dependence is 1.4–1.7 times, not the 3–6 times that Q differences suggest.
- A-03: "V 001" is forbidden in bcc; the 61 deg peak is V 002.
- E-03: a "not" appears to be missing from "improved structural ordering of the V films dominantly mitigate loss".
- B-04: the main panel of Fig. 3(a) carries the inset's temperature labels.

![Fig. 3(a) with main-panel axis reading 4.8 to 5.4 K](figures/fig3a_axis.png)

*The main panel's axis repeats the inset's, although its curves reach the 300 K resistances of Table I. From Fig. 3(a) of Fujita et al., arXiv:2607.00809v1; cropped and resized.*

- References [32]/[62] and [9]/[65] are duplicates.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Ref. 27 supports the numbers taken from it (read as preprint). Refs. 22 and 29 support the hydride mechanism in Nb and Ta. Refs. 23, 35, 66 and 71 support narrower statements than those attached to them. Ref. 72 could not be read. Refs. 67 to 70 and the introduction's literature were not examined for content.

## 7. Methods

Loss extraction and the matched-design comparison are sound. Gaps: one wafer per structure (two pairs agree for each effect), no participation-ratio series, loosely constrained TLS parameters, light-element EDS without detection limit or control, no data availability statement.

## 8. What would settle the open questions

1. Hydrogen and oxygen depth profiles (SIMS) on capped and uncapped films, with and without BHF. With item 2, this addresses I-1.
2. Conductor-width or trench series on capped and uncapped stacks.
3. STEM-EELS or atom-probe tomography across grain boundaries (I-2).
4. A repeat deposition of each stack.
5. Loss after controlled surface oxidation or anneal.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: better orientation uniformity with Nb | established |
| A-02: smaller grains with Nb | established |
| D-01: V-surface loss is mainly non-TLS | established in part |
| D-02: Ta cap mitigates it | established |
| D-03: Nb buffer gives lower Qint, higher non-TLS loss | established |
| E-02: ordering does not dominate loss | established |
| E-05: V oxides at surfaces and boundaries as origin | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Nb buffer improves orientation uniformity | 2 | Supported | none | High |
| A-02 | Nb buffer gives smaller grains | 1 | Supported | none | Medium |
| A-03 | V 001 peak in Si/V | 1 | Partially Supported | Cosmetic | High |
| A-04 | Buffer suppresses roughness | 1 | Supported | none | Medium |
| B-01 | Tc near bulk | 1 | Supported | none | High |
| B-02 | Buffer lowers Tc and RRR | 1 | Supported | none | High |
| B-03 | Scattering explains Tc, RRR drop | 1 | Partially Supported | Minor | Medium |
| B-04 | Fig. 3(a) spans 3–300 K | 1 | Contradicted | Cosmetic | High |
| C-01 | No significant interdiffusion | 1 | Partially Supported | Minor | Medium |
| C-02 | Interior oxygen beyond 50 nm | 2 | Partially Supported | Minor | Medium |
| C-03 | Grain-boundary V oxides | 2 | Unsupported | Major | Medium |
| C-04 | Mixed V surface oxides | 1 | Supported | none | High |
| C-05 | Ta2O5 above 70 % | 1 | Supported | none | High |
| C-06 | BHF removes SiO2 | 1 | Supported | none | High |
| C-07 | BHF useless on Ta oxide | 1 | Partially Supported | Minor | Medium |
| D-01 | V-surface loss is non-TLS | 2 | Partially Supported | Major | Medium |
| D-02 | Ta cap mitigates it | 2 | Supported | none | Medium |
| D-03 | Buffer: lower Qint, higher non-TLS | 2 | Supported | none | High |
| D-04 | Cap raises TLS share | 2 | Supported | none | Medium |
| D-05 | Cap raises TLS via Ta oxide | 2 | Partially Supported | Minor | Medium |
| D-06 | Smaller TLS share than Ta, Nb | 2 | Supported | none | High |
| D-07 | Trends hold on resonators 2–4 | 1 | Supported | none | High |
| D-08 | Fit uncertainty below 3 % | 1 | Partially Supported | Minor | High |
| D-09 | Averaged TLS values | 1 | Partially Supported | Minor | High |
| D-10 | δother well above α-Ta | 1 | Supported | none | High |
| D-11 | Buffer raises kinetic inductance | 1 | Partially Supported | Minor | Medium |
| E-01 | Buffer adds loss in the bulk | 2 | Unsupported | Minor | Medium |
| E-02 | Ordering does not dominate loss | 2 | Supported | none | Medium |
| E-03 | Ordering 'dominantly mitigates' loss | 1 | Contradicted | Cosmetic | High |
| E-04 | Grain boundaries dominate added loss | 2 | Unsupported | Minor | High |
| E-05 | V oxides at surfaces and boundaries | 2 | Partially Supported | Major | Medium |
| E-06 | V hydrides plausible | 2 | Unsupported | Minor | Medium |
| E-07 | Loss sources in bulk or edges | 1 | Supported | none | Medium |
| E-08 | V losses underexplored | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Urade 2024 | full_text | confirmed |
| C-002 | Torres-Castanedo 2024 | full_text | confirmed |
| C-003 | Lozano 2025 | abstract | confirmed |
| C-004 | Crowley 2023 | full_text | confirmed |
| C-005 | Bharadwaja 2009 | abstract | confirmed |
| C-006 | Li and Peng 2017 | abstract | confirmed |
| C-007 | Pan and Yu 2022 | metadata | unverified |
| C-008 | Luo 2011 | abstract | confirmed |
| C-009 | Sung 2026 | abstract | confirmed |
| C-010 | Jones 2023 | abstract | confirmed |
| C-011 | McRae 2020 | full_text | confirmed |
| C-012 | Premkumar 2021 | full_text | confirmed |

## Appendix C: Limits of this review

- Published versions of refs. 27, 22, 29, 26, 23 and 35 were not opened; preprints were read, several only in part.
- Ref. 72 was not read; refs. [40]–[51], [57]–[60], [67]–[70] were not opened for content.
- No raw data are available. Values read from plots carry the stated reading errors.
- Oxygen values read from Fig. 5 carry about ±2 at.%.
- The novelty statement (E-08) rests on a brief search.
- Core-checklist benchmark papers were not re-verified in this run.
