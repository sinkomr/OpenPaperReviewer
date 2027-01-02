# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 used the same model and effort as Phases 0 to 6.

## 1. Sources

No source had the result error or could not open.

Valid: C-001 to C-010 (10 sources). The record lookup matched all 10 identifiers and reported no correction or retraction on them; the titles of C-002 and C-005 did not text-match because of markup in the records and were compared by eye. Each recorded quotation was matched to the downloaded source text. C-001 and C-004, which the Major findings rest on, were reread at the passages used.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-04, I-2 | θ ≤ 0.018°, ε ≤ 0.03% | 0.0181°, 0.032% | 0.316 nm / 1000 nm = 3.16e-4 rad | yes |
| F-04, I-2 | splitting about 4 cm-1 | 4 to 4.5 cm-1 | Fig. S7a, E(L) about 377.5, E(H) about 382 | yes |
| F-04, I-2 | about 1%, period near 35 nm | 0.93%, 34 nm | 4 / 4.3; 0.316 / 0.0093 | yes |
| F-04 (added here) | 200 nm, 0.09° [C-001] | 201 nm | 0.316 / (2 sin 0.045°) | yes |
| C-01 | r = 0.50; "one clear maximum" | r = 0.498; other peaks 0.48 and 0.42 | rerun of the correlation with a second-peak search | value yes, description no |
| B-04 | 89 mV | 89.4 mV | 36.5 + 52.9, labels in Fig. S3b | yes |
| D-02 | p = 0.016 | 0.0159 | 2 / 126 | yes |
| C-03 | about 2e12 cm-2 | 2.25e12 cm-2 | 0.5 / 4 × 1.8e13 | yes |
| C-01 | about 82 h | 81.7 h | 4900 × 60 s | yes |

## 3. Quotations

All 33 claim texts were matched against the paper's text: 30 exactly. B-08, C-01 and E-02 failed only on line-break hyphenation and were confirmed by hand. The short quotations from the paper in the F-02 and F-04 blocks were checked and are verbatim.

## 4. Consistency

No difference found between scrutiny blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-05 | The sentence is a passing remark; no conclusion rests on strain | no | severity lowered, Major to Minor; verdict kept | Conclusions, p. 12, attributes the domains to the "initial exfoliation conditions" and coupling, and the Abstract names no strain cause; withdrawing the sentence leaves both standing |
| F-01 | Patterns track Au coupling across samples (Fig. 4), so Au matters | yes, in F-01 and I-1: a correlation with uncontrolled variables | none | — |
| F-02 | The Discussion already says lost contrast need not mean lost domains | yes: the Conclusions still use it as support | none | — |
| F-04 | Only consistency is claimed, and the moiré would come from "small differences"; exfoliation is known to give natural moirés [C-001] | partly | answered with evidence: micrometre domains would satisfy such a moiré only by near-perfect matching, and no periodicity or mismatch is shown to separate it from slip | — |
| G-02 | It is worded as a potential route | yes: the moiré part rests on F-04, which the title and Abstract build on | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The correlation was described as having one clear maximum; other shifts along the quasi-periodic streaks reach 0.48 (about half overlap) and 0.42 (at least 70% overlap), and mirrored controls are a weak null | Stated these values and that edge registration singles out the peak | group_C, 06 | C-01 | no |
| 2 | [C-001] also reports a natural moiré (about 200 nm) in exfoliated 3R-MoS2 on SiO2, which F-04, G-02 and the reference deep-dive left out | Added, with its bearing | group_F, group_G, ref_39, 06, citations | F-04, G-02 | no |
| 3 | The E(L)/E(H) strain reading was given as the review's own assumption and the tension with micrometre domains was not stated | Attributed to [C-004] and stated that either it does not describe the interface at the triangles or they are not set by it | group_F, 06 | F-04 | no |
| 4 | "Usable in devices" was attached to [C-001], which was not found to show it; "transfer off the metal" was wrong, since Ti is a metal | Removed and reworded | group_G | G-02 | no |
| 5 | I-1 implied that [C-003] shows an effect of deposition method | Reworded to surface condition only | 06 | F-01 | no |
| 6 | E-05 rated Major | Minor (section 5); moved from I-1 to the minor points | group_E, 06 | E-05 | severity only |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read as preprints, as `citations.json` notes.
