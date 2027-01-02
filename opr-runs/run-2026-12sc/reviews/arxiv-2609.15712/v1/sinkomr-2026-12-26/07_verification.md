# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-022 | Ladak et al. 2013 (ref. [14]) | metadata | could not open | none | kept as unverified; no finding rests on it |

Valid: C-001 to C-021 and C-023 to C-027 (26 sources; access levels in `citations.json`). C-021 to C-027 were cited in the review without an entry and were added in this phase. C-008: the identifier was changed from the arXiv id to the journal DOI, so that the record matches the reference's year. [13] (C-001) was re-read for the electrode geometry, the depairing values and the oxidation statement; all hold. No individual wrinkle was contacted in it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | factor about 100 | 93-108 | text 1.07e-5; figure 1e-3 emu/g / 1e4 Oe = 1.0e-7; low-field 0.099e-5 per mT = 9.9e-8 | yes |
| B-03, B-04, B-05, 00_extraction | centres and half-widths of Figs. 6 and S5 | same | marker scripts rerun | yes |
| B-06 | field shifts 19 and 17 mT, 14 mT needed | 18-19, 17; 14.4 | (1.43+0.44)/0.099; point-by-point check; 1.43/0.099 | yes |
| C-01 | Jc 8e12 to 8e13 A/m^2 | same | 7.96e5 A/m / 1e-7 m and / 1e-8 m | yes, with d an assumption |
| C-08 | 0.13-1.3 ppm | same | 1.4e-5 / (r × 218), r = 0.05-0.5 | yes; wording of what r means corrected |
| B-08 | field equivalent 0.4 Oe | 40 Oe | 0.4e-5 / 1e-7 | no, corrected |
| B-08 | 7e-8 emu for 18 mg | 7.2e-8 | 0.4e-5 × 0.018 | yes |
| B-02 | ratio 1.08 | 1.08 | 1.07/0.987 | yes |
| Fig. 7 readings (B-07) | 2.15 at 10 K, about 0.4 at 350 K | consistent | page render | yes |

## 3. Quotations

All 31 claim texts were matched against a non-layout text of the paper: 30 exact; A-05 was not matched because of a line-break hyphen and was checked by hand against the abstract (verbatim).

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated for every change below; no other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | strong pinning in nanoscale regions keeps flux through ±1 T; a ferromagnet would be reversed too | partly | answered: pinned moments named, assumptions of the Jc estimate stated; verdict and Critical kept | — |
| C-10 | the correlation across three treatments is the evidence | yes | none | — |
| A-05, A-06 | raw images show periodic stripes only in the air sample | yes | none | — |
| B-04 | the paper reports the small shifts; the air offset is several times larger | partly | p. 14 point added; confidence Medium; Major kept (abstract and p. 12 state no trapping) | — |
| B-06 | exchange bias must be tested after removing the diamagnetic line | no | answered in block and I-3 | — |
| B-08 | non-zero, sign-following values reach about 390 K | yes | Major kept by the headline rule | — |
| B-01 | an axis-label slip; only relative values are used | no | severity lowered Major to Minor | pp. 10-13: comparisons are between samples on the same axes; offset, sign and temperature behaviour do not depend on the scale |
| D-01 | the conclusions need only wrinkle-associated superconductivity | no | severity lowered Major to Minor | pp. 13 and 15 rely on wrinkled regions, which [13] does claim |
| C-02, C-03, C-04, C-05 | the protocol and mechanism are interpretive; strong pinning | yes | none | — |
| C-08 | controls share the composition | yes | estimate reworded | — |
| C-09 | ref. [39] reported the effect earlier | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Field equivalent of the 390 K moment was 100 times too small | 40 Oe; a field artefact is now said to be unlikely | group_B | B-08 | no |
| 2 | Jc requirement said to hold up to room temperature, though the reversal was at 10 K; size assumption and ordinary ferromagnet case unstated | reworded | group_C, synthesis | C-01 | no |
| 3 | Impurity estimate read as a simple remanence, which ±1 T would reverse | frozen (hard or pinned) moment, iron-equivalent | group_C, synthesis, 05_methods | C-08 | no |
| 4 | "2.1 below 350 K" judged Contradicted although the sentence allows another reading | Partially Supported, Minor | group_B, synthesis | B-07 | yes |
| 5 | Figs. 6 and 7 called inconsistent without noting the different field histories | reworded | group_B, synthesis | B-07 | no |
| 6 | Severity above the rubric's test | Major to Minor | group_B, group_D, ref_13, synthesis | B-01, D-01 | severity only |
| 7 | Confidence too high for a judgement call | High to Medium | group_A, group_B, synthesis | A-04, B-04 | no |
| 8 | Susceptibility anisotropy "orders of magnitude" beyond what C-008 shows | "more than an order of magnitude" | group_B | B-02 | no |
| 9 | Sources described without a citation entry | C-021 to C-027 added | citations, group_D, synthesis | D-02, D-04, D-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-022 (ref. [14]); only the statement in D-02 that it was not read.
