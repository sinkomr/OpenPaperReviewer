# Verification log

Done in a fresh context: yes (separate agent with the phase files and the review's output, not its reasoning; same model)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Kac 1947 | metadata | could not open | — | Kept as unverified; removed the statement that it is not the recurrence article |

Valid: C-001 to C-008 (8 sources). All 9 records match (record script). C-001, C-004, C-005, C-006 rechecked in the texts fetched in this run; abstracts of C-002 and C-003 re-fetched from OpenAlex; C-007 and C-008 on their recorded quotations.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-09 | λF 52.8 nm, λF/2π 8.4 nm | 52.8, 8.4 | 2(π/4.5e15)^0.5 | yes |
| B-09 | λF/D 1.06 | 1.06 | 52.8/50 | yes |
| C-07 | 2.25, 4.39, 8.56; 2.32, 4.69 | same | (228.3, 319.0, 445.3)/152.2 squared; (278.8, 396.9)/183.2 squared | yes |
| C-04 | 102, 149, 193, 282 nm | same | (h/eΔB)^0.5 | yes |
| B-06 | a = 200 nm line | yes | Eq. (1) at 2.3e12: 1.77 T (a = 200), 2.36 T (a = 150); Fig. 3a line ends at 1.80 T | yes |
| A-02 | 0.78, 1.6 µm | same | µħ(πn)^0.5/e | yes |
| C-09 | n/na ≈ 400, filling ≈ 40 | 405, 41 | 1.8e16 × a^2; nh/eB | yes |
| C-05 trace spacing | 0.10–0.127 T, r 0.87–0.97, offset 0.008–0.018 T | 0.103–0.127 T, r 0.86–0.97, 0.010–0.016 T | rerun of the Fig. 3c script with the field axis set from its ticks (the script assumed curve ends at ±2.42 T; they are at ±2.50 T) | corrected |
| C-05 cross-density | r −0.54 to +0.67 (5/11 negative), coherence 0.37 vs 0.97 | −0.57 to +0.67 (5/11), 0.38 vs 0.97 | same rerun | corrected |
| C-05 robustness | not tested | pooled 0.33–0.41, within 0.87–0.99, 3–6 of 11 negative | 12 other combinations of filter widths and window | finding holds |
| C-07, Fig. 2 | 3a equals noise floor (0.3 Ohm) | not valid | compared bands of unequal width (7 and 20 T^-1); redone with windowed spectra | corrected |
| Fig. 2 axis | a/Rc −2.44 to 2.45 | −2.47 to 2.47 | tick positions | yes (1 %) |

## 3. Quotations

All 33 claim texts matched against the paper's text by script: 28 exact, 2 on words only (A-01, E-04), 3 not found (C-01, C-09, D-03). C-01, C-09 and D-03 were checked by hand and are verbatim across line or page breaks.

## 4. Consistency

No mismatch between blocks, synthesis and `claims.json` after rebuilding.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 | Period set by the cell and independent of n is Brown-Zak | yes: orbit quantization gives a similar period, positions differ | answered with evidence | — |
| C-05 | Differences between traces are sweep offsets | partly | answered: traces are symmetric about offsets also seen in the smooth curve, yet differ between densities | — |
| C-07 | Flat bands in two regions, seen in Fig. 5b,c, are not noise | no | text narrowed; Fig. 2 argument corrected; verdict and severity kept, since no noise floor, window or repeat is shown | — |
| C-08 | Offered as an interpretation of Fig. 5 | yes (blocked by C-07) | none | — |
| B-09 | 8 nm against 50 nm is not "much less" than | partly: C-001's onset and its λF = 75 nm data added | answered with evidence | — |
| B-10 | Peaks at λF ≈ D extend what was known | yes, with C-001 data | answered with evidence | — |
| E-02 | Any lithographic periodicity modulates the spectrum | yes: no miniband feature is observed | none | — |
| B-02 | A peak need not be visible for a family to exist (§2.2) | yes: the claim says "resolve" | none | — |
| B-03 | Lorentzians are stated to be empirical | yes: abstract relies on them | none | — |
| A-01, B-11, E-03 | Peaks require clean patterned regions | yes | none | — |
| C-09, C-10, D-03, E-01 | Mechanism is offered as interpretation | yes | none | — |
| E-04 | Abstracts not mentioning Brown-Zak do not exclude it; B-periodic oscillations are the same effect | no | verdict lowered to Unsupported, severity to Minor | §1 p.3 and §2.3 p.9: the attribution is background; the identification in the present data is judged separately (C-05), and every conclusion stands after the attribution is corrected |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 3c field axis scaled 3 % short | Numbers updated; robustness and smooth-trace offset added | group_C, 05, 06 | C-03, C-05 | no |
| 2 | Orbit oscillations said to "vanish at low temperatures" | They damp on warming | 06, group_C | C-05 | no |
| 3 | Cited Brown-Zak form (1/B periodic, mostly φ0/q) not compared with B-periodic ripples | Added from C-004, C-005 | group_C, 06 | C-05 | no |
| 4 | "No field-symmetric signal" and "noise floor" at the higher bands overstated | Weak 2a-window weight reported; lithographic agreement added | group_C, 06 | C-07 | no |
| 5 | Mirror test offset presented without its freedom | Value at the smooth-trace offset given | group_C | C-02 | no |
| 6 | E-04 Contradicted on abstracts only | Unsupported, Minor; ref. 24 verdict now Could not access | group_E, 04, 06 | E-04 | yes |
| 7 | Kac article said not to be the recurrence work, without reading it | Statement removed | group_B, 01, 04, 06 | B-04 | no |
| 8 | Source's λF = 75 nm data omitted | Added | group_B, 06 | B-09, B-10 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Kac 1947), B-04 (Minor, confidence Low). The Liouville attribution is from standard physics.
