# Review of "Molecular Doping of MoS2 with N-Heterocyclic Carbenes: A Raman Study of Interfacial Charge Transfer"

| | |
|---|---|
| Paper | arXiv:2610.24769v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that thin exfoliated MoS2 is electron-doped by vapour-deposited N-heterocyclic carbene, seen as softening of the A1g Raman mode. The softening and broadening, strongest in thin regions and absent in bulk, are clearly shown. Their assignment to the carbene is not established: the treated flakes were vacuum-annealed and kept out of air, no flake received that treatment without the precursor, and the paper's own calibration source reports that vacuum alone produces a shift of similar size in the same direction. The "two orders of magnitude" density increase has no starting density behind it.

**In plain language.** The researchers heated a very thin semiconductor in vacuum, coated it with a molecule, and saw its vibrations change in a way that suggests extra electrons. Heating in vacuum can do something similar by removing water and oxygen stuck to the surface, and that was not tested separately. So the molecule may well be doing what they say, but these measurements cannot show how much.

## 2. What the paper establishes

- A1g softens after the treatment on three flakes, with E2g nearly unmoved (B-01, B-02, D-01).
- The change is largest in thin regions and absent in bulk-like ones (B-03, B-04, B-05).
- A gas exchange from air to N2, without annealing, moves the separation by about 0.5 cm-1 (C-01).
- Before-and-after maps of the same flakes with many pixels, a bulk region that checks frequency offset, a gold witness showing that carbene vapour reached the samples (A-01), and a gate-calibration slope that agrees with published gating work are sound features. The binding mode is correctly left open (D-07).

## 3. Main problems

### 3.1 Critical

#### I-1: The doping is not separated from the anneal and handling (C-03, C-02, C-04, D-02, E-04)

The as-exfoliated flakes were measured in air. The treated flakes had been held at 1e-5 mbar and 190 °C for about an hour, dosed, and measured in N2 without seeing air (Experimental). The control (Fig. 5) swaps air for N2 on a flake that was not annealed, so it does not test desorption by vacuum and heat. Ref. [64] reports that monolayer A1g in vacuum (5e-6 mbar or better, no heating) is softened and broadened relative to air, with E2g unmoved, by about 1.2-1.5 cm-1 [C-001]; Fig. S2 of this paper shows about 1.4 cm-1 between vacuum and ambient. The total monolayer change is about 2 cm-1. The authors could answer that this exceeds the vacuum effect, leaving 0.5-0.8 cm-1 for NHC. That margin rests on one monolayer without uncertainties; in [64] light-induced desorption alone reaches 2.3 cm-1 on one sample, the treated A1g (about 402.2) sits where vacuum-state monolayers sit (402.0-402.6, other flakes), and heating may remove more than room-temperature vacuum. The same source finds that such environmental doping scales as 1/N, so thickness dependence (D-02) does not single out NHC. No measurement shows NHC on the flakes. The subtraction giving 1.5 cm-1 (C-02), the NHC density figure (C-04) and the promise drawn from it (E-04) inherit this. NHC may still dope MoS2; the data do not isolate it. An anneal-only control, processed and measured identically, would decide it.

#### I-2: "Two orders of magnitude" has no baseline (C-05)

A factor of about 100 to a final density near 1e13 cm-2 needs a starting density near 1e11 cm-2. None is measured, assumed or cited, and the gate curve (Fig. S1c) gives only changes. The paper shows no bilayer conversion although the abstract includes bilayers ([64] has a bilayer gate curve). The paper's hedge ("typically two-orders of magnitude") and ref. [64]'s "almost two orders of magnitude" describe a tunable range on [64]'s own flakes [C-001]; neither fixes this paper's baseline, and its ambient spectra were taken at up to 1 mW, where [64] already sees light-induced doping. What remains is an absolute change of order 1e13 cm-2 in one monolayer, subject to I-1.

### 3.2 Major

#### I-3: Defects and lattice perturbation are not excluded (B-07, D-04, D-05, D-06)

The text says E2g widths show no systematic change, but Figs. S4, S6 and S8 show broadening in thin regions on all three flakes (bulk stays near 1.8-2 cm-1). The LA(M) band is said to be absent, but no spectrum covering it is shown. The E2g position does bound strain. The statement that the channel is left unperturbed also rests on donors sitting outside the lattice, while the binding mode is stated to be unknown.

## 4. Minor and cosmetic points

- "Variations in laser power do not affect the reported parameters" is contradicted by [64] for ambient MoS2 [C-001], and optics and power differ between the two states (100x, up to 1 mW; 50x, up to 2 mW). In [64] higher ambient power softens A1g, which would shrink the reported shift, so the softening does not rest on this sentence (A-04).
- Monolayer frequencies on p.3 (386.19 and 405.26 cm-1) disagree with Figs. 1b and S5, which give E2g near 385.1 (A-02).
- "E1g" on p.5 should be E2g.
- Fig. 4c is cited for a monolayer result but has no monolayer; only one NHC-treated monolayer was measured (B-08).
- Bilayer A1g width of "7 to 15" does not describe sample 3 (about 10 to 17) (B-06).
- Broadening is larger than the inferred density predicts from gating data [C-002] (D-03).
- "No laser-induced modifications" is not documented (A-03); the bulk reference cannot test surface effects (A-05).
- The 1/N mechanism assumes coverage-limited transfer without a coverage measurement (C-06).
- Citations: [28] and [64] do not concern NHC on TMDs, and [27] is theory (E-01); [26] and [27] do not show controlled doping (E-02); [66] is attached to electron-phonon doping where [77] belongs (E-05); the Fig. S1c caption cites [65] for electrolyte gating [C-010, record only].
- The modulation-doping analogy has no spacer or mobility data (E-03).
- Data are on request only.

## 6. References

[77] supports its use [C-002]. [64] supports the water-gating and 1/N statements but is also the source of the main alternative explanation [C-001]. [63] supports NHC electron transfer [C-006]. [27], [26] and [66] support their uses only in part, at abstract level [C-005, C-007, C-003]. [28] does not support the doping sentence it is listed under [C-004]. Other references were checked for record only.

## 7. Methods

Sound: same-flake before-and-after mapping, inert handling, bulk region, witness substrate, calibration slope. Gaps: anneal-only control, matched Raman conditions, uncertainties, number of monolayers, initial carrier density, LA(M) spectra, surface evidence of NHC.

## 8. What would settle the open questions

1. Anneal-only flakes (same vacuum, heat, transfer, cell), including a monolayer. (Smallest set for I-1.)
2. Pristine carrier density from a gated or Hall device on comparable flakes, or removal of the fold-change statement. (Smallest set for I-2.)
3. Same objective and power in both states, with a power series.
4. LA(M) spectra and E2g width histograms.
5. NHC coverage or binding evidence on MoS2, and a dose series.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: A1g softens after NHC treatment | established |
| B-03: largest in 1L/2L, none in bulk | established |
| C-03: electron doping by NHC deposition | not established |
| C-04: density increase of order 1e13 cm-2 | established in part |
| C-05: two orders of magnitude | not established |
| D-02: thickness dependence shows NHC interfacial transfer | established in part |
| D-06: channel left unperturbed | established in part |
| E-04: promising tunable doping route | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | NHC exposure shown by the gold witness | 1 | Supported | none | Medium |
| A-02 | quoted monolayer mode frequencies | 1 | Contradicted | Minor | High |
| A-03 | no laser-induced modification observed | 2 | Unsupported | Minor | Medium |
| A-04 | laser power does not affect frequencies or widths | 2 | Contradicted | Minor | Medium |
| A-05 | bulk region as internal reference | 1 | Partially Supported | Minor | High |
| A-06 | separation as a layer indicator | 1 | Supported | none | High |
| B-01 | A1g softens after treatment | 1 | Supported | none | High |
| B-02 | E2g does not shift | 1 | Supported | none | Medium |
| B-03 | largest shifts in thin flakes, none in bulk | 1 | Supported | none | High |
| B-04 | thinner regions change by 1-2 cm-1 | 1 | Supported | none | High |
| B-05 | monolayer 2 and bilayer 1.2-1.5 cm-1 | 1 | Supported | none | High |
| B-06 | bilayer A1g width about 7 to 15 cm-1 | 1 | Partially Supported | Minor | Medium |
| B-07 | E2g width unchanged | 2 | Contradicted | Major | High |
| B-08 | monolayer larger than thicker regions, Figures 3c and 4c | 1 | Partially Supported | Minor | High |
| C-01 | ambient to N2 changes separation by 0.5 cm-1 | 1 | Supported | none | High |
| C-02 | NHC-induced change about 1.5 cm-1 for monolayers | 2 | Unsupported | Major | High |
| C-03 | electron doping by NHC deposition | 2 | Unsupported | Critical | Medium |
| C-04 | density increase of order 1e13 cm-2 in the monolayer | 2 | Partially Supported | Major | Medium |
| C-05 | two orders of magnitude in mono- and bilayers | 2 | Unsupported | Critical | High |
| C-06 | per-layer density scales as Δn/N | 2 | Partially Supported | Minor | Medium |
| D-01 | softening consistent with electron transfer | 1 | Supported | none | Medium |
| D-02 | thickness dependence shows NHC interfacial charge transfer | 2 | Partially Supported | Major | High |
| D-03 | broadening consistent with substantial doping | 1 | Partially Supported | Minor | Medium |
| D-04 | no LA(M) mode | 2 | Unsupported | Major | High |
| D-05 | strain and defects largely ruled out | 2 | Partially Supported | Major | High |
| D-06 | lattice left unperturbed | 2 | Partially Supported | Major | Medium |
| D-07 | binding mode undetermined | 1 | Supported | none | High |
| E-01 | recent studies show NHC doping of TMDs | 1 | Partially Supported | Minor | Medium |
| E-02 | NHCs emerged as suitable dopants | 1 | Partially Supported | Minor | Medium |
| E-03 | molecular analogue of modulation doping | 2 | Partially Supported | Minor | Medium |
| E-04 | promising approach for tuning carrier density | 2 | Partially Supported | Major | Medium |
| E-05 | density modifies A1g through electron-phonon coupling | 1 | Supported | none | High |
| E-06 | water causes the opposite response | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Miller et al. 2015 | full_text | corrected |
| C-002 | Chakraborty et al. 2012 | full_text | confirmed |
| C-003 | Mignuzzi et al. 2015 | abstract | confirmed |
| C-004 | Crudden et al. 2014 | abstract | confirmed |
| C-005 | Jones et al. 2022 | abstract | corrected |
| C-006 | Tran et al. 2025 | abstract | confirmed |
| C-007 | Gao et al. 2025 | abstract | confirmed |
| C-008 | Lee et al. 2010 | abstract | confirmed |
| C-009 | Dasgupta et al. 2025 | abstract | confirmed |
| C-010 | Dingle et al. 1978 | metadata | unverified |

## Appendix C: Limits of this review

Most of the paper's 85 references were checked for bibliographic record only, and two lookups ([15], [61]) failed with a rate limit. [26], [27], [28], [62], [63], [66] and [68] were read as abstracts; [65] was checked for record only. Checklist benchmark sources on the core cards were not re-opened. Values from colour maps carry the resolution of the colour scale. Raw spectra and maps were not available.
