# Verification log

Done in a fresh context: yes
Web access: yes

The Phase 7 agent had the phase files, the paper, the source copies and the calculation scripts, not the reasoning behind the review.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Delapierre et al. (2018) | metadata | could not open | none | stays unverified; no Critical or Major finding rests on it |
| C-004 | Atalie et al. (2019) | metadata | could not open | none | stays unverified; no Critical or Major finding rests on it |

Valid: C-001, C-002 (2 sources). All four records match (Crossref and arXiv). The two quotations were found in the copies read. Statements about SI refs 4-7 were reworded so that nothing relies on unopened work.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, flat limit and circles | So = 18.8; circles ÷5.5 = 21.8, 146, 456 | same | Rayleigh-Ritz, bent base sag, centrifugal stress only | yes |
| Topic 4, bending-free sag | up to 2 times higher | 2.25, 2.39, 2.05 at Gr/ε = 300, 1e3, 3e3 | same | no: now "about 2.4" |
| C-01, base state with stretching | λ from the energy method | same to four figures at seven points | finite differences on the paper's S11-S12, then the eigenvalue | yes |
| C-01, λ/(m²So) at Gr/ε = 1e2-1e4 | 0.615, 0.556, 0.545 (maximum) | same | 10, 14 and 18 deflection functions | yes |
| C-01, C-05, range with a root | only below Gr/ε ≈ 45; none at 50 or 70 | below ≈ 64 for α = 0.2; a root at 50 and 60 was missed; ≈ 43-185 for α = 0.13-0.32 | the earlier scan stopped at So = 8; roots lie at So ≈ 7.5 (50) and 2.2 (60) | no: corrected |
| C-01, measured sheets | "below every measured point" | no root for any of the 17; λ/(m²So) = 0.52-0.61 at measured So | each sheet's Gr/ε, α, ν; spin scanned down to 0.05 | yes, now stated per sheet |
| C-01, hoop stress | compressive near the rim | tensile at all 17 measured spins; compressive at the lower spins where the paper puts the onset | base state at measured So and at 1.41(Gr/ε)^(2/3) | partly: reworded |
| C-01, size of omitted term | (Gr/ε)²/So³, same order as shell term | relative to centrifugal stress (Gr/ε)²/So³; in the operator (Gr/ε)²/So², as the shell term | from S8, S12, S21 | wording corrected |
| D-01 | 0.59 ± 0.10; 0.42 ± 0.10; 0.50; null 0.78 | 0.592 ± 0.097 (95%); 0.415 ± 0.098 (s.e.); 0.502; 0.784 | re-run fit; marker positions checked on Fig. 3b | yes; 95% interval of the subset added |
| D-07, E-01 | c2 = 7, 15, 30 | 7.0, 14.5, 29.9 | geometric mean of So/(Gr/ε)^(2/3) | yes |
| D-07 strongest reading | VPS within ±30% | -24% to +56% | VPS 5.0 to 10.3 against 6.6 | no: corrected |
| D-07, Fig. 4(c) | flat points 2-3 times above the line | about 1.9-2.5 | read from the figure | yes |
| B-01 | 0.88 ± 0.08; 0.63 ± 0.14 | 0.876 ± 0.084; 0.616 ± 0.138 | independent reading of Fig. S2 | yes, within reading error |
| D-03 | HDPE 2.7-3.3, rubber 6.6-11.5 times scaled theory | same; unscaled 15-18 and 36-63 | data / (5.5 × theory) | yes; verdict was wrong |
| C-07 | ±9% at 1e5; 14.8 to 35.2 at 0 | same | α = 0.13, 0.2, 0.32 | yes |
| E-02 | So = 1.8e6, 1.25 Hz | 1.81e6, 1.25 Hz | 6.6 (1.44e8)^(2/3); Ω = (So D/ρhR⁴)^(1/2) | yes |
| D-06 | 0.09-0.16 | 0.089-0.158 | 2.5^(1/2) Re^(-1/4) | yes |
| A-05 | flattening about 2.8 Hz | 2.8 Hz | So = 35 × 2.6e5 | yes |
| B-02 | both thresholds about 590; ε²Gr = 0.0067 | 595, 592; 0.0067 | Gr = 17, ε = 0.02 | yes |

## 3. Quotations

All 32 claim texts were matched mechanically against the paper's text: 24 exact, 1 as words only (A-07), 7 not found because of two-column line breaks and symbols (A-08, D-01, D-02, D-04, D-05, D-06, E-02). The seven and A-07 were checked by hand in the layout text and are verbatim up to extracted symbols. The claim texts of all six Major findings are verbatim.

## 4. Consistency

`claims.json` was built from the registry and the verdict blocks; the synthesis table was edited to match. The Group D summary counts were updated. No other differences were found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | A minimal theory with a stated approximation; dimensions fix 2/3; real drapes are fluted, so an axisymmetric test says little. | partly | wording narrowed; Major kept (the stated model still gives the result, and fluted states are untested) | — |
| C-05 | The SI openly says the term is O(1). | no | answered: the conclusions go on to rely on the scaling; Major kept | — |
| B-01 | Offered as an expectation from an elementary balance, with R² = 0.7 shown. | partly | answered: Fig. 4 uses it as a boundary; Major kept | — |
| D-01 | The fit is meant for the gravity-dominated range; the direct radius dependence is real. | partly | answered in the block; Major kept | — |
| D-07, E-01 | p.5 acknowledges the rubber excess and larger HDPE discrepancy. | no | answered: Fig. 4 and the conclusion keep one constant; Major kept | — |
| D-02 | No conclusion uses an experimental plateau; HDPE alone is compatible with a weak slope; material effects explain rubber. | no | verdict Contradicted to Unsupported; severity Major to Minor | p.5 and Fig. 3b restrict the fit to Gr/ε > 2.5e3, and the Abstract claims thickness independence "in the gravity-dominated limit". The theory's plateau stands (C-03), so deleting "and experiments" leaves every conclusion as written. |
| D-03 (Contradicted, Minor) | The sentence says HDPE departs more than 5.5 times, not most. | no | verdict Contradicted to Partially Supported | p.5: unscaled, HDPE is 15-18 times, so the words hold; rubber (36-63) and the regime of the 5.5 are the gaps. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "No root for Gr/ε ≥ 50" and "below about 45" | no root for any measured sheet; α = 0.2 limit ≈ 64 | group_C, 05, 06 | C-01, C-05 | no |
| 2 | Base state said to be compressed and fluting where tested | tensile at measured spins, compressed only at lower spins | group_C, 05, 06 | C-01 | no |
| 3 | Order of the omitted term loosely stated | relative and operator orders separated | group_C, 06 | C-01 | no |
| 4 | Bending-free curve "up to 2 times" | "about 2.4 times" | group_C, 05 | C-04 | no |
| 5 | D-02 overstated | Unsupported, Minor; I-4 moved to Minor points | group_D, 06 | D-02 | yes |
| 6 | D-03 read "larger" as "largest" | Partially Supported | group_D, 06 | D-03 | yes |
| 7 | "Within about ±30%" | "-25% to +55%" | group_D | D-07 | no |
| 8 | Error types of exponents unmarked | standard error and 95% stated | group_D, 06 | D-01, B-01 | no |
| 9 | Unopened SI references relied on as recall | reworded | group_C | C-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (the paper's statement that unwrinkling obeys the same scaling; E-04 rests on dimensional analysis instead) and C-004 (the fabric stiffness behind the dancer estimate, E-02 and E-03, judged on the stated inputs).

Final counts: 13 Supported, 12 Partially Supported, 6 Unsupported, 0 Contradicted, 1 Cannot Evaluate; 0 Critical, 6 Major, 13 Minor, 0 Cosmetic.
