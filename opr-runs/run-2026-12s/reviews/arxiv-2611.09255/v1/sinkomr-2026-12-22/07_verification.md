# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was in error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-002 to C-012 (11 sources). C-010 to C-012 (refs. 11, 14, 16) were cited in phases 3 and 4 without an entry; added after their abstracts were read. Record lookup: C-002 to C-009 match; C-010 to C-012 opened by DOI. Quotations of C-002, C-003, C-005, C-006, C-007 matched the saved text mechanically; C-004 by line inspection (two-column layout); C-008 to C-012 against OpenAlex abstracts. The 420 W pump power for ref. 29 was checked on its Fig. 3.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04 | peak 0.79 V/nm; 4.6 V/nm | 0.79; 4.65 | read from embedded Fig. 4a; 0.79×5.88 | yes |
| D-05 | 490; 325; 220 | 490; 325; 219 | 7/(0.017×0.84); 4.6/(0.017×0.84); 4.6/(0.025×0.84) | yes |
| E-14 | 1.8e6/h; 0.028 | 1.8e6; 0.0278 | 0.005×1e5×3600; 1e7/(3600×1e5) | yes |
| E-05, E-06 | tail widths; FWHM similar | consistent within stated reading error | Figs. 5a, 6a re-read | yes |
| E-09 | no peak at 28 or 29 amu | same; 29 amu at plot edge | Fig. 6a re-read | yes |
| A-03 | 9.6 mJ/cm² | 9.65 | 2×6e-4 J/(π×0.22×0.18 cm²) | yes |
| B-02 | 0.133% | 0.133% | 0.080/60 | yes |
| B-05 | 0.26% | 0.255% | 0.07/27.43 | yes |
| A-04 | 0.21 | 0.212 | 160/(2.2×175×tan 63°) | yes |

## 3. Quotations

All 36 claim texts were matched against the paper text: 31 exact, 4 as words only (B-02, B-04, B-06, E-10; numbers checked by hand, verbatim), 1 not found (A-01; found by hand on p. 5, split by page layout). Quotations of source figures and captions for Major findings were checked against the pages.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and claims.json before correction; claims.json rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | 80 mW, 0.13% and about 250 kV/cm at 100 kHz and room temperature are shown; cryogenic 445 mW is compared in the introduction | yes, I-1 | none | — |
| C-03 | two methods agree (250, 266 kV/cm); details are in SI S3/S4; abstract says only "several hundred" | partly | answered in I-1; kept | — |
| E-05 | MRP values are in SI Table S2; tails are narrower than IR, UV and VP | yes, I-2 | none | — |
| E-06 | Fig. 6a shows a narrower Al+ tail than VP and UV | yes, I-2 | none | — |
| E-13 | values are in SI Table S3 | yes, I-2 | none | — |
| E-14 | "up to" is a capability; 0.028 ion/pulse is ordinary | no | answered in E-14 and I-3; kept | — |
| D-04 | the slip changes no conclusion; emission is demonstrated directly | no | severity Major to Minor | p. 13 last sentence on the apex field, and Figs. 5, 6: ion emission is observed, and 1.2 or 7 V/nm is in neither abstract nor conclusions |
| D-05 | order of magnitude is what is claimed ("approximately", "same order") | no | severity Major to Minor | p. 13 ("same order of magnitude"); Figs. 5, 6; 500 is not in abstract or conclusions |
| E-08 | Fig. 3a shows two positive lobes; the point concerns the negative polarity, a side observation | no | severity Major to Minor | pp. 2 and 19–20: conclusions rest on positive-polarity data and do not use the mechanism; verdict unchanged |
| E-09 | the bump may be a hydride; the point is incidental | partly | severity Major to Minor, confidence High to Medium | pp. 2 and 19–20: no hydride statement; all conclusions stand without it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Severity Major for statements no conclusion uses | lowered to Minor (table above) | groups D, E; synthesis; claims.json | D-04, D-05, E-08, E-09 | no |
| 2 | Ref. 10 abstract described as giving simulated enhancements | states that the abstract gives no value | group D; ref_10 | D-05 | no |
| 3 | Ref. 48 point stated as established without opening it | reworded as the paper's citation | group A | A-02 | no |
| 4 | Confidence too high: unopened ref. 33; plot may be cropped | A-01 to Low, B-06 to Medium | groups A, B; synthesis | A-01, B-06 | no |
| 5 | Refs. 11, 14, 16 had no citation entries | added C-010 to C-012 | citations.json; synthesis | E-03, E-04 | no |
| 6 | Verification line said partial | set to all | synthesis; run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The paper's own refs. 33, 39, 42 and 48 are mentioned but not opened, and no finding rests on them. Sources reached at abstract level only are marked as such in citations.json.
