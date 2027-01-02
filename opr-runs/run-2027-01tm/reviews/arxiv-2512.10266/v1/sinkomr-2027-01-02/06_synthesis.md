# Review of "Defects Engineering of ZrTe5 for Stabilizing Ideal Topological States"

| | |
|---|---|
| Paper | arXiv:2512.10266v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper combines point-defect and strain calculations for ZrTe5 with resistivity ratios of crystals grown from Te flux at five Zr:Te ratios (one previously published). It concludes that Zr interstitials and Te vacancies set the Fermi level, that defect density sets the topological phase, and that a higher Te/Zr ratio suppresses defects and stabilizes a nearly ideal weak topological insulator. The calculations give a plausible picture of Zr-rich versus Te-rich growth, but the experimental confirmation does not stand: the only data are normalized resistivity curves, which do not measure defects, carriers or topology, and the ratio falls at the highest flux ratio although the text calls the rise monotonic. The single most important reason is that no defect density, carrier density, gap or topology is measured on any crystal. In addition, a simple estimate shows that ratios from 25 to 400 change the Te chemical potential by only a few meV at a given temperature, so the calculation as presented gives no reason to expect the series to differ in defect density.

**In plain language.** The authors say that growing this crystal with more tellurium removes flaws and makes it behave in an ideal way. Their measurements show that the electrical resistance rises more on cooling for most of the tellurium-rich samples, but not for the richest one. Resistance alone cannot tell how many flaws there are or which kind of material state the crystal is in.

## 2. What the paper establishes

- The sample-dependence problem is real (A-01), and bulk gaps reported by experiment are well below the calculated ideal values (C-11).
- Crystals at five flux ratios are shown, one previously published (D-01).
- Within the calculation, Zr interstitials are much costlier to form under Te-rich than under Zr-rich conditions (B-05). This agrees in direction with STM work finding Zr intercalants only in vapour-grown samples [C-003].
- PBE and HSE gap-versus-strain curves, shown side by side, make the functional dependence of the topology visible (C-03; the WTI part of C-04 holds for the unstated structure used). In the model, the densest vacancy cell is STI and the ideal cell WTI (C-06, in part).
- Within the calculation, the five defects lower the gap (C-10), most compress the lattice (C-01), and the zigzag-site vacancy is the one assigned STI (C-05).
- The proposal to tune high-ratio crystals with strain is reasonable and rests on published experiments (D-09).

## 3. Main problems

### 3.1 Critical

#### I-1: The experiment does not confirm defect suppression or a nearly ideal weak topological insulator (D-04, D-10, D-02, D-03)

The evidence is ρ_T/ρ_300K for five crystals, one per ratio (Fig. 4c,d), read as 6.2, 9.7, 15.0, 19.6 and 18.4 (±0.3) at ρ(2K) for ratios 25, 50, 200, 300 and 400. The text's "increases monotonically" is contradicted by the last point (D-03). There are no absolute resistivities, Hall data, composition or defect measurements, replicates, or any probe of the gap or topology. Source purity, growth temperature, growth recipe (none is stated, and the 1:300 crystal was published earlier) and crystal-to-crystal scatter are alternative causes that nothing excludes; one flux study names source purity as the most important growth parameter for reaching very low carrier density [C-005]. The practical strategy in the conclusion rests on this confirmation (D-10). Resolution: a replicated ratio series from one source batch and temperature programme, with Hall data, composition or STM, and a gap or topology probe.

### 3.2 Major

#### I-2: The tested flux ratios hardly change the chemical potential (D-05)

*Calculation (ideal solution).* Taking the initial melt composition, Δμ_Te = kT ln(0.9975/0.9615) = 2.3-3.0 meV for T = 733-933 K, and Δμ_Zr = -5Δμ_Te = -12 to -15 meV at equilibrium with ZrTe5. At fixed temperature this lowers the Zr-interstitial concentration by about 17 % and the neutral Te-vacancy concentration by about 4 %, against a 2.7 eV span in Zr formation energy between the paper's limits. The figure is generous, because a melt saturated with ZrTe5 has the same composition at a given temperature whatever the starting ratio. A ratio effect through growth temperature or kinetics is possible but is not what the paper calculates. STM also finds Te vacancies no rarer in flux than in vapour-grown crystals, for the chain site it sees [C-003]. The narrower statement that Te-rich growth beats Zr-rich conditions survives.

#### I-3: The Fermi-level statement is not demonstrated in the available material (B-02)

No charge-neutrality solution, concentration or Fermi level appears in the main text, and dominance rests on the unavailable Fig. S4. The zigzag-vacancy acceptor also differs from the usual donor description of Te vacancies [C-004]. STM identifies vacancies in the top surface chains, and supports electron doping by intercalated Zr [C-003]. This verdict is Cannot Evaluate, not a finding that the claim is wrong.

#### I-4: Topological assignments are not secured (C-04, C-07)

No Z2 invariants are shown. PBE and HSE disagree for the ideal crystal by about 1.1 % in strain. Within the model the densest vacancy cell is STI (Fig. 3c), but the threshold density is not located (C-06). No sample's defect density and topology are measured together. The two densities assigned STI are about 0.25 and 0.33 vacancies per unit cell: 50-65 times the STM count for chain-site vacancies at the surface [C-003], several times the bulk X-ray values for flux crystals, but comparable to those for Te-deficient vapour-grown crystals (3-4 % on each of two Te sites) [C-004]. Experiments on ZrTe5 report both STI [C-010, C-021] and WTI [C-009, C-013].

#### I-5: The four-phase explanation is not shown (C-08, C-09)

The paper attributes phase (ii), an electron-doped STI, to a high defect density with Zr interstitials dominant, but its one Zr_i1+ cell has no a-axis compression (Fig. 3a) and is a weak TI (Fig. 3c), and no mixed-defect or higher-density cell is calculated. No concentrations or Fermi levels are computed for any of the four combinations.

## 4. Minor and cosmetic points

- A-02: reference [33] does not state the category it is listed under.
- A-03: reference [45] is a study of AlN, not ZrTe5.
- A-04: partial growth strategies are already documented.
- B-01, C-02: the Supporting Information is not available.
- B-03, B-04: the two-electron picture and the charge-density plot are qualitative; no site charges are given.
- B-06 (cosmetic): the Fig. 1 caption swaps the colours of Te_z and Te_a.
- C-06: the vacancy density at which the model turns STI is not located; Fig. 3d draws the boundary where the sampled gap is still 0.010 eV.
- D-06: two of the five cited flux studies report electron-type low-temperature transport.
- D-07: residual holes are seen in one 1:300 crystal; "unavoidable" is not shown.
- D-08: the iodine evidence is from polycrystals made by solid-state reaction.
- References [26]/[50], [27]/[53], [29]/[39] and [30]/[51] are duplicates; [36] could not be found at the volume and article number given [C-024]; [54]'s author is printed "Mille"; Fig. 4b labels the vacancy V_Te2; the text cites Fig. 4(b),(c) for panels (c),(d).

## 6. References

[32], [44], [46], [47], [49], [55] support their uses; [35], [37], [38] in part. [33] and [53] report low-temperature electrons where they are cited for hole doping; [51] (hole carriers, but no growth method in the preprint) and [52] support that use only in part; [54] supports in part; [45] does not concern the subject. The remaining background references were record-checked at most.

## 7. Methods

Broad defect-configuration coverage and a PBE/HSE comparison are strengths; the use of a resistivity ratio avoids geometric-factor errors. Gaps: computational settings and neutrality analysis (Topic 1), invariants (Topic 2), growth documentation and replicates (Topic 3), absolute resistivity and Hall data (Topic 4), no quantitative theory-experiment comparison (Topic 5), no SI or data (Topic 6).

## 8. What would settle the open questions

Smallest set resolving the Critical findings (first two):
1. A replicated flux-ratio series at fixed purity and temperature programme, with absolute ρ(T) and Hall density.
2. Defect densities (STM or composition) on the same crystals, and a gap or topology probe.
3. Self-consistent E_F and concentrations against μ and growth temperature.
4. Z2 invariants for each pristine-strained and defective cell.
5. Posting the Supporting Information.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: defect competition governs the Fermi level | not established |
| C-04: HSE gives ideal ZrTe5 as a WTI | established in part |
| C-07: defect density determines topological phase | established in part |
| D-04: resistivity confirms suppression and nearly ideal WTI | not established |
| D-05: higher Te/Zr ratio suppresses defects | established in part |
| D-10: clear strategy for stabilized states | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Reports conflict; samples differ | 1 | Supported | none | High |
| A-02 | Four reported phases | 1 | Partially Supported | Minor | Medium |
| A-03 | Defects explain CVT vs flux | 1 | Partially Supported | Minor | High |
| A-04 | No strategy established | 2 | Partially Supported | Minor | Medium |
| B-01 | All intrinsic defects calculated | 1 | Cannot Evaluate | Minor | High |
| B-02 | Competition governs Fermi level | 2 | Cannot Evaluate | Major | Medium |
| B-03 | Vacancy acceptor via p filling | 2 | Partially Supported | Minor | Medium |
| B-04 | Te_z loses charge | 2 | Unsupported | Minor | Medium |
| B-05 | Zr-rich vs Te-rich ordering | 1 | Supported | none | Medium |
| B-06 | Fig. 1 colour key | 1 | Contradicted | Cosmetic | High |
| C-01 | Defects compress lattice | 1 | Supported | none | Medium |
| C-02 | a-axis most sensitive | 1 | Cannot Evaluate | Minor | High |
| C-03 | PBE STI gap grows | 1 | Supported | none | High |
| C-04 | HSE: WTI | 2 | Partially Supported | Major | Medium |
| C-05 | V_Tez most effective | 2 | Supported | none | Medium |
| C-06 | Density drives STI | 2 | Partially Supported | Minor | Medium |
| C-07 | Density determines phase | 2 | Partially Supported | Major | Medium |
| C-08 | Phase (ii) from Zr_i | 2 | Unsupported | Major | Medium |
| C-09 | Unified explanation | 2 | Unsupported | Major | Medium |
| C-10 | Defects lower gap | 1 | Supported | none | Medium |
| C-11 | Experimental gaps smaller | 1 | Supported | none | Medium |
| D-01 | Five samples synthesized | 1 | Supported | none | Medium |
| D-02 | Systematic resistivity rise | 1 | Partially Supported | Major | High |
| D-03 | Monotonic ratio | 1 | Contradicted | Major | High |
| D-04 | Confirms suppression and WTI | 2 | Unsupported | Critical | High |
| D-05 | Ratio suppresses defects | 2 | Partially Supported | Major | High |
| D-06 | Flux samples hole-doped | 1 | Partially Supported | Minor | High |
| D-07 | Hole pockets unavoidable | 2 | Partially Supported | Minor | Medium |
| D-08 | Iodine doping route | 2 | Partially Supported | Minor | High |
| D-09 | Strain route to STI | 1 | Supported | none | Medium |
| D-10 | Clear practical strategy | 2 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Freysoldt et al., Rev. Mod. Phys. 2014 | abstract | confirmed |
| C-002 | Fu and Kane, Phys. Rev. B 2007 | full text | confirmed |
| C-003 | Salzmann et al., Phys. Rev. Materials 2020 | full text | confirmed |
| C-004 | Shahi et al., Phys. Rev. X 2018 | full text | confirmed |
| C-005 | Mutch et al., arXiv:2101.02681 2021 | full text | confirmed |
| C-006 | Galeski et al., Nat. Commun. 2021 | full text | confirmed |
| C-007 | Tang et al., Nature 2019 | full text | confirmed |
| C-008 | Xing et al., Nat. Commun. 2024 | full text | confirmed |
| C-009 | Xiong et al., Phys. Rev. B 2017 | full text | confirmed |
| C-010 | Jiang et al., Phys. Rev. Lett. 2020 | full text | confirmed |
| C-011 | Chen et al., Proc. Natl. Acad. Sci. 2017 | full text | confirmed |
| C-012 | Wu et al., Phys. Rev. X 2016 | full text | confirmed |
| C-013 | Zhang et al., Nat. Commun. 2021 | full text | confirmed |
| C-014 | Cheng et al., Phys. Rev. Mater. 2020 | abstract | confirmed |
| C-015 | Miller et al., Phys. Rev. Appl. 2018 | full text | confirmed |
| C-016 | Jo et al., Phys. Rev. B 2024 | full text | confirmed |
| C-017 | Mutch et al., Sci. Adv. 2019 | full text | confirmed |
| C-018 | Liang et al., Nat. Phys. 2018 | full text | confirmed |
| C-019 | Peterson et al., Adv. Phys. Res. 2025 | full text | confirmed |
| C-020 | Li et al., Nat. Phys. 2016 | full text | confirmed |
| C-021 | Manzoni et al., Phys. Rev. Lett. 2016 | full text | confirmed |
| C-022 | Wang et al., Nat. Commun. 2021 | full text | confirmed |
| C-023 | Zhang et al., Nat. Commun. 2017 | full text | confirmed |
| C-024 | Wang et al., AIP Adv. 2018 | abstract | confirmed |

## Appendix C: Limits of this review

- The Supporting Information (method, Figs. S1-S5, Table S1) was not available; no calculation could be checked beyond the main-text figures.
- Several sources were read as arXiv preprints or repository manuscripts, not published versions, including those behind D-06 and C-07.
- Many of the paper's background references were not opened or only record-checked; no finding rests on them.
- Values from plots carry reading uncertainties. The chemical-potential estimate assumes an ideal Te-rich liquid at equilibrium; growth temperatures for this paper's crystals are unstated (range taken from cited recipes).
