# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the paper text but not the reasoning behind the review)
Web access: yes (arXiv and Crossref reachable; publisher sites not tried beyond what the review already recorded; sources behind them are marked unverified)

## 1. Sources

Order followed: `verify_citations.py` on the draft `citations.json`, then `build_claims.py --paper … --write`, then the source checks below.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Pradhan et al. [18] | full text (arXiv:1111.6284, `refs/vil.txt`) | valid. The script flagged "year" because the arXiv posting is 2011 and the journal year is 2012; Crossref gives Solid State Commun. 152, 284–287 (2012), doi:10.1016/j.ssc.2011.11.029, so the identifier was changed to that DOI and the script now matches | none | kept confirmed; note says the text read is the preprint |
| C-007 | Huang et al. [29] | full text of the arXiv preprint (arXiv:2307.12132) | valid, but the review's statement "I could not open it" was out of date and its use was incomplete: Table II gives A1g vectors for Bi2Te3 (XRD) and Bi2Se3 (DFT) only; "Sb" occurs only in its reference list | other (the review had left its content unchecked) | B-02, B-05, ref_29, Phase 1 table, synthesis and citations.json updated; status confirmed (supports the revised review statement); the paper's citation of it for Sb2Te3 vectors is "Does not support" |
| C-014 | Mertens et al. [31] | metadata (Crossref) | the review described the cited study as one "whose printed title reads Sb2Te2". Crossref's title is Sb2Te3; "Sb2Te2" is a misprint in the paper's reference list | misattributed (review's description) | B-08, synthesis and Phase 1 table corrected; year added to the reference text so the script matches |
| C-018, C-019, C-020, C-021 | [11], [20], [9], [10] | metadata | D-06 said [9–11] and [20] all name Bi0.5Sb1.5Te3 or "bismuth antimony telluride" in their titles. The title of [10] (Kim et al.) names no composition | other | D-06 corrected; confidence lowered to Low because the verdict rests on titles only; C-020/C-021 added |

Records found in Crossref in this run, content not opened (status unverified, access metadata): C-001, C-003 to C-006, C-008 to C-021 except C-007, plus C-022 (new, [28]); C-012, C-013, C-014, C-017, C-018, C-019 now carry DOIs found by title search (the paper gives none).

Could not open (content): [8] (C-006), [13] (C-001), [27] (C-013), [28] (C-022), [30] (C-012), [31] (C-014), [32] (C-015), [33] (C-003), [34] (C-016), [35] (C-017), [38] (C-004), [39] (C-005), [9]–[11] (C-020, C-021, C-018), [20] (C-019), and the benchmark sources C-008 to C-011. Publisher hosts were not tried again; the review had recorded them as refused.

Quotation check on [18] (opened again from `refs/vil.txt`):
- "Taking the bulk modulus B0 = 36.1 GPa, γi for both the modes in phase I are 1.2 (Eg2) and 0.75 (A1g2)." is verbatim (the superscripts are line-broken in the extraction).
- B0 = 36.1 GPa is "the average of their B0 values … for phase I".
- ETT at 3.6 GPa and a new mode near 107 cm⁻¹; "rhombohedral (α-Bi2Te3) to monoclinic (β-Bi2Te3) structural transition at ~ 8 GPa": in the abstract.
- No first-principles calculation: the paper only says its experiments "will motivate first-principles calculations".
- No "1.56": a search of the full text for "1.56" and "1.5" finds nothing.
- The review's statements about [18] therefore hold, including E-01 (Unsupported for [18]; [27] still unopened, so E-01 stays at confidence Low, and its verdict rests on [18] only).

Valid with no change: C-002 (one correction, the identifier). Sources whose statements were not checked beyond the record are listed above and in `citations.json`.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04: fifteen γT of Table I | all within ± 0.01 | A1g1: 2.723, 2.589, 3.193, 2.700, 2.504; Eg2: 1.553, 1.486, 1.828, 1.471, 1.002; A1g2: 0.995, 1.058, 0.745, 0.981, 0.661 | B0·slope/ω0, e.g. 43.6 × 4.87 / 66.5 = 3.193. Largest difference from the printed value 0.006 (Eg2, x = 0.2) | yes |
| C-09, I-2: three-mode averages | 1.757, 1.711, 1.922, 1.717, 1.389 "from Table I" | printed entries give 1.753, 1.710, 1.920, 1.717, 1.387; the first set is from the unrounded recomputation | (2.72 + 1.55 + 0.99)/3 = 1.753, etc. | yes, rounding; text now gives both |
| C-09: x = 0.7 above neighbours | 0.21 (12 %) | 1.920 − (1.710 + 1.717)/2 = 0.207 (12.1 %); 0.210 and 0.203 against each | | yes |
| C-09: combined bar | ≈ 0.20 | √(0.15² + 0.14²) = 0.205 | | yes |
| C-09 (new in this phase): bar if propagated from the mode bars | not in the draft | quadrature sum √(0.11² + 0.07² + 0.05²) = 0.140, matching the plotted ± 0.14–0.15; divided by 3 it is 0.047; difference/σ = 0.21/√(0.047² + 0.047²) = 3.2 | the mode bars (± 0.11, 0.07, 0.05) are readings from Fig. 5, ± 0.02 | new; the review now gives both readings |
| I-1, D-02: mean atomic masses | 153.2, 135.7, 128.8 (x = 0.2, 0.7, 0.9) | 153.17, 135.73, 128.75 (x = 0: 160.15; x = 1: 125.26) | [2((1 − x)·208.98 + x·121.76) + 3·127.60]/5 | yes |
| D-02: step sizes | 5–11 % | 1 − 135.73/153.17 = 11.4 %; 1 − 128.75/135.73 = 5.1 % | | yes |
| D-02: γ² factor | 12 % higher mean γ gives 26 % in 1/γ² | 1.1206² = 1.256; (1.92/1.71)² = 1.26 | | yes |
| B-05, I-3: A1g2 index at x = 1 vs cation share a | 1.52, 1.13, 1.07, 1.00, 0.89 at a = 0, 0.5, 0.61, 0.74, 1 | 1.524, 1.129, 1.067, 1.000, 0.888 | k ∝ ω²·M, M = a·m(cation) + (1 − a)·127.60, m(cation) = (1 − x)·208.98 + x·121.76, ω from Fig. 1b (133.9, 144.4, 152.3, 157.1, 160.5, 162.7, 165.3) | yes |
| B-02: a from Fig. 2 at x = 1 | ≈ 0.61 | 0.613 (solving the index = 1.065) | bisection | yes |
| B-05: ± 2 cm⁻¹ at 157 cm⁻¹ | ± 2.5 % in k | (159.1/157.1)² − 1 = 2.56 %; 1 − (155.1/157.1)² = 2.53 % | | yes. The ± 2 cm⁻¹ corresponds to a reading uncertainty of 1.3 % in ω |
| B-05: maximum at x = 0.7 (new) | not in the draft | index at a = 0.61 with Fig. 1b frequencies: 1.093, 1.100, 1.087, 1.092, 1.078, 1.067 (no maximum at 0.7); with 159.2 at x = 0.7: 1.089, 1.100, 1.117, 1.092, 1.078, 1.067. Fig. 2: 1.09, 1.10, 1.113, 1.088, 1.073, 1.065; rms difference 0.003 (with 157.1: 0.011) | | new; added to B-05 as my inference |
| B-05: neighbours | peak 1.4 % and 2.3 % above | Fig. 2 1.113/1.10 − 1 = 1.2 %; 1.113/1.088 − 1 = 2.3 % | readings ± 0.005 | yes, within the reading |
| B-04: Eg2 index at x = 1 | 0.893 | (112.3/102.3)² × 124.68/168.29 = 0.893 | | yes |
| B-04: mass-only ratio | 1.16 | √(168.29/124.68) = 1.162 | | yes |
| D-07: A1g2 frequency ratio | 1.23 | 165.3/133.9 = 1.234 | | yes |
| B-03: A1g1 equal displacement at x = 1 | 0.92 | (69.1/62.0)² × 0.7409 = 0.920 | | yes |
| C-07: differences and slope jumps | 0.5–0.6; 0.35; slopes 14–35 % higher | 0.49 and 0.60; 0.35 and 0.36; 13.5–36 % (A1g1), 19–35 % (Eg2) | | yes; "14–35" changed to "14–36" |
| C-08: dip | 30 % below neighbours; x = 1 33 % below x = 0 | 0.74 is 30 % below 1.06 and 24.5 % below 0.98 (27 % below their mean); 0.66/0.99 − 1 = −33 %; range/bar = 0.40/0.05 = 8 | | corrected to "25–30 %" |
| C-03: Sb2Te3 γT, Fig. 5 vs Table I | 2.5–3 % above | 2.56/2.50 = 1.024; 1.02/1.00 = 1.020; 0.68/0.66 = 1.030 | | corrected to "2–3 %" |
| C-05: B0 ratio | 0.80 | 36.1/45.0 = 0.802 | | yes |

Figure re-checks (300 dpi pages): Fig. 1b A1g2 at x = 0.7 is about 157 cm⁻¹ and at x = 0 and 1 about 134 and 165; Fig. 2 A1g2 values 1.09, 1.10, 1.113, 1.088, 1.073, 1.065 (A1g2 at x = 0.7 is the highest, A1g1 and Eg2 as in the extraction); Fig. 5 average 1.75, 1.71, 1.92, 1.72, 1.42 with bars of about ± 0.14–0.15; the Sb2Te3 A1g1 point is at about 2.57 against 2.50 in Table I. All agree with `00_extraction.md`.

## 3. Quotations

`build_claims.py --paper` matched 30 of 31 claim texts exactly and one (B-07) only when numbers and symbols are ignored (the paper text prints the mode labels as superscripts). B-07 was compared by hand: the sentence "…our simplified model accurately reproduces an almost concentration-independent force constant for the low frequency … modes (both below 100 cm−1) in full agreement with the comparative study of the PDOS in Ref. [13], further strengthens the qualitative validity of our approach." is verbatim (p. 10) with the mode labels elided.

All other quoted strings in phases 1 to 6 (about 110) were matched against the paper text after normalizing punctuation and case. The ones that did not match were checked by hand in the text file and are all line-break, hyphenation, apostrophe or subscript artefacts of the extraction (for example "directly related" at a line end, "Slack’s", "benchmark materials", "mainly correlated with acoustic phonons", "does not imply that the Grüneisen parameter alone determines…"); or they are not quotations from the paper (for example the title in the synthesis header, the review's own summary sentences, or a short label). Page locations were checked for the quotations behind the Major findings: "directly related" (abstract, p. 1; Conclusion, p. 14), "clear indication about the origin" (p. 14), "does not imply…" (p. 5), "benchmark materials" (p. 3), "model-dependent variations" (p. 10), "minimizes the effect" (p. 13), "practically composition independent" (p. 13), "diverging response" (p. 14). The quotation from [18] was checked in section 1. No misquotation or mislocation was found.

## 4. Consistency

All 31 rows of Appendix A in `06_synthesis.md` (tier, verdict, severity, confidence) were compared with `claims.json` built from the blocks: no differences. `build_claims.py` reports 0 problems. The only change of a value in this phase is D-06 confidence (Medium to Low), made in the block, the synthesis table and `claims.json` together. Counts: verdicts 14 Partially Supported, 9 Supported, 6 Unsupported, 1 Contradicted, 1 Cannot Evaluate; severities 15 Minor, 7 Major, 9 none (Critical 0). The one Contradicted verdict (C-08) rests on Table I and Fig. 5, which are checkable in the paper.

## 5. Defence pass

Severity re-rated on the rubric's tests alone.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 (Sb2Te3 A1g vectors, Unsupported, Major) | The vectors are an approximation the paper states, the text says the trends are "model-dependent variations" and the Eg1/A1g1 results agree with [13] | yes, in B-01 and B-07 (the caveat is there; the conclusion and abstract drop it). Now also answered with evidence: [29], the source cited for the vectors, gives none for Sb2Te3 | none (Major kept; the cited source does not contain the vectors and no numbers are given) | p. 10 states the model dependence but not that the vectors for Sb2Te3 come from a source that does not contain them; the caveat is not enough to make it Minor because the abstract ("profound softening", "stiffening") ignores it |
| B-05 (A1g2 stiffening, maximum near 0.7, Partially Supported, Major) | Fig. 2 shows the rise and a maximum; the paper calls the trends model-dependent and the analysis "approximate" | yes (peak-position error, sign depends on share); strengthened: Fig. 2 is reproduced only if 159.2 rather than 157.1 cm⁻¹ is used at x = 0.7 | none | p. 9–10 narrows the claim only in the model sense; the maximum itself is not qualified anywhere |
| C-09 (clear maximum of the average, Partially Supported, Major) | The maximum is visible for two of the three modes at 4–5 times their bars, and the average bar if propagated from the mode bars would give about three standard deviations; "after taking into account relevant uncertainties" (p. 13) | partly: the draft used the plotted bar (one standard deviation) and noted the factor of two. Now answered with the calculation, both readings given | none (Major kept: the maximum is among three own compositions and two literature end members, no composition between 0.2 and 0.7 or 0.7 and 0.9, one run per composition, bar origin unstated, B0 and replicate scatter not in the bars; the narrower statement "highest of the five" stands) | p. 13 ("after taking into account relevant uncertainties and experimental errors") states a check but gives no uncertainty budget, so it does not answer the objection |
| D-02 ("directly related to the optimal ZT") | p. 5 says the correspondence "does not imply that the Grüneisen parameter alone determines" ZT; p. 13 offers it as a clue; x = 0.7 is the benchmark composition | yes (the review quotes both) | none | the p. 5 and p. 13–14 caveats are not carried into the abstract or Conclusion, which says "directly related"; the paper has no κ or ZT data |
| D-03 (origin of the lower κ, Unsupported, Major) | "as mentioned" refers to the introduction, which cites [20] for a low κl at x = 0.75 and names x ≈ 0.7 the benchmark | partly; answered with evidence in the block this phase | none | p. 13–14 says "mainly correlated with acoustic phonons" and "further studies are needed, mainly on the γT of acoustic phonons"; the verdict rests on that, not on [20], which was not opened |
| D-04 ("a solid framework", Partially Supported, Major) | The word "framework" is hedged by "towards" and by p. 5 | yes | none | the paper has no thermal-transport measurement or calculation; the abstract and Conclusion say "provides" and "critical step forward" |
| D-07 ("diverging response … beyond the PDOS scaling", Partially Supported, Major) | p. 10 says "model-dependent variations … rather than direct evidence", and the Conclusion hedges the interpretation ("may reflect"); the divergence between Eg2 and A1g2 holds for any cation share below 0.74 | yes (B-06, B-07, D-07) | considered a lowering to Minor and not made: the headline rule makes a headline claim whose narrower form stands Major, and the Conclusion sentence reads "a diverging response of the force constant … was concluded" without the p. 10 qualifier | p. 10, last paragraph, answers the objection for the force-constant meaning, but it does not support "beyond the PDOS scaling" (the comparison with [13] was not opened; B-06 gives half the size) |

No severity or verdict was lowered. No Major finding rests on an unverified source: B-02 rests on the paper and now on an opened source; B-05 and C-09 on the paper's figures and table; D-02, D-03, D-04 on the paper's own statements; D-07 on the paper's p. 10 and Fig. 2.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [29] was reported as not opened and its content as unknown | Opened its arXiv preprint; it holds Bi2Te3 and Bi2Se3 vectors only; text and status updated | `03_scrutiny/group_B.md`, `04_references/ref_29.md`, `01_checklist_and_references.md`, `02_claims_registry.md`, `06_synthesis.md`, `citations.json` | B-02, B-05 | no (B-02 gains a checkable basis, C-007) |
| 2 | B-05 treated the maximum as only within peak-position error | Added the recomputation: Fig. 2 is reproduced only with 159.2 at x = 0.7 | `group_B.md`, `06_synthesis.md` | B-05, D-07 | no |
| 3 | C-09 gave one reading of the average's error bar and called the averages "from Table I" with unrounded values | Gave the printed-entry averages, the quadrature-sum reading and the three-sigma alternative; summary and synthesis reworded | `group_C.md`, `06_synthesis.md` | C-09, D-02, D-04 | no |
| 4 | D-06 said [9–11] and [20] all name the composition in the title; [10] does not | Corrected; confidence lowered Medium to Low | `group_D.md`, `06_synthesis.md`, `citations.json` | D-06 | no (Supported, confidence Low) |
| 5 | B-08 and the synthesis described the study [31] as having the title "Sb2Te2" | The Crossref title is Sb2Te3; "Sb2Te2" is a misprint in the paper's list | `group_B.md`, `01_checklist_and_references.md`, `06_synthesis.md`, `citations.json` | B-08, C-014 | no |
| 6 | C-08 "30 % below the neighbours"; C-07 "14–35 %"; C-03 "2.5–3 %" | "25–30 %", "14–36 %", "2–3 %" | `group_C.md`, `06_synthesis.md` | C-08, C-07, C-03 | no |
| 7 | Sources cited in phases 1 to 6 without an entry ([9], [10], [28]); no identifiers for [27], [30], [31], [35], [11], [20] though records exist | Added C-020 to C-022; added identifiers for C-012, C-013, C-014, C-017, C-018, C-019; C-002 identifier set to the journal DOI | `citations.json`, `06_synthesis.md` (Appendix B) | none | no |
| 8 | D-03 did not state the authors' own reply | Added the reply and why the verdict stands | `group_D.md` | D-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error, and no remaining statement that [29] could not be opened or that its content is unknown (the one earlier statement in `00_extraction.md`, Q-13, is a question put in Phase 0 and is answered in B-02).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [13] (C-001: the roughly 20 % Sb–Te force-constant softening and the PDOS mass scaling behind B-01, B-04, B-06, B-07, C-09 context and D-07; no verdict rests on it alone), [8], [33], [32], [34], [35] (B0, slopes and the stability range, C-02, C-03, C-05, C-06), [38] and [39] (the form of Slack's expression, D-01, D-02), [20], [11], [9], [10] (D-03 and D-06), [27] (the second source cited for 1.56, E-01), [30] and [31] (E-02, B-08). The one Contradicted verdict (C-08) and every Major finding rest on the paper itself and on [18] and [29], which were opened. E-01 rests on [18] opened and leaves [27] open, which is why its confidence stays Low.
