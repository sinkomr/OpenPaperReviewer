# Verification log

Done in a fresh context: yes
Web access: yes (record lookups run again; source texts were the arXiv PDFs saved earlier in this run)

An earlier verification attempt was stopped almost at once. No 07_verification.md or claims.json existed and no partial edit was found.

## 1. Sources

No source had an error or could not be opened. The record lookup matched all eight entries (first author, year, title).

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

Access levels: C-001 to C-007 had been recorded as full text although most were read only in passages found by search. In this phase C-001 (with supplement), C-003, C-004, C-005, C-006 and the main text of C-002 and C-007 were read through, so full_text now stands for them; C-002's supplement was read only in part. C-008 was not read through and is now recorded as abstract, with a quotation from a located passage that bears on the statement (field-pulse snapshots).

Paper references that Phase 1 only triaged by record (for example refs 6, 16, 18, 20, 23, 37) carry no statement of the review and have no table entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-06 | 0.6 mT at 1.11 um (1.47 um) | 1.11 (1.47) um | two-edge thin-film step, z = 70 nm, W = 5 um, Ms t = 1.3 (1.56) mA; scripts/model.py | yes |
| C-06 | 0.82 mT at 0.74 um | 0.82 mT | same formula | yes |
| I-1, C-06 | 0.71 um for 0.92 mA | 0.71 um | same; added 1.1 mA gives 0.89 um | yes |
| I-1, C-05 | literature Ms t 0.91-0.93 mA | 0.90-0.93 mA | 97 uB/nm^2 x 9.274e-24 / 1e-18 = 0.90 mA; Tetienne 0.926 mA | no, corrected |
| C-06 | plot about 0.8 of formula | 0.80, 0.79 | 0.167/0.208 at x = 0; 0.45/0.57 at x = 2.0 (Fig. 4c viewed again) | yes |
| I-2, B-06, C-03 | 0.33 mT centre step | 0.33 mT | 2 x 0.167 | yes |
| C-03 | 0.42 mT analytic centre step | 0.42 mT | 4 x 2e-7 x 1.3e-3 / 2.5e-6 | yes |
| new, I-2 | step at ND5's drawn position about 0.38 mT | 0.46 mT analytic, about 0.37 from the curve | d about 1.7 um; curve about 0.19 mT at x = 0.8 um | added |
| I-2, B-06, Topic 3 | -6.7 +/- 2.0, -5.1 +/- 1.8 MHz, called a quadratic fit | same values from scripts/nd5.py, but they are the straight-line fit (quadratic: -7.5, -5.3) | rerun; panel (c) was split into 29 columns with repeated points, so columns were redone uniformly (scripts/nd5_uniform.py): -6.8 +/- 1.0, -4.9 +/- 1.1 at 22.25 mT; -0.5, -2.2 at 22.9 mT | no, corrected; indication unchanged |
| B-05 | ND2 +35.0, +33.4 MHz | same | scripts/run_steps.py | yes |
| B-02 | 3.8 combined sigma | 3.8 | 1.9 / sqrt(0.3^2 + 0.4^2) | yes |
| B-04 | 0.66 +/- 0.15 mT | 0.66 +/- 0.16 | (29 - 12.5)/25; 4/25 | yes |
| C-01 | about 160 mT as printed | 159 mT | 2e-7 x 1.56e-3 x 2.5e-6 / (70e-9)^2 | yes |
| A-06 | step about 0.05 mT at ND3 | 0.047 mT | 2 x (0.047 - 0.024) | yes |

## 3. Quotations

All 33 claim texts were matched against paper_raw.txt: 28 exactly, 5 as words only (A-04, B-02, B-03, C-02, C-07), none missing. The five were compared by eye; the differences are page numbers, line breaks and mathematical symbols.

## 4. Consistency

build_claims.py found no disagreement between blocks and registry. claims.json was built from the blocks. The synthesis table and claims.json agree after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | The SI describes and justifies the fit (p. 6) | yes: the SI was not obtained | none; headline table now says "cannot be evaluated" rather than "not established" | — |
| B-06 | The centre step in Fig. 4c is about 12% of the near-edge step, and no change is visible | partly | answered with evidence: it exceeds half the ND1 step, ND5 sits where the curve gives about 0.38 mT, and no bound is given | — |
| B-08 | Magnetostatics fixes which side of the edge each sign comes from | yes: that uses the signal to place the sensor | none | — |
| C-03 | "Negligible" is relative to the edge signals, with w much larger than t | partly | reply added to the block; kept Major | — |
| C-06 | The Fig. 4c curve gives 0.6 mT at 740 nm, as the caption says | no | verdict lowered from Unsupported to Partially Supported: the model value stands. Severity kept Major: no uncertainty or independent position | Fig. 4c and caption (p. 22); p. 8 |
| C-08 | Signs and size follow from literature-type parameters | yes: distances are free | none | — |
| C-09 | The simulations are computed independently of the data | yes: the comparison uses a position read from the data | none | — |
| D-01 | A 140 nm sensor samples a sub-diffraction volume (p. 9) | yes: narrower form stated | none (headline rule: Major) | — |
| D-02 | It is a prospect in the comparison section, not a result | no | severity lowered from Major to Minor; verdict unchanged | Conclusions (p. 10) and abstract: the demonstration and its conclusions use 140 nm NDs and do not rest on the small-ND prospect |
| D-03 | The conclusions call this proof-of-principle work (p. 10) | yes: what is shown on one device is stated | none; the abstract still claims quantitative and transferable | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-06 Unsupported although the paper's own curve gives the number | Partially Supported, with the model-value reading | group_C, synthesis, claims.json | C-06 | yes |
| 2 | D-02 rated Major for a prospect no conclusion rests on | Minor; moved from I-5 to the minor list | group_D, synthesis, claims.json | D-02 | severity only |
| 3 | ND5 fit described as quadratic; column splitting in panel (c) | values and description replaced | group_B, synthesis, 05_methods | B-06 | no |
| 4 | ND5 treated as if at the centre | its drawn position (about 1.7 um from an edge) added | group_B, synthesis | B-06 | no |
| 5 | Literature Ms t given as 0.91-0.93 mA | 0.90-0.93 mA; thickness-scaled case and composition difference added | group_C, synthesis, ref_27, ref_5 | C-05, C-06 | no |
| 6 | Access levels overstated or not yet earned | sources read; C-008 set to abstract; notes rewritten | citations.json, 04_references, synthesis | D-06 | no |
| 7 | Stray sentence in synthesis section 8; "Refs. 5" | removed; fixed | synthesis | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The arXiv versions were read, not the journal versions.
