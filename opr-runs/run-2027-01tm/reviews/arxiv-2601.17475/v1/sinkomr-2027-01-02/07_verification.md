# Verification log

Done in a fresh context: yes
Web access: yes

Sources were checked against the copies downloaded in this run (read in Phase 7), and all DOIs were looked up with verify_citations.py (11 matches; C-012 has no identifier).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Vir et al. 2019 | metadata | could not open (record only) | none | kept as unverified; no verdict rests on it |
| C-012 | Mydosh, Spin Glasses | none | could not open | none | kept as unverified; no verdict rests on it |

Valid: C-001 to C-010 (10 sources). Each stored quotation was matched mechanically against the downloaded text. C-001 is a valid source, but one statement the review drew from it in D-08 was wrong (correction 7).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-04 τ0 at Tg = 2.282, 2.27, 2.25, 2.20 K | 1.7e-7, 1.8e-9, 4.6e-12, 5e-17 s | same | least squares of log f on log(Tf/Tg − 1); Tf = 2.294, 2.310, 2.320, 2.327, 2.338 K, read again from Fig. 6e | yes |
| E-04, synthesis: "1 % change of Tg moves τ0 by over four orders" | four orders | 1 % (2.259 K) gives 6.1e-11 s, 3.4 orders; 1.4 % (2.25 K) gives 4.6 orders | as above | no; corrected |
| E-04: residuals ten times smaller | 0.0044 vs 0.046 | 0.00435 vs 0.0458 | sum of squared residuals | yes (sum of squares, now said so) |
| E-03 shift per decade | 0.010 | 0.0101 | 0.044 / (2.294 × log10(233/3)) | yes |
| C-02 d for (2/3,0,0) | 6.20 Å | 6.20 Å | 3 × 4.772 × √3/2 / 2 | yes, but the "1 % discrepancy" was wrong (correction 3) |
| C-05 net moment of the drawing | about 5 µB | 5.3 µB | 5.8 × cos 23.5° | yes |
| F-02 carrier density | 6.2e20 cm⁻³ | 6.17e20 | 1/(e R_H), R_H = 9.1 µΩ cm / 9 T | yes |
| F-02 mobility | 187; 313 cm²/Vs | 187; about 330 (31 µΩ cm), 307 (33 µΩ cm) | R_H/ρ | second value corrected |
| B-02 µeff | 7.7 µB | 7.68 | slope of Fig. 2b | yes |
| B-03 3NR | 74.83 | 74.83 | 9 × 8.314 | yes |

Figure readings re-taken: Fig. 1b (embedded image, contrast raised), 2a-d, 3c-e, 4, 5, 6, 8, 9a, 10b (embedded image), 11.

## 3. Quotations

All 37 claim texts were matched against the paper text: 32 exactly; C-05, D-02, D-04, D-08 and E-03 differ only in line breaks or hyphenation and were confirmed verbatim with spaces and punctuation removed.

## 4. Consistency

claims.json was built from the registry and the blocks. The synthesis appendix and headline table were updated to match; no other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | "4 K (TN1)" names the upper transition; that phase is sampled by the 3.5 K pattern and fit | no | verdict Contradicted → Partially Supported, severity Critical → Major | Abstract and Sec. III B ("TN1 for the commensurate antiferromagnetic transition"); Fig. 3b. Order below TN1 survives; a distinct structure is still not shown |
| C-05 | Fig. 3e only omits the k phase; the refinement used k | partly | verdict Contradicted → Partially Supported, severity Critical → Major | Sec. III A (JANA2020 superspace refinement, three-site modulation) and the fit in Fig. 3c. The figure itself stays wrong as drawn |
| C-02 | The extra reflections index on k; the text states the resolution limit | no | verdict Partially Supported → Supported | Sec. III A ("no evidence for slight incommensurability"), Fig. 3b,c; reviewer's d-spacings |
| D-08 | Upper boundary agrees; lower one is a hysteretic first-order boundary and the phase is called "possible" | no | severity Major → Minor | Fig. 9a, Fig. 4c, Sec. III E: the phase and upper boundary stand with a caveat on the lower one |
| E-02 | Five monotonic points, visible in raw curves too | no | severity Major → Minor | Fig. 6d,e: the shift stands as written at 2 T; only uncertainties are missing |
| D-10 | "possible presence", "indirect evidence", imaging needed (pp. 9, 10, 12) | yes | none: the abstract ignores the limit | — |
| E-05 | Fit shown in Fig. 6f | yes | none | — |
| G-02 | "may coexist" | yes | none: the conclusion drops the hedge | — |
| B-07 | Impurity reading is only "more likely" | yes | none; strengthened by correction 1 | — |
| A-04, B-01, F-04, G-01, E-03, E-04 | Calculation / M(T) feature / coupling shown / caption notes the unknown phase / cited law | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 10b zero-field ρ read as 29 µΩ cm at 1.8 K and 32.3 at 2 K; the 1.8 K curve in fact leaves the axis below 28, and 2 K is about 31 | Readings fixed; B-06 rewritten; figure added | 00, 03 B and F, 04 ref_33, 05, 06 | B-06, B-07, F-02 | B-06 severity Minor → Major |
| 2 | "Almost no spots" in the Laue photograph: a few dozen faint spots appear with contrast raised | A-02 rewritten | 00, 03 A, 05, 06 | A-02 | Unsupported → Partially Supported (Minor) |
| 3 | C-02 implied a 1 % peak-position discrepancy; the calculated profile of Fig. 3c peaks where the data do | Removed | 03 C, 06 | C-02 | Partially Supported → Supported |
| 4 | C-04 rated as contradicted on the literal "4 K" | Rewritten (defence pass) | 03 C, 06 | C-04 | yes, see section 5 |
| 5 | C-05 rated as contradicted by a figure that probably omits the k phase | Rewritten (defence pass) | 03 C, 05, 06 | C-05 | yes, see section 5 |
| 6 | "1 % change of Tg", "over four orders" | 1.4 %; free-Tg fit and ±1 mK range added | 03 E, 06 | E-04 | no |
| 7 | Takahashi et al. said to show a similar intermediate region; their upper line ends near 2 K | Corrected; their falling saturation line added to G-01 | 03 D and G, 06 | D-08, G-01 | no |
| 8 | Saturation line "three points", paramagnet "above about 3 T", "coAFM" without neutron support stated too broadly | At least four points plus one at the top edge; about 4 T; label statement narrowed | 00, 03 G, 06 | G-01 | no |
| 9 | Fig. 9a χ′(T) points quoted as 3.3 and 2.8 K | 3.2 and 2.84 K | 03 D | D-08 | no |
| 10 | F-04 lacked its blocked-by | Added D-10 | 03 F | F-04 | no |

Final sweep: no source is marked as an error; no phase file relies on C-011 or C-012 for a verdict. Phases 1 and 2 keep their original wording as a record of those phases.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (the remark that Ref. 30 is cited as an example of coexistence, G-02); C-012 (the frequency-shift parameter is given without a benchmark, E-03).
