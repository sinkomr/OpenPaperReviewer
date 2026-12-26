# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open. `citations.json` holds all of them.

Valid: C-001 to C-009 (9 sources). Records matched by identifier lookup (`verify_citations.py`, 9 of 9). Quotations of C-001 to C-007 and C-009 matched the downloaded arXiv texts by script; the C-008 quotation matched the abstract re-fetched from OpenAlex. C-008 was read as an abstract only, which settles the point it is cited for. C-004 and C-005 were read as preprints; the statements about them are limited to the versions read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, tuned mean | −9 MHz | −9.1 MHz | 4680 × (1.0039^−½ − 1) | yes |
| D-02, as-fabricated qubits | +290 MHz | +289.7 MHz | 4680 × (0.8868^−½ − 1) | yes |
| D-02, couplers | about +130 MHz (was +128, first order) | +133.5 MHz at 4.68 GHz | 4680 × (0.9453^−½ − 1) | yes, after correction |
| D-02, spread | 11.5 MHz | 11.5 MHz | 4680 × 0.0049 / 2 | yes |
| D-02, Fig. 4(b) reading | 0.39 ± 0.49%, r ≈ +0.35 | same | marker positions of 36 qubits, against Fig. S1(a) | yes |
| E-03, measured and predicted | 132 ± 30; 9 ± 12 MHz | 132.4 ± 30.2; 9.2 ± 11.6 | 36 values of Fig. S1 | yes |
| D-05 | r = 0.13 | 0.131 | same values | yes |
| D-08 | 34 and 21 MHz; rms 44 and 28; offsets up to 55 MHz | 34.2 and 20.7; 43.7 and 27.8; 55 | 12 IMC and 48 TC edges; 166.0 − 111.0 | yes |
| D-07 | rms about 32 MHz | 31.6 MHz | 60 edges | yes |
| A-07 | at most about 5 MHz | about 5 MHz | √(8² − 6²) = 5.3 | yes |
| A-08 | 0.36%, two thirds | 0.362%, 0.68 | 0.44² − 0.25² | yes |
| A-09 | about −50 MHz | −50.8 MHz | −½ × 2.17% × 4680 | yes |
| A-03 | 188; 115 | 188.7; 114.7 | 212 × 0.89; 188 × 0.61 | yes |

The row-by-row mapping of Fig. 4 component index to the Fig. S1 lattice was checked: measured minus predicted read from Fig. 4(c) correlates at 0.96 with Fig. S1 in row-major order, and poorly in the other seven orientations.

## 3. Quotations

All 36 claim texts were matched against the paper's text: 32 exact. A-08, D-07, D-08 and E-04 are broken by hyphenation or two-column mathematics in the text file; they were read by hand and are verbatim and correctly located. The paper quotations in the A-07 block were checked by hand.

## 4. Consistency

No difference in verdict, severity or confidence between blocks, synthesis table and `claims.json` after the change to A-07. `run.json` had citation verification "partial" while the synthesis said "all"; see correction 3.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 (Major) | The abstract states the 132 MHz offset next to the claim; the design is built on detunings, met to 1 MHz on average; "precision" is not accuracy; [28] notes global offsets do not affect detunings on one chip | partly | answered in the block and synthesis; verdict and severity kept. This is a judgement: a reader who takes the stated offset as enough caveat would rate it Minor. It is kept because the closing statements do not limit the result to relative frequencies and the device is multi-chip | — |
| A-07 (was Contradicted) | The sentence is about the workflow in general; Sec. V lists control of the wait before cooldown among steps against the dominant sources; by week 14 aging spreads reach 13 to 23 MHz | no | verdict lowered to Partially Supported; severity Minor unchanged | Sec. V, "Paths to improved cryogenic precision"; Sec. II and Fig. 1(d), week-14 spreads. The narrower statement, that aging is significant after long storage, holds |
| D-02 (Contradicted) | The prediction may include an unstated correction, or the tuning target may differ from the design-frequency resistance by an aging allowance | partly | answered with evidence: a common shift cannot make predictions rise with resistance; the paper (Sec. V) says the resistance targets correspond to the design frequencies and states no correction. Verdict kept, severity Minor (measured values and conclusions unaffected), confidence Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-07 called Contradicted although its narrower form holds | Partially Supported | group_A, synthesis | A-07 | yes |
| 2 | D-02 described as essentially a sign error; a flip alone does not reproduce per-qubit values | Block and synthesis reworded; per-qubit evidence and coupler figure added | group_D, synthesis, 05_methods | D-02 | no |
| 3 | `run.json` said citation verification "partial"; all nine relied-on sources are confirmed | set to "all" | run.json | none | no |
| 4 | E-03 did not answer the obvious reply | reply and answer added | group_E, synthesis | E-03 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. References of the paper that the review did not open ([31] among them) are not relied on.
