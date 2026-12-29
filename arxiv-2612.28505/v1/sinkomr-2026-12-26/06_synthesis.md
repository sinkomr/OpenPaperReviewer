# Review of "The influence of AFM ironing on KPFM surface-potential mapping of monolayer MoS2"

| | |
|---|---|
| Paper | arXiv:2612.28505v1 |
| Notices on the paper | none found (arXiv listing, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper scans three PDMS-transferred MoS2 flakes on Au with AFM and KPFM before and after contact-mode "ironing". The images show clearly that ironing moves material into accumulations and changes the potential maps, and the Sample 2 contrast values can be reproduced from its maps. The Sample 1 and Sample 3 contrasts cannot: with the marked Au areas, the after-ironing maps do not allow the tabulated +326 mV and +121 mV. The potentials are referenced to a single HOPG reading although the neighbouring Au shifts by up to 259 mV between scans, so a common decrease in all three samples is not established. Most height profiles are longer than the rectangles they are said to come from, and nothing identifies the moved material as PDMS residue.

**In plain language.** The researchers dragged a tiny tip across very thin crystals to sweep off dirt, then measured height and electrical potential. The pictures show material being pushed into piles. Some of the key numbers do not match the pictures, and the reference used to compare before and after may not have stayed steady.

## 2. What the paper establishes

- Ironing changes topography and the potential pattern in the treated areas (D-07, D-06), with smoother patches and raised features that coincide with higher KPFM potential (B-05), consistent with displacement of material (B-06).
- In Sample 2 the Au-MoS2 contrast rises from about +87 to +135-139 mV; this review reproduced it from the colour maps (C-03).
- Within one map, taking the difference to adjacent Au removes a common tip offset (A-04). The paper states that residue and contact effects are not separated (D-03) and that its roughness values describe profiles only.
- The statements taken from other work that were checked match the sources at the level read (E-01 to E-07).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Sample 1 and Sample 3 contrasts do not match the maps (C-02, C-04, C-05)

Each KPFM image was converted back to volts with its own colour bar. Sample 2 gives +87 and +135 mV against +87 and +139 in Table 1, so the method works on these figures. In Fig. 1(d) the marked Au square averages 231 mV on a 0-464 mV scale; a contrast of +326 mV would need MoS2 at −95 mV, below the bottom of the scale, so no choice of MoS2 region gives it. No two 0.5 µm areas of the map differ by more than 169 mV. In Fig. 5(d) the marked Au averages 156 mV, and +121 mV would need MoS2 at 35 mV, below the 1st percentile of the map (square regions of 0.2 µm or more give at most about +63 mV). The Sample 1 sign reversal is therefore contradicted by its own figure. The increase of contrast magnitude in Sample 1 is not seen.

![Fig. 1(d) with the Au comparison square](figures/fig1d_au_region.jpg)

*What to look at: the square (dashed, lower right) is at mid-orange, about 0.23 V; nothing of comparable size in the map is 0.33 V lower. From Fig. 1(d) of Kusz et al., arXiv:2612.28505v1; cropped, and the Au square of Fig. 1(c) redrawn onto the KPFM panel.*

Resolution: raw maps and the region masks. If the displayed maps were processed differently from the analysed data, that needs stating.

#### I-2: The decrease "in all three samples" lacks a stable reference (A-03, C-01)

HOPG was read once, after the sample scans. The adjacent Au, not meant to change, moves by +177, −7 and −259 mV. The paper attributes this possibly to the tip and notes that contrasts cancel it; the same argument removes the support for the HOPG-referenced shifts. Referenced to adjacent Au, the tabulated shifts are −355, −52 and +41 mV (Sample 3 reverses; these numbers inherit the problems of 3.2 I-1 and only show that the reference matters). What stands is the Sample 2 decrease of about 50-60 mV.

#### I-3: The MoS2 regions are not identified (A-06)

No figure marks where any MoS2 mean was taken, and Au regions differ in position before and after. Every number in Table 1 depends on these choices.

#### I-4: Profiles do not fit the marked rectangles, and describe selected traces only (A-05, B-04)

The rectangles are 0.68-1.06 µm long in five of six panels, against profiles of 1.2-1.47 µm. Before and after areas are not shown to coincide. The profiles also leave out the accumulations: an approximate areal estimate from the images gives about fourfold higher roughness in the Sample 1 treated area, while for Sample 2 it depends on levelling and on the raised strip at the box edge, below which the box is smoother than before. The paper states that its values are not areal. "The plotted traces, and some cleared patches, are smoother" is the supported form.

#### I-5: Residue removal and reduced residue influence are not demonstrated (D-01, D-04)

Material is moved, but its composition is not measured. Trapped-substance blisters (which can be triangular on graphene and hBN [C-011], and which shift the work function on MoS2/Au [C-009]) and damage to the flake are not excluded. PDMS residue reported elsewhere is real but thin (about 2.5 nm [C-005]; see also [C-004]), so its identity here rests on morphology alone. No metric of residue influence on KPFM is defined; the Sample 1 map has more structure after ironing than before. What is seen is local removal of a surface pattern (Sample 2) together with new high-contrast accumulations.

## 4. Minor and cosmetic points

- A-02: monolayer identity rests on optical contrast only.
- A-07: "nearly the entire scan area" is hard to reconcile with Fig. 5(c).
- B-01, B-02, B-03: values match the plotted traces; origin open (I-4).
- C-06: much of the uniform central patch in Sample 3 lies on the Au side of the flake edge line; it is not shown to be cleaned MoS2. This deserves attention when revising.
- C-07: the RMS-shift comparison rests on open inputs.
- D-02: trapped charge is speculation; topographic crosstalk not excluded.
- D-05: no ironing condition was varied or given per sample.
- E-08: the reference-specimen detail of Nečas et al. was not checked.
- Cosmetic: panel letters printed above the profile plots in Figs. 4 and 6 disagree with the subcaptions; the arXiv listing title shows raw TeX.

## 6. References

Supports: [15] (abstract), [16], [17], [18], [19], [21] (abstract), [22], [23], [25]. Could not access: [27] beyond its abstract, [26] beyond its abstract. All 27 records match their DOIs. [18], [22], [23] were read as arXiv versions.

## 7. Methods

Sound: standard dry transfer; named ironing probe and force range; stated formulas; within-map contrast; stated limitations. Gaps: KPFM mode and settings; single reference reading; unmarked MoS2 regions; profile selection; per-sample ironing parameters; no chemical or integrity check; no uncertainties; data on request only.

## 8. What would settle the open questions

Smallest set for the Major findings, in order:

1. Release raw AFM/KPFM files with the region and profile masks, and recompute Table 1.
2. Repeat one or more flakes with HOPG bracketing every map and an unironed MoS2 area in the same frame, with KPFM mode stated.
3. Areal roughness on co-located areas before and after.
4. Raman/PL after ironing, and chemical identification (nano-IR or ToF-SIMS) of the accumulations.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: referenced potential decreases in all three samples | established in part |
| B-04: selected profiles show reduced range and RMS | established in part |
| B-05: flattening, raised features with higher potential | established |
| C-05: contrast magnitude up in 1 and 2, down in 3 | established in part |
| D-01: PDMS residue displaced and concentrated | established in part |
| D-04: ironing reduces residue influence on KPFM | established in part |
| D-06: supports use for local modification | established |
| D-07: morphology and potential distribution modified | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | sample preparation | 1 | Supported | none | High |
| A-02 | monolayer identity | 1 | Partially Supported | Minor | Medium |
| A-03 | HOPG referencing | 2 | Unsupported | Major | High |
| A-04 | contrast cancels the tip term | 1 | Supported | none | High |
| A-05 | profiles come from the white rectangles | 1 | Contradicted | Major | Medium |
| A-06 | MoS2 regions for the means | 2 | Cannot Evaluate | Major | High |
| A-07 | ironing covered nearly the whole Sample 3 scan | 1 | Unsupported | Minor | Low |
| B-01 | Sample 1 profile | 1 | Partially Supported | Minor | Medium |
| B-02 | Sample 2 profile | 1 | Partially Supported | Minor | Medium |
| B-03 | Sample 3 profile | 1 | Partially Supported | Minor | Medium |
| B-04 | selected profiles flatten | 1 | Partially Supported | Major | Medium |
| B-05 | local flattening, raised features with higher potential | 1 | Supported | none | High |
| B-06 | consistent with displaced material | 1 | Supported | none | Medium |
| C-02 | Sample 1 contrast sign change | 2 | Contradicted | Major | High |
| C-03 | Sample 2 contrasts | 2 | Supported | none | High |
| C-04 | Sample 3 contrasts | 2 | Contradicted | Major | Medium |
| C-01 | potential decreases in all three samples | 2 | Partially Supported | Major | High |
| C-05 | contrast magnitude up in 1 and 2, down in 3 | 2 | Partially Supported | Major | Medium |
| C-06 | uniform central region in Sample 3 after ironing | 1 | Partially Supported | Minor | Medium |
| C-07 | no monotonic relationship RMS versus shift | 1 | Cannot Evaluate | Minor | Medium |
| D-01 | PDMS residue displaced and concentrated | 2 | Partially Supported | Major | Medium |
| D-02 | trapped charge on accumulations | 2 | Unsupported | Minor | Medium |
| D-03 | contributions not separated | 1 | Supported | none | High |
| D-04 | ironing reduces residue influence on KPFM | 2 | Partially Supported | Major | Medium |
| D-05 | controlled ironing conditions | 1 | Unsupported | Minor | High |
| D-06 | supports use for local modification | 1 | Supported | none | Medium |
| D-07 | morphology and potential distribution modified | 1 | Supported | none | High |
| E-01 | Ochedowski work function | 1 | Supported | none | High |
| E-02 | Tilmann PDMS fragments | 1 | Supported | none | High |
| E-03 | Jain residues and strain | 1 | Supported | none | High |
| E-04 | Palai force dependence | 1 | Supported | none | Medium |
| E-05 | Kim bubbles | 1 | Supported | none | High |
| E-06 | Pollmann potential variations | 1 | Supported | none | High |
| E-07 | Sohn substrate dependence | 1 | Supported | none | Medium |
| E-08 | Nečas reference specimen | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Axt 2018 | full_text | confirmed |
| C-002 | Ochedowski 2014 | full_text | confirmed |
| C-003 | Palai 2023 | full_text | confirmed |
| C-004 | Tilmann 2023 | full_text | confirmed |
| C-005 | Jain 2018 | full_text | confirmed |
| C-006 | Kim 2019 | full_text | confirmed |
| C-007 | Rosenberger 2018 | abstract | confirmed |
| C-008 | Sohn 2017 | abstract | confirmed |
| C-009 | Pollmann 2021 | full_text | confirmed |
| C-010 | Nečas 2020 | abstract | confirmed |
| C-011 | Khestanova 2016 | full_text | corrected |
| C-012 | Markeev 2021 | abstract | unverified |

## Appendix C: Limits of this review

- No raw data: voltages and heights were decoded from 8-bit figure images. Contrasts are testable, absolute HOPG-referenced values are not.
- The MoS2 regions are unknown; alternatives tried are stated in the blocks.
- Areal roughness and profile reconstructions are approximate (unknown levelling).
- [27] full text and [26] beyond its abstract were not read (open copies of [26] are listed but could not be fetched); [15], [21] abstracts only.
- Checklist-card benchmark references were not reopened; no finding rests on them.
