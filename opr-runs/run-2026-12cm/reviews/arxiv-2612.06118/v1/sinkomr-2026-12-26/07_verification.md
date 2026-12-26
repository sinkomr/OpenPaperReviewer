# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Huang et al., arXiv:1003.1980 | full_text | error | other | statement narrowed: the preprint reports fitting Clercx-Schram theory but does not print the trapped formulas |
| C-005 | Clercx and Schram (1992) | metadata | could not open | — | kept as unverified; no finding rests on it (search logged in Phase 4) |

Valid: C-001, C-002, C-004 (3 sources), and C-003 as corrected. The record lookup matched all 5 records. Supporting quotations were found in the Phase 4 copies; for C-002, a search of the text for GLE and initial-value wording found none, consistent with F-04. References of the paper listed only in the Phase 1 triage, with no statement of the review resting on them, have no table entry.

## 2. Numbers

The calculation scripts were read and rerun. No Critical or Major finding remains; the figures behind the four Contradicted verdicts and a sample of others were checked.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | 0.498 bit; 0.345 nat in Fig. 2 | 0.4985; 0.3455 | Eq. 19 for the exponential kernel; times ln 2 | yes |
| B-03 | printed sum tends to AkBT | yes | exponential kernel: explained variance AkBT exp(-2δt/T), conditional AkBT(1-exp(-2δt/T)) | yes |
| C-02 | Eq. 25 gives 0.67 at 1 µs and -0.46 at 30 µs; true 0.99995, 0.974 | 0.668, -0.462; 0.99995, 0.974 | e.py, root convention with B equal to the Green function | yes |
| C-02 (Eq. C2) | not stated | 0.716 at 1 µs | same script: the D sign also fails | added |
| C-03 | Eq. 30 has units of force | force | γ√τf Cvv t^-1/2 times inverse velocity variance times v | yes |
| C-01 | integral of Eqs. 27-28 equals closed form | ratio 1.000 (0.995 at 0.75 µs) | paper_omega against closed_omega; quadrature warnings at short lag | yes |
| D-04 | leakage about 50 times smaller than data | 14 to 60 times over the lags | f.py eighth-order: -0.3 to -6.7 pm against data 4.8 to 370 pm | no, corrected |
| E-02, F-06 | at most about 8 % variance reduction | 7.96 % maximum | c.py | yes |
| Topic 4 | ±0.1 µm radius moves Fig. 4 curve about 10 % | +10 %, -9 % | c.py | yes |

The estimator model (c.py, b.py) computes what the review says: the expected squared-error reduction with finite-difference velocities, under the assumed central eighth-order stencil.

## 3. Quotations

All 30 claim texts were matched mechanically: 29 exact. F-06 was not matched because of a page break and was checked by eye on page 8 (verbatim). Short quotations in the synthesis (Fig. 3 and 4 wording, typographical errors) were checked against the text.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after rebuilding it.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 (I-1, Major) | Eq. 18 is general for any Gaussian variable and the paper gives the conditional moments of future force and, by convolution, position; the abstract claims the expressions, not an evaluation | no | verdict lowered: Partially Supported to Supported; severity Major to none; confidence High to Medium; issue I-1 removed; kept as a note | Sec. II, Eqs. 16-18 and the sentence after Eq. 17 on convolution; App. A, Eqs. A1-A2. The abstract's statement is about deriving the expressions, which these provide; what remains (write out the position case, evaluate it) changes no conclusion |

The Contradicted verdicts (B-03, B-04, C-02, C-03) were also tested: the plotted curves do not share the printed errors, which the blocks already say; severities stand.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-04 finding answerable from the paper | see defence pass | group_A, synthesis, methods, claims.json | A-04 | yes |
| 2 | Huang et al. said to give or describe the trapped result | narrowed; citation marked corrected | group_C, ref_71, checklist, registry reading list, methods, synthesis, citations.json | C-01 | no |
| 3 | "about 50 times smaller" overstated at some lags | at least 14 times; more than 30 from 10 to 150 µs | group_D | D-04 | no |
| 4 | C-02 named only the γB sign, while Eq. C2 also fails | D-term sign added | group_C, ref_41, synthesis | C-02 | no |
| 5 | C-03 basis omitted App. D | Eq. D1 added | group_C | C-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its earlier form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (Clercx and Schram): only the statement that the paper cites it as the basis of Appendix C; no verdict rests on it.
