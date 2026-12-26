# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open. `citations.json` holds them all.

Valid: C-001 to C-012 (12 sources). C-001 to C-010 were read from the downloaded arXiv versions, and each recorded quotation was found in its source. C-011 (abstract) and C-012 (full text, PMC) were added for the reference [9] DOI and the notice on reference [1], and opened in this phase.

Record lookup: 11 of 12 matched. C-010 differed in year only (record 2020, printed volume year 2021); the citation now gives 2020 with a note.

The paper's other references were checked as records in Phase 1. They are bibliographic triage and no finding rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, I-2 transmon tan δ | 2.8 to 1.1 | 2.79 to 1.12 | 1/(6.4e-7 × 0.56e6), 1/(6.4e-7 × 1.40e6) | yes |
| D-05, I-2 resonator tan δ | 2.1 to 0.66 | 2.07 to 0.66 | 1/(6.2e-6 × 7.8e4), 1/(6.2e-6 × 2.45e5) | yes |
| D-05, I-2 flip-resonator tan δ | 1.4 to 0.15 | 1.37 to 0.15 | 1/(1.52e-5 × 4.8e4), 1/(1.52e-5 × 4.5e5) | yes |
| D-05 with Table II transmon P | 0.5 to 1.2 | 0.48 to 1.19 | 1/(1.5e-6 × Q) | yes |
| D-05 offset of plotted lines | about 15 | about 15 to 17 | line 1e-1: 1/(4.1e-7 × 1.47e6) = 1.66; 1/(3.2e-4 × 2.05e3) = 1.52; lines 1e-2 and 5e-1 are offset alike | yes |
| I-3 (A-03) top-substrate bound | tan δ below about 2e-6 | 2.0e-6 | 1/(1e6 × 0.493) | yes |
| E-01 note, gap in Fig. 8 | 42 µm | 42 µm | field singularities at x = 100 and 142 µm (400 dpi crop); Fig. 8(f) edge at 100.0 µm; Table II 1.5e-6 at the upper-axis "42" tick | yes |
| D-07 participation scaling | 0.8e6 to 1.9e6 | 0.83e6 to 1.94e6 | 2.0e5 × 6.2e-6/1.5e-6 and /6.4e-7 | yes |
| C-07 rise on Au removal | 14-fold | 14 | 2.8e6/2.0e5 | yes |
| C-05 resistance bound | about 1e-4 Ω | 1.2e-4 Ω | R = π Z0/(4Q), Z0 = 50 Ω, 1/Q = 3e-6 | yes |
| C-05 difference of medians in 1/Q | 3e-7 | 4e-7 | 1/1.85e5 − 1/2.0e5 | no, corrected |
| C-02 quartiles (Fig. 3f, 600 dpi) | Step 2 inside Step 1 | lower edge 1.44e5 is below 1.55e5 | pixel reading on the log axis | no, corrected |
| E-04 resistance bound | about 3 mΩ | 2.8 mΩ | 1/(1e6 × 0.25 × 2π × 2.8e9 × 80e-15) | yes |

Fig. 4 and Fig. 8(d) were looked at again. The point positions, line labels and the simulated geometry are as the review reads them.

## 3. Quotations

All 39 claim texts were matched against `paper_raw.txt`: 34 exactly and 1 (B-01) when numbers and symbols are ignored. A-02, B-02, C-11 and D-03 did not match the script and were checked by hand against the text (hyphenation, symbol spacing, and a column break); all four are verbatim. The paper quotations used in the Major blocks were read against the text and agree. The source quotations in `04_references/` are within 40 words and were found in their sources.

## 4. Consistency

`claims.json` was built from the registry and blocks. The build reports no problems. Verdict, severity and confidence in the synthesis table were updated to match the blocks after the changes below. The group verdict counts for C and E were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-08 (I-1) | "Interface" contrasts the Au-covered top with the substrate interfaces; stripping Au shows that top stack dominates | partly | confidence High to Medium; verdict and severity kept (which part of the stack is lossy is still open) | — |
| C-09 (I-1) | Deposition clearly introduces the loss; the location is worded "at or near" | yes, in the block | none | — |
| D-07 (I-1) | Participation scaling carries resonators to qubits within a factor of about 3 | yes, in the block | none | — |
| E-02 (I-1) | The text says "likely", and the Au strip raises Q 14-fold | yes, in I-1 | none | — |
| D-05 (I-2) | The value is called "effective" and "broadly consistent"; the conclusion also rests on Fig. 3f | yes, in I-2 (the ordering survives) | none: no passage gives a definition that reconciles Q, P and tan δ | — |
| A-03 (I-3) | Only silicon is claimed to be tested (Sec. II); Sec. IV says the split can be engineered; "future" hybrid qubits | yes, in I-3 and the block | none: the abstract's suitability claim concerns the symmetric geometry and no loss budget is given | — |
| E-01 (former I-3) | The split follows from mirror symmetry, the bump is screened more strongly in the built device, and Fig. 4 uses the 300 µm participation for the data | the block conceded it | verdict Partially Supported to Supported; severity Major to none; the geometry mismatch moved to the minor points | Fig. 1(a) and Fig. 8(c) (mirror design, 300 µm gap); Sec. III, p. 3 ("transmon gap of 300 µm"); Fig. 4 upper axis. A-01 and A-02, resting on the same evidence, were already Supported |
| E-03 (I-4) | The paper uses "coherence" for energy relaxation (Sec. III, p. 5), and Q near 1e6 is shown | yes, in the block's strongest reading | confidence High to Medium; severity kept, since the headline claim must be narrowed to relaxation | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 rated Major although the claim holds as written | Supported, Medium; former issue I-3 moved to section 4; later issues renumbered; summary and headline table updated | 03_scrutiny/group_E.md, 06_synthesis.md | E-01 | yes |
| 2 | C-03 rated Partially Supported on the strength of ref. [29], whose Au was deposited ex situ; the only cited source reports no improvement | Contradicted, Minor | 03_scrutiny/group_C.md, 04_references/ref_29.md, ref_30.md, 06_synthesis.md | C-03 | yes |
| 3 | D-10 rated Minor for a wording error that affects no conclusion | Cosmetic, as D-08 | 03_scrutiny/group_D.md, 06_synthesis.md | D-10 | severity only |
| 4 | C-02: Step 2 quartiles said to lie inside Step 1's | "almost wholly within" | group_C.md, 06_synthesis.md | C-02 | no |
| 5 | C-05 median difference 3e-7 | about 4e-7 | group_C.md | C-05 | no |
| 6 | D-05 did not note that the text's lower value 5e-2 differs from the legend's 5e-1, and put the text's range on the mislabelled lines too tightly | reworded | group_D.md | D-05 | no |
| 7 | Bump radius: only the App. D value was given | added that Fig. 8 appears to draw about 80 µm | 06_synthesis.md | — | no |
| 8 | Confidence of C-08 and E-03 | High to Medium | group_C.md, group_E.md, 06_synthesis.md | C-08, E-03 | no |
| 9 | Ref. [9] article and the notice on ref. [1] had no citation entries | added C-011 and C-012 | citations.json, 01_checklist_and_references.md, 06_synthesis.md | — | no |
| 10 | Verification line "partial" | "all" | 06_synthesis.md, run.json | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the outside sources the review relies on. Published versions of C-001 to C-010 were not opened.
