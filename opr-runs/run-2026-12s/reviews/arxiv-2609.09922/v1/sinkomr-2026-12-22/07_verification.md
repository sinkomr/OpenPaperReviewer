# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Makartsou et al. 2024, arXiv:2404.13006 | full_text | error | other (quotation not verbatim: words omitted) | quotation replaced; status corrected; the statement it supports is unchanged |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). Their quotations match the source texts.

Records: all six arXiv records were looked up; the only mismatch was C-003 (arXiv year 2020 against journal year 2021), resolved by giving the journal DOI as identifier. The lookups that had been rate-limited for paper refs. [18], [26], [30] now match, with no notices seen. Ref. [21] carries a correction notice, as Phase 1 recorded. C-005 and C-006 were raised from abstract to full text, because a Major finding (E-02) cites them; neither addresses the prevalence of momentum mixing.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, C-04: branch offset | 2.7 ± 0.2 rad/µm | 2.6–2.65 | pixel positions on the 400 dpi crop, bar 186 px = 10 rad/µm; 48–49 px at four columns | yes |
| C-04: solid-curve gap half-width | 3.3 ± 0.15 | 3.33 | 62 px / 18.6 | yes |
| C-04: DE peaks, Fig. 2a | 3.76 ± 0.1 | 3.74 | 69.5 px / 18.6 | yes |
| C-04: dashed curve at kx = 0 | about 0.7 rad/µm from origin | 0.7 | 13 px / 18.6 | yes |
| C-04: shortfall | 20–30 % | 20 %, 30 % | 1 − 2.65/3.3; 1 − 2.65/3.76 | yes |
| B-05: lobe maxima | 13.3 solid, 10.6 dashed | 13.3, 10.75 | 248 px, 200 px / 18.6 | yes |
| A-05: resonance from Eq. S8 as printed | wrong at k → 0 | confirmed | 200 dpi page image; diagonals h+ex+1−P and h+ex+P sin²φ at θ = π/2 | yes; wording on φ corrected |
| A-05: lobe maximum, correct / printed form | 13.0 at kx 19 / 10.7 at 15 | 13.0 at 19 / 10.7 at 14.5 | in-plane 13.0 mT, µ0Ms 176 mT, A 3.7 pJ/m, L 140 nm, 28 GHz/T | yes |
| A-02: DE wave number at 15.9 / 13.0 mT | 2.74 / 3.28 rad/µm | 2.75 / 3.29 | same parameters | yes |
| B-09: backward-volume band bottom | 1.99–2.02 GHz (33.3 mT), about 1.8 GHz (27.2 mT) | 1.99–2.02; 1.78–1.81 | numerical minimum over k, µ0Ms 170–180 mT | yes |
| B-02: e^(−kd) at 10 rad/µm | 0.61, 0.14 | 0.61, 0.14 | e^−0.5, e^−2 | yes |
| C-01: stripe wave numbers, Fig. 1b / 1c | 3.5 / 3.2 rad/µm | 3.47 / 3.16 | column-profile Fourier peak; 5 µm bar about 63 px | yes |
| C-09: kL | about 0.5 | 0.46 | 3.3 × 0.14 | yes |

## 3. Quotations

All 37 claim texts were matched against the paper's text: 30 exact, 2 as words only (C-07, C-10), 5 not matched by the program (A-01, A-02, B-05, C-05, C-12). All seven were checked by hand and are verbatim; the differences come from hyphenation, column and page breaks and symbols.

## 4. Consistency

No disagreement between blocks, synthesis table and `claims.json` after `claims.json` was rebuilt from the blocks. C-05 listed C-04 under Blocked by although it also fails for its own reasons; the line was removed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | p. 2 says what lacks a mode is the gap in ky at kx = 0 | partly | none. The abstract sentence as written says "frequencies"; the claim is a headline claim of which a narrower form stands, which the rubric rates Major | — |
| B-11 | the abstract and Fig. 3b caption already say defects or transducer | yes | none. p. 4 uses the antenna-only inference as the experimental demonstration of corrugation scattering | — |
| C-01 | agreement in caustic-like and height-dependent features is visible; Fig. 2e matches the contour shape | yes | none | — |
| C-04 | the dashed curve is labelled a shifted fit and follows the data; Fig. 2e passes through the origin | yes | none; the shift is still not compared with kexc | — |
| C-05 | the decomposition in Figs. 2c–e isolates the term | yes | none | — |
| C-07 | Fig. 4g shows the scattered wave is weaker than the primary, so BSW,scat > Bant implies BSW,exc > Bant | no: the block said the inequality was insufficient | verdict Unsupported → Partially Supported; severity Major → Minor | Eq. (2), p. 3, and Fig. 4g, p. 5: the dominance condition follows, so the conclusion stands; only the simulations said to show it are missing |
| C-08 | Eq. (2) predicts weak mixing where spin waves are weak | yes | none; the experimental and simulated null is stated but not shown | — |
| D-04 | the text says these are simulations | yes | none; the conclusion says "observable" with no noise level | — |
| E-02 | scattering and square-law detection are generic | yes | none; "ubiquitous" needs narrowing | — |
| E-03 | the sentence is limited to systems with defects | yes | none; "cannot be excited" and "inevitably" go beyond one device | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 and synthesis said the printed and correct forms differ only for φ ≠ 90° | only the resonance frequency agrees at φ = 90°; the elements are interchanged at every φ | group_A, synthesis, claims.json | A-05 | no |
| 2 | C-07 overlooked that the scattered wave is weaker than the primary | block rewritten; issue I-4 now covers C-08 only; C-07 listed under §2 and §4 | group_C, synthesis, claims.json | C-07 | yes |
| 3 | C-05 Blocked by line misapplied | removed | group_C, claims.json | C-05 | no |
| 4 | C-006 quotation not verbatim | replaced | citations.json, ref_25 | E-02 | no |
| 5 | Refs. [24], [25] judged from abstracts ("Could not access") | read in arXiv full text; "Does not support" | ref_24, ref_25, group_E, citations.json, synthesis | E-02 | no |
| 6 | Records for [18], [26], [30] unchecked | checked on retry | ref_18, ref_30, checklist, synthesis, citations.json | none | no |

Final sweep: after corrections, no phase file uses the old C-006 quotation; no other source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the outside sources the review relies on. Paper references the review does not rely on (for example [22], [23], [26], [27], [33]) were not read.
