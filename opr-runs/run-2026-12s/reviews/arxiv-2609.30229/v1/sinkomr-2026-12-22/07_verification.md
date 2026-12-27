# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Valant et al. 2007 (ref 16) | metadata | could not open (record matches; no abstract on the records queried) | - | stays unverified; A-08 stays Cannot Evaluate |
| C-013 | Belyaev et al. 1978 (ref 19) | none | could not open (no identifier) | - | stays unverified; A-04 stays Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-014 (12 sources). Abstracts were re-read from Crossref or OpenAlex records; C-007, C-009 and C-010 were re-downloaded from arXiv and searched for the statements used. Record lookup: DOIs matched (C-014 flagged on year only because the reference string had none; added). The arXiv lookups for C-007, C-009 and C-010 timed out; title and authors were checked on the downloaded PDFs. The publisher PDF of ref 22 (C-004) was refused (403), so A-06 is unchanged. C-010's quotation had cut a word ("intermixed"); restored.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05 (Contradicted) | plotted FWHM about 0.013 / 0.014 deg | 0.0137 / 0.0137 deg | half maximum on the log axis (0.301 decade), 600 dpi render: 23 px outer width, minus about 7 px line, / about 1167 px/deg | yes |
| C-06 (Contradicted) | about 0.044 / 0.050 deg; "about 2.5 times" labels | 0.040 / 0.047 deg; 2.2-2.3 times | (48-8) and (55-8) px / about 1002 px/deg; 0.040/0.0178, 0.047/0.0210 | widths yes; ratio reworded to 2.2-2.5 |
| C-14 (Contradicted) | {211} coordinates | yes | sqrt(0.209² + 0.592²) = 0.628 = sqrt6/3.905; sqrt5/3.905 = 0.573 | yes |
| C-08 (Major) | ordered size about 13 nm | 13.4 nm | 0.9 × 1.5406 Å / (0.01396 rad × cos 42.4°) | yes |
| D-03, E-03 (Major) | disordered top "a third or more" of 17 nm | 41% | (17 - 10)/17 | yes |
| C-11 | c = 3.931-3.944 Å; excess 0 to 0.012 Å; KTaO3 0.035 Å | r = 0.27-0.48 and 0.86; c = 3.9314-3.9437 Å; 0.0115; 0.035 | r = -2s12/(s11+s12) from ref 29 Table S3; 3.9258(1 + 0.0053r); 4.063 - 4.028 | yes |
| C-01 | -0.53%, -0.1% | -0.527%, -0.100% | (3.9051-3.9258)/3.9258; (5.5226-5.5281)/5.5281 | yes |
| C-02 | 26 nm | 25.7 nm | 1.5406/(0.00611 × cos 11.3°) Å | yes |
| C-12 | d111 2.286 Å, c/6 2.286 Å | 2.2863, 2.2860 | 1.5406/(2 sin 42.365°)×2; 13.7159/6 | yes |
| C-03, synthesis | plotted Qx 1.4% below 1/aSTO | 1.6% | 1 - 0.252/0.25608 | reworded "about 1.5%" (reading precision) |

## 3. Quotations

All 42 claim texts were matched against the paper's plain text: 36 exact, 4 as words only (A-03, A-05, D-04, D-08), 2 not found (A-06, D-03). The six were compared by hand: the differences are superscript reference numbers, the arrow scheme interleaved in A-06, and a line-break hyphen in D-03. All are verbatim and correctly located.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before the corrections. `claims.json` was rebuilt from the registry and blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-08 | "Structural perfection" means the diffracting crystal, supported by RSM, fringes and STEM; the (111) disorder is stated openly | partly | none: for (111) equal widths still say nothing about the disordered part, and the summary repeats the inference without the limit; Major kept (headline, narrower form stands) | - |
| D-03 | The preceding results text already limits (111) to 10 nm | yes, in the block | none: the summary sentence covers "the samples" and drops the limit, so the stated-limitation rule does not reduce it | - |
| E-03 | The abstract itself says (111) is coherent only up to 10 nm | partly | none: the summary (p. 7) still calls both orientations high-quality without the limit; Major kept | - |
| E-04 | The claim is only that a route to single-crystal films works; it asserts no robustness, growth window or uniformity on (111), and the (111) limit is stated just before it | no | verdict lowered to Supported (severity Major removed) | Fig. 2a,b and Fig. 3a,b show a coherent 28 nm (001) film; Sec. II gives the recipe; the abstract sentence on (111) states the limit. An existence claim survives on the (001) film; missing composition and replicates are optional controls for it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-01 said no loss value was found; the opened review [C-007] plots tanδ and ε of AgTaO3 ceramics (Fig. 24) | judged on those data | group_A, ref_16, synthesis, citations, claims | A-01 | yes: Cannot Evaluate/Minor/Low to Supported/Medium |
| 2 | E-04 counted robustness and composition against an existence claim, and the (111) limit already judged in D-03 and E-03 | defence pass | group_E, synthesis, claims | E-04 | yes: Partially Supported/Major to Supported |
| 3 | A-08: the thermogravimetry in the secondary review is for AgNbO3 formation | wording | group_A | A-08 | no |
| 4 | Rocking-width ratio "about 2.5" for (111) | 2.2-2.5; synthesis "about 2 to 2.5" | group_C, synthesis | C-06 | no |
| 5 | Qx offset 1.4% | about 1.5% | group_C, methods, synthesis | C-03 | no |
| 6 | Truncated word in quotation; year missing in a reference; ref 33 missing from the abstract-only list | fixed | citations, ref_28, synthesis | - | no |

Final sweep: no source was marked as an error; a search of the phase files found no remaining use of the superseded A-01 and E-04 judgements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (ref 16): A-08 Cannot Evaluate, and the note that ref 16 was not opened in A-01. C-013 (ref 19): A-04 Cannot Evaluate. No Critical finding or Contradicted verdict rests on either. Not checked: supplementary Figs. S1-S7 (not obtained); the E-01 literature search for an earlier MBE report was not repeated.
