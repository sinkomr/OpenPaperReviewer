# Review of "Controlling magnetization compensation in Co/Tb ferrimagnetic multilayers by Au buffer thickness"

| | |
|---|---|
| Paper | arXiv:2612.30643v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that the thickness d of an Au buffer under Pt changes the magnetization compensation temperature TComp of [Co(0.7)/Tb(t)]×6 multilayers, and attributes this to interfacial roughness. The central effect holds: for d = 3, 5 and 10 nm, TComp rises by 200 K or more, in the same order in two deposition runs. What does not hold as written is the link to roughness. In the paper's own data, two buffers with nearly a factor of two in roughness give the same TComp, a sample on a rougher surface (d = 3 nm) has a much lower TComp than one on a smoother surface (d = 0), and the minimum does not sit at the smoothest buffer for t = 0.7 nm. Roughness was measured only on uncapped Au/Pt surfaces. The 400 K upper end of the range lies above the highest measurement temperature, and the cause of the change on heating is not identified. No finding is Critical.

**In plain language.** The authors changed one buried layer and saw a magnetic "balance temperature" move a lot. That movement is convincing. The explanation that surface bumpiness is what sets it is only partly shown.

## 2. What the paper establishes

- The Au buffer thickness changes TComp of as-grown stacks by 200 K or more at fixed nominal Co and Tb thicknesses (C-01, C-04). An independent second deposition run reproduces the ordering, which is a strong element.
- The representative sample compensates near 221 K (B-01), with a sign change of the field-cooled moment and a diverging hard-component switching field.
- Au/Pt surfaces roughen from about 0.3 nm at d ≤ 1 nm to about 0.7 nm at 8-10 nm (A-02).
- The soft sub-loop has a small coercivity at all temperatures (B-04).
- Heating to 390 K in the measurement sequence moves TComp down by about 60 K in the samples shown (D-02), and annealing effects are known at higher temperatures (D-04).
- Intermixing is offered, carefully, as a possible origin (E-01), and the earlier Au-buffer result is cited correctly (F-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: TComp does not follow roughness as stated (C-03, C-07)

At t = 0.9 nm (Fig. 5), d = 0 and d = 5 nm give 315 ± 15 and 313 ± 16 K with RMS 0.31 and 0.60 nm; d = 3 nm (RMS 0.44 nm) gives 147 ± 16 K, far below the smoother d = 0 sample. At t = 0.7 nm (Fig. S2) the lowest TComp is at d = 3 nm (90 K), not at the smoothest buffer (141 K at 1.5 nm), so the SI statement that the trend is reproduced for all three Tb thicknesses is contradicted by its own figure. There is no d = 0 point at t = 0.7 and no d = 1.5 point at t = 0.8; at t = 0.8, d = 0 gives 270 K against 90 K at d = 3 nm. The paper's caveat that RMS describes the thinnest buffers incompletely (p. 11) is not carried into the abstract or the SI. What stands: above 3 nm both TComp and RMS increase. Resolve with repeated samples at d ≤ 3 nm and roughness measured on the stacks.

#### I-2: Roughness of the magnetic interfaces is not measured (A-01)

RMS values come from uncapped Au(d)/Pt(5) surfaces. No change is resolved between 0 and 1 nm, and d = 1.5 nm, used for magnetometry, has no roughness value. What stands: Au thickness controls the roughness of the growth surface above about 1 nm. X-ray reflectivity on the capped stacks would test the transfer.

#### I-3: The 400 K end of the range is not a measured value (C-02)

Two samples are quoted at 400 ± 20 K, but loops stop at 390 K (Sec. 2.3). The SI takes TComp from the coercivity divergence but does not say how one at or above the last loop was located. The repeat series gives 388 and 395 K, within the loop window. More important, the first field-cooled curve stops at 300 K, so no value above room temperature is known to be as-grown. The paper cautions that values above room temperature may be affected by heating; the 10 nm, t = 0.7 sample changes sign near 290 K after heating against 354 K quoted. What stands: tuning from about 90 K to above room temperature.

#### I-4: What changes is not identified: composition, oxidation or interfaces (C-08, D-01)

The deposited composition is fixed by design, but active amounts and oxygen were not measured. Selective Tb oxidation changes compensation in Au-capped Tb/Co multilayers after ion bombardment [C-009], and dead layers shift it in RE-TM films [C-006]. Oxidation would also lower TComp on heating, the sign observed. The authors can point to the Au cap (Sec. 2.1), whose continuity was not tested. The paper notes that its intermixing model predicts the opposite sign for heating. The instability is shown (Fig. S3); that it is an interface rearrangement, and that morphology rather than effective composition sets TComp, is not. A depth profile of Co, Tb and O across d, before and after heating, would separate these.

#### I-5: The "route" and "practical way" conclusions are broader than the data (F-03, F-04)

The route demonstrated is buffer thickness in as-grown films. Roughness as the control variable is not shown (I-1); above 3 nm, where it does rise with TComp, so does d. Replicates differ by up to 59 K, and 390 K shifts TComp by about 60 K. What stands: a coarse, ordered shift of TComp in as-grown films at fixed nominal composition.

## 4. Minor and cosmetic points

- "Both sets agree within the uncertainty" is contradicted by Fig. 4: 90 ± 25 vs 149 ± 15 K (t = 0.8, d = 3) and 313 ± 16 vs 364 ± 18 K (t = 0.9, d = 5) (C-06). The ordering is still reproduced.
- Fig. 3d shows the soft sub-loop carrying the larger moment from 150 K upward, including far above TComp, against the text (B-05).
- The coercive field as defined goes to near zero at TComp; the hard component's field diverges (B-02).
- The sum of the sub-loops misses the 150 K saturation level by about 14% (B-03).
- A single TComp per sample is shown only for the hard component, and criteria differ by up to about 18 K (B-06).
- Thicker Tb does not raise TComp at d = 1.5 nm, or from 0.7 to 0.8 nm at d = 3 nm in run 1 (C-05).
- The smoothest surface cannot be placed at 1 nm rather than 0 nm (A-03).
- Island coalescence and columnar growth are not shown (A-04); conformal transfer through the stack is assumed (A-05); roughness-driven mixing is asserted (E-02).
- Other buffer materials are untested for TComp (A-06); an identical cap recipe does not show identical protection (A-07); PMA is not demonstrated with in-plane loops (A-08).
- Multidomain formation is inferred from loop shape only (B-08).
- Sub-loop behaviour "in all samples" and heating changes for "all samples" cannot be checked from the data shown (B-07, D-03).
- Simulations use 50 at.% Tb against about 26-31 at.% in the samples (E-03).
- The anisotropy statement drops the SI's own caveat that samples cannot be compared (E-04).
- FIB damage does not rule out structural study; XRR is not discussed (E-05).
- The structural statement resting on reference [23] could not be checked (E-06).
- References [8] and [9] attribute compensation shifts after ion treatment to a lost Tb moment (in [9] by oxidation), not to modified interfaces (F-01).
- The SI gives TComp of the 3 nm samples as 70-140 K; Fig. 4 gives 90-149 K.

## 6. References

[15] (preprint read), [28] (preprint), [20], [6], [25] and [26] support the statements checked. [27] supports the FIB argument only in part. [8] does not support modification of interfaces, and [9] attributes its shift to Tb oxidation. [11] was read as an abstract only. [23] could not be read (record only). All 28 records match.

## 7. Methods

Sound: a buffer series with an independent second deposition; temperature-dependent loops together with field-cooled M(T); deposition conditions held fixed; disclosed exclusion of unresolved points near TComp; a heating remeasurement that exposed an instability and is reported openly in the paper. Gaps: roughness on a proxy surface only; no verification of deposited amounts or oxidation; per-criterion TComp not tabulated; decomposition without residuals; simulation not at the sample composition; no data statement.

## 8. What would settle the open questions

1. Depth-resolved Co, Tb and O profiles (or RBS plus XRR) across the d series, before and after heating. Settles I-4.
2. XRR roughness of the capped stacks and repeated TComp at d = 0, 1.5 and 3 nm for all t. Settles I-1 and I-2.
3. A second buffer material giving matched roughness, to test whether RMS alone sets TComp.
4. Measurement above 400 K, or a stated extrapolation, for the two top points (I-3).
5. Replicate calibration and stability at operating temperature (I-5).
6. Simulations at the experimental composition and period; release of data and input files.

The smallest set for the Major issues is items 1, 2 and 4.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: buffer thickness engineers TComp | established |
| A-01: buffer controls interfacial roughness | established in part |
| C-02: range about 90 to 400 K | established in part |
| C-03: TComp tracks the morphology | established in part |
| D-01: anneal reveals metastable interfaces | established in part |
| E-01: intermixing a possible origin | established |
| F-03: interface route to tune TComp | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Buffer controls interfacial roughness | 2 | Partially Supported | Major | Medium |
| A-02 | RMS range | 1 | Supported | none | High |
| A-03 | Smoothest surface at 1 nm | 1 | Partially Supported | Minor | High |
| A-04 | Growth mode of Au | 1 | Partially Supported | Minor | Medium |
| A-05 | Conformal transfer of roughness | 2 | Unsupported | Minor | Medium |
| A-06 | Other buffers would serve | 2 | Unsupported | Minor | Medium |
| A-07 | Capping layer ruled out | 1 | Unsupported | Minor | Medium |
| A-08 | Perpendicular anisotropy | 1 | Partially Supported | Minor | Medium |
| B-01 | TComp of representative sample | 1 | Supported | none | High |
| B-02 | Divergence at TComp | 1 | Partially Supported | Minor | High |
| B-03 | Decomposition reproduces loops | 1 | Partially Supported | Minor | High |
| B-04 | Soft sub-loop coercivity | 1 | Supported | none | High |
| B-05 | Soft moment smaller far from compensation | 1 | Contradicted | Minor | High |
| B-06 | Single TComp per sample | 2 | Partially Supported | Minor | High |
| B-07 | Same behaviour in all samples | 1 | Cannot Evaluate | Minor | High |
| B-08 | Multidomain state | 1 | Unsupported | Minor | Medium |
| C-01 | TComp engineered by buffer thickness | 2 | Supported | none | Medium |
| C-02 | Range 90 to 400 K | 2 | Partially Supported | Major | High |
| C-03 | TComp tracks morphology | 2 | Partially Supported | Major | High |
| C-04 | Monotonic increase from 3 nm | 2 | Supported | none | High |
| C-05 | Thicker Tb raises TComp | 1 | Partially Supported | Minor | High |
| C-06 | Repeat series agrees | 2 | Contradicted | Minor | High |
| C-07 | Minimum at smoothest interface for all t | 2 | Contradicted | Major | High |
| C-08 | Morphology rather than composition | 2 | Partially Supported | Major | Medium |
| D-01 | Anneal reveals metastable interfaces | 2 | Partially Supported | Major | Medium |
| D-02 | Decrease of about 60 K | 2 | Supported | none | Medium |
| D-03 | All samples change | 1 | Cannot Evaluate | Minor | High |
| D-04 | Higher-temperature annealing literature | 1 | Supported | none | Medium |
| E-01 | Intermixing a possible origin | 2 | Supported | none | Medium |
| E-02 | Roughness promotes mixing | 2 | Unsupported | Minor | Medium |
| E-03 | Simulations reproduce direction | 2 | Partially Supported | Minor | Medium |
| E-04 | Anisotropy changes with buffer | 1 | Unsupported | Minor | High |
| E-05 | FIB would modify the state | 1 | Partially Supported | Minor | Medium |
| E-06 | Thin layers behave as alloys | 1 | Cannot Evaluate | Minor | Medium |
| F-01 | Ion treatment modifies interfaces | 1 | Partially Supported | Minor | High |
| F-02 | Previous Au-buffer result | 1 | Supported | none | High |
| F-03 | Interface route to tune TComp | 2 | Partially Supported | Major | Medium |
| F-04 | Practical way to set TComp | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Verbeno et al. 2023 [15] | full_text (preprint) | confirmed |
| C-002 | Avilés-Félix et al. 2021 [28] | full_text (preprint) | confirmed |
| C-003 | Frąckowiak et al. 2018 [20] | full_text (part) | confirmed |
| C-004 | Zhang et al. 2022 [11] | abstract | confirmed |
| C-005 | Ertl et al. 1992 [23] | metadata | unverified |
| C-006 | Suzuki et al. 2023 [6] | abstract | confirmed |
| C-007 | Heigl et al. 2021 [25] | abstract | confirmed |
| C-008 | Avilés-Félix et al. 2020 [14] | full_text | confirmed |
| C-009 | Kiphart et al. 2025 [27] | full_text (preprint) | corrected |
| C-010 | Rodriguez E. et al. 2026 [26] | full_text (preprint) | confirmed |
| C-011 | Hunt et al. 2025 [8] | full_text (preprint) | confirmed |
| C-012 | Frąckowiak et al. 2021 [9] | full_text | corrected |
| C-014 | Avilés-Félix et al. 2019 [5] | abstract | confirmed |
| C-015 | Al-Qawasmeh et al. 2022 [12] | abstract | confirmed |
| C-017 | García et al. 2009 | abstract | confirmed |

## Appendix C: Limits of this review

- Reference [23] was not read; [11], [6], [25], [5], [12] and García et al. as abstracts only; [15], [28], [27], [26], [8] as preprints. Several publisher hosts were blocked or refused requests.
- References [1]-[4], [7], [10], [13], [16]-[19], [21], [22] and [24] were checked for their records only or not relied on.
- Values read from plots carry about ±3 K (Fig. 4) and ±5 K (Fig. S3) reading uncertainty.
- Atomic densities used for the at.% Tb estimate are textbook bulk values, not from a source opened here.
- No raw data or simulation inputs were available.
- Citation C-003 was read in part; the passages relied on were rechecked in the Europe PMC full text.
