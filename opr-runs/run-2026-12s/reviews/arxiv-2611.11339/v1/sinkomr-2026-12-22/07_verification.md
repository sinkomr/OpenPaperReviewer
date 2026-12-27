# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error or could not be opened.

Valid: C-001 to C-021 (21 sources).

Records: `verify_citations.py` matched all 21 (four lookups were rate-limited on the first run and matched on a later one). Titles containing mathematics were compared by hand. Quotations: full-text sources C-001 to C-006 were found in the saved copies (arXiv or OSTI); abstract-level sources C-007 to C-021 were compared with the OpenAlex abstracts, verbatim apart from mathematical markup. No record was flagged as retracted. `used_for` of C-002 and C-005 was completed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07, I-1 | map \|I\| 0.19 pA at O, 0.07 hollow, 0.06 Cu | 0.19, 0.07, 0.065 | own colour-scale inversion of Fig. 4b, c; 0.06 nm discs (ring around the Cu markers) | yes |
| C-07 | ratio near 3; \|Ic\| about half | 2.6-3.4; 0.54-0.62 | 0.19/0.07 and nearby radii; square root of the inverse | yes |
| C-04, I-1 | O-site peaks about 0.1-0.47 pA, four-fold | 0.11-0.46 pA, 4.1 | 90th percentile per O site, 22 sites | yes |
| C-04 | sublattices 0.19 and 0.20 pA | 0.20, 0.20 | O discs split by parity, +90 µV | yes |
| C-04 | b, c against d correlation 0.996 | 0.997 | pixel correlation | yes |
| C-04, C-05 | registry within 0.04 nm | current 0.01-0.03 nm per axis; topograph 0.03 nm | phase of lattice Fourier fit | yes |
| C-06 | topograph-current r = −0.04 | −0.055 | own inversion and mask | yes, within reading error |
| C-01 | lattice-fit rms 0.05 and 0.03 nm, shuffled 0.095 | 0.052, 0.031, 0.096 and 0.094 | reran the rigid lattice fit on the marker positions | yes |
| C-07 | map currents 3-4 times below point spectra | about 3.4 (0.75/0.22) | median map O-site peak against Fig. 3e; the strongest sites differ less | yes, as a typical value |
| C-07 | point residual 0.02-0.03 pA | 0.02-0.05 pA | Fig. 3e and ED 3e at 90 µV | no, corrected |
| C-01 | O peaks about 11-16 nS | about 8-19 nS singly | Fig. 3b, ED 3b; 11-16 nS are the averages | no, corrected |
| B-05 | gJ exponent 2.8 ± 0.1, Im 3.1 | 2.77 ± 0.13, 3.03 ± 0.11 | log-log fit to values read from Fig. 2d, e; Fig. 2c curves are evenly spaced | yes |
| B-04 | Im/gJ 0.053-0.073 mV | 0.054-0.073 | point-by-point ratio | yes |
| D-01, A-04 | means implied 43.9, 52.7 meV | 43.9, 52.7 | 0.869/0.0198, 0.780/0.0148 | yes |

Figures viewed: 2, 3, 4, ED 3, ED 4, ED 6.

## 3. Quotations

All 30 claim texts matched the paper text exactly. The wording points quoted in the synthesis ("hase", "signals at be detected", "refection", "These leads") and the ED 6 colour mismatch were confirmed.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` before or after correction. `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-07 | Point spectra in three regions nearly vanish; the text also says "strongly suppressed"; resolution limits the map | partly | none; reply added to the block | — (abstract and Fig. 4 caption say "nearly" and "almost"; the paper does not analyse the map residual) |
| E-05 | The claim is "evidence", not proof; only a sign change enforces zeros on the diagonals; a sign-preserving gap gives no cancellation; d-wave is established | no: the review's own narrower statement ("consistent with and favouring d-wave") amounted to the claim as written, and the missing model maps are a further control | verdict raised to Supported (was Partially Supported, Major) | p.8, expression for Ic(r) and the paragraph deriving Ic(rd) = 0; p.6, Fig. 3b-e with ED Figs. 3-4. The conclusion survives because the predicted pattern follows from the sign change and was observed; the alternatives left open (matrix element, s admixture) are recorded as caveats |
| F-05 | The capability is shown here and in ref. 23, which the paper cites and which reports no such modulation in s-wave samples | partly (C-002 was named) | verdict raised to Supported (was Partially Supported, Major) | p.2, citation of ref. 23; p.8 symmetry argument. The conclusion survives at the strength of a method claim; the caveat that the s-wave test is in a preprint is stated |

C-07 re-rated on the rubric's tests: a headline claim that stands only in a narrower form, so Major.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-05 held to a standard of exclusion that the claim does not assert | Supported, Medium; caveats kept | group_E, 05, 06, claims.json | E-05 | yes |
| 2 | F-05 likewise, and it rested on E-05 | Supported, Medium | group_F, 05, 06, claims.json | F-05 | yes |
| 3 | Range of single O-site peak heights too narrow | 8-19 nS singly | group_C | C-01 | no |
| 4 | Point-spectrum residual understated; map and spectrum setpoint signs not noted | 0.02-0.05 pA; +7 and −7 mV noted | group_C | C-07 | no |
| 5 | Exponent argument did not say that Ic need not follow GN for an s-d junction | sentence added | group_B | B-05 | no |
| 6 | Summary, problems, open questions and headline table followed the old verdicts | rewritten to match | 06 | E-05, F-05 | — |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Reference 28 of the paper was not reached; no statement in the review rests on it.
