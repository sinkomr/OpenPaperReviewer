# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Ivanova et al. 2026 | abstract | could not open (the abstract lacks the coherence length) | — | stays unverified; E-02 already says so |
| C-011 | Dynes et al. 1978 | metadata | could not open beyond the record | — | stays unverified; names the fit formula only |
| C-008 | Guillamón et al. 2008 | abstract | error | other (quotation dropped "(CDW)") | quotation corrected to the source wording; status confirmed |
| C-002 | Sajan et al. | full_text | error | other (year missing from the reference) | year added |
| C-009 | Almoalem et al. | full_text | error | other (authors missing from the reference) | first author confirmed by record lookup and added |

Valid: C-001, C-003, C-004, C-005 (for what the review reports of it), C-007, C-010 (6 sources). With the three repaired entries, nine sources are confirmed and two unverified.

Record lookup: one lookup per run failed with a rate limit (C-010 in the first run, C-005 in the second); each matched in the other run. Title "not found" messages for C-001 and C-008 are subtitle and markup differences, compared by hand. Abstracts of C-001, C-004, C-005, C-006, C-007 and C-010 were re-fetched from OpenAlex; C-002, C-003, C-008 and C-009 quotations were matched in the fetched texts.

## 2. Numbers

The FFT radii were re-measured with separate code and, for the printed Fig. 2(e), from dot positions in the bitmap (scale bar 94.5 px = 5 nm⁻¹).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, B-04 | hexagonal radius 3.05 nm⁻¹ | 3.07, 2.99 (printed, sixfold-only); 3.04–3.13 (FFT of panel c) | peak positions | yes |
| B-04 | square radius 3.07 | 3.05, 2.97 (printed); 3.00–3.17 (FFT) | peak positions | yes |
| B-03 | a = 0.379 nm | 0.3786 | 2/(√3 × 3.05) | yes |
| B-03 | a = 0.332 needs 3.48 | 3.477 | 2/(√3 × 0.332) | yes |
| B-04 | d_sq/a = 0.866 at equal radii; observed radius ratio 1.01 | 0.866; 1.01 | √3/2; 3.05/3.03 (mean of 3.07 and 2.99) | yes; uncertainty widened to ±0.05 |
| B-04 | 45° set 2.12–2.22, ratio 0.71 | 2.09–2.18 (printed), 2.11–2.25 (FFT); 0.70–0.71 | 2.14/3.05 | yes |
| B-04 | 45° set is above noise | yes | vector half-sum and half-difference of the first-order peaks give 2.23 at 112° and 2.15 at 24°; found at 2.25 and 2.13; present in all four quadrants of panel (c) (ring-local rank in the top 4 %); one unrelated feature near 2.0 nm⁻¹ reaches 6.7 times the median | yes |
| B-06 | bulk (020) 3.478, NbS2 3.477, (200) 3.53, (110) 2.48, ratio 0.71 | 3.478, 3.477, 3.525, 2.476, 0.712 | from a = 0.5673, b = 0.5751, a_hex = 0.3321 nm | yes |
| B-06 | ratios agree within ±3 % | up to 5 % | 3.17/3.02 = 1.05 against 1.01 predicted | no; changed to about 5 % |
| B-06 | 45° set is the "bulk 0.575 nm period" | (110) spacing 0.404 nm | 1/2.476 | no; wording corrected |
| B-03 | scale 14 % long | 1.14 | 3.48/3.05 | yes |
| C-03 | pure Dynes prefers 0.30 | 0.30 | review script re-run | yes |
| C-03 | background model admits 0.20–0.41 | 0.30–0.41 | the fits at 0.20 and 0.25 need negative background weight (−1.19, −0.37) | no; corrected |
| C-04 | 0.41, 0.32, 0.25, 0.19 meV | 0.41, 0.318, 0.252, 0.187 | 1.764 k Tc and tanh form | yes |
| A-01 | d(002) = 0.586 nm | 0.5862 | 0.154056/(2 sin 7.55°) | yes |
| D-02, D-03 | r = 0.04; no map peak above about 5 × median | 0.039; 5.1 | review script re-run | yes |

A further check on Fig. 2(b): its Nb sites form a regular hexagonal lattice whose constant equals the blue-square side, which predicts a sixfold-to-square radius ratio of 1.155; Fig. 2(e) shows about 1.0. Added to B-04 and I-1.

## 3. Quotations

All 21 claim texts were matched by script: 20 exact. B-03 was not found only because of a line-break hyphen ("sixfold-symmetric"); checked by hand on p. 3, verbatim. Quotations in the Group B blocks behind Critical and Major findings were compared by hand with the paper text; none was mislocated.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 (Critical) | "Commensurate" means matching along one direction (p. 4, next sentence), and Fig. 2(b) already shows alternating Sn and S, so the blue square was never the unit cell | partly | answered: the direction match is the bulk b-axis match (B-05), not equality with the lattice constant; wording on the 45° set narrowed | — |
| B-06 (Critical) | The scale is right, since NbS2 gives 0.33 nm; the surface therefore differs | partly | answered with evidence: 0.33 uses 1/\|g\| for a hexagonal lattice; ratios and angles are scale free | — |
| B-07 (Critical) | Relaxation is offered as an explanation and SnS rocksalt is known to be unstable | yes | none; stability of the bulk phase does not show a difference that the peaks do not show | — |
| B-03 (Major) | 0.33 nm is the literature NbS2 constant | yes | none | — |
| C-03 (Major) | Equal gaps are the result; 0.33 meV is within the allowed range | partly | answered; numbers corrected. Severity kept: a headline value whose stated uncertainty the data do not support, and no passage of the paper gives the fit parameters | — |
| E-04 (Major) | Imaging and spectroscopy do give an atomic-scale picture | yes | none; that is the narrower form | — |

Re-rating on the rubric's tests gave the same severities: B-04, B-06 and B-07 Critical; B-03, C-03 and E-04 Major.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Background-fit range included fits with negative background weight | 0.30–0.41 meV | group_C.md, 06_synthesis.md | C-03 | no |
| 2 | 45° set called the bulk 0.575 nm period | (110) of the 0.567 × 0.575 nm cell | group_B.md | B-06 | no |
| 3 | 45° set said to show the blue square is not the smallest unit, without the paper's Fig. 2(b) reply | wording narrowed; noise and vector checks added | group_B.md, 06_synthesis.md | B-04 | no |
| 4 | Precision overstated (±3 %) and causes worded as established | about 5 %; causes marked as inferred; issue title narrowed | group_B.md, 06_synthesis.md | B-04, B-06 | no |
| 5 | Confidence High for verdicts that rest partly on abstracts | Medium | group_B.md, group_E.md, 06_synthesis.md | B-06, B-07, E-04 | no |
| 6 | Reference entries and one source quotation (section 1) | repaired | citations.json | E-03, E-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (the ~2 nm coherence length quoted in E-02, marked unverified there); C-011 (the name of the Dynes fit formula). No Critical severity and no Contradicted verdict rests on either.
