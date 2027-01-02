# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. None of the 18 could not be opened at the level recorded.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-016, C-017, C-018 (18 sources).

Record lookup (`verify_citations.py`): 18 of 18 match; a correction notice is on the record of C-011 (not opened, no verdict rests on it). Full-text quotations (C-001 to C-006, C-008, C-010, C-011, C-013, C-014, C-017) were matched mechanically in the downloaded text. Abstract-level quotations (C-007, C-009, C-012, C-015, C-016, C-018) were checked against the OpenAlex abstract, and C-012 also against Europe PMC. The PubMed Central files saved for C-012 and for the extra copy noted under C-003 were server error messages, so the notes that relied on a sub-agent's reading of them were reworded. The context of C-001 was read to confirm that its later report of band splitting below TN concerns MnBi2Te4, not EuSn2As2; for C-003 that the extra Hall term is attributed to momentum-space Berry curvature.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07, I-2: Fig. 3b at 13 T (2, 23, 30, 40, 100 K) | 1.6, 1.5, 1.0, 1.4, 1.2 µΩ cm | 1.62, 1.47, 0.97, 1.40, 1.19 | read at high resolution; colours matched to legend (30 K magenta) | yes |
| I-2 (old text): spread at 13 T exceeds the signal | background uncertainty above 0.29 µΩ cm | at most about 0.07 µΩ cm above TN | each Fig. 3b curve has its own slope removed; Fig. S3 35/40 K residuals read directly | no, corrected |
| B-07: Fig. S2, 110 nm | nh 1.3×10^20 to 4×10^20; ne down about tenfold | 1.3 to 4.0×10^20; 4.9×10^19 to 5.3×10^18 | 4.9/0.53 = 9 | yes |
| C-08, I-1: effective field | 0.26 T; (130 nm)^2 | 0.26 T; (126 nm)^2 | 2.9e-9/1.1e-8; sqrt(4.14e-15/0.26) | yes |
| A-06: J ratio and implied µ0Ms | 1.56; 0.40 T | 1.56; 0.398 T | 8.9/5.7; (5.7e5/1.8) × µ0 | yes |
| A-11: µ0Ms, Ku | 0.60 T; 1.7×10^5 J/m3 | 0.604 T; 1.68×10^5 | 21 µB per 405.5 Å3; (1.3 − 0.62)/2 T × 4.93e5 A/m | yes |
| B-05: Hall number and mobility, 110 nm | 5.5×10^20 cm−3; 39 cm2/Vs | 1.13 µΩ cm/T; 38.6 | 1/(e n); σ/(e n) | yes |
| C-07: amplitude shortfall | 20–27 % | 21 %, 27 % | 0.23/0.29; 0.19/0.26 | yes |
| C-06, C-07: Fig. S6d | 27 K 0.065; 17 K +0.065, −0.09 | same within reading error | legend checked | yes |

## 3. Quotations

All 35 claim texts were matched by `build_claims.py`: 30 exact, 1 as words only (B-05), 4 not found (C-03, C-05, C-06, C-11). These five were compared by hand: they differ from the extraction only in symbols, line breaks and, for C-11, an initial capital. Three short phrases in the synthesis stood in quotation marks without being the paper's words ("First clear evidence", "vanishes above Hs", "maximal at TN"); corrected.

## 4. Consistency

No claim differed in verdict, severity or confidence between its block, the synthesis table and `claims.json`. `run.json` said `partial` for citation verification while the synthesis said `all`; set to `all`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-08, C-10 (Critical) | The feature shows before the magnetization fit, in two flakes, only below TN, and with 30, 35 or 40 K backgrounds | partly | answered with evidence (C-08, I-1); Critical kept: none of this senses chirality or excludes momentum-space terms or changes that come with order | — |
| C-09, D-01 (Critical) | Further work is announced only for the kind of texture; no bulk study opened reports a THE | yes | none; existence and clear evidence rest on C-08 | — |
| B-07 (Major) | High-field slope constant (Fig. 3a); bulk carrier concentration unaffected by order [17]; above-TN background choice does not matter (Fig. S3) | no | answered with evidence; size argument from Fig. 3b withdrawn; confidence High to Medium; Major kept, since nothing bounds the ordinary term below TN | — |
| B-06 (Major) | The paper says only that ARPES "tends to confirm" its reading | yes | none; the cited work does not test the bulk bands | — |
| C-01 (Major) | An AHE below TN is reported independently; Δρ30K is non-zero | yes | none; α and the proportional form stay assumed | — |
| D-02 (Major) | Ref. [16] reports a Hall term not proportional to M from non-collinear spins | yes | none; the source places it in momentum space | — |
| D-03 (Major) | Worded "could be"; EuIn2As2 has a reported THE | yes | none; the outlook must be narrowed because its MnBi2Te4 support is wrong, which a hedge does not repair | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The Fig. 3b spread at 13 T was said to be larger than the 0.29 µΩ cm signal. Those curves have separate slopes removed, and Fig. S3 already shows 35 and 40 K residuals near zero | Argument withdrawn; Fig. S3 and S6d reply stated; open point narrowed to the ordinary term below TN | group_B, group_C, 05_methods, 06_synthesis | B-07, C-08 | no; B-07 confidence High to Medium |
| 2 | Proposed test (35 and 40 K backgrounds) is already visible in Fig. S3 | Replaced by a constraint on the ordinary term below TN | group_B, 05_methods, 06_synthesis | B-07 | no |
| 3 | Minor point faulted the citing of [14] for ARPES; the paper's sentence also names DFT bands, which [14] can support | Point removed; reference file reworded | 06_synthesis, ref_14 | none | no |
| 4 | Notes implied PubMed Central text had been checked | Reworded to what was read | citations.json, ref_16, ref_24 | C-01, D-02 | no |
| 5 | Three quoted phrases not verbatim | Quotation marks removed or exact words used | 06_synthesis | C-05, A-10, D-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those the review relies on. Read only as preprints or abstracts, as listed in the synthesis limits. Reference-list entries of the paper that the review does not rely on were checked at record level or not at all.
