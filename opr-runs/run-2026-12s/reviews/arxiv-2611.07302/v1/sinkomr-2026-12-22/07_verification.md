# Verification log

Done in a fresh context: yes (a separate agent with the skill files, the review folder and the paper's material, not the reasoning that produced the review)
Web access: yes (the records were looked up again with verify_citations.py; source texts were checked in the copies downloaded during this review run)

## 1. Sources

No source has the result error or could not open in the citations table. [36] (not reachable) and [22] (not read) are references of the paper that no verdict rests on; they are not citations of this review and have no entry.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources; record lookup: 10 matches). Each recorded quotation was matched against the downloaded text. Nine matched; the C-006 quotation had dropped a Γ ("ΓY line"), now restored. C-009 is read in place of ref. 48 under a different title, as its entry says. The arXiv record of C-005 says "smectic" where the downloaded PDF says "unidirectional"; the synthesis now uses the record title, as the citations table does.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, I-1 | 0°/180° about 5 at 2 K | 5.3 | 0.85/0.16, Fig. 2e re-read | yes |
| B-05, I-1 | 135°/315° about 130 | 130 | 5.6/0.043 | yes |
| I-1 | 135°/315° about 2 at 200 K | 2.1 | 1.45/0.68 | yes |
| B-06 | R90/R0 about 230 | 231 | 37/0.16 | yes |
| B-06, I-1 | "one pair" above 200, others about 40 | 90°/0° 231, 270°/0° 213, 90°/180° 44, 270°/180° 40 | from Fig. 2e | no: corrected |
| B-02, methods | square: 9.4, 39, 299, 1410 at ρb/ρa = 2, 3, 5, 7; 200 near 4.5 | 9.4, 39, 299, 1410; 191 at 4.5 | S(1/r)/S(r), series summed again | yes |
| B-02, methods | disk: 6.9, 23, 122, 420; 200 near 6 | same; about 5.8 | calc/aniso.py rerun (same code, not independent); ln-interpolation in sqrt | yes, for the a axis along the S-D line of the 0° configuration, which was not stated: added |
| F-05 | stiffness ratio about 5.7 | 5.67 | 1.7/0.3 | yes |
| B-04 | R90/R0 about 4 at 200 K | 3.9 | 2.15/0.55 | yes |

The reciprocity argument was checked against the inset of Fig. 2d: S, D, V+, V- sit at 135°, 225°, 45°, 315°. A 180° rotation gives current 315° to 45° and voltage 225° minus 135°. This is the original with current and voltage pairs exchanged and both reversed, so R is unchanged in sign and size. It holds at zero field and in linear response; the review now says so.

## 3. Quotations

All 43 claim texts were matched with build_claims.py: 37 exact, 3 as words only (A-01, F-01, F-06), 3 not found (A-02, C-02, F-04; spacing, symbols and a formula broken by the text extraction). The six were compared by eye with the paper's text and agree apart from typesetting. The Major claims all matched. The new, longer B-07 text is from the Discussion, p. 6.

## 4. Consistency

claims.json was rebuilt from the registry and blocks. The B-06 and B-07 rows of the synthesis table were updated to match. The synthesis said ref. 48 by its own title for C-009; corrected to the source actually read.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Only directions of current are claimed; an isotropic sheet would give equal values, as Device 1 nearly does at 200 K; a bilayer control and a simulation exist. | yes: anisotropy is conceded; the controls are not supplied | none (Major: the directional resistances and their size still need narrowing) | — |
| B-05 | The high 90°/270° against low 0°/180° pattern is two-fold, and 45°/225° and 90°/270° agree. | partly | answered in the block and I-1; verdict and severity kept, since two of four pairs fail by 5 and 130 | — |
| B-06 | 37/0.16 exceeds 200, and so does 270°/0°. | partly; the review wrongly said only one pair did | wording corrected; Major kept, since the reciprocal partner gives about 40 | — |
| B-07 | The sentence compares in kind (Tc shift or normal state only), not by number. | no; the review had quoted the sentence without this clause | verdict Unsupported to Partially Supported; severity Major to Minor; confidence High to Medium | p. 6, "where anisotropy either manifests as direction-dependent Tc or is restricted to the normal state". The conclusion survives because no headline claim rests on the comparison, and Figs. 2a, 2d show the two configurations differing in character at low T; the size of the anisotropy is carried by B-02 and B-06. |
| C-04 | Only the a-type configuration shows a superconducting response; Fig. 3j's caption says correlations are "detectable only" along a. | yes, in I-3 | none; the abstract says "confined", which the caption's narrower wording does not repair. A trace description was corrected | — |
| D-06 | The bilayer without CDW is metallic and superconducting in all directions, and doping removes the anisotropy of the undoped state. | yes: Fig. S6 is not supplied; density and CDW are not separated | none | — |
| F-07 | The model shows anisotropic gapping, and the transport is strongly anisotropic. | yes | none; the paper's own p. 6 remarks on the missing gapless quasi-1D channels added as support | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-06: "one pair" exceeds 200 | Both 90° and 270° against 0° do; against 180° they do not | group_B, 06 | B-06 | no |
| 2 | B-07 judged without the sentence's qualifying clause | Full sentence quoted and re-judged | 02, group_B, ref_21, ref_48, 06 | B-07 | yes |
| 3 | Reciprocity and two-fold wording lacked the sign and linear-response conditions | Added | group_B, 06 | B-05 | no |
| 4 | Model estimates did not state the assumed axis orientation | Added | group_B, 05, 06 | B-02 | no |
| 5 | C-04 said 135° "falls below 6 K"; the large fall is at 315° | Corrected | group_C | C-04 | no |
| 6 | C-006 quotation lacked Γ | Restored | citations.json, ref_34 | F-03 | no |
| 7 | Titles of C-005 and C-009 in Appendix B differed from the citations table | Made identical; "[48] supports" now names the preprint read | 06 | none | no |
| 8 | Citation verification recorded as partial although all ten citations are confirmed | Set to all | 06, run.json | none | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the review's citations. All were read as preprints, not journal versions. G-01 rests on a search, at Low confidence, and two checklist items (P-14, P-15) on unverified judgement.
