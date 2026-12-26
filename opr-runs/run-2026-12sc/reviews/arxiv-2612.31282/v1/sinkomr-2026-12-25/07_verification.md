# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. None was wholly unreachable.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Berti et al. 2023 | abstract | could not open the content needed (the abstract does not show the morphology comparison) | none | kept as unverified; no verdict rests on it |

Valid: C-001 to C-010, C-012, C-013 (12 sources). Records of all 13 entries match (verify_citations.py). C-012 and C-013 were added here: the review stated a changed title for [6] and a correction notice for [40] with no table entry. Recorded quotations for C-001, C-002, C-003, C-005, C-007 were searched in the source text; C-008 to C-011 abstracts were fetched from Crossref. The full correction notice for [40] was not read. The review's other statement that all 40 references of the paper match by identifier rests on the Phase 1 lookup and was not rerun.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, I-2 | mean QPI 3.46, 3.16, 2.20, 2.41, 2.36 ×10⁶ | 3.46, 3.17, 2.14 to 2.20, 2.41, 2.36 | points re-read from Fig. 5b at 800 dpi (6 h: 4.15, 2.6, 2.27, 2.05, 1.8, 1.57; 14.44/6 = 2.41) | yes |
| D-05, I-2 | Welch p ≈ 0.06 | 0.046 (20 points at 3 h) to 0.056 (19); no Games–Howell pair below 0.05 | scipy Welch ANOVA and studentized range | reworded to 0.05–0.06 |
| D-05, I-2 | median 1/QPI 0.31 → 0.47 ×10⁻⁶; difference about 0.16 | control 1/3.25 = 0.31; 3 h 0.55; 6 h 1/2.16 = 0.46 | difference 0.15 to 0.24 | no; corrected |
| D-05 | 3 h points at 0.1 and 0.25 ×10⁶ lie above the loss range of Fig. S9 | 1/0.1e6 = 10e-6, 1/0.25e6 = 4e-6; S9 high-power floors reach about 1.9e-6 | Fig. S9 | yes |
| D-05 | 6 against 15 points at 6 h; 10 against 15 at 0.5 h | same | count, ±1 for overlaps | yes |
| D-02 | ANOVA p ≈ 2×10⁻⁵; 6 h − control 0.61, interval 0.36–0.86 | p = 2.0×10⁻⁵; 0.61; unadjusted 0.36–0.86, Tukey 0.26–0.97 | scipy on re-read Fig. 5a points | yes; interval now labelled |
| D-03, D-04 | means 0.91, 1.16, 0.95, 1.52, 0.94; ratio about 1.7 | 0.91, 1.17, 0.96, 1.52, 0.94; 1.68 | same | yes |
| B-02, I-3 | 14, 12, 18 at.% Nb = 1:6, 1:7, 1:4.6; top 32:68 | 86/14 = 6.1; 88/12 = 7.3; 82/18 = 4.6 | Fig. S2 tables | yes |
| B-07 | 1.79, 2.62, 2.79, 3.03, 3.24 Å⁻¹ | 1.787, 2.618, 2.786, 3.023, 3.235/3.239 | hexagonal d-spacing, a = 4.80, c = 6.59 | yes |
| C-07 | 100, 90, 140 mK | same | 9.12 − 9.02, 9.03, 8.98 | yes |

## 3. Quotations

build_claims.py matched 33 claim texts exactly and 2 as words only (A-07, B-10); B-03 was not found. All three span a page or figure break and were read against paper.txt: verbatim. Reference quotation for C-006 (ref_38.md) was a condensed wording and was replaced by a verbatim one.

## 4. Consistency

Verdicts, severities and confidences agree between scrutiny blocks, synthesis Appendix A and claims.json (claims.json is built from the blocks) after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Major) | [35] reports the metal-substrate interface as the largest participation for such a mask; the observable is total device loss | in part | kept; reasoning corrected (a conducting layer's lower face is still probed). Major because E-01 cannot be carried beyond this geometry without participation | — |
| E-01 (Major) | total loss barely moved while the layer grew more than tenfold, whatever its participation; p. 13 says "suggest ... not a leading source" | no | answered with evidence in E-01 and I-1; verdict kept, because the abstract says "demonstrate" and "Nb superconducting devices" from one resonator geometry | — |
| D-05 (Major) | "no observable effect" is what the tests show; p. 12 reports them | yes | none. Welch p is borderline on the plotted points and group sizes are uneven and unexplained | — |
| E-02 (Major) | the sentence (p. 13) is limited to "modest" protocols and to losses; 400 °C and up to 3 h show no significant change | yes | none: it speaks of device fabrication processes in general; headline claim standing in narrower form is Major | — |
| B-02 (Major) | the ratio is "approximate"; p. 16 says error bars cover broadening and uneven interfaces; crystallites sit inside a Si-rich layer, and the conclusion claims only "evidence of NbSi2 crystallites" | in part | severity lowered to Minor | p. 13–14 (conclusion) and abstract use "Si-rich" and "crystallites" but never the 1:5 ratio; B-06, B-07 and the loss results do not depend on it, so every conclusion stands with a caveat |
| B-09 (Major, Contradicted) | "Si-rich and Nb-rich" is relative, and fits the 400 °C film (top 53 ± 11 at.% Nb) | no | verdict kept (the annealed films contradict it as written); severity lowered to Minor | p. 7–8 and Fig. S2 give the correct compositions; the abstract's statements (bilayer, thickening, NbSi2, loss) do not use "Nb-rich", so correcting the two words leaves every other conclusion as written |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 rated Major | Minor (see Defence pass) | group_B.md, 06_synthesis.md | B-02 | severity only |
| 2 | B-09 rated Major | Minor (see Defence pass); issue I-3 moved to section 4 | group_B.md, 06_synthesis.md | B-09 | severity only |
| 3 | median 1/QPI difference understated | 0.46–0.54 at 3 h and 6 h; difference 0.15–0.25 ×10⁻⁶ | group_D.md, 06_synthesis.md | D-05 | no |
| 4 | Welch p given as 0.06 | 0.05–0.06, reading-dependent; no significant pair | group_D.md, 06_synthesis.md | D-05 | no |
| 5 | conducting-layer argument omitted that the lower face and the total loss are still probed | reworded; Nava abstract added as a basis | group_D.md, group_E.md, 05_methods.md, 06_synthesis.md | D-01, E-01 | no |
| 6 | interval in D-02 not labelled | unadjusted and Tukey intervals given | group_D.md | D-02 | no |
| 7 | [32] recorded as metadata only | abstract read; still unverified | ref_32.md, 06_synthesis.md | C-01 | no |
| 8 | condensed quotation in ref_38.md | verbatim | ref_38.md | none | no |
| 9 | [6], [40] notes without table entries | C-012, C-013 added | citations.json, 06_synthesis.md | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 ([32]), the paper's comparison of control-film morphology with earlier films; C-01 rests on the paper's own AFM data.
