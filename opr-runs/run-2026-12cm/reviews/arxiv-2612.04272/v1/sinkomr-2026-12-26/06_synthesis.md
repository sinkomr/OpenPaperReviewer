# Review of "Effect of elasticity on the drying pattern of confined colloidal droplets"

| | |
|---|---|
| Paper | arXiv:2612.04272v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper adds Laponite nano-clay to slowly drying, confined suspensions of TPM colloids and reports that the dried pattern changes from labyrinthine fingers to crack-like structures as the clay concentration rises. Those images and videos establish the change (B-01), and at 0.2 wt% the finger orientation differs from clay-free samples (B-02, D-01). The mechanisms are not established. No measurement shows that Laponite sits on the particles (A-02, E-01), and neither gelation nor elasticity is measured (E-02, E-03). No finger widths are measured, and the crossover series is narrower than the text says (B-09, B-11).

**In plain language.** Adding a little clay to a drying drop of tiny beads clearly changes the pattern left behind, and adding more makes it crack. The paper explains this by saying the clay coats the beads and that the liquid turns into an elastic gel. Both ideas are plausible, but neither was measured directly.

## 2. What the paper establishes

- Two distinct drying behaviours with rising Laponite concentration, seen in photographs and time-lapse videos (B-01, B-08, B-10).
- At 0.2 wt%, three samples have mean finger deflection angles of 0.77-0.93 rad against 0.60 for one clay-free sample; a companion preprint's 0.58 ± 0.09 rad for 12 clay-free patterns [C-002] supports the difference (B-02, D-01, E-08).
- Deposits form on both surfaces (C-07), more on top (C-01); ridges are clay-rich and form without colloids (C-03, E-06).
- Both spheres and irregular platelets can form labyrinths (E-09).
- Branch opening angles change little (D-04). The choice of pattern centre hardly affects the statistics (D-07), a robustness check shown in Figs. S10-S11. The image-processing steps are illustrated step by step (Figs. S9, S13).

## 3. Main problems

### 3.1 Critical

#### I-1: The surfactant-like adsorption of Laponite, and its use to explain the patterns, is not shown (A-02, E-01)

The zeta potential is about -40 ± 4 mV without clay and -38.4 ± 1 mV with it (Fig. S8a), which neither shows nor excludes adsorption. The SEM image is of a dried sample in which the disks cannot be resolved, with no uncoated comparison. The mechanism is then inferred from a resemblance to salted patterns, while pp. 18-19 say the two mechanisms may be very different. Free clay changing viscosity, ionic conditions or local gelation is not separated from a surface coating. These are proposals and are worded as such in the abstract; the finding is that the evidence does not yet support them. A depletion or elemental assay on washed particles, then drying of washed coated particles against uncoated particles in clay-containing water, would settle it.

### 3.2 Major

#### I-2: Gelation and elasticity are inferred from shapes, not measured (E-02, E-03, E-04, E-15)

Cracks, non-coalescing bubbles and ridges at 0.6 wt% fit a solid-like clay-rich phase. No modulus, relaxation time, concentration profile or transport estimate is given. Water loss must concentrate the clay, but the radial gradient invoked for rapid gelation at the rim is a hypothesis (E-04). The conclusion that clay changes the pattern stands; neither of its two routes is measured (E-15). At 0.2 wt% and below the paper says the samples stay liquid (p. 14), so the abstract's statement of gelation applies to the higher concentrations only. Literature on fracturing in viscoelastic colloidal fluids [C-004] and in ageing Laponite [C-006] makes the reading plausible but does not measure these samples. Without drying, gelation at these concentrations takes of order thousands of hours [C-003]. Microrheology during drying and a tagged-clay concentration profile would settle it.

## 4. Minor and cosmetic points

- The estimate against depletion of free clay assumes freely rotating disks (SI S1.1). A static house-of-cards, as on p. 4, could pack more densely; the free clay is not measured (A-04). The 1.3 µm column of Table ST1 uses a different disk area from the 1.8 µm column (A-03).
- Fig. S2 has one photograph per concentration, 1.8 µm particles, from 0.1 wt%, although the text cites 0.05 wt% and both sizes. Fig. S14 does show a change between 0.2 and 0.3 wt% (B-09).
- The role of the colloid-to-clay number ratio is not separated from the Laponite concentration, since TPM concentration was never varied (E-05).
- Thinner, more frequent fingers are asserted without widths; neither cited work studies Laponite [C-002, C-008]. The existing skeletons would give the numbers (B-11).
- Drying time from [2] is quoted as 8 ± 4 days; the source says 8 ± 2 days [C-001] (B-04).
- Faster pattern formation at 0.6 wt% is not shown consistently: one video is no faster than the clay-free one (B-05); bubble onset before 24 h does not hold for that sample (B-06).
- "Larger than 0.2 wt%" cracking is clear from 0.5 wt% (B-07).
- p. 16 says deflection angles do not change with radius; pp. 15-16 say they increase slightly, as L3 in Fig. S11 does (D-02, D-03).
- The SI reads larger junction angles (119° against 108°) as more crack-like, though its own fracture value is 90° (D-05).
- Fig. S1 is labelled 0.1 wt% but cited for 0.2 wt% (C-06).
- The blue colour is not evidence for a coating, since bare TPM monolayers are coloured too (C-04). The index 1.54 could not be confirmed in [14].
- Not shown: shear driving particles upward (C-02), 2-3 layers at finger rims (C-05), chains from stickiness (E-10), CO2 as the source of bubbles (E-11), retraction due to other cracks (E-13), flat adsorption being prevented (A-05).
- Gelation times quoted from [8, 10] could not be confirmed (E-14). Aggregation radius saturates above 0.3 wt% (D-06). The illite control does not isolate gelation (E-07).
- Cosmetic: 1143 for 11343 (p. 8); a 25 nm "radius" in the SI assumption against 12.5 nm in use; 706.9 nm² printed for a 12.5 nm radius; Fig. 4 heights (~110, ~40 µm) against a 0-80 µm colour bar; "Supporting Fig.§7(a)" for S8; reference [21] omits its first author.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

[2] supports the baseline description but not the ± 4 days [C-001]. [15] supports the salt statements but not the Laponite width claim [C-002]. [8] supports slow gelation in order of magnitude [C-003]. [20] (abstract) and [21] support their uses [C-004, C-006]. [3] is a method paper without Laponite [C-008]. [24] supports a CO2 surface layer only [C-007]. [14] could not be judged from its abstract [C-005].

## 7. Methods

The imaging, videos, dye-contrast microscopy and particle-free and illite controls are useful, and the skeleton analysis is illustrated and checked against the centre choice. Gaps: replicate numbers and drying conditions, a direct adsorption assay, rheology, uncertainties on angles, more than one clay-free and salted pattern in this paper, and deposited data and code.

## 8. What would settle the open questions

The first two form the smallest set that addresses the Critical and Major findings.

1. Adsorption assay (supernatant depletion, Mg mapping) and drying of washed coated particles (I-1, A-04).
2. Microrheology during drying and a tagged-clay concentration profile (I-2).
3. Replicated series including 0.05 wt%, both particle sizes, and varied TPM concentration (B-09, E-05).
4. Finger width and spacing from existing skeletons, with several clay-free samples (B-11).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Laponite sticks to the colloids like a surfactant | not established |
| E-01: this accounts for the morphology differences | not established |
| B-01: concentration gives cracking or fingering regimes | established |
| B-02: small additions alter fingering | established |
| E-02: Laponite gels the aqueous phase during drying | established in part |
| E-03: cracking results from induced elasticity | established in part |
| E-15: clay influences patterns via interactions or gelation | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Zeta potentials similar | 1 | Supported | — | High |
| A-02 | Laponite adsorbs and acts as a surfactant | 2 | Unsupported | Critical | Medium |
| A-03 | Maximum disk counts per particle | 1 | Contradicted | Minor | High |
| A-04 | A monolayer barely depletes free Laponite | 2 | Partially Supported | Minor | Medium |
| A-05 | Disks cannot lie flat | 1 | Unsupported | Minor | Low |
| B-01 | Two drying regimes | 2 | Supported | — | High |
| B-02 | Small Laponite additions alter fingering | 2 | Supported | — | Medium |
| B-03 | Laponite samples dry in 6 ± 4 days | 1 | Supported | — | Medium |
| B-04 | Pure TPM drying time cited from [2] | 1 | Contradicted | Minor | High |
| B-05 | 0.6 wt% Laponite speeds up pattern formation | 2 | Unsupported | Minor | Medium |
| B-06 | Bubbles at 0.6 wt% are distorted and crack | 1 | Partially Supported | Minor | High |
| B-07 | Cracking above 0.2 wt% | 2 | Partially Supported | Minor | Medium |
| B-08 | 0.2 wt% behaves like pure TPM | 1 | Supported | — | High |
| B-09 | Crossover at 0.2 wt% for both particle sizes | 2 | Partially Supported | Minor | Medium |
| B-10 | Cracks give way to fine fingers | 1 | Supported | — | Medium |
| B-11 | Finer, thinner fingers with Laponite | 2 | Unsupported | Minor | High |
| C-01 | Deposit mostly on top; flakes moved down | 1 | Supported | — | Medium |
| C-02 | Shear pushes stegloids to the top | 2 | Unsupported | Minor | Medium |
| C-03 | Ridges are Laponite gel coated with particles | 1 | Supported | — | Medium |
| C-04 | Blue colour shows Laponite coating | 2 | Unsupported | Minor | Medium |
| C-05 | Fingers hold 2-3 layers at their edges | 1 | Unsupported | Minor | Medium |
| C-06 | Cracks in fingers at 0.2 wt% | 1 | Partially Supported | Minor | High |
| C-07 | Deposits on both surfaces | 1 | Supported | — | High |
| D-01 | Deflection angles | 2 | Supported | — | Medium |
| D-02 | Deflection rises toward the centre | 1 | Partially Supported | Minor | Medium |
| D-03 | Deflection does not change with radius | 1 | Contradicted | Minor | Medium |
| D-04 | Opening angles change little | 1 | Supported | — | Medium |
| D-05 | Elasticity gives more crack-like junctions | 2 | Contradicted | Minor | High |
| D-06 | Aggregation radius grows with concentration | 1 | Partially Supported | Minor | High |
| D-07 | Choice of centre does not matter much | 1 | Supported | — | High |
| E-01 | Adsorbed disks explain the morphology change | 2 | Unsupported | Critical | Medium |
| E-02 | Laponite gels the aqueous phase during drying | 2 | Partially Supported | Major | Medium |
| E-03 | Cracking results from induced elasticity | 2 | Partially Supported | Major | Medium |
| E-04 | Evaporative flux concentrates clay at the rim | 2 | Partially Supported | Major | Medium |
| E-05 | Number ratio of colloids to disks is crucial | 2 | Unsupported | Minor | High |
| E-06 | Pure Laponite makes similar ridges | 1 | Supported | — | Medium |
| E-07 | Illite control supports the gelation hypothesis | 2 | Partially Supported | Minor | Medium |
| E-08 | Low-Laponite patterns resemble salted patterns | 1 | Supported | — | Medium |
| E-09 | No special particle geometry needed for fingers | 1 | Supported | — | High |
| E-10 | Coating makes colloids sticky | 2 | Unsupported | Minor | Medium |
| E-11 | Large bubbles come from displaced CO2 | 2 | Unsupported | Minor | Medium |
| E-12 | Similar transition known in ageing Laponite | 1 | Supported | — | High |
| E-13 | Tip retraction due to other cracks | 2 | Unsupported | Minor | Low |
| E-14 | Literature gelation times | 1 | Cannot Evaluate | Minor | Medium |
| E-15 | Nano-clay acts through interactions or gelation | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [2] Beechey-Newman et al. 2025 | full_text | confirmed |
| C-002 | [15] Hennig et al. 2026 | full_text | confirmed |
| C-003 | [8] Ruzicka et al. 2011 | full_text | confirmed |
| C-004 | [20] Lemaire et al. 1991 | abstract | corrected |
| C-005 | [14] Neumann and Sansom 1971 | abstract | unverified |
| C-006 | [21] Palak et al. 2022 | full_text | confirmed |
| C-007 | [24] Vogel et al. 2022 | full_text | confirmed |
| C-008 | [3] Hennig et al. 2026, arc-length method | full_text | confirmed |
| C-009 | [10] Xu, thesis | none | unverified |
| C-010 | [1] Deegan et al. 1997, with its 2021 correction | metadata | unverified |

## Appendix C: Limits of this review

- The thesis [10] was not reached. [14] and [20] were read as abstracts only. [3], [8], [21] and [24] were read as preprints. [15] was read as v3, dated after the paper.
- Videos were judged from sampled frames. The animation linked from Fig. S6 was not opened.
- Source data and code were not available. Plot values are read by eye.
- The packing bounds behind A-04 are this review's geometric estimate, not a measurement.
