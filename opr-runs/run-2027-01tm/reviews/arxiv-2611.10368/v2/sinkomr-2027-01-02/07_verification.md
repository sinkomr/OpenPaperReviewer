# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Wang, Wu, Zhao, CeCoGe3 | full_text (preprint) | error | misattributed | called a preprint, but published as npj Comput. Mater. 12, 171; reference and D-02 text updated |
| C-011 | Paschen et al. 1998 | metadata | could not open | — | left unverified; no finding rests on it |
| C-012 | Desgranges and Schotte 1982 | none | could not open | — | left unverified; the A-06 remark stays marked |
| C-014 | Li et al. 2025, ref. [23] | none | could not open | — | not opened in this phase; B-11 says the value was not checked |
| C-015 | Shen et al. 2026, ref. [21] | none | could not open | — | not opened in this phase; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009, C-010, C-013 (10 sources). Added in this phase: C-010 to C-015 (cited in the drafts without an entry, or, for C-013, found while checking D-02).

Notices mentioned by the review: the correction on ref. [5] is on its Crossref record (doi:10.1038/s41467-024-55351-2); confirmed. The correction flag on ref. [48] points to the article's own DOI; the checklist wording was narrowed.

A single further search for prior work on D-02 found C-013. It was not an exhaustive priority search.

## 2. Numbers

Curve coordinates were read from the vector drawings of Figs. 2a, 3a and 3b, with axes calibrated on the drawn ticks. Fig. 2a has two light grey curves of one colour; the lower one was taken as 10 K, since M falls as T rises (with the upper one the 10 K fit gives S ≈ 0.05 and R0 ≈ 0.011).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-12, 05 Topic 1: hand-read M and ρ at 1–6.5 T | table | M 0.20–1.00 µB, ρ 0.022–0.123 µΩ cm at 10 K | median of curve points at each field | yes, within reading error |
| B-12: R_S at 10 K and low T (R0 free) | 0.069 vs 0.078 | 0.081–0.085 vs 0.072–0.078 | least squares ρ = R0 B + S M, 1–7 T | no; conclusion holds more strongly; text updated |
| B-12: R_S with R0 = 0.0085 | — | 0.071–0.073 vs 0.074–0.076 | mean of (ρ − R0 B)/M | yes (change ≤ about 5 %) |
| B-12: R_S(10 K), R0 0.0075–0.0095 | 0.064–0.076 | 0.066–0.079 | same | yes, updated |
| I-3: 10 K intercept | 0.013–0.020 µΩ cm, 20–30 S/cm | 0.016–0.031 µΩ cm, 17–42 S/cm | line fits over 4–6.5, 5–8.9, 7–8.9 T to ρ or σ | window dependent; text updated |
| B-12: paper's "∼20 S/cm around 10 K" | 20 | Fig. 3c lowest point about 32 | read from Fig. 3c | text and figure differ; added |
| B-08: change in σ_A and σ_xx, 10 to 3.5 K | ×4.5, +0.8 % | ×4.5, +0.8 % | 143/32; 3.735/3.705 | yes |
| B-09: skew and σ_xx² changes below 3.5 K | 6 and 12 S/cm | 6.3 and 12.9 | 143 × 4.4 %; 143 × 9.0 % | yes |
| C-07: DFT against experiment | 40–50 % | 38–50 % | 220/160; 240/160 | yes |
| B-03: mobility | 3.1 cm²/V s, factor 230 | 3.13, 228 | 39 060 S/cm / (7.8e22 × 1.602e-19) | yes |
| B-04: AHC | 160 S/cm | 162 | 0.106 / 25.6² × 1e6 | yes |
| B-10: Hall angle | 0.24° | 0.235° | atan(160/39 000) | yes |
| A-05: S(T_N)/R ln 2 | 0.42 | 0.416 | 2.4/5.76 | yes |

A-07 to A-10 (Contradicted): Figs. 1f, S2a and S2b were looked at again; no upturn, maximum, 50 K hump or field-dependent peak is drawn. The A-10 reading rests on Phase 3. The slopes quoted in B-02 were not rechecked.

## 3. Quotations

All 36 claim texts were matched against plain.txt by `build_claims.py`. Those not matched (A-02, B-04, B-06 to B-09, B-11, B-12, C-01, C-04, C-06, and A-06 on symbols) were compared by hand or involve superscripts, ellipses or column breaks; those behind Major findings (B-08, B-09, B-12) are verbatim. Source quotations behind Critical and Major findings (C-001 to C-005) were found in the copies read.

## 4. Consistency

D-03 and all other claims agree between block, synthesis Appendix A and `claims.json` after the changes below. The checklist's statement that ref. [73] is truncated was wrong (a column break) and was removed from it and the synthesis.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (Critical) | Fig. 1c and S6a show heavy nodal lines near E_F, and a Kondo lattice puts heavy bands there | partly | answered with evidence in I-1; kept | — |
| B-05 (Major) | the abstract claims a large AHE below T_K, which Fig. 3c shows | yes | kept: the link to T_K and Kondo correlations still needs narrowing | — |
| B-08 (Major) | skew scattering off fluctuating moments need not follow σ_xx | no | verdict Contradicted → Unsupported; severity kept; blocked-by B-12 removed | Sec. III, pp. 5–6 cites heavy-fermion skew-scattering work [58, 59] beside the σ_xx law; the data show no scaling but do not exclude such scattering, so the attribution is unshown, not disproved |
| B-09 (Major) | σ_xx lies in the intrinsic range (Fig. 3d) | yes | none | — |
| B-12 (Major) | σ_A is defined as the extrapolated intercept, and that number does fall | no | verdict Contradicted → Unsupported; severity kept | Sec. II, p. 4 ("by extrapolating high-field Hall conductivity data to zero field"); the reported number follows that definition, but it is not shown to measure the anomalous response at 10 K, which also depends on R0 not changing |
| C-07 (Major) | Sec. II, p. 5 already says "qualitative" | yes | kept: the Discussion says "quantitatively" and attributes the value to the nodal lines | — |
| C-09 (Major) | m ∥ b breaks the mirrors and DFT gives σ_zx | yes | none | — |
| D-02 (was Critical) | priority is for explicit identification as Kramers lines in a Kondo lattice, apart from "general nodal lines", with an AHE | no | verdict Contradicted → Partially Supported; severity Critical → Major | Sec. I, p. 2 ("first explicit identification of KNL topology in a Kondo lattice system"); the prior works use other names and measure no Hall effect, so that narrower priority stands |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | CeCoGe3 work called a preprint | published reference given | synthesis, 01, ref file, citations | D-02 | no |
| 2 | D-02 rated beyond the narrower form the paper's wording allows; prior CeTX3 work missing | re-judged; C-013 added | group_D, synthesis, ref file | D-02 | Contradicted/Critical → Partially Supported/Major |
| 3 | B-08 contradicted beyond what the data exclude | re-judged | group_B, synthesis | B-08 | Contradicted → Unsupported |
| 4 | B-12 rested on a hand reading and one window | vector check; re-judged | group_B, 05, synthesis | B-12, B-05 | Contradicted → Unsupported |
| 5 | 1.8 K remanence remark (above T_N) used against the FM reading | removed | synthesis, ref_28 | none | no |
| 6 | Ref. [73] called truncated | removed | 01, synthesis | none | no |
| 7 | Text (20 S/cm) and Fig. 3c (32) differ, not noted | added | group_B, synthesis | B-12 | no |
| 8 | Session network blamed for Paschen not being read | reworded | synthesis | none | no |
| 9 | Smallest set for the Critical finding included a Major-only analysis | reordered | synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its wrong form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (none); C-012 (the remark in A-06 that the entropy relation is for a paramagnetic impurity); C-014 (none; the CePd2P2 value is stated as not checked); C-015 (none).
