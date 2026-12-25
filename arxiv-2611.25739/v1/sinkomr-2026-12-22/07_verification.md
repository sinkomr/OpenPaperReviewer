# Verification log

Done in a fresh context: yes (separate agent with the phase files and outputs, not the reasoning behind them)
Web access: yes (some publisher hosts blocked; abstracts read through OpenAlex and Europe PMC)

## 1. Sources

Record lookup: final run, 17 of 17 entries match (one transient lookup failure cleared on re-run). First run: 12 of 13 original entries matched. C-006 mismatched on year only (arXiv preprint 2007, SIAM Review 2009); identifier changed to the DOI, which matches. C-005 title not matched by the tool (MathML in the record); compared by hand, agrees. Quotations of the full-text entries were found in the saved copies; the abstracts for C-008 to C-013 were re-read in this phase.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Mallik et al. (ref. 65) | abstract | error | unsupported | patched: E-02 said "thermally set" states; the source reports temperature-assisted states written by gate field |

C-012 (ref. 35) was unverified and is now confirmed at abstract level. Refs 6, 24, 32 and 34 were cited in Phases 3-4 without table entries; added as C-014 to C-017 (abstract).
Valid: C-001 to C-012, C-014 to C-017 (16 sources). The abstracts for C-016 and C-017 give no exponents; the review attaches none to them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-07, I-1 | about 2.8 decades | 2.83 | Fig. 4c axis re-read: extremes about 1.1e-3 and 0.75 um^3; log10(0.75/0.0011) | yes |
| D-08, extraction | 132 nm slope 0.88, α about 1.9 | 0.89, 1.89 | Fig. 4a dashed line: 0.76 decade in N over 0.85 decade in ΔR/R | yes |
| D-08 | α 1.80-1.96 | 1.80-1.96 | Fig. 4d marker positions | yes |
| D-10 | other Ni-Fe-table experiments 1.33-1.7 | 1.33-1.88 | ref. 31 Table I, non-integrated row: 1.74, 1.78, 1.88; 1.5±0.5; 1.33; 1.5-1.7 | no, corrected |
| C-04 | chance about 0.4 | 0.43 | 1 - exp(-8*3/43) | yes |
| A-08 | 20% drop | 20% | (0.15-0.12)/0.15 | yes |
| A-03 | 16 K bulk, 75 K flake | 16 K, 75 K | 207-191, 241-225; 260-185 (inputs as read in Phase 3) | yes |

Values for Major findings re-read from the figures: 4.7 nm segments 2 and 3 coincide (Fig. 1c); Fig. 4c legend lacks 45 nm; Fig. 4e MoS2 about 1.55 and vortex points outside the band; Fig. 5a this-work points about 23-50 and five to six levels in Fig. 5b,d.

## 3. Quotations

All 43 claim texts were matched by build_claims: 31 exact, 10 as words only, 2 not found. B-01 (split by a page break and Fig. 2) and C-02 (spacing around V12) were checked by hand and are verbatim. A whitespace-only comparison also flagged A-09 (split by a page break; verbatim) and B-05, which had "For" where the paper has "for" (corrected). The words-only matches for D-01, D-06 and D-10 differ in symbol spacing only. Other quotations in the synthesis were not separately matched.

## 4. Consistency

No differences between blocks, synthesis table and claims.json after repair; claims.json rebuilt from the blocks. Totals: 14 Supported, 15 Partially Supported, 8 Unsupported, 3 Contradicted, 3 Cannot Evaluate; 14 Major, 15 Minor, 14 none.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Steps appear at 10-132 nm in two crystals | yes; narrower form stated; headline claim, so Major | none | — |
| A-05 | Segments 1 and 2 do not overlap; transition is incomplete | no | answered with evidence | — |
| A-09 | Thinnest points are incidental to the mixed window | no | severity Major to Minor | Fig. 1c (52, 132 nm) and Fig. 3c-e, p.2 and p.5: the broadened step window is shown without the two thinnest points, and no later analysis uses them |
| B-02 | Ripplocations are an aside ("some regions") | no | severity Major to Minor | p.4 and Fig. 2d: the structural conclusion rests on coexisting ABC and ABAB domains, which do not depend on ripplocations; the abstract wording is still judged in B-06 |
| B-04 | Bulk sequence is established (ref. 26) | yes | none | — |
| B-06 | Total resistance change near bulk value (Fig. 1e) supports a structural origin | yes, as "plausible"; no step is tied to structure | none | — |
| D-01 | Fits are linear for nine flakes and two crystals | yes | none | — |
| D-05 | Details are in Supplementary Note 2 | yes (Cannot Evaluate) | none | — |
| D-06 | Curves overlap in Fig. 4c | yes | none | — |
| D-07 | Four orders may count data not plotted | yes; the cited figure shows under three | none | — |
| D-08 | All fitted values fall in the band | yes | none | — |
| D-10 | Fig. 4e shows every compared value, including outliers | no | severity Major to Minor | Fig. 4e, p.5, displays the spread; α and the scaling claim rest on Fig. 4a,d, not on the comparison, so a qualification of "highly consistent" suffices |
| D-11, D-12 | Power-law sizes are the usual signature of avalanches (refs 36-39) | yes | none | — |
| E-05 | Supplementary Fig. 5 shows retention | yes (Cannot Evaluate) | none | — |
| E-06 | Claim says "many", not all; 3,024 includes gate doping | no | answered with evidence | — |
| F-01 | Worded as an argument ("we argue") | yes; offered as the Discussion's explanation without test | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-09 severity | Major to Minor | group_A, synthesis, claims.json | A-09 | no |
| 2 | B-02 severity | Major to Minor | group_B, synthesis, claims.json | B-02 | no |
| 3 | D-10 severity | Major to Minor | group_D, synthesis, claims.json | D-10 | no |
| 4 | Range 1.33-1.7 misread from ref. 31 | 1.33-1.88, non-integrated | group_D, citations | D-10 | no |
| 5 | Ref. 65 described as thermally set states | reworded | group_E, citations | E-02 | no |
| 6 | B-05 quotation capitalisation | "for" | registry, group_B, claims.json | B-05 | no |
| 7 | Missing citation entries; ref. 35 unverified | added and verified | citations, synthesis, ref_32, ref_34, group_C | B-06, C-04, D-10 | no |
| 8 | Replies not addressed | sentences added | group_A, group_E | A-05, A-09, E-06 | no |
| 9 | Ref. triage status of refs 36, 50 | updated | 01 file | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all (sixteen confirmed, one corrected; several at abstract level only).
Sources still unverified and the statements that rest on them: none among the sources the review relies on. Not verified: most of the paper's own reference list (record check only), refs 42-59 data behind Fig. 5a, the exponents plotted for refs 32 and 34, and the supplementary material.
