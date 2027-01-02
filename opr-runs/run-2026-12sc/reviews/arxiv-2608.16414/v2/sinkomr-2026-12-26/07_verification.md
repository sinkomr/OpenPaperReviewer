# Verification log

Done in a fresh context: yes
Web access: yes

Model and effort for this phase: Claude Sonnet 5.6 (claude-sonnet-5-6), medium, the same as the other phases (`run.json`).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Suominen et al. 2017, arXiv:1611.00190v1 | full_text | error | unsupported | The review said asymmetry persisted for all in-plane field directions. Sec. V B reports strong asymmetry along both principal axes and a node at an off-axis angle. Patched in B-08 and E-01; verdicts unchanged |
| C-011 | Wang et al. 2026, Nat. Commun. 17, 1310 | metadata | could not open | | Stays unverified; only a Minor citation remark rests on it |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012, C-013 (11 sources).

Record lookup (`verify_citations.py`): 12 match; C-004 is not registered in Crossref and was confirmed against the Zenodo API (access_right "restricted", empty file list, 2026-12-26). C-013: the registry title carries markup and was compared by hand. Quotations were matched against the downloaded source text; C-007's is split across two columns and was checked by hand; C-004's and C-011's are a metadata field and a title.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, Zeeman splitting | 0.35 meV; g about 140 | 347 µeV; g 143 | 2 × 57.9 µeV/T × 3 T; 347 / (57.9 × 0.042) | yes |
| D-04, g = 18 at 0.04 T | 42 µeV; g about 17 at 42 mT | 41.7 µeV; 17.1 | 18 × 57.9 × 0.04; 18 × 40/42 | yes |
| D-03, field conversion | 0.07 to 3.5 mT; factor 71 | 0.07 to 3.5 mT | 0.005 T and 0.25 T × 0.014; 1/0.014 | yes |
| D-07 | 6.2 to 55.9 mT; A = 2.31 µm² for the labels | same | 0.5 and 4.5 T × 0.0324/2.61; 0.0324 × 4.5/0.063 | yes |
| D-06 | 0.82, 0.97, 1.74, 1.29, 1.79 | same | (144/le)^0.5 (µ/t)^0.25 | yes |
| D-02 | 4× calculated, 1.7× measured | about 4; 1.7 | 0.37/0.09; 35/20 | yes |
| C-03, Fig. S5(f), 600 dpi | 0.73, 0.78, 0.04 µA at 90, 270, 180° | same | read off the plot | yes |
| B-06, Fig. 2(c) | 1.3 and 1.7 µA at 0 and 180° | 1.27 and 1.71 | radius on the polar plot | yes |

## 3. Quotations

All 30 claim texts were matched by `build_claims.py`: 28 exact. A-05 matches apart from the line break inside the URL (checked by hand, p. 9). E-02 is not matched because the text layer drops the hyphen of "field-current" at a line break (checked by hand, Abstract).

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` was found in the draft. `claims.json` was rebuilt after the changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | Both current signs are plotted on one field axis and coincide; the Fig. 4(c) offset appears in the T pair too | no: the draft said no figure overlays the branches and did not use Fig. S3 | verdict lowered from a finding to none (Partially Supported, Major → Supported) | Fig. 1(b) insets (40 mT), Fig. 4(b), Fig. S3(a,c) (70 mT): lobes coincide to about 1 µA. Time reversal requires the T pair, so its equal shift in Fig. 4(c) is alignment, not a P violation |
| E-02 | The map is a summary of relations shown in Figs. 1 to 4 | partly | finding removed (Partially Supported, Major → Supported), following B-04 | p. 8 ("We summarize these symmetry operations") with Figs. 2, 3(b), 4, S3; the untested intermediate angles for P are kept as a note |
| C-03 | An angle offset; the maps, labelled by arrows, show the right contrast; the curves are two-fold | partly | kept Contradicted, Major; added that no single offset reconciles the 1.6 µm maps with curve (f) | — |
| D-01 | Electrodes must focus flux; bulk spin-orbit coupling is weak; other inhomogeneity is allowed for | yes | kept; confidence High → Medium | — |
| D-03 | The linear scaling in Figs. S15, S16 and the large-field realizations of Fig. S17 show no fine tuning | partly | verdict raised from Unsupported to Partially Supported, since a narrower form is established; severity kept | Figs. S9 to S11, S13, S15 to S17: angle law and SQUID-like crossover across realizations. The experimental asymmetry size is still not covered |
| D-04 | The claim is hedged and nothing else rests on the value of g | no | severity lowered Major → Minor | p. 9, Methods ("These results suggest"): the statement is confined there; Abstract and Discussion draw no conclusion from g, so they stand without it |
| D-05 | Bulk PtTe2 is centrosymmetric, so Rashba splitting is not expected; "unlikely" is hedged | partly | verdict raised from Unsupported to Partially Supported; severity kept; confidence High → Medium | p. 6 and SI Sec. 4.1: the material argument supports "implausible", not exclusion of the contact-asymmetry case |
| E-01 | The cited work did not test current polarity or restore symmetry by a chosen perpendicular angle | yes | kept | — |
| E-03 | p. 5 and p. 8 describe the protocol: which traces are compared is the geometry | yes | kept, Major by the headline rule; confidence High → Medium, as this is a reading of the wording | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Current-reversal comparison judged without Fig. S3 and the common-axis plots | Rewritten; old Major finding removed from the synthesis | group_B, 05, 06 | B-04, B-05 | B-04: Partially Supported/Major → Supported |
| 2 | Map finding depended on 1 | Rewritten | group_E, 06 | E-02 | Partially Supported/Major → Supported |
| 3 | Unsupported used where the block itself stated an established narrower form | Narrower form stated as the verdict | group_D, 06, ref_11, ref_29 | D-03, D-05 | Unsupported → Partially Supported |
| 4 | Severity of the g inference | Moved to minor points | group_D, 06 | D-04 | Major → Minor |
| 5 | Misdescription of C-002 | See section 1 | group_B, group_E, ref_24, citations | B-08, E-01 | no |
| 6 | Fig. S5 offset explanation too favourable for the 1.6 µm device | Mismatch added | group_C, 06 | C-03 | no |
| 7 | A-02 literature note lacked the cited supplement's metallic 30 nm flake | Added | group_A, ref_36 | A-02 | no |
| 8 | Unused figure after 1 (`figures/fig_4c.png`) | Deleted | figures, 06 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the statement marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (Ref. [1]); the Minor remark that its title concerns a superconductor although it is cited for ferromagnets.
