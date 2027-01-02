# Verification log

Done in a fresh context: yes
Web access: yes

Records were looked up again with `verify_citations.py`. Source texts were checked in the copies downloaded in this run (C-001 to C-004, C-007). C-005 and C-006 were not reopened: their recorded abstract quotations were kept, and no finding depends on them.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Rondin et al., arXiv:1311.5214 | full_text | error | misattributed (year 2014; record says 2013) | patched; statements unaffected |
| C-008 | Erratum to the paper's ref. [27], cited in Phase 1 without a table entry | metadata | could not open (text not opened) | — | entry added as unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). One wording in D-03 went beyond C-002 ("Bloch-point walls"); corrected (see 6).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-1 wall charge and moment | Q 1.5×10⁻⁸ A·m; m 9×10⁻¹⁶ A·m² | 1.52×10⁻⁸; 9.1×10⁻¹⁶ | A = π(55 nm)² = 9.50×10⁻¹⁵ m²; Q = 2·8×10⁵·A; m = 8×10⁵·A·120 nm | yes |
| D-03, I-1 ratio | 0.9 (0.45–1.8) | 0.90 | 3m/(Qd) = 3Δ/(2d) = 360/400; factor 2 in Δ or d | yes |
| D-03 lower strand | (added) a few per cent | about 4% of the upper wall's charge term | (175/515)³ = 0.039 | yes |
| E-04, I-1 phase at 5.5 and 9.8 mT | about −0.25° | −0.33°, −0.31° (deepest, 5×5 median) | colour-bar inversion of the embedded Fig. 4 image | no: now "about −0.3°", ratio "at least three times" (was four) |
| E-09 residual at 9.2 mT | about −0.2° | −0.24° (5th percentile), −0.26° minimum | same, Fig. 5b | yes |
| B-06, I-3 share of NV pixels below −1 mT | about 5%; 1st percentile −1.7 mT | about 4%; −1.6 mT | colour-bar inversion of Fig. 2f, dashed line and labels excluded | corrected |
| E-05 upper bound | 10.9 ± 1.1 mT | 10.9 ± 1.1 | midpoint of 9.8 and 12.0 | yes |
| E-08 longitudinal threshold | 8.2 ± 1.0 mT | 8.2 ± 1.0 | midpoint of 7.2 and 9.2 | yes |
| E-10 anisotropy factor | about 2.4 | 2.44 | 11.0 / 4.5 | yes |
| C-02 ratios | 10.7, 16.7, 20; 0.65, 0.83; 0.44, 0.33, 0.29; 19, 4.4 | same | pitch/r; d/r; c·r/(r²+c²); d/5.7 nm | yes |
| D-01 ratios and gap | 3.3, 2.5, 1.7; 230 nm | same | (pitch/2π)/r; 2·170 − 110 | yes |

Physics checked against the schematics of Figs. 3 and 4. After saturation along +y the upper strand carries a head-to-head wall (positive net charge) and the lower a tail-to-tail wall. In Fig. 3f the charge term therefore predicts dark and the locked core bright, as D-03 says. In Fig. 3g both signs reverse. After unlocking in Fig. 4c, charge and core both predict dark. The inequality in E-04 holds by superposition only if wall position, width and shape are unchanged, and its wording now says so.

## 3. Quotations

All 38 claim texts were matched mechanically: 36 exactly; B-03 as words only (a page number splits the sentence) and C-02 not found (a hyphenated line break). Both were compared by hand and are verbatim.

## 4. Consistency

No differences between scrutiny blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | The sentence is tentative ("compatible", "supporting"); bright contrast excludes unlocked transverse walls | partly | defence added; verdict and Major kept, since the Conclusions (p. 13) say "demonstrate" and the core-versus-charge sign is not computed | — |
| E-04 | Positive-to-negative switch is what core reversal predicts (p. 10) | partly | defence added; wording narrowed to unchanged wall position and shape; broadening added as an alternative; Major kept | — |
| E-11 | The unlocked state is held by the field (p. 10), so it should re-lock on removal | no | defence added; Major kept: an expectation is stated as a result | — |
| E-12 | Locked cores oppose the initialising field, which implies coupling (pp. 7–8); p. 12 says "supports" | no | defence added; Major kept: the abstract says "confirm" and this argument rests on D-03 | — |
| B-06 | Only the alternation and period are used | no | severity lowered Major → Minor; verdict kept | p. 6 ("similar spatial modulation and periodicity") and Conclusions p. 13: no conclusion uses the field values, and Fig. 2h's negative side stays within 1 mT |
| B-08 | No reply in the paper explains values above the bias | no | verdict kept (Contradicted); severity lowered Major → Minor | same passages: a corrected bias or processing statement leaves every conclusion standing |
| E-09 | Wall motion is given as what "is expected", and Fig. 5c as a "Schematic interpretation" | no | severity lowered Major → Minor; verdict kept | p. 12 and Fig. 5c caption; the measured 9 mT threshold and the Conclusions do not depend on imaging the motion, and the residual is of single-domain size (Fig. 2g) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-06, B-08 rated Major though no conclusion uses the NV values | Minor; main problem I-3 moved to section 4 | group_B, 06 | B-06, B-08 | no |
| 2 | E-09 rated Major | Minor; removed from I-2 heading, noted in section 4 | group_E, 06 | E-09 | no |
| 3 | E-07 called Contradicted: an unshown fourth series is not an inconsistency, and "mirrored" was an inference | Unsupported, Medium; wording says no series is shown | group_E, 05, 06 | E-07 | Contradicted → Unsupported |
| 4 | Post-switch phase and ratio overstated | −0.3°, at least three times | 00, group_E, 06 | E-04 | no |
| 5 | "Unlocked signal should be larger" lacked its condition | condition and broadening added | group_E, 06 | E-04 | no |
| 6 | "Bloch-point walls" attributed to C-002 | "vortex or hybrid walls" | group_D | D-03 | no |
| 7 | NV pixel share | about 4% | group_B, 06 | B-06 | no |
| 8 | C-007 year; erratum missing from the table | fixed; C-008 added | citations.json, 01, 06 | none | no |
| 9 | Figure crop cut through a label and a neighbouring panel letter | recropped from the embedded image | figures/fig4c_crop.png | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (the existence of an erratum to ref. [27], a note in Phase 1; record only). [23] was read as abstract; its use for field-driven wall motion was not checked, and no finding rests on it. Supplementary sections 1–6 were not available.
