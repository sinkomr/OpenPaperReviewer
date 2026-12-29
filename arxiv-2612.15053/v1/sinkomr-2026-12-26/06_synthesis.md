# Review of "Aluminium, slip planarity, and notch fatigue performance in Ti alloys"

| | |
|---|---|
| Paper | arXiv:2612.15053v1 |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares notched (Kt = 1.92) high-cycle fatigue of a low-Al alloy, Ti-407, with Ti-6Al-4V (Ti-64), and links the better Ti-407 performance to less planar slip. The ranking at R = 0.5 holds for the two forgings and few specimens tested, and planar basal slip with surface steps in the Ti-64 tensile sample is shown directly. The quoted Ti-407 strength is less secure: it comes from two step-loaded specimens, while fresh specimens failed before 10^7 cycles at lower stresses, and the abstract gives the cycle count as 10^6. The attribution to Al and slip planarity is consistent with the images but not isolated, because the two forgings also differ in other ways, including primary alpha size, whose tabulated values appear reversed relative to Fig. 1. No finding is rated Critical: each headline claim survives in a narrower form.

**In plain language.** Two titanium alloys were fatigue-tested with a notch in them. The one with less aluminium lasted longer for its strength in these tests. How much longer is uncertain, because so few samples were tested in two different ways that do not agree. The reason offered is reasonable but has not been separated from other differences between the two materials.

## 2. What the paper establishes

- Ti-407 has a much lower yield strength than this Ti-64 (A-05), and at R = 0.5 it reached higher nominal peak stresses, and its fresh specimens lasted 4.5 to 8.8 million cycles at 816 to 924 MPa against 1.4 million for Ti-64 at 816 MPa (the narrower form of B-01). The tables list every specimen's stress and life, so the values can be rebuilt.
- Both origins examined are slightly subsurface, highly inclined, near-basal facets in chains of similarly oriented grains (C-01 to C-04, C-06).
- The Ti-64 tensile sample shows planar slip bands ending in surface steps (D-01). The two initiating grains differ visibly: sharp prism bands in Ti-64, spread-out dislocations in Ti-407 (E-08, E-01, E-06).
- Site-specific TEM lift-outs and a 250 x 200 x 127 um 3D-EBSD volume around one origin are informative methods well suited to the question (F-05).
- The notch-root relaxation caveat (B-08), the motivation on Al-driven planarity (A-06) and the two literature statements checked on abstracts (B-09, B-10) stand, as do the primary alpha fractions (A-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The quoted fatigue strengths are step-test values that fresh specimens do not reproduce (B-02, B-03)

The abstract's 460 MPa (net, "at 10^6 cyclic life"; the body says 10^7) is 881/1.92 and the 375 MPa is 720/1.92. The two Ti-407 values in Table 2, 881 and 926 MPa, can be rebuilt from two step tests with a step of about 61 MPa (derivation: s = s_prev + ds*N/10^7; 924 - 61*0.71 = 881 and 986 - 61*0.96 = 927). Yet Table 3 shows fresh Ti-407 specimens failing at 816 MPa after 8.8 million cycles, 864 after 5.0 million and 924 after 4.5 million. With one specimen per level, those point to a 10^7 strength at or below about 816 MPa (425 MPa net, 66% of yield) rather than 459 MPa (72%); scatter cannot be excluded. The Ti-64 value of 720 MPa comes from one step test that failed 0.1 million cycles into its last block, so it is essentially the previous runout level. The statement that Ti-407 sustains more than 880 MPa therefore applies to step-loaded specimens, and it is an elastic nominal stress above both the 640 MPa yield and the tensile maximum (about 735 MPa engineering, about 800 MPa true; Fig. 2). The ordering of the two alloys survives: at 816 MPa the lives are 8.8 against 1.4 million cycles. A related inconsistency: the Fig. 5 caption says the 924 MPa, 2.9 million cycle specimen was a single-level test, while Table 3 marks it "step". What would resolve it: fresh-specimen tests to 10^7 cycles below 816 MPa and around 720 MPa, and stated step parameters.

#### I-2: The ranking rests on very few specimens and is not general to Ti-6Al-4V (B-01)

Ti-64 has two R = 0.5 results and Ti-407 five, with no runouts or scatter. Gao et al. [13] (abstract only) report notched Ti-6Al-4V at R = 0.5 surviving 5.6 million cycles (hard macrozones) and 58.6 million (soft) at 912 MPa. The Ti-64 here failed at 816 MPa after 1.4 million cycles, and the Ti-407 at 924 MPa after 2.9 and 4.5 million, so those published lives are no shorter than the Ti-407 ones either. Geometry, forging and orientation in [13] could not be checked beyond what the present paper says (Kt = 1.92), but the gap means the result may depend strongly on this Ti-64 product or cut. The paper does not discuss it. What would resolve it: replicated tests with orientation controlled relative to macrozones.

#### I-3: The two microstructures are not shown to be equivalent (A-01)

Table 1 gives primary alpha sizes of 7 um (Ti-407) and 14 um (Ti-64). In Fig. 1 the grains labelled Ti-407 are clearly the larger. An estimate by eye from one field each, using the 20 um bars, gives about 12-22 um for Ti-407 and 6-10 um for Ti-64. The disagreement with Table 1 is itself Minor (A-03), since no numbered conclusion uses grain size, but the aside that Ti-407 gains strength from finer grains would reverse. Sec. 3 claims equivalence only "in type"; the abstract says "roughly equivalent", and the discussion attributes the fatigue difference to slip without weighing grain size, lath size or texture. Macrozones and texture are not quantified. What would resolve it: the grain-size distributions and images behind Table 1, plus pole figures and heat treatments.

![Fig. 1a and 1b at a common scale](figures/fig1_grain_size.jpg)

*Compare the size of the smooth equiaxed grains: left (labelled Ti-407, tabulated 7 um) against right (labelled Ti-64, tabulated 14 um). From Fig. 1 of Langdon et al., arXiv:2612.15053v1, CC BY 4.0; the two embedded images were converted to greyscale, rescaled to a common scale, placed side by side and labelled.*

#### I-4: The contrast in tensile slip character is only partly shown (D-03)

Ti-64 is shown with surface steps and a planar array. No Ti-407 surface section or step measurement is shown; Fig. 6d itself shows straight parallel lines, and Fig. 6f is an invisibility condition (D-04). Conclusion 2 speaks of prismatic <a> dislocations in the tensile test, but Fig. 6 analyses basal ones. The number of foils and grains is not stated. What would resolve it: matched slip-trace and step-height statistics over many grains.

#### I-5: The mechanism is consistent with the data but not isolated (F-01, F-02)

The alloys differ in Al, but also in yield strength, grain and lath size, texture and probably O, Fe and Si; Worsnop et al. [6] show that O also changes slip localisation. Ordering is not measured. The pile-up relation (tip stress n times applied stress) is standard, but no n is obtained for Ti-407 or for the fatigued state, and pile-up length matters as much as planarity, so "chiefly responsible" is not shown. What would resolve it: one composition tested with and without ordering at matched microstructure, and measured band lengths and dislocation numbers.

#### I-6: The 3D-EBSD description is stronger than Fig. 10 shows (F-03, F-04)

On the Fig. 10c colour scale (read to about 0.05) the initiating grain has a prismatic Schmid factor of about 0.3-0.35 and its neighbours about 0.15-0.45, not "very low". A band of lower-factor grains is visible, but a low prism factor alone does not make a region hard, because basal slip may be well oriented, and the result is from one Ti-407 specimen. What would resolve it: c-axis angle and basal Schmid factor maps and a table of the touching grains.

## 4. Minor and cosmetic points

- A-03: Table 1 gives primary alpha sizes of 7 um (Ti-407) and 14 um (Ti-64), the reverse of what Fig. 1 shows (see I-3).
- A-04: the grain-size strengthening argument depends on the Table 1 assignment.
- E-07: that boundary stress from lack of slip transmission drove initiation is a suggestion from one post-failure foil with no comparison boundary; the paper calls the TEM a highly local observation.
- B-04: at R = 0.05, 624 against 590 MPa from one step test each does not resolve a difference.
- B-05: "At R = 0.05 ... 74% of the yield strength" should be R = 0.5; R = 0.05 gives 590/970 = 61%.
- B-06: from a Goodman estimate, the observed/predicted R = 0.5 peak is 0.78-0.82 (Ti-407, step), at most 0.73 (Ti-407, fresh 816 MPa) and 0.71 (Ti-64).
- B-07: Fig. 3 plots individual failure stresses, not 10^7 strengths; its R = 1 points (about 1655 and 2210 MPa) sit below Table 2's 1689 and 2283.
- C-05: flat facet appearance does not show absence of plasticity.
- D-02, D-04, D-05, D-06: single-plane count not shown; Fig. 6f (g = 0002) cannot show <a> dislocations; ordering presumed; tensile foils do not measure notch-plasticity tolerance.
- E-02 to E-05: order of prism systems not established; an <a> variant along the beam is invisible on zone; one-to-one transmission not resolvable; <c> and <c+a> not separated.
- F-06: this paper adds one case to the macrozone literature.
- Not tied to a claim: "31 h for 10^7 cycles" at 80 Hz should be 34.7 h; the g and B labels of Fig. 7 give g.B = 12, so a bar is misplaced; "Fig. 7f" does not exist; the text gives B = [11-20] for Fig. 8 while the labels read [1-210]; "in − 1" for n − 1.

## 6. References

[13] supports the order-of-magnitude statement it is cited for (abstract). [26] supports higher HCF endurance of Ti-407 (abstract). [6] supports slip localisation from Ti3Al (preprint full text). [33] supports the pile-up treatment (abstract). [22], [27], [38], [44], [45] were not opened; statements resting on them are unverified.

## 7. Methods

Sound: full listing of fatigue results; tilt fractography with an edge-on check; site-specific TEM from identified origins; 3D-EBSD with the uniaxial-loading limitation stated. Gaps: step parameters and runouts missing, and step results not reconciled with fresh specimens; composition and heat treatments not reported; limited diffraction conditions in TEM; only the prismatic Schmid factor mapped; no data statement.

## 8. What would settle the open questions

Items 1 to 3 address the fatigue, microstructure and slip findings; item 4 is needed to test the attribution (F-01) and item 5 the macrozone description (F-03, F-04).

1. Fresh-specimen S-N or staircase tests at R = 0.5 for both alloys, with runouts and orientation controlled.
2. Grain-size distributions, measured chemistry, heat treatments and pole figures for both forgings.
3. Matched slip-localisation statistics on both alloys, and ordering measured.
4. One composition with and without ordering.
5. Basal and c-axis maps of the 3D volume; TEM of uncracked control boundaries.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: microstructures and macrozones roughly equivalent | established in part |
| A-05: Ti-407 has much lower yield strength | established |
| B-01: superior mid-R notched fatigue | established in part |
| B-02: 460 against 375 MPa net | established in part |
| B-03: sustains more than 880 MPa | established in part |
| D-01: planar bands and surface steps in Ti-64 | established |
| D-03: planar in Ti-64, homogeneous in Ti-407 | established in part |
| E-08: banded against homogeneous slip at the origins | established |
| F-01: dislocation configuration explains the difference | established in part |
| F-03: soft grain in a hard macrozone | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Comparable microstructures and macrozones | 1 | Partially Supported | Major | High |
| A-02 | Primary alpha fractions | 1 | Supported | none | Medium |
| A-03 | Primary alpha grain sizes | 1 | Contradicted | Minor | Medium |
| A-04 | Grain-size strengthening offsets solid solution | 1 | Unsupported | Minor | Medium |
| A-05 | Ti-407 has the lower yield strength | 1 | Supported | none | High |
| A-06 | Al-driven slip planarity is a concern | 1 | Supported | none | Medium |
| B-01 | Superior mid-R notched fatigue of Ti-407 | 2 | Partially Supported | Major | Medium |
| B-02 | Net-section strengths 460 and 375 MPa | 2 | Partially Supported | Major | High |
| B-03 | Sustains more than 880 MPa, above yield | 2 | Partially Supported | Major | High |
| B-04 | Better at all R except R = 1 | 2 | Partially Supported | Minor | Medium |
| B-05 | 74% of yield at R = 0.05 | 1 | Contradicted | Minor | High |
| B-06 | Range-mean dip less apparent in Ti-407 | 2 | Unsupported | Minor | Medium |
| B-07 | Fig. 3 shows 10^7-cycle strengths | 1 | Contradicted | Minor | High |
| B-08 | Notch-root stress relaxation expected | 1 | Supported | none | High |
| B-09 | Consistent with Davey et al. | 1 | Supported | none | Medium |
| B-10 | Macrozone notch debit of an order of magnitude | 1 | Supported | none | Medium |
| C-01 | Slightly subsurface initiation | 1 | Supported | none | Medium |
| C-02 | Facet inclinations 48 and 55 degrees | 1 | Supported | none | Medium |
| C-03 | Near-basal initiating facets | 1 | Supported | none | Low |
| C-04 | Chains of similarly oriented grains | 1 | Supported | none | High |
| C-05 | Featureless facets mean no plasticity | 2 | Unsupported | Minor | Medium |
| C-06 | Facet geometry does not explain the difference | 2 | Supported | none | Medium |
| D-01 | Slip bands and surface steps in Ti-64 | 1 | Supported | none | High |
| D-02 | At least 166 dislocations on one plane | 1 | Partially Supported | Minor | High |
| D-03 | Planar in Ti-64, homogeneous in Ti-407 | 2 | Partially Supported | Major | Medium |
| D-04 | Fig. 6f shows a homogeneous network | 1 | Contradicted | Minor | High |
| D-05 | Planarity from ordering or alpha-2 | 2 | Unsupported | Minor | Medium |
| D-06 | More notch-root plasticity tolerated at low Al | 2 | Unsupported | Minor | Medium |
| E-01 | Two prismatic slip systems in the Ti-64 origin | 1 | Supported | none | Medium |
| E-02 | Which prism system formed first | 2 | Unsupported | Minor | Medium |
| E-03 | All dislocations visible along [11-20] | 1 | Contradicted | Minor | High |
| E-04 | Easy slip transmission across the subgrain boundary | 1 | Unsupported | Minor | Low |
| E-05 | <c+a> dislocations near the facet surface | 1 | Partially Supported | Minor | High |
| E-06 | Prismatic <a> dislocations in the Ti-407 origin | 1 | Supported | none | Medium |
| E-07 | Boundary stress drove facet initiation | 2 | Unsupported | Minor | Medium |
| E-08 | Banded slip in Ti-64 origin, homogeneous in Ti-407 | 2 | Supported | none | Medium |
| F-01 | Dislocation configuration explains the difference | 2 | Partially Supported | Major | Medium |
| F-02 | Pile-up scaling is chiefly responsible | 2 | Unsupported | Major | High |
| F-03 | Initiation in a soft grain within a hard macrozone | 2 | Partially Supported | Major | Medium |
| F-04 | Neighbours have very low prism Schmid factor | 1 | Contradicted | Major | Medium |
| F-05 | Value of 3D EBSD | 1 | Supported | none | Medium |
| F-06 | Macrozones limit many fatigue regimes | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gao et al. 2025, Int. J. Fatigue 194, 108820 | abstract | confirmed |
| C-002 | Davey et al. 2020, MATEC Web Conf. 321, 11044 | abstract | confirmed |
| C-003 | Worsnop et al. 2022, Nat. Commun. 13, 5949 | full_text | confirmed |
| C-004 | Eshelby et al. 1951, Phil. Mag. 42, 351 | abstract | confirmed |
| C-005 | Nicholas 2006, High Cycle Fatigue (book) | none | unverified |
| C-006 | Oberwinkler 2016, Int. J. Fatigue 92, 368 | metadata | unverified |
| C-007 | Britton and Wilkinson 2012, Acta Mater. 60, 5773 | metadata | unverified |
| C-008 | Liu and Dunne 2021, Int. J. Fatigue 142, 105971 | metadata | unverified |
| C-009 | Le Biavant et al. 2002, Fatigue Fract. Eng. Mater. Struct. 25, 527 | metadata | unverified |

## Appendix C: Limits of this review

- [13] and [26] were read as abstracts only; the publisher hosts were not reachable or returned no article text.
- [22] was not opened, so the step interpolation formula is reconstructed from the tables and the remarks on staircase practice are judgement. Whether step loading itself raises the strength of these alloys was not checked in the literature.
- [27], [38], [44], [45] and the background references were not opened; their records only were checked, and [2], [12], [24], [32] were not checked.
- Grain sizes, Fig. 3 points and Fig. 10 colours were read from the figures by eye; no segmentation or raw data were available.
- TEM remarks rest on the printed panels. No data or supplementary material is provided.
