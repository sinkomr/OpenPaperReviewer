# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open; `citations.json` holds all nine.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-009 (9 sources). The record lookup (`verify_citations.py`) matched all nine; C-009 carries an addendum notice, not a correction or retraction.

How they were checked: C-001 and C-002 quotations and the statements attached to them were re-read in PubMed Central through a web-fetch tool, which returns short fragments from a small model, not the whole page. C-004, C-005 and C-007 were searched in the downloaded preprints. C-003 and C-006 abstracts were retrieved again from OpenAlex. C-008 (BIPM copy; introduction and clause 7.1.4 read) and C-009 (Europe PMC full text; principle searched) had only metadata before and were opened in this phase. Refused hosts (mdpi.com, mdsoar.org, repository.tudelft.nl) were not retried.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1 | mean differs by 1.4, 2.1, 0.9, 1.2 % | same | 2√µ·√(−2 ln F) at F = 0.9986, 0.9952, 0.9991, 0.9981 | yes |
| D-01, I-1 | low-µ fidelity "not informative" | 99.99 % bounds the difference to about 3 % at µ = 1.06 | F = exp[−(√µm − √µl)²/2] | no: reworded |
| D-02, I-2 | about 1 to 120 pW | 1.3 and 123 pW | µ_sent × 3.06 eV × 50 s⁻¹ | yes |
| E-03, I-3 | 2.32 eV at 1 %, 2.5 eV at 3 % (30 eV) | 2.324, 2.508 eV | √(2.3² + (2.355 εE)² × 2/9) | yes |
| A-01 | 3.1 times | 3.13 | 7.07 / 2.26 | yes |
| B-07 | 9 × 10⁻⁸ s⁻¹ | 8.6 × 10⁻⁸ | 2.2×10⁻⁴ × (0.0312 cm)² × 0.4 keV | yes |
| F-03 | 86 % | 86.4 % | 290² / 312² | yes |
| D-05 | ±1.2 % | 1.23 % | 5 / 405 | yes |
| E-02 | agreement "at about one standard deviation" | up to 1.7 | (2.61 − 2.14) / 0.27 | no: reworded |

Fig. 8a (µ and resolution labels) and Fig. 6c were looked at again; the values read agree.

## 3. Quotations

All 30 claim texts were matched by `build_claims.py`: 25 exact, 3 as words only (C-02, D-02, D-03: symbols), 2 not found (A-03, E-02). The last two were checked by hand on pp. 6 and 10-11 and are verbatim; the match fails on a line break or page break. D-01's text elides words with "…", and what remains is verbatim.

## 4. Consistency

No difference found between blocks, synthesis table and `claims.json` before the corrections. `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Alignment was done as described; no result depends on which pixel is centred, and poor confinement is acknowledged | no | severity lowered, Major to Minor | p. 10 ("Two additional TES pixels detected optical photons") and p. 12 ("improving the optical confinement"): combs, Poisson and linearity results and η̂ hold whichever pixel is centred |
| D-01 | One fitted efficiency predicts nine means to 1-2 %; the test is stated to be simpler than POVM | yes, in the block | none | — |
| D-02 | η̂ is fitted, so only relative meter accuracy matters; the meter is downstream of both source arrangements | no | answered with evidence; verdict and severity kept (meter linearity and equal splice coupling not shown) | — |
| D-04 | Panel (d) is stated to test only the scaling of peak positions, without the power meter | yes: the constraint and per-dataset scale still impose it | none | — |
| D-05 | The sentence only reports the calibration's consistency | yes: it is offered as evidence of linearity in §4 | none | — |
| E-03 | Gross bias would blur the comb, and it stays resolved | yes (strongest reading) | none | — |
| E-04 | "Without measurable bias" means at the sensitivity available | yes: that sensitivity is a few per cent and gains are divided out | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-01 rated Major although no conclusion depends on it | Severity Minor; moved from main problems (old I-3) to minor points; old I-4 is now I-3 | group_A, synthesis, claims.json | A-01 | no (severity only) |
| 2 | C-01 Contradicted for labels 0.04-0.06 eV above an "approximately" range (p. 8; Fig. 5 labels) | Supported; exact span 2.14-2.56 eV kept as a note | group_C, synthesis, claims.json | C-01 | yes: Contradicted (Cosmetic) to Supported |
| 3 | Low-µ fidelity called blind or not informative | Says it bounds the mean to about 3 % | group_D, synthesis, 05_methods | D-01 | no |
| 4 | D-02 and I-2 did not answer that absolute meter scale cancels and the meter follows both source paths | Reply added; "one η applied to all" removed as an objection in itself | group_D, synthesis | D-02 | no |
| 5 | E-02 "about one standard deviation" | "within two standard deviations" | group_E | E-02 | no |
| 6 | C-008, C-009 unverified | Opened; confirmed; verification line now all | citations.json, synthesis, run.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-003 and C-006 are confirmed from abstracts only. The paper's references [10], [11] and [23] were not opened and are not used by the review as sources.
