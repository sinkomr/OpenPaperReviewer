# Review of "Phase-Resolved Electronic Structure of van der Waals ferromagnet Fe5−xGeTe2"

| | |
|---|---|
| Paper | arXiv:2612.13319, v1 (8 Dec 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a cleaved crystal of nominal Fe5GeTe2 contains regions whose Ge 3d core level, Fermi surface and band dispersions are nearly identical to those of a separate bulk Fe4GeTe2 crystal, coexisting with Fe5GeTe2 regions, and that a sharp band of the Fe5GeTe2 regions disappears on warming between about 100 K and 125 K while the Fe4GeTe2-like regions change only by broadening up to 200 K. The spectroscopic identification of Fe4GeTe2-like regions by comparison with a reference crystal is well supported (C-01–C-04), and the loss of the Fe5GeTe2 band is visible in two ramps (D-01). What does not hold as written is the paper's framing: the "first time" claim holds only for the Fe5GeTe2/Fe4GeTe2 distinction, because micro-ARPES of distinct Fe5GeTe2 phases was already reported in the paper's own reference [23] (E-01); that Fe deficiency is accommodated by bulk segregation rather than point disorder is not established, because the crystal's composition was never measured and all three probes are surface-sensitive (E-03); the link of the band change to Fe(1) magnetic ordering rests on temperature coincidence alone (D-06); and the relevance to spin–orbit torques and chiral interactions is not measured (E-04). The single most important reason is that no measurement ties the observed regions to bulk composition or the band change to a magnetic order parameter.

**In plain language.** The authors looked at the surface of one crystal of an iron-based layered magnet with three microscopes and spectroscopes. They found patches that look, electronically, exactly like a related compound with less iron, next to patches of the intended compound. One band in the intended compound disappears when the sample is warmed past about 100–125 K, near a known magnetic change. The patch identification is convincing; the claims that this is how the missing iron is accommodated in the whole crystal, that the band change is caused by magnetic ordering, and that this matters for spintronic devices go beyond what was measured.

## 2. What the paper establishes

- **Two kinds of regions on the cleaved surface.** STM shows smooth and mottled domains (B-01), √3 × √3 R30° order in the smooth region at room temperature (B-02), and nanometre patches with 1 × 1 order next to √3-ordered patches at 4 K (B-03).
- **Fe4GeTe2-like regions identified by a reference crystal.** Micro-XPS maps show two Ge 3d spectral types in different places (C-01). The minority spectrum is almost identical to bulk Fe4GeTe2 (C-02), and so are its Fermi surface and K̄–Γ̄–K̄ dispersion, measured at the same photon energies (C-03). Two independent spectroscopic fingerprints matching a reference compound measured on the same instrument make the identification of Fe4GeTe2-like regions at the ≥10 µm scale sound (C-04). Relatively pure examples of each were found (C-05).
- **A temperature-dependent change in the Fe5GeTe2 regions.** A sharp near-E_F band is resolved at 24–101 K and gone at 125–143 K, across two ramps (D-01), in the range where Fe(1) moments are known to order (D-05). The Fe4GeTe2-domain spectra along Γ̄–K̄ change only by broadening to 200 K, as in Fe3GeTe2 (D-10).
- **Method strengths.** Photon energies, polarizations and resolutions are stated for every panel; the reference crystal is measured with the same apparatus and photon energies; the "purest" regions are disclosed as selected; the authors themselves say that finer temperature steps are needed to identify the mechanism.
- **Caution to the field.** The point that measurements averaging over mixed regions can confuse comparisons is supported (E-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**The "first time" claim (E-01).** Gao et al. ([23], read in full as arXiv:2508.03116v2) report the electronic structures of "two distinct phases of Fe5GeTe2" with 6 eV micro-ARPES of the same 10 × 15 µm² spot size, including domain maps and temperature-dependent spectra. The present paper cites [23] only as background. The new element here is the identification of Fe4GeTe2-like regions by a reference crystal; read in that sense the claim stands; read generally it is contradicted by [23]. Related: Ni et al. [29] (abstract) already report phase separation into an Fe-deficient secondary phase in Fe5GeTe2 (E-02, Minor).

**Segregation as the way Fe deficiency is accommodated (E-03, B-05).** The crystal's Fe content was not measured (Topic 1), so the deficiency to be accommodated is unknown. STM, XPS at hν = 160 eV and ARPES all probe the top slab; the data do not separate bulk Fe4GeTe2 domains from Fe(1) depletion of the cleaved surface (C-04, Topic 3). The nm-scale 1 × 1 patches in STM and the µm-scale photoemission domains are not shown to be the same objects (Topic 6), and a 1 × 1 STM pattern has been assigned elsewhere to all-up (UUU) Fe5GeTe2 with Fe(1) vacancies (Luo et al. [37], full text). Point vacancies are visible in the smooth region (Fig. 1d) and are not excluded. All data come from one crystal of unknown thermal history, which [36] and [29] show governs this behaviour. What would resolve it: composition and XRD of the crystal, cross-sectional STEM-EDS, and STS of the dark patches against an Fe4GeTe2 surface.

**Association with Fe(1)-sublattice ordering (D-06).** The only link is that the band disappears at 100–125 K, where Fe(1) moments order [36]. Kondo-like coherence changes [23], charge-order competition and exchange-splitting-driven Lifshitz transitions [41], a first-order transition near 100 K in quenched crystals [36], and thermal broadening all fall in the same range. No magnetic measurement of this crystal is shown, and the abstract's "Fe(1)-sublattice ordering" is ambiguous because the structural Fe(1) site order is already present at room temperature (Fig. 1e). The abruptness of the change is not resolved with 28–44 K steps (D-02, Minor).

**Fe4GeTe2 "unchanged over the same temperature range" (D-04).** The control was measured along Γ̄–K̄ at 93 eV s-polarized, whereas the Fe5GeTe2 effect was along Γ̄–M̄ at 58 eV p-polarized. Only the narrower statement, that the Γ̄–K̄ spectra change only by broadening, is shown.

**Relevance to spin–orbit torques and chiral interactions (E-04).** No symmetry, spin-texture, SOT, DMI or magnetic measurement is presented; the abstract's conclusion that local stoichiometry and Fe-sublattice organization govern the states from which SOT and chiral interactions emerge is not tested. What is shown is the narrower statement that local Fe stoichiometry changes the surface electronic structure. The design-pathway sentence depends on it (E-05, Minor).

## 4. Minor and cosmetic points

- A-02: absence of contamination asserted without pressure, time-after-cleave or survey spectra.
- B-04: the ≈0.5 Å height difference comes from a histogram that is not shown, at one bias (−40 mV); Luo et al. [37] attribute similar height differences to electronic contrast.
- B-06: the description of Ly et al. [31] could not be checked; its abstract describes two √3 phases, not a 1 × 1 Fe4GeTe2 region.
- B-07: Luo et al. [37] did not draw "similar conclusions"; they assign the 1 × 1 region to UUU Fe5GeTe2.
- D-03: the second ramp is shown as constant-energy maps at different photon energies, and Fig. 3d has no temperature labels.
- D-07: the claim that Stoner exchange splitting develops within ~10 K of T_c is given without derivation; Fe3GeTe2 ARPES [44] already departs from Stoner behaviour.
- D-08: [36] describes the resistivity as nearly temperature-independent above ≈120 K, not as a quadratic-to-linear change.
- D-09, E-07: statements cited to [35] and to [3], [4], [8], [45], [46] could not be checked.
- Transition temperature quoted as T≈100 K (Fig. 3 caption), 100–125 K (text) and 120 K (Fe(1) ordering).
- Cosmetic: "x>5" should read N>5 (F-01); Fig. 2 caption panel letters are wrong for the maps and ARPES panels (F-02); typos ("the the", "dependening", "reveals shows", "to to"); reference [14] (Fe3GeTe2/graphene) is cited for Fe5GeTe2 ferromagnetism at 300 K and for SOT, which it does not address (E-08 stands on [24]); T_C = 310 K is uncited where stated on p.4.
- No data-availability statement.

## 6. References

- Support their use: [44] Xu et al. (full text; Fe3GeTe2 bands barely change except broadening); [24] May et al. (abstract; T_C = 310 K); [29] Ni et al. (abstract; Fe-deficient phase); [41] Wu et al. (abstract; magnetization).
- Support in part: [36] May et al. (full text) supports Fe(1) ordering at 100–120 K and c = 29.177 Å, but not the quadratic-to-linear resistivity; [37] Luo et al. (full text) shows two regions but assigns the 1 × 1 region to UUU Fe5GeTe2; [23] Gao et al. (full text) is cited only as background but contains prior phase-resolved micro-ARPES of Fe5GeTe2.
- Do not support: [14] Zhao et al. (abstract) concerns Fe3GeTe2/graphene.
- Could not access in full: [31] Ly et al. and [35] Seo et al. (abstracts only).
- Not read: [39], [43] (Co substitution), [3], [4], [8], [45], [46] (alloys), and background references.

## 7. Methods

- Sample (Topic 1): one commercial crystal, composition and thermal history not measured or stated — gap.
- STM (Topic 2): observations sound; height value and chemical assignment of patches not established — gap.
- Core-level spectroscopy (Topic 3): reference-compound assignment on the same instrument is the paper's strongest method; information depth not related to the bulk claim — partly sound.
- Micro-ARPES comparison (Topic 4): same photon energies for domain and reference — sound.
- Temperature-dependent ARPES (Topic 5): coarse steps, no quantification, control in a different geometry, no domain-position check on warming — gap.
- Cross-scale consistency (Topic 6): nm STM patches and µm photoemission domains not linked — gap.
- Reporting (Topic 7): resolutions and photon parameters well stated; no data availability, uncertainties, pressure or thermometry — gap.

## 8. What would settle the open questions

No Critical findings. Most decisive first:

1. Composition (EDS/ICP), powder XRD and magnetization of the same crystal, with its thermal history (E-03, D-06).
2. Cross-sectional STEM-EDS or depth-resolved photoemission (photon-energy series of the Ge 3d components) to tell bulk Fe4GeTe2 domains from surface Fe(1) depletion (E-03, C-04).
3. ARPES on the Fe5GeTe2 domain in 5 K steps from 80 to 140 K, with fitted band intensity and width and a Ge 3d check of the spot at each temperature; the same cut on the Fe4GeTe2 domain (D-01, D-02, D-04, D-06).
4. A measurement coupling to Fe(1) magnetic order on this crystal (field-dependent or spin-resolved ARPES, XMCD) (D-06).
5. STS of the 1 × 1 patches compared with a cleaved Fe4GeTe2 surface, plus the height histogram at several biases (B-04, B-05).
6. A revised priority statement relative to [23] and [29] (E-01, E-02).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Two distinct domains in STM | established |
| B-03: √3 light and 1 × 1 dark areas at 4 K | established |
| B-05: Dark 1 × 1 patches are Fe4GeTe2, smooth region stoichiometric Fe5GeTe2 | established in part |
| C-01: Ge 3d maps show two domains | established |
| C-02: Minority Ge 3d matches bulk Fe4GeTe2 | established |
| C-03: Minority ARPES matches bulk Fe4GeTe2 | established |
| C-04: Distinct Fe4GeTe2 and Fe5GeTe2 phases present | established |
| D-01: Fe5GeTe2 band vanishes between ~100 and ~125 K | established |
| D-04: Fe4GeTe2 domain unchanged to 200 K | established in part |
| D-06: Reconstruction associated with Fe(1)-sublattice ordering | established in part |
| E-01: Phase-resolved electronic structure for the first time | established in part |
| E-03: Fe deficiency accommodated through segregated domains | established in part |
| E-04: Stoichiometry/Fe-sublattice organization govern states behind SOT and chiral interactions | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | One commercial crystal, UHV exfoliation | 1 | Supported | none | High |
| A-02 | Not influenced by oxidation or contamination | 1 | Partially Supported | Minor | Medium |
| A-03 | Beam footprint < 10 µm × 15 µm | 1 | Supported | none | Medium |
| B-01 | Two distinct STM domains | 1 | Supported | none | High |
| B-02 | √3 order in smooth region (FFT) | 1 | Supported | none | High |
| B-03 | Light √3 / dark 1 × 1 at 4 K | 1 | Supported | none | Medium |
| B-04 | Dark regions ≈0.5 Å lower | 1 | Partially Supported | Minor | Medium |
| B-05 | Smooth = Fe5GeTe2; dark = Fe4GeTe2 | 2 | Partially Supported | Major | Medium |
| B-06 | Ly et al. attributed second region to Fe4GeTe2 | 1 | Cannot Evaluate | Minor | Low |
| B-07 | Luo et al. drew similar conclusions | 1 | Partially Supported | Minor | High |
| C-01 | Ge 3d maps show two domains | 2 | Supported | none | High |
| C-02 | Ge 3d matches bulk Fe4GeTe2 | 2 | Supported | none | High |
| C-03 | ARPES matches bulk Fe4GeTe2 | 2 | Supported | none | Medium |
| C-04 | Distinct Fe4GeTe2 and Fe5GeTe2 phases | 2 | Supported | none | Medium |
| C-05 | Relatively pure examples can be found | 1 | Supported | none | Medium |
| D-01 | Band vanishes between 100 and 125 K | 2 | Supported | none | Medium |
| D-02 | Vanishing is abrupt | 2 | Unsupported | Minor | High |
| D-03 | Reproducible over two ramps | 1 | Partially Supported | Minor | Medium |
| D-04 | Fe4GeTe2 unchanged to 200 K | 2 | Partially Supported | Major | Medium |
| D-05 | Matches Fe(1) ordering near 120 K | 1 | Supported | none | Medium |
| D-06 | Associated with Fe(1)-sublattice ordering | 2 | Partially Supported | Major | Medium |
| D-07 | Stoner splitting within ~10 K of T_c | 2 | Unsupported | Minor | Medium |
| D-08 | Resistivity quadratic to linear [36] | 1 | Contradicted | Minor | Medium |
| D-09 | Fe4GeTe2 transition is spin reorientation [35] | 1 | Cannot Evaluate | Minor | Low |
| D-10 | Similar to Fe3GeTe2 ARPES [44] | 1 | Supported | none | High |
| E-01 | First phase-resolved electronic structure | 2 | Partially Supported | Major | Medium |
| E-02 | First to show how Fe deficiency is accommodated | 2 | Partially Supported | Minor | Medium |
| E-03 | Fe deficiency accommodated by segregated domains | 2 | Partially Supported | Major | Medium |
| E-04 | Stoichiometry governs states behind SOT/DMI | 2 | Partially Supported | Major | High |
| E-05 | Design pathway for devices | 2 | Unsupported | Minor | High |
| E-06 | Phase segregation not always considered | 1 | Supported | none | Medium |
| E-07 | Alloys prone to separation; disorder aids SOT | 2 | Cannot Evaluate | Minor | Low |
| E-08 | Fe5GeTe2 ferromagnetic up to 300 K | 1 | Supported | none | High |
| F-01 | "x>5" not synthesized | 1 | Partially Supported | Cosmetic | Medium |
| F-02 | Fig. 2 caption panel letters | 1 | Contradicted | Cosmetic | High |

Counts: 15 Supported, 12 Partially Supported, 3 Unsupported, 2 Contradicted, 3 Cannot Evaluate (35 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gao et al., Sci. Adv. 12, eaeg5930 (2026) [23]; arXiv:2508.03116v2 | full_text | confirmed |
| C-002 | May, Bridges, McGuire, PRMaterials 3, 104401 (2019) [36]; arXiv:2004.00494 | full_text | confirmed |
| C-003 | Luo et al., Nat. Commun. 16, 5080 (2025) [37] | full_text | confirmed |
| C-004 | Xu et al., PRB 101, 201104 (2020) [44]; arXiv:2004.10379 | full_text | confirmed |
| C-005 | May et al., ACS Nano 13, 4436 (2019) [24] | abstract | confirmed |
| C-006 | Ni et al., Adv. Mater. 38, e15150 (2026) [29] | abstract | confirmed |
| C-007 | Ly et al., Adv. Funct. Mater. 31, 2009758 (2021) [31] | abstract | confirmed |
| C-008 | Seo et al., Sci. Adv. 6, eaay8912 (2020) [35] | abstract | confirmed |
| C-009 | Wu et al., PRB 104, 165101 (2021) [41] | abstract | confirmed |
| C-010 | Zhao et al., J. Phys. D 56, 094001 (2023) [14] | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists or was referred to; no data or code were available.
- Full texts of [24], [29], [31], [35], [41], [14] could not be reached (publisher pages blocked or behind browser checks); abstracts were used, and claims that depended on their full text (B-06, D-09) are Cannot Evaluate. [3], [4], [8], [45], [46], [39], [43] were not read (E-07 Cannot Evaluate).
- [23] and [36] were read as arXiv versions, not the published versions.
- Values read from figures (peak positions, temperatures) are estimates from rendered pages at 300 dpi.
- No sub-agents were used (the tool provided none); Phase 7 was done in the same context that produced the review, so it is not an independent check.
