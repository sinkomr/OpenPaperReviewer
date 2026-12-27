# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source in the citations table was found to be in error or nonexistent. One could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Kotani 2012 [41] | metadata | could not open | none | kept as unverified; no verdict rests on it |

Valid: C-001 to C-012 (12 sources). The record lookup matched all 13 DOIs (authors and year; titles compared by hand). Abstracts of C-001, C-003, C-004, C-007, C-008, C-011 and C-012 were re-read through OpenAlex; the copies of C-002, C-005, C-006, C-009 and C-010 were searched for the recorded statements. One recorded quotation (C-006) lacked its last word ("mode") and was completed.

The statements on refs. 44, 29 and 6 hold at the access reached: the abstract of [44] covers β-YbAlB4 only; the abstract of [29] gives 2.90 and 2.74; [6] (preprint) has the εf + Ufc n̄c condition. Fig. 3(c) holds only calculated curves.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, Fig. 2(b) | Yb2+ step 0.10 eV | 0.099 | −0.046 − (−0.145), re-read on the 400 dpi crop | yes |
| B-03 | δXPS step 0.14 eV | 0.136 | 6.986 − 6.850 | yes |
| B-03 | gradual 0.05 eV, 50–120 K | 0.046 | 0.000 − (−0.046) | yes |
| B-03 | dashed TV near 46 K | 45.9 K | pixel position on the temperature axis | yes |
| I-3, C-04 | about 1 eV per eV | 1.0 | lowest peak −19.2 to −15.2 eV for Ufd 0 to 4 eV | yes |
| 05 Topic 2, table | valences 2.848, 2.920; changes −0.212, −0.117, −0.099 eV | same | independent re-implementation | yes, after completing the description (see 6) |
| I-2, B-05 | Vcf-only share 25–50% | 23–47% (mean of weighted states); 19–35% (broadened peak maxima) | four combinations of Nf and band | restated as 20–45% |
| B-02 | minimal-model valences "similar" to the paper's | 2.54–2.98 | same four combinations | no; corrected |
| D-03 | δnd ≈ 0.04 | 0.036 | 0.1 / 2.8 | yes |
| D-04 | factor of about three | 3.3 | 0.12 / 0.036 | yes |
| B-02 | difference up to 0.06; [29] change 0.16 | 0.063; 0.16 | 2.803 − 2.74; 2.90 − 2.74 | yes |
| I-2, D-01 | Vcf change 13% | 12.7% | (0.275 − 0.24) / 0.275 | yes |

## 3. Quotations

All 26 claim texts were matched against a non-layout extraction: 16 exactly, 9 as words only (symbols), and A-04 not found by the script. A-04 was checked by hand (p. 5; a line-break hyphen) and is verbatim. Short quotations added in this phase ("may affect", "on an equal footing", "cannot be neglected") are on p. 5. The location of D-03 was retyped as "p. 4".

## 4. Consistency

`claims.json` was built from the registry and blocks; the synthesis table was edited to match. No mismatch was reported.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 (I-1, Critical) | p. 5 says only that changes in nd "may affect" ∆′; [43] supports a 5d change | no | answered with evidence; Critical kept, because the conclusion states it as a result and only the hypothesis survives | — |
| B-05, D-01, D-02 (I-2) | p. 5 states the Vcf alternative and asks for equal footing | partly | answered with evidence; the abstract and conclusion do not carry the caveat | — |
| D-03 (I-2) | the assumption is stated in the claim | yes | none: the conclusion on p. 5 drops the assumption | — |
| I-2, chemical-potential argument | δXPS is a difference of two Yb peaks, so a rigid shift cancels | no | review argument corrected | — |
| C-03 (I-3) | Figs. 3(a) and 3(c) together locate 2.8 eV | no | verdict Unsupported → Partially Supported; severity Major → Minor | Fig. 3(c) (about 1 eV shift per eV) with Fig. 3(a) (2.8 eV curve on the measured peak): the value stands for fixed other parameters |
| C-04 (I-3) | the same | yes, the 2p core-hole terms remain unstated | severity kept Major; "Blocked by C-03" removed, since C-04 no longer fails because of C-03 | — |
| C-01 (I-4) | SPring-8 proposals are listed; [44] may be a technique reference | partly | answered: acknowledgments added to I-4; Major kept, as the data lack a description | — |
| D-06 (former I-5) | "consistent with" claims no independent check, and Fig. 3(a) transfers the XPS values to a second spectroscopy | no | verdict Unsupported → Partially Supported; severity Major → Minor | p. 4, "Using the corresponding charge-transfer energy ∆′ and c–f hybridization strength Vcf determined from the XPS analysis", and Fig. 3(a): the sentence claims compatibility, and δ∆′ rests on XPS |
| A-02 (former I-6, part) | the gap is stated for impurity frameworks only; lattice models are credited on p. 1 | no | verdict Partially Supported → Cannot Evaluate; severity Major → Minor | p. 1, "within microscopic impurity-based frameworks" and the first paragraph citing [5–8]: the lattice term does not narrow the claim, and no other conclusion depends on the gap |
| A-03 (now I-5) | "counterpart" is only an analogy; p. 2 says no new definition | yes | none: the same sentence claims a direct connection, which needs the mapping | — |
| A-04 (now I-5) | Eq. (4) gives ∆ a physical content | yes | none | — |
| B-01 (former I-7) | the claim concerns the evolution and the Yb2+ shift, not the lineshape; the inset shows the calculated shift | no | verdict Partially Supported → Supported; severity Major → none; confidence High → Medium | Fig. 2(a) and inset: calculated maxima move about 0.1 eV, as the data do |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-01 rated a lineshape gap as narrowing a claim about evolution and shift | Supported; gap kept as a note | group_B, synthesis | B-01 | yes |
| 2 | C-03 ignored what Figs. 3(a) and 3(c) show together | Partially Supported, Minor; I-3 retitled; summary reworded | group_C, synthesis | C-03, C-04 | yes (C-03) |
| 3 | D-06 read "consistent with" as independent confirmation | Partially Supported, Minor; former I-5 moved to minor points | group_D, synthesis | D-06 | yes |
| 4 | A-02 narrowed by a lattice-model term outside the claim's scope | Cannot Evaluate, Minor | group_A, synthesis | A-02 | yes |
| 5 | A chemical-potential shift was offered against the whole peak-shift argument | Stated that it cancels in δXPS and bears only on the Yb2+ position and on ∆(0) | synthesis, group_B, group_D, 05_methods | B-03, B-05, D-02, D-03, D-05 | no |
| 6 | The impurity-model description omitted the band grid and the intensity weighting; an unweighted mean gives a Vcf share of only about 10–15% | Description completed, peak-maximum check added, range restated | 05_methods, group_B, synthesis | B-05, D-01 to D-03 | no |
| 7 | The minimal model was said to give valences in a similar range | Range over conventions stated | group_B, 05_methods | B-02 | no |
| 8 | D-05 hedge on p. 5 not addressed | Answered in I-1 and the block | group_D, synthesis | D-05 | no |
| 9 | Incomplete quotation; garbled condition line | Fixed | ref_8, ref_12 | none | no |
| 10 | Former findings I-6 renumbered I-5; limits wording and a location tidied | Fixed | synthesis, registry | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [41] (C-013), listed as unread among the valence comparisons of B-02; no verdict depends on it.
