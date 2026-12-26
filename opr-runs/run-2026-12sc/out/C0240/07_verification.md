# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

`verify_citations.py` on 2026-12-26: 12 of 12 records match. No source is in error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Lowe 1997 ([12]) | metadata | could not open | none | stays unverified; no finding rests on it |

Valid: C-001 to C-011 (11 sources). Recorded quotations were matched against the copies the review read; C-002, C-008 and C-011 were missed by the plain match (column and line breaks) and were found by hand. All are arXiv versions; published versions were not opened. For C-005 and C-001, which the Major finding D-01 rests on, the relevant passages were read. C-007's recorded quotation did not support the statement attached to it (sensor short of single-electron sensitivity); the source does, and the quotation was replaced.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01: phonon energy at 120 eVee | about 2.8 keV | 2.7-2.9 keV | factor 1 + 70/3 = 24.3, less the ETF term (about 2); 5 x 600 eV / 24.3 = 123 eVee; C-001 uses the same convention (25 eVee at 78 V = 0.68 keV) | yes |
| B-04: Eq. (1) at 90 V | 0.045 pair | 0.045 baseline; 0.061 one-pair | 0.08 x 90 = 7.2 eV; 0.325/7.2; (0.325 + 0.016 x 7.2)/7.2 | yes, but the one-pair width matches the paper and was omitted |
| E-01: Fig. 6 step radii | 0.88 mm x n^(1/3); one event within 1 mm | radii confirmed; two steps reach inside 1 mm | edges on the embedded 4096 x 1896 image: (r/0.88)^3 = 1, 1.99, 2.98, 3.97, 4.96, 6.95, 7.96, 8.95 | radii yes; "only value within 1 mm" no |
| A-04: factor of 100 | no basis | about 100-130 | mean eps_R of the Fig. 6 curve over a 30 x 10 mm cylinder 7e-4 to 9e-4; 0.085 / mean | no |
| Fig. 3(c) laser counts | exceed 72,000 at 0.025 bins | about 1.7e5 at 0.026 bins | log-axis digitisation; integral about 4.5e3 counts x e-h / 0.026. Background about 5e6 in 2 h, about 700 Hz, consistent with the quoted rate | yes |
| Pile-up | ratio 0.011, 22 µs; also the 3 e-h peak | ratio 0.011; not robust beyond that | 3/2 ratio (about 0.014) exceeds the simple pile-up expectation and the integration window is not stated | weakened |
| B-06 | 2.6 sigma | 2.5 sigma | 1/(0.073 + 0.016 x 20) | corrected |
| A-05 | 26% | 26% | 1 - exp(-10 kHz x 30 µs) | yes |
| B-09 | F = 0.151 | 0.151 | (8.5/3)^2 / (160/3) | yes |
| B-10 | 24 eV, 68 eV | 24, 68 eV | sqrt(0.15 x E x 3 eV) | yes |
| B-01 | 37.6 g | 37.6 g | pi x 1.5^2 x 1.0 cm3 x 5.32 g/cm3 | yes |

Fig. 2 zero-peak FWHM (B-02) was re-read as about 0.17 e-h.

## 3. Quotations

All 36 claim texts were matched against `plain.txt` by `build_claims.py`: 32 exact, 4 not found (A-04, A-06, D-04, E-04). The four were compared by hand and are verbatim; line-break hyphenation and the two-column layout defeat the match.

## 4. Consistency

`claims.json` was rebuilt by script from the registry and blocks after the changes; the synthesis table and group counts were updated to match, and `validate_review.py` checks them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The TES barely responds to phonon-only events in the bulk, so the excess cannot mimic pairs; Sec. V states the 120 eVee limit | partly; the passive suppression was not addressed | answered in the block and synthesis; verdict and Major kept; confidence High to Medium | not lowered: the abstract states rejection without the limit, and no data test the passive suppression (Secs. II, V; App. D) |
| D-06 | Same passive suppression; single-pair sensitivity alone is an advance below 100 eV | partly | answered; Major kept; confidence High to Medium | not lowered: Sec. VI asserts effective discrimination without the condition |
| D-05 | The claim is only a pathway, and the paper states the resolution needed and that it is future work | no | verdict raised to Supported (severity none). A headline claim cannot be Partially Supported and Minor, and a stated limitation is at most Minor | Sec. V, p. 6-7 (600 eV now; 1-10 eV "would enable"; near-TES caveat) and Sec. VI (further improvements expected): the claim of a route stands as worded |
| A-03 | Only signal amplitude is claimed to be preserved, and it follows from the field geometry; elsewhere the paper says "pathway" | yes, mostly | Major kept; confidence High to Medium; hedge noted in the synthesis | not lowered: Sec. II states it unhedged with no calculation at another size |
| A-04 | Fig. 6 gives eps_NTL 0.085 against eps_R below 1e-3 in the bulk, which is where most of the volume is | no; the review dismissed it | verdict Unsupported to Partially Supported; severity Major to Minor | Fig. 6 and App. D: relative to bulk-emitted phonons the factor follows; only the baseline needs stating, and the conclusion (single-pair sensitivity) stands |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-04 said the factor had no basis | Fig. 6 estimate added | group_A, synthesis, methods | A-04 | yes: Unsupported/Major to Partially Supported/Minor |
| 2 | D-05 rated a stated condition as Major | Supported | group_D, synthesis, methods | D-05 | yes |
| 3 | B-04 omitted that Eq. (1) gives 0.061 pair for the one-pair peak | added; quoted value follows from the paper's fit | group_B, synthesis, methods | B-04 | yes: Unsupported to Partially Supported (Minor) |
| 4 | E-01 said only one value lies within 1 mm; each step is one event stated without caveat | one or two events, a handful at most; element count does not match the stated 10^4 | group_E, synthesis, methods | E-01 | no; confidence High to Medium |
| 5 | TES passive suppression not addressed | added | group_D, synthesis, methods | D-01, D-06 | no; confidence High to Medium |
| 6 | Pile-up estimate (resolving time, 3 e-h peak) overstated | softened; not quantified | synthesis, methods | none | no |
| 7 | Fig. 3(c) bin width and counts | updated to 0.026 e-h and 1.7e5 | synthesis, methods, group_C | C-01 | no |
| 8 | C-007 quotation | replaced | citations.json | B-03 | no |
| 9 | B-06 arithmetic; A-03 confidence | 2.5 sigma; Medium | group_B, group_A | B-06, A-03 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (Lowe 1997), cited in B-09 for the paper's Fano comparison; B-09 rests on C-001 and the arithmetic. Reference [42] (C-03) and references without identifiers ([23], [25], [35], [45], [46]) were not opened or checked; no finding of the review depends on their content.
