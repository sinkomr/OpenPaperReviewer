# Review of "Geometry-tunable magnetic edge contrast in Bi2Te3 Corbino nanoplates"

| | |
|---|---|
| Paper | arXiv:2603.23693v1 |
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

The paper reports Bi2Te3 nanoplates with central pores and argues, from magnetic force microscopy (MFM), that both rims show magnetic contrast which grows as the ring narrows, pointing to coupling between edge channels. Pored thin plates and a plate rim visible in phase images are shown. The central trend is not: the paper's own Fig. 4c is not monotonic for either edge, and the widest ring has nearly the largest outer-edge value. The three narrowest rings do give larger values than most, which is too little to show a dependence on edge separation. Nothing in the measurements separates a magnetic force from electrostatic or topographic ones.

**In plain language.** The authors made tiny flat rings of a special material and scanned them with a magnetised needle. They say the ring edges act magnetically, more strongly in narrower rings. Their own plot does not show a steady pattern of that kind, and no test shows the signal is magnetic.

## 2. What the paper establishes

- A stated solution recipe gives thin hexagonal or rounded Bi2Te3 plates with central pores (A-07; the recipe part of A-01), a few quintuple layers thick in the one AFM profile shown (A-05).
- The MFM-channel phase image changes with lift height and amplitude (B-06), and shows contrast at the outer rim in some images (C-05, in part).
- No earlier measurement of MFM edge signal against pore size was found in a single search (F-01, low confidence).
- Sound practice: both imaging parameters are swept, every plate's values in Fig. 4c are plotted individually, and the discussion names defect and strain magnetism as alternatives and lists the temperature, field and reference-material tests still needed.

## 3. Main problems

### 3.1 Critical

#### I-1: The width dependence is not in the data, and what rests on it (D-02, D-03, E-03, F-02, E-04)

Fig. 4c has 18 values per edge (digitised, about ±3 nm and ±2°). Moving to wider rings the value goes up in 8 of 17 steps for the outer edge and 6 of 17 for the inner. The 490 nm ring has 54° outer; two rings at 345 nm give 51° and 4°. Outer edge: Pearson r = −0.32 (permutation p ≈ 0.2), Spearman ρ = −0.18. Inner edge: r = −0.62 (p ≈ 0.007) but ρ = −0.28 (p ≈ 0.25) and r = −0.40 without the 160 nm point. So "increases monotonically" is contradicted (D-02). The authors' best reply is that the three narrowest rings (160–272 nm) average 49° outer and 43° inner against 20° and 14° for the other 15. That split is post hoc, rests on three plates whose thickness and pore size are not given, and leaves no trend among the rest, so the weaker abstract wording is not established (D-03, medium confidence). The coupling reading (E-03), the agreement with hybridisation theory (E-04) and the "geometry-controlled platform" (F-02) depend on it. Of the works cited for E-04, [4] treats thin films in a strong field [C-004] and [12], [13] are synthesis studies [C-005, C-009, abstracts].

A separate calculation (vF = 4e5 m/s assumed, 5 meV gap for four layers [C-002]) gives an edge decay length near 100 nm and exp(−w/ξ) from 0.22 at 160 nm to 0.009 at 490 nm, with the gap far below room-temperature kT. It does not predict a larger zero-field magnetic signal from mixing [C-001].

![Fig. 4c values redrawn without the guide arrows](figures/fig4c_redrawn.png)

*Look at the 490 nm outer point and the spread at 345 nm. Redrawn from points digitised from Fig. 4c of Mirhosseini et al., arXiv:2603.23693v1; the guide arrows are removed, points are joined in order of width, and the error bars show reading uncertainty only.*

Resolution: many plates at fixed thickness and outer diameter, repeated scans, error bars and a rank test.

#### I-2: The signal is not shown to be magnetic (B-05, C-01)

The only tests are an amplitude sweep and a lift sweep, apparently on two different plates, and electrostatic and topographic forces also depend on both. There is no tip reversal, non-magnetic tip, KPFM compensation or reference sample, and no instrument, tip or calibration is stated. Helical edge states with time-reversal symmetry carry no net equilibrium current without a flux [C-001]; Fig. 1 draws an external field but none is reported. A generous 100 nA edge current would give about 6e-4° (calculation: tip moment 1e-16 A·m², Q = 200, k = 3 N/m, 30 nm distance, all assumed), against plotted values of 10–60°. The gap stays above 100 times even if the values are divided by 57.3. It rules out an edge current as the source, not a moment from defects. The cited companion preprint quotes edge values of about 1–4° on other plates, reports no such enhancement on trivial plates (not shown for the present samples), and notes that one of its microscopes reports phase in units needing division by 57.3 [C-003]. Which instrument and units apply here is not stated.

Resolution: tip-up and tip-down MFM with KPFM nulling and a non-magnetic tip on the same plates, with a calibrated phase scale.

### 3.2 Major

#### I-3: The operating window and lift-height argument do not follow from Fig. 2 (B-01, B-04, E-01)

At the chosen 17.4 nm the inner-edge value is 9°, against 39° at 11.6 nm, and no higher than outside the stated window; the outer value is also larger at 11.6, 20.3 and 23.2 nm. So 17.4 nm does not maximise contrast (B-03, minor, since all plates share it). The amplitude-sweep plate shows no visible pore. The lift images go from dark outline (0 nm) to bright rim (20 nm) to nearly featureless (40 nm) to dark outline (60–100 nm) as the background brightens, which is not a short-range force decaying to leave a magnetic one. The operating lift is not given. Resolution: plot both edge values against lift, state the lift, and justify or change the amplitude.

#### I-4: Inner-edge contrast is barely visible (C-05)

No central pore is visible in Fig. 2a–e, and in Fig. 2g–l the inner feature is a few pixels. No MFM image of the wide-pore plates behind Fig. 4c is shown. Resolution: show full-resolution MFM and topography of several of them.

#### I-5: Synthesis control and mechanism are asserted (A-01, A-02)

The Te-rod template appears only as a cartoon, and no pore-size statistics or parameter table supports tunable, reproducible diameters. Solution-grown Bi2Te3 plates with single pores have been reported with other formation accounts [C-005, C-008]. Resolution: aliquot imaging and a dimension table.

## 4. Minor and cosmetic points

- Single-crystallinity and EDS homogeneity rest on Figs. S2–S3, which were not supplied (A-03, A-04, E-05).
- Thickness reads about 4.2 nm, not 5 (A-05); 2D-TI status depends on the exact layer count (A-06).
- The stated fall above 20 nm appears only above about 23 nm, and not steadily (B-02). The amplitude 17.4 nm does not give the largest contrast (B-03).
- Edge location does not show origin (C-04); bulk is not generally quiet (C-02).
- Outer-versus-inner persistence and the state-density inference are unquantified (C-03, E-02).
- A larger pore does not lengthen the outer circumference (D-01).
- The claim that other effects would be small beside width is unsupported (E-06).
- The text calls Fig. 2 "Figure 3" (p. 3); [15] has no venue or year.
- Several citations do not fit their sentences: [24] is a study of a photonic topological insulator [C-012, abstract] cited for MFM ring contrast; [7] is a review of high-field magnetoresistive sensors [C-011, abstract] cited for edge hybridisation and defect magnetism.

## 5. Concerns raised at intake

None (standard review).

## 6. References

[15] supports in part (MFM edge contrast, no ring dependence; read as a differently titled arXiv version). [14] supports in part (edge mixing, not an MFM trend). [4] does not support the ring-hybridisation use. [12] does not support that use (abstract). Work a reader would expect: imaging of QSH edge currents under applied current [C-013].

## 7. Methods

Recipe given; supplement absent; MFM hardware and phase calibration unstated; no controls against non-magnetic forces; edge values extracted by "line profiles or azimuthal averages" without uncertainties; signal size and symmetry not checked against the proposed mechanism; data on request only.

## 8. What would settle the open questions

1. (Smallest set, with 2 and 3) Tip-reversal MFM, non-magnetic tip and KPFM nulling on the same plates.
2. State instrument, tip, cantilever, Q, environment, lift and phase calibration; check the degree scale.
3. A per-plate table for Fig. 4c with dimensions, repeats and errors, and more plates at fixed thickness.
4. A force-gradient estimate for the proposed current or moment.
5. Temperature and field dependence and a trivial reference plate of the same geometry.
6. Supplement, raw scans, aliquot study of pore formation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Te-rod-templated Corbino growth | established in part |
| A-07: thin plates with central pores | established |
| B-05: magnetic separated from other effects | not established |
| C-01: magnetic contrast at both edges | not established |
| D-02: monotonic increase as width falls | contradicted |
| D-03: contrast increases as separation falls | not established |
| E-03: stronger inner–outer coupling | not established |
| F-02: geometry-controlled platform | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Te-rod-templated route to Corbino nanoplates | 2 | Partially Supported | Major | Medium |
| A-02 | Reproducible, tunable pore diameters | 2 | Unsupported | Major | High |
| A-03 | Single-crystallinity | 2 | Cannot Evaluate | Minor | High |
| A-04 | Homogeneous Bi and Te near the pore | 1 | Cannot Evaluate | Minor | High |
| A-05 | Flat surface, ~5 nm thickness | 1 | Partially Supported | Minor | Medium |
| A-06 | Thickness puts plates in a 2D-TI regime | 2 | Partially Supported | Minor | Medium |
| A-07 | Few-quintuple-layer hexagonal plates with central pores | 2 | Supported |  | Medium |
| B-01 | Pronounced contrast for both edges at 10–18 nm | 2 | Partially Supported | Major | Medium |
| B-02 | Larger amplitudes reduce peak phase shift | 1 | Partially Supported | Minor | Medium |
| B-03 | 17.4 nm maximises edge contrast | 1 | Contradicted | Minor | High |
| B-04 | Intermediate lift window isolates magnetic stray fields | 2 | Unsupported | Major | High |
| B-05 | Magnetic response separated from electrostatic and topographic effects | 3 | Unsupported | Critical | High |
| B-06 | Signal depends on lift height and amplitude | 1 | Supported |  | Medium |
| C-01 | Magnetic contrast at both edges | 3 | Unsupported | Critical | Medium |
| C-02 | Signal confined to edges, weaker bulk | 2 | Partially Supported | Minor | Medium |
| C-03 | Outer-edge contrast persists to higher lift | 2 | Unsupported | Minor | Medium |
| C-04 | Edge registration shows the signal comes from the boundaries, not bulk inhomogeneity | 2 | Partially Supported | Minor | Medium |
| C-05 | Phase contrast visible at inner and outer edges | 2 | Partially Supported | Major | Medium |
| D-01 | Larger pores give narrower rings and longer circumferences | 1 | Partially Supported | Minor | High |
| D-02 | Monotonic increase of edge contrast as width decreases | 3 | Contradicted | Critical | High |
| D-03 | Contrast increases as edge separation decreases by varying pore size | 3 | Unsupported | Critical | Medium |
| E-01 | Threshold lift and amplitude suppression imply magnetic origin | 3 | Unsupported | Major | High |
| E-02 | Outer edge has more or stronger states | 3 | Unsupported | Minor | Medium |
| E-03 | Stronger coupling between inner and outer edge channels | 3 | Unsupported | Critical | High |
| E-04 | Agreement with hybridisation theory | 3 | Unsupported | Major | Medium |
| E-05 | Structural data reduce likelihood of defect origin | 2 | Cannot Evaluate | Minor | Medium |
| E-06 | Temperature, field or material effects would be small next to width | 2 | Unsupported | Minor | High |
| F-01 | Geometry–signal relationship not previously established | 2 | Supported |  | Low |
| F-02 | Geometry-controlled platform established | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Michetti & Recher 2011 | full_text | confirmed |
| C-002 | Liu et al. 2010 | full_text | confirmed |
| C-003 | Carlson et al., arXiv:2602.18281v2 | full_text | confirmed |
| C-004 | Zhang, Lu, Shen 2015 | full_text | confirmed |
| C-005 | Dun et al. 2018 | abstract | confirmed |
| C-006 | Jaafar et al. 2011 | abstract | confirmed |
| C-007 | Kazakova et al. 2019 | abstract | confirmed |
| C-008 | Hosokawa et al. 2019 | full_text | confirmed |
| C-009 | Zhang et al. 2013 | abstract | confirmed |
| C-010 | Leis et al. 2022 | full_text | confirmed |
| C-011 | Žurauskienė 2023 | abstract | confirmed |
| C-012 | He et al. 2022 | abstract | confirmed |
| C-013 | Nowack et al. 2013 | full_text | confirmed |

## Appendix C: Limits of this review

- Figs. S2 and S3 were not supplied and no published version was found.
- [15] was read as arXiv:2602.18281v2, whose title differs from the cited one; the Research Square copy was blocked by the network proxy.
- [12], [13], [21], [7] and [24] were read as abstracts only. Jaafar et al. was read in full from Europe PMC.
- The other references were checked for their records only, not their content, and no finding rests on them.
- Plot values are digitised; the underlying data are not public.
- The edge-current and decay-length estimates use assumed tip, cantilever and velocity values.
- The novelty check was a single web search.
