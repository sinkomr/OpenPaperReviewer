# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the review folder, not the reasoning behind them)
Web access: yes

## 1. Sources

No source has a result of error or could not open.

Valid: C-001 to C-016 (16 sources). Records: verify_citations.py matched 15; C-015 is flagged on the first author only, from the apostrophe in "D'Elia". All 16 quotations were matched mechanically in the downloaded preprint texts, and each is within 40 words. The published versions were not opened. The paper's 41 references were looked up again: 39 match, ref. 14 has the same apostrophe flag, and ref. 12 matches under doi:10.1103/3ssz-jjt6 (volume 24, 034016, checked at Crossref). Corrections are on record for refs. 15, 16 and 35. The correction to ref. 35 was not opened (publisher page returned HTTP 503).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07, I-1, Fig. 3G | (52, 1.0, 35), (37, 0.17, 1.2), (10, 1.2, 2.5), (31, 1.7, 13), (52, 1.9, 21) µs | same | read from a 300 dpi render | yes |
| B-05, B-06 histograms | 53, 50, 44 entries | same | bars 6,4,18,12,9,2,1,1; 1,8,16,8,6,6,2,2,1; 2,6,7,12,10,4,3 | yes |
| B-02 | 9.15–9.30 MHz; ratio 2π | 9.09–9.28 MHz; 9.2/1.46 = 6.3 | FFT of rows at 2.001, 2.003, 2.005 GHz, 600 dpi; maxima counted by eye | yes |
| A-05 | f01 1.973, f03 5.437 GHz for EC 0.130; 2.00 and 5.515 for 0.134 | 1.973, 5.437; 2.003, 5.513 | charge-basis diagonalization | yes |
| A-07, C-03, C-08 | 156–167 kHz; 44 MHz; about 4 kHz | 155–167 kHz; 44 MHz; 4.3 kHz | same | yes |
| A-02 | 145 fF; 4.7 µm² | 145 fF; 4.66 µm² | e²/(2h·EC); C/(ε0·3.5/1 nm) | yes |
| B-08 | 1.93, 26.0; 0.72, 4.9 µs | 1.93, 25.96; 0.72, 4.92 µs | first-order propagation | yes |
| C-06, C-07 | 2.4 µs; about 2 µs | 2.38; 2.04 µs | 1/e of the cosine envelope, without and with a 6 µs exponential | yes |
| C-10 | 0.25–0.9 K | 0.25–0.87 K | two forms, χ/2π = 34 and 68 kHz | yes |
| D-05, I-2 | Q ≈ 6.9×10⁵; T2 ratio about 50 | 6.91×10⁵; 95/1.9 = 50 | 2πfT1 | yes |
| D-06, D-07 layout | opening 115 × 160 µm; Al cross 0.43 mm; area ratio 2–5 | 115 × 159 µm; about 0.42 mm; 2–10 | scale bars of Fig. 1C, 1D; 90000/18400 = 4.9, 90000/40000 = 2.3, 180000/18400 = 9.8, 180000/40000 = 4.5 | ratio no, corrected |
| D-04 | 1–2 µs for ref. 13 | 0.2–1.7 µs | source table | no, corrected |
| A-09 | label 4.4580 GHz beside the highlighted qubit; 6.268 GHz beside the Al transmon | same | 600 dpi crop of Fig. 1D | yes |

## 3. Quotations

All 39 claim texts were compared with the paper's text by build_claims.py: 34 exact, 3 as words only (B-07, C-10, D-08), 2 not found (A-09, D-03). The five were checked by hand and are verbatim; page breaks, a figure and symbols interrupt the plain text.

## 4. Consistency

Before the corrections below, scrutiny blocks, synthesis table and claims.json agreed. claims.json was rebuilt after them. Appendix B of the synthesis printed "et al. et al."; fixed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-07 (Major) | All five cooldowns are plotted and the text says times fluctuate between them | yes: the abstract and conclusion give one set without condition | none | — |
| D-05 (Major) | "Can achieve" is an existence statement; T1, echo time and Q are within the range of Al devices; the abstract states the Ramsey limit | partly | answered with evidence (C-011 echo and Q ranges, C-010 Q added). Kept at Major: the unqualified "coherence times" still has to exclude the Ramsey time. Experts might weigh this differently | — |
| D-06 (Major) | The claim gives no factor, and Fig. 1 shows the smaller device next to an Al transmon | no | verdict Partially Supported → Supported; severity Major → none | Fig. 1C (scale bar), Fig. 1D, p. 3 ((300 µm)²): smaller by at least about 2 times on any outline, so the claim stands as written; the missing size is a note |
| D-07 (Major) | A parallel-plate junction confines the field; the statement is one clause and nothing rests on it | partly | verdict stays Unsupported; severity Major → Minor | p. 13, Conclusion ("the electric field is strongly confined to a small volume"): the expectation has a stated physical basis, the Conclusion claims only a compact footprint, and no result depends on the clause |

No finding is rated Critical and one claim, B-02 (Minor), is Contradicted; it was confirmed from the figure.

Not changed, but open to judgement: A-02 is a headline claim rated Cannot Evaluate with Minor severity. The geometry in Fig. 1C makes the junction the natural shunt, and another reviewer might call it Supported.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-06 judged on a missing number | Verdict and severity changed; area ratio 2–5 → 2–10; Al cross 0.43 → 0.42 mm | group_D, synthesis | D-06 | yes |
| 2 | D-07 severity too high for a clause nothing rests on | Major → Minor | group_D, synthesis | D-07 | no |
| 3 | D-05 omitted the source data in the paper's favour | Echo and Q ranges added; narrower statement and summary reworded | group_D, synthesis, citations.json | D-05 | no |
| 4 | Ref. 13 lifetimes given as 1–2 µs | 0.2–1.7 µs | group_D | D-04 | no |
| 5 | Citation verification marked partial although every source relied on was opened | "all" | synthesis, run.json | — | no |
| 6 | Refs. 11 and 30 missing from the "read for use" list; "et al. et al." in Appendix B; used_for of C-012 lacked A-02 | Fixed | synthesis, citations.json | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Preprint copies were read in place of published versions, and the correction to ref. 35 was not opened.
