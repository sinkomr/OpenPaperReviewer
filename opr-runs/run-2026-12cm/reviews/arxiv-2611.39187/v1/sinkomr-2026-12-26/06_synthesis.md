# Review of "Effect of microstructural inhomogeneity on load-dependent mechanical response and thermally induced shape memory recovery in plasma-sprayed NiTi coatings"

| | |
|---|---|
| Paper | arXiv:2611.39187v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper indents four plasma-sprayed NiTi deposits at five loads and follows the same imprints through a 150 °C anneal. It reports large indent-to-indent scatter, recovery that falls with load, differences between deposits, and near-complete recovery of shallow imprints. The design is useful, and the large scatter and the fall of thermal recovery from 50 to 500 mN (Table 6) are shown. Several general statements are wider than the paper's own tables: unloading recovery falls with load in two deposits, not four; the inverse ranking holds at 500 mN only; and "almost complete" recovery at 25 mN is a detection limit. The most important single problem is that Fig. 9 gives sample 2 residual depths that disagree with the load–displacement data, in one case exceeding the depth reached under load. No finding is rated Critical.

**In plain language.** The authors pressed a tiny tip into sprayed nickel–titanium coatings and then heated them to see how much of each dent heals. Dents do heal partly, and bigger dents heal less. Some summary statements go further than the numbers in the paper, and one graph does not match the tables for one of the four samples.

## 2. What the paper establishes

- Indents made at the same load differ widely in depth; at 25 mN in sample 1 by more than a factor of two (B-01). The relative spread of depth falls with load in samples 1 and 2 (B-02).
- At 500 mN, recovery on unloading spans 29–67 % and thermal recovery 35–60 % (B-06, C-03), and the 72–79 % totals for samples 1 and 2 recompute (D-03).
- Thermal recovery in Table 6 falls from 50 to 500 mN in all four deposits (C-02).
- Sample 2 is the deepest at every load (B-10). The anneal at 150 °C is well above Af (A-02).
- Good practice shown: all load–displacement curves plotted (one panel is incomplete, B-12); the same imprints followed through annealing; a repeat depth measurement about four months apart (C-07); roughness measured before and after (C-08); a confocal-against-curve check that holds for sample 4 (C-05).
- Local probes show fine and coarse grains, hardness differences and, in small volumes, austenite and twinned martensite (E-02, E-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Fig. 9 does not match the tables and curves (C-04, C-06)

For sample 2 at 50 mN, Fig. 9 shows a residual depth of 0.89 µm before heating. Table 4 gives a maximum depth under load of 0.66 ± 0.06 µm, and Tables 4–5 imply a residual of 0.26 µm. Fig. 9 also gives thermal recoveries of about 52 % (50 mN) and 63 % (100 mN) against 85 ± 8 % and 77 ± 10 % in Table 6. Sample 3 differs by about 30–45 % in residual depth at 50 and 100 mN. The conclusion that confocal and curve-derived depths agree "within a few %" was tested on sample 4 only. The paper does not show which data set is right.

![Fig. 9 with the residual depths implied by the tables](figures/fig9_sample2_check.png)

*What to look at: the red filled circles at 50 and 100 mN lie far above the crosses; at 50 mN the circle is also above the bar (maximum depth under load). From Fig. 9 of Tomáštík et al., arXiv:2611.39187v1; cropped, with crosses, bar and labels added by this review.*

#### I-2: Recovery on unloading does not fall with load in all deposits (B-05)

The abstract and conclusions say both kinds of recovery decrease with load. Table 5 shows this for samples 1 and 3. Sample 2 rises (60→67 %) and sample 4 is flat (35–40 %), as the results text itself says (p. 15).

#### I-3: Cross-deposit statements hold at some loads only (D-01, D-02, D-04)

The near-inverse ranking of unloading against heating holds at 500 mN, not at 100 or 250 mN. The largest-NiTi deposit recovers most on heating from 50 to 500 mN but least on unloading only at 500 mN. The results text gives these at 500 mN (p. 20); the abstract sentence and conclusions give no load. The most porous deposit is lowest in both measures at 50–250 mN and in total recovery from 50 to 500 mN (computed in D-04), but at 500 mN it cannot be separated from the lowest of the others within the ± values.

#### I-4: Near-complete recovery of shallow imprints is not measured (C-01, C-09)

At 50 mN three deposits recover 81–88 % (Table 6). At 25 mN the entries are "immeasurable", "< 100" or "~ 100". Residual depths implied by Tables 4–5 are 55–175 nm, against Rz of about 110–240 nm (Fig. 10). Unchanged roughness shows that nothing new hid the imprints, not that they vanished completely. These entries should be lower bounds with a stated detection limit.

#### I-5: The link from scatter to splat or grain structure is not tested (B-03)

Material heterogeneity is a likely contributor: the same instrument gives ±14 nm on sample 4 and ±74 nm on sample 1 at 25 mN. No indent is matched to the structure beneath it, EBSD covers sample 2 only, and sample 1, the most scattered, is called the most uniform in hardness mapping.

#### I-6: Phase fractions and room-temperature state (A-03, A-06)

The text calls the "transforming" matrix martensitic at room temperature, but Table 3 lists 27–48 wt% austenite, in proportions that differ between deposits (B19′ is 37–59 % of the NiTi), and TEM shows austenite. So the deposits do not share one room-temperature state. Table 3 has no stated quantification method. Taken at face value it implies about 44 at.% Ni (sample 3) to 52 at.% Ni (sample 2) from a 50 at.% powder, and no Ni4Ti3 reflection is marked in Fig. 3.

#### I-7: Causes assigned without a test (D-05, D-06)

"Governed by phase composition and porosity" rests on one deposit per condition, with several things differing at once. Samples 2 and 3, sprayed at the same power and feed rate, differ strongly. Pore collapse is not observed, and dislocations are shown in one lamella with no comparison (Fig. 15a). A simpler contributor is not discussed: the Rockwell tip is spherical only to about 1.34 µm (nominal 10 µm radius, 120° cone), and representative strain rises with depth on a sphere [C-003].

## 4. Minor and cosmetic points

- A-01: porosity image count not given.
- B-04: the load dependence of the scatter does not "confirm" a material origin, since a fixed depth error also shrinks in relative terms; the absolute scatter in Table 4 supports the origin better.
- A-04: Ni depletion is not measured; the paper's TEM reports a Ni-rich matrix, and the cited work, read as a preprint, reports matrix Ni enrichment [C-005].
- A-05: "15 Pa" and "sccm" look like unit slips for an RF torch (from recollection; unverified); sheath gas and H2, listed in a companion study [C-004], are absent.
- B-07: "highest elastic recovery at every load" is wrong at 25 mN.
- B-08: sample 4 is not lowest at 500 mN.
- B-09: samples 2–4 are not more uniform than sample 1 at 500 mN.
- B-11, E-04: transformation and reorientation explanations for sample 2 are untested.
- B-12: Fig. 6c shows nine curves; the 2043 nm indent is off the axis.
- B-13: the pore explanation for that indent is not imaged.
- E-01: grain sizes shown for one deposit, no distribution.
- E-03: hard regions are not identified by phase.
- E-06: the sample 1 particle reads about 75 at.% Ti, not NiTi2.
- E-07: the Ni-rich matrix is within EDX error of equiatomic.
- F-02: the dataset record is restricted.
- Fig. 2b has a black curve not in its legend; "± 25 %" on p. 17 has no clear meaning.

## 6. References

All 32 records match Crossref. Errata exist on [8] and [24]; their content was not read. [19] supports its use (abstract). [5] supports retained shape memory in a related system. [8], read as a preprint, does not support the Ni-depletion sentence. [14] and [18] were read as abstracts only, which do not settle the numbers cited. [4] and [15] could not be read.

## 7. Methods

Indentation: full curves and a wide load range; no area function, compliance, drift or contact-point information. Confocal recovery: a good same-imprint design with a repeat null; no noise floor, and validation on one sample. XRD: semi-quantitative without method or uncertainty. Local probes: informative but not co-located with the analysed indents. Statistics: ten indents per load, one deposit per condition.

## 8. What would settle the open questions

Most decisive first. The first two resolve the largest problems; there are no Critical findings.

1. Release the per-indent depths and regenerate Fig. 9 and Tables 4–6 from them (I-1).
2. Restate abstract and conclusions with the loads and deposits for which each trend holds (I-2, I-3).
3. State the confocal noise floor, or use AFM on the 25 and 50 mN imprints (I-4).
4. Run the same matrix on a dense homogeneous NiTi reference, and map phase and porosity at indent sites (I-5, I-7).
5. Rietveld analysis with bulk chemistry and oxygen content (I-6).
6. Replicate sprays per condition (I-7).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: up to 120 % deeper at 25 mN | established |
| B-02: scatter narrows with load in the most heterogeneous deposits | established |
| B-03: signature of splat-scale heterogeneity | established in part |
| B-05: recovery on unloading decreases with load | established in part |
| C-02: thermal recovery decreases with load | established |
| B-06: 29–67 % on unloading at 500 mN | established |
| C-03: 35–60 % thermal at 500 mN | established |
| C-01: 25–50 mN imprints recover almost completely | established in part |
| D-01: nearly inverse ranking | established in part |
| D-02: largest NiTi fraction, least then most | established in part |
| D-03: comparable 72–79 % totals | established |
| D-04: most porous recovers least in both | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | porosity by sample | 1 | Partially Supported | Minor | Medium |
| A-02 | anneal above Af | 1 | Supported | none | High |
| A-03 | room-temperature phase state | 2 | Partially Supported | Major | Medium |
| A-04 | Ni depletion explains the upward shift | 2 | Unsupported | Minor | Medium |
| A-05 | spray gas flows and chamber pressure | 1 | Cannot Evaluate | Minor | Low |
| A-06 | phase fractions | 2 | Unsupported | Major | Medium |
| B-01 | depth scatter at 25 mN | 1 | Supported | none | High |
| B-02 | scatter narrows with load | 2 | Supported | none | Medium |
| B-03 | scatter as a signature of splat-scale heterogeneity | 2 | Partially Supported | Major | Medium |
| B-04 | load dependence proves a material origin | 2 | Unsupported | Minor | High |
| B-05 | recovery on unloading decreases with load | 2 | Partially Supported | Major | High |
| B-06 | elastic recovery range at 500 mN | 1 | Supported | none | High |
| B-07 | sample 2 highest and only non-decreasing | 1 | Contradicted | Minor | High |
| B-08 | sample 4 lowest elastic recovery at every load | 1 | Contradicted | Minor | High |
| B-09 | samples 2–4 markedly more uniform | 1 | Contradicted | Minor | High |
| B-10 | sample 2 deepest at every load | 1 | Supported | none | High |
| B-11 | sample 2 behaviour from reversible transformation | 2 | Unsupported | Minor | Medium |
| B-12 | all ten curves shown | 1 | Contradicted | Minor | High |
| B-13 | deep indent due to a pore | 1 | Unsupported | Minor | Medium |
| C-01 | low-load imprints recover almost completely | 2 | Partially Supported | Major | High |
| C-02 | thermal recovery decreases with load | 1 | Supported | none | Medium |
| C-03 | thermal recovery range at 500 mN | 1 | Supported | none | High |
| C-04 | sample 2 low-load thermal recovery | 2 | Contradicted | Major | High |
| C-05 | confocal validated on sample 4 | 1 | Supported | none | Medium |
| C-06 | confocal and curve depths agree, generally | 2 | Contradicted | Major | High |
| C-07 | imprints stable at room temperature | 1 | Supported | none | Medium |
| C-08 | roughness unchanged by annealing | 1 | Supported | none | High |
| C-09 | disappearance is genuine recovery | 2 | Partially Supported | Major | Medium |
| D-01 | deposits rank inversely in the two recoveries | 2 | Partially Supported | Major | High |
| D-02 | largest NiTi fraction, least on unloading, most on heating | 2 | Partially Supported | Major | High |
| D-03 | comparable totals of 72–79 % | 1 | Supported | none | Medium |
| D-04 | most porous deposit recovers least in both | 2 | Partially Supported | Major | High |
| D-05 | differences governed by phase composition and porosity | 2 | Unsupported | Major | High |
| D-06 | mechanism of the load dependence | 2 | Unsupported | Major | High |
| E-01 | broad grain-size distribution | 1 | Partially Supported | Minor | Medium |
| E-02 | HSNI hardness and modulus | 1 | Supported | none | Medium |
| E-03 | hard regions assigned to phases | 1 | Unsupported | Minor | Medium |
| E-04 | sample 2 compliance includes martensite reorientation | 2 | Unsupported | Minor | Medium |
| E-05 | TEM phases in samples 1 and 2 | 1 | Supported | none | Medium |
| E-06 | NiTi2 in the sample 1 line scan | 1 | Partially Supported | Minor | Medium |
| E-07 | Ni-rich matrix explains austenite in sample 1 | 1 | Unsupported | Minor | Medium |
| F-01 | heterogeneity effect not previously quantified | 2 | Supported | none | Low |
| F-02 | reference dataset | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Samal et al., Surface Deformation Recovery by Thermal Annealing of Thermal Plasma Sprayed Shape Memory NiTi Alloys, Coatings 13, 433 (2023) | abstract | confirmed |
| C-002 | S. Samal et al., Recovery of deformation surface of superelastic and shape memory NiTi alloy, Applied Surface Science Advances 25, 100684 (2025) | abstract | unverified |
| C-003 | W. Ni, Y.-T. Cheng, D.S. Grummon, Recovery of microindents in a nickel–titanium shape-memory alloy: A self-healing effect, Applied Physics Letters 80, 3310 (2002) | abstract | confirmed |
| C-004 | S. Samal et al., Preparation and Characterization of Multilayer NiTi Coatings by a Thermal Plasma Process, Materials 17, 694 (2024) | abstract | confirmed |
| C-005 | S. Samal et al., HVAF spraying of NiTi coatings: Microstructure, phase transformation and shape memory behavior, Applied Surface Science Advances 34, 101038 (2026) | full_text | confirmed |
| C-006 | S. Samal, J. Zeman, J. Kopeček, P. Šittner, Thermal plasma spraying of NiTi powder for thick coating of shape memory alloy, Journal of Alloys and Compounds 984, 173962 (2024) | metadata | unverified |
| C-007 | J. Frenzel et al., On the effect of alloy composition on martensite start temperatures and latent heats in Ni–Ti-based shape memory alloys, Acta Materialia 90, 213 (2015) | metadata | unverified |
| C-008 | ISO 14577-1, Metallic materials — Instrumented indentation test for hardness and materials parameters | none | unverified |
| C-009 | W.C. Oliver, G.M. Pharr, An improved technique for determining hardness and elastic modulus using load and displacement sensing indentation experiments, Journal of Materials Research 7, 1564 (1992) | metadata | unverified |
| C-010 | Joint Committee for Guides in Metrology, Evaluation of measurement data: Guide to the expression of uncertainty in measurement, JCGM 100:2008 (2008) | metadata | unverified |
| C-011 | Dataset of Effect of microstructural inhomogeneity on load-dependent mechanical response and thermally induced shape memory recovery in plasma-sprayed NiTi coatings, Zenodo record 24579456 (2026) | abstract | confirmed |

## Appendix C: Limits of this review

- [4] and [15] were not read; [14], [18], [19] and [5] were read as abstracts (plus passages of [5]). Several publisher hosts are blocked in the environment where the review ran.
- [8] was read only as its arXiv version.
- The paper's dataset is restricted, so no raw data were checked.
- Values from Fig. 9 and Fig. 15b are read from the images (about ±0.03 µm and ±3 at.%).
- XRD indexing, TEM indexing and EBSD processing were not re-analysed.
- The statement on usual RF-torch units and on ISO 14577 practice is from recollection.
