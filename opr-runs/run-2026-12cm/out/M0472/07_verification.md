# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

All 14 records were looked up by identifier (verify_citations.py: 14 match). C-001, C-004 and C-013 statements were checked against the downloaded arXiv copies; the quotations of C-002, C-003, C-005 to C-010 were matched against the OpenAlex abstracts. No Critical or Major finding and no Contradicted verdict rests on an outside source.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Guo et al. 2010 | abstract | error | unsupported | the abstract does not say Y and Sb stayed near 1e18, nor give the Table I values; those statements now rest on the paper's Table I and C-001; status corrected |
| C-011 | Nguyen et al. 2017 | metadata | could not open | — | stays unverified; E-05 stays Cannot Evaluate |
| C-012 | Pan et al. 2025 | metadata | could not open | — | stays unverified; E-05 stays Cannot Evaluate |
| C-014 | CRC Handbook, 97th ed. | metadata | could not open | — | stays unverified; only the record year is used |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-010, C-013 (10 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, B-07 | 4.6e19 | 4.56e19 | 1/(e·3.7 Ω/T·37 nm) | yes |
| B-04, B-06 | 21 % | 20.9 % | 4.6e19/2.2e20 | yes |
| B-04 | 2.6–2.7 % | 2.61 %, 2.73 % | 2.3e19/8.8e20; 2.4e19/8.8e20 | yes |
| B-04 | 2.6 standard errors above 2.0e19 | 2.6 | (4.6−2.0)/1.0 | yes |
| B-06 | 1.4 combined errors over Ga 3.0e19 | 1.43 | 1.6/√(1.0²+0.5²) | yes |
| C-01 | 99, 62, 161 meV | 99, 62, 161 | kT ln(N_A N_V/2p²), N_V = 5.56e19, 300 K | yes |
| C-01 | 81, 44, 143 meV (g = 4); 27 meV (O2 film) | 81, 44, 143; 27 | same formula | yes |
| Synthesis, C-01 | 27 against 100 meV | 27 against 71 at matched N_D = 2.2e20 | vacuum film, p = 2.0e19 | no (unequal N_D); corrected |
| D-05 | 2.8 standard errors | 2.83 | 0.04/√(0.01²+0.01²) | yes |
| A-02 | other Hall rows recompute | Al 925 °C: 1.44e19, listed 1.3e19; Ga 620 °C μ: 4.7, listed 4.2 | all 23 rows with Hall data | no; corrected |
| B-02 | rises 4 to 10 times UID | 13, 9, 6 | 2.4e19/1.9e18; 2.9e19/3.1e18; 1.2e19/1.9e18 | no; corrected |

Table II was read from a rendered page; the Figure 3 labels confirm 3.3e19 (Ga) and 8.6e19 (In).

## 3. Quotations

All 40 claim texts were compared with the paper's text by script. A-03, A-04 and C-04 did not match only because of how the PDF encodes +, =, ± and ×; they were read by eye against the text and are verbatim. build_claims.py lists more claims as unmatched because of the two-column layout. No mislocation was found.

## 4. Consistency

claims.json was built from the registry and blocks. The synthesis table was updated for C-01 and E-02; validate_review.py checks the three against each other.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | Table III and Fig. 1 compare the vacuum series; the O2 film is one point with a 27 % Hall-slope error | partly | answered with evidence (synthesis I-1); neither abstract, Table III caption nor summary restricts the series | — |
| B-06 | the ranking is among dopants in the vacuum series | yes | none; the summary states it after describing the O2 series | — |
| B-07 | the same; the O2 value may be an outlier | yes | none; lower end of the interval, 3.6e19, is above 3e19 | — |
| C-01 | the paper states the activation assumption next to the claim, and draws nothing further from it | no | severity lowered, Major to Minor; verdict unchanged | p. 5, sentences after the claim ("assumes complete electrical activation"); abstract and summary (p. 6) do not carry the deep-acceptor claim, so their conclusions stand |
| E-02 | it is a hedged suggestion; abstract and summary use the narrower wording | no | severity lowered, Major to Minor; verdict unchanged | abstract, fourth sentence ("hinting"); p. 5 "requiring further investigation"; p. 6 summary, "observed hole concentration limit ... roughly in-line with further literature" |

Also considered: B-05 quotes 1 % for In where Table III has 0.5 %. It is kept Supported, as loose rounding of a headline value with the maxima correct; the difference is listed under minor points and in the block's summary.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-01 rated Major despite the stated caveat | Minor; moved to minor points | group_C, synthesis, claims.json | C-01 | no (severity) |
| 2 | E-02 rated Major although no conclusion needs the stronger form | Minor; moved to minor points | group_E, synthesis, claims.json | E-02 | no (severity) |
| 3 | Y/Sb and Table I values attributed to the C-007 abstract | re-sourced to Table I and C-001 | group_E, synthesis, citations.json | E-02, E-06 | no |
| 4 | Al 925 °C density and Ga 620 °C mobility missed | added | group_A, 05_methods, synthesis | A-02 | no |
| 5 | UID ratio 4–10 wrong | about 6–13 | group_B | B-02 | no |
| 6 | 27 meV compared with a film at another doping | compared at matched N_D (71 meV) | synthesis | C-01 | no |
| 7 | B-05 summary said "within rounding" | names the 0.5 % against 1 % | group_B | B-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was wrong.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 and C-012 (the higher conductivity or mobility reports on Al doping, E-05, Cannot Evaluate); C-014 (the year of the handbook's 97th edition, a minor point; the record lookup matched 2016 but the book was not opened).
