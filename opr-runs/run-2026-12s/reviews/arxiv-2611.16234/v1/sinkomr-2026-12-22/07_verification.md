# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-014 (14 sources).

Checks made: the record lookup matched all 14 (C-009 carries the correction notice that is C-010). Re-read in this phase: C-001 (saved full text and inset), C-002, C-003, C-008, C-011, C-012, C-013 (abstracts, OpenAlex), C-004, C-007, C-009, C-014 (saved full text), C-005 (abstract, Semantic Scholar), C-006 (publisher PDF). C-010 was confirmed by record and the saved copy. The C-009 quotation was replaced by one that shows the hard gap, which E-07 uses it for. The 36 reference records of Phase 1 were not looked up again.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, μ from fit inputs | 1.9 m²/Vs | 1.92 m²/Vs | R = 1/(3.95×7.75e-5) = 3.27 kΩ; −2.2 = 1.07 kΩ; 1e-12/(2.44e-17×20×1070) | yes |
| D-01, μ at other C | 17 000; 14 000-15 500; 11 000-12 500 | 17 200; 13 600-15 500; 10 800-12 500 | 19 000×24.4/C for C = 27, 30-34, 37-43 aF | yes (rounded) |
| Topic 4, solver runs | 22.8 vs 23.1; 51-54 aF/μm; 37-43, 51, 41, 141 aF | 22.8 vs 23.1; 51.3-54.3; 37.4-43.2, 50.8, 40.7, 140.9 | solver scripts run again | yes |
| Topic 4, comparison with [36] | per-length capacitance agrees; only the end effect differs | does not agree | inset 27 and 96 aF include 0.8: classical 34 and 120 aF, slope 43 aF/μm, against 41 and 141 aF, slope 50 | no, corrected |
| B-02, lengths (600 dpi crops) | 0.86 ± 0.05 μm; 0.9-2.4 μm | 0.81-0.87; 0.90, 1.39, 1.87, 1.95, 2.29, 2.39, 2.41 μm | pixel lengths / 430 px per μm | yes |
| B-02, delayed start | about 8 min | 7.8 min | (2.6−0.86)/35 = 0.0497 μm/min; 25 − 0.86/0.0497 | yes |
| C-04, Fig. 3j levels | InSb side 45 ± 10; GaAs side 80-120 | same | read from the crop | yes |
| C-05 | 3.7% As | 3.66% | 45/(480+660+45+45) | yes |
| A-05 | about 70 at.% In | 70% | (1200/675)/(500/660) = 2.35; 2.35/3.35 | yes |
| C-03 | 14.6% mismatch | 14.6% | (6.479−5.653)/5.653 | yes |
| D-05 | 6.0 meV; η ≈ 0.006 | 6.0 meV; 0.006 | 25×57.9 μeV/T×4.15 T; /1 V | yes |

## 3. Quotations

All 30 registry claim texts were matched against the paper's text: 26 exactly. C-01, E-01, E-04 and E-07 were not matched only because of hyphenation or line breaks; they were checked by hand and are verbatim. Other quoted strings in the phase files were matched mechanically; three paraphrases shown as quotations in the synthesis, one in group A and one in the extraction map were corrected. The rest of the unmatched strings are quotations from sources or suggested rewordings.

## 4. Consistency

The claim check found no difference in verdict, severity or confidence between blocks, synthesis table and `claims.json` before the corrections; `claims.json` was rebuilt afterwards. The citation-verification line said partial, but every source in the table is confirmed: set to all here and in `run.json`. Some were read as abstracts only.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Lengths rise from about 0.8 to 2.6 μm with time | yes: two times cannot test linearity | none (Major) | — |
| C-01 | Side view in <110> and even contrast in Fig. 3a show no faults | partly | answered with evidence (Major) | — |
| D-01 | C follows [36]; the value is called "decent" and S6 has more data | partly | numbers corrected; severity kept (Major): one shown device, no uncertainty, model inputs not stated | — |
| D-03 | Levels at 0.5, 1.0, 1.5; more data in S6 | yes; S6 unseen, now said in the synthesis | none (Major) | — |
| D-06 | Figure S5 shows it | yes: not judged, evidence unseen | none (Major) | — |
| E-01 | The exchange happens at the tip of an established GaAs wire, so the substrate does not matter | no | answered with evidence: plausible, not shown (Major) | — |
| E-02 | Devices work and show quantization | yes | none (Major) | — |
| E-03 | Worded as a strategy it "offers" | yes: one material pair, one substrate | none (Major) | — |
| C-05 | The paper states about 4% As, its cause and a remedy, and names it as a limit on mobility | partly | severity lowered Major to Minor | p. 15 and p. 16. The growth, structure and transport results were measured on these wires as grown and stand once the As content is stated; only "very low" and the bare name InSb need a caveat |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said the solver agreed with [36] per unit length and differed only at the ends; it reads about 20% high at both lengths | Text corrected; scaled range 25-29 aF (16 000-18 500) added | 05, group D, synthesis, ref_36 | D-01, D-02 | no |
| 2 | Synthesis did not say that S6 is said to hold more mobility and ballistic data | Added | group D, synthesis | D-01, D-03 | no |
| 3 | C-04 judged Contradicted although the sharp drop and no-interdiffusion parts hold (one verdict per claim) | Partially Supported, confidence Medium | group C, synthesis | C-04 | yes: Contradicted to Partially Supported |
| 4 | C-05 severity above the rubric's test for a stated limitation | Major to Minor; moved to minor points; later issue renumbered | group C, synthesis | C-05 | severity only |
| 5 | [30] omitted from the list of references supporting only in part | Added | synthesis | E-06 | no |
| 6 | C-009 quotation did not show the statement used by E-07 | Replaced | citations.json | E-07 | no |
| 7 | Citation verification line | partial to all | synthesis, run.json | — | no |
| 8 | Paraphrases in quotation marks | Fixed | synthesis, group A, 00 | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The paper's supplement and published version were not read; this limits the review but is not a cited source.
