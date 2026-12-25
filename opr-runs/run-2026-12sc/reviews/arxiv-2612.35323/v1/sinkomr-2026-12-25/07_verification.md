# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error that needed replacing, and none was left unopened.

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-016 (15 sources).

- C-003 ([2]) was recorded as metadata only; its abstract was opened here (Europe PMC) and now confirmed.
- C-015 and C-016, the two correction notices cited in Phases 1 and 4, had no entry; both notices were opened and added.
- C-005: the quotation in ref_22.md dropped a "~" before 157.6 K; restored.
- Record lookups on C-005, C-010 and C-011 first differed only in year (arXiv year against journal year), and on C-015 and C-016 only in first author; the reference strings were completed and all 15 then matched.
- [23], [35], [36], [46], [42], [22] were opened from the text files of the run and searched for the statements behind Major and Critical findings.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, I-2 | Pr/La prepeak 1.4–1.5 | 1.48 | Fig. 1c pixels: (389−210)/(389−268) | yes |
| C-02, I-1 | raw 0.34 vs 0.37, about 10% | 9% | (0.37−0.34)/0.34; values re-read from Fig. 3a,b | yes |
| C-02 | fitted peaks 0.05 and 0.10 | 0.05, 0.10 | pixel reading of Fig. 3a,b | yes |
| C-05, I-3 | La 20 and 48 meV, factor 2.4 | 2.4 | 48/20; markers re-read from Fig. 3g | yes |
| C-13, I-4 | trilayer λ about twice bilayer | 2.3 | (0.12+0.16)/(0.05+0.07) | yes |
| D-05 | error bars "a quarter to a third" of 60 meV | 0.20–0.32 | 12/60, 19/60 | no; now "a fifth to a third" |
| D-06 | 122.6/60 about 2 | 2.04 | 122.6/60 | yes |
| D-04 | within roughly 30 per cent | 27% | 15/55 | yes |

## 3. Quotations

All 40 claim texts were matched against the paper's text by script: 35 exact, 1 on words only (E-07), 4 not found (A-01, B-01, B-02, C-11). Those four were compared by eye with the text and differ only in symbols, superscripts or line breaks; C-11 (Major) is verbatim on p. 5.

## 4. Consistency

The scrutiny blocks and the synthesis table agreed before the changes below. `claims.json` was built from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | [36] assigns the 1.1 eV feature to out-of-plane states, La shows a visible level-off and tilting predicts weaker overlap | partly | none; a structural expectation and one fit do not measure hybridization | — |
| E-03 (Critical) | The in-plane difference alone is an orbital-dependent effect | yes: the claim is the contrast, and the in-plane part is A-04 | none | — |
| C-02 | La has a hump near 1.2 eV in the raw data that Pr lacks | no | answered in block and I-1: a steeper background under a similar feature gives the same difference | — |
| A-04 | Caption gives the same polarization and angle for both curves | no; the review said conditions were not stated | wording corrected; normalization and detection mode still unstated, Major kept | p. 2, Fig. 1c caption (answers the geometry only) |
| C-05 | The two La points average 34 meV, near 39 | yes: they differ from each other by 2.4; La error bars, if drawn, are hidden inside markers of about ±4 meV | none | — |
| C-07 | Both La points are low-energy modes in the phonon range | yes, in the strongest reading | none | — |
| C-10 | A visible phonon shows substantial coupling | yes | none | — |
| C-11 | Two features fit the data; no 70 meV peak is needed | partly | answered with evidence: the 40 meV Gaussian is about three times the resolution width | — |
| C-12 | "pronounced" describes relative strength, which [35] supports | no | severity lowered Major → Minor | p. 5, "exhibits additionally a pronounced bond-stretching mode": [35] finds that peak significantly stronger in the bilayer, so changing "additionally" to "more pronounced" leaves the contrast standing |
| C-13 | [35] finds stronger buckling coupling in the trilayer, which could explain the larger λ | no | verdict lowered Contradicted → Unsupported, confidence High → Medium, Major kept | p. 5, "Both trilayer compounds exhibit a pronounced bond-buckling response … indicating dominant EPC": the differences include buckling strength, so no source shows the explanation false; it is still not argued or shown |
| D-01, D-02, D-03 | The paper says resolution limits the low-energy modes; fitted energies match the La scale | yes | none | — |
| D-04 | Fitted energies are comparable whatever the model, and [46] agrees | partly | answered: E-05 sets this against a one-third difference in Tc; Major kept | — |
| D-05 | Fifteen points fix the mean (about 57 meV, standard error about 2 meV) | no | answered in block: statistical precision within one fit model is not a measured bandwidth; confidence High → Medium, Major kept | — |
| D-07 | [36] identifies the O K feature as a bimagnon using temperature dependence | partly; the block said no alternative was addressed | severity lowered Major → Minor | p. 4, "supporting a common bimagnon assignment": offered as support, and no headline or concluding statement (p. 5) rests on it |
| E-05 | The wording is only "may also influence" | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | La O K XAS conditions described as unstated | Caption gives σ, normal incidence | group_A, 05_methods, 06_synthesis | A-04 | no |
| 2 | C-13 rated Contradicted and blocked by C-12 | Unsupported, Medium; blocker removed as it fails on its own | group_C, 06_synthesis | C-13 | yes |
| 3 | C-12 rated Major | Minor; moved to minor points | group_C, 06_synthesis | C-12 | no (severity) |
| 4 | D-07 rated Major and said [36]'s alternative was unaddressed | Minor; I-6 removed and former I-7 renumbered I-6 | group_D, 06_synthesis | D-07 | no (severity) |
| 5 | D-05 error-bar fraction and confidence | "a fifth to a third"; Medium | group_D, 06_synthesis | D-05 | no |
| 6 | Width of the 40 meV component not noted | Added | group_C, 05_methods, 06_synthesis | C-04, C-11 | no |
| 7 | Replies on C-02 and D-04 unanswered | Added | group_C, group_D, 06_synthesis | C-02, D-04 | no |
| 8 | [2] unverified; notices without entries; quotation in ref_22 | Fixed as in section 1 | ref_2, ref_22, citations.json, 06_synthesis | E-04 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified: none. [42] was read in its arXiv version, and [2], [21], [24] and [28] at abstract level.
