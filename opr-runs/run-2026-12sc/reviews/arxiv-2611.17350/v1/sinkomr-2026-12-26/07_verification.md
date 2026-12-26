# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records were looked up with `verify_citations.py` (C-001 to C-005 match; C-006 and C-007 have no identifier; C-008 and C-009, added here, match). Recorded quotations and supporting statements were checked against the copies Phase 4 read for C-001 to C-004, including the R0 baseline definition in de Visser et al. (C-002) and the shunt-noise expression in Hattori et al. (C-001).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Kozorezov et al. 2006 | metadata | could not open | | kept, marked not opened |
| C-006 | Swordy et al. 2026 | none | could not open | | kept, marked not opened |
| C-007 | Irwin and Hilton 2005 | none | could not open | | equations used as the paper prints them |
| C-008 | Gerrits et al. 2016 | metadata | could not open | | was missing from the table; added |
| C-009 | Kaplan 1979 | metadata | could not open | | was missing from the table; added |

Valid: C-001, C-002, C-003, C-004 (4 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 | ∆E_noise 20.7 meV | 20.65 | NEP integral of digitized Fig. 2 | yes |
| C-01 | zero-photon 1.5-1.8 × | 1.55, 1.83 | 32.5/21, 38.4/21 | yes |
| C-01 | κ 0.65, 0.55 | 0.646, 0.547 | 21/32.5, 21/38.4 | yes |
| C-03, I-1 (old) | at most 11 meV left for photons | invalid | sqrt(34.3² − 32.5²) mixes Fig. 4 and Fig. 3; within Fig. 3 it is 25.2, within Fig. 4 imaginary | no |
| C-04 | X 0.87-0.88 | 0.866, 0.882 | Eq. 1 solved for 34 meV, base 19 or 21 | yes |
| C-04 (old) | κ ≈ 0.6 gives X 0.3-0.45 as an alternative fit | does not fit | Eq. 1 at X = 0.3-0.45 gives 62-72 meV, not 34 | no |
| C-04 | J term 25.5 meV; 48, 55 meV for 2, 3 photons | 25.5; 48.5, 54.8 | 2.355 sqrt(0.12 × 1220 × 800 µeV); quadrature with 32.5 | yes |
| C-05 | 45, 29, 27 and 31, 22, 26 meV | 44.9, 28.6, 26.7; 31.1, 22.1, 25.5 | quadrature with ∆E_noise and ∆E_noise/κ | yes |
| C-06 | 1.80, 1.43, 1.62 | same | 54/30, 40/28, 34/21 | yes |
| A-03 | τ 4.97, 5.06, 5.68 µs; 7, 22, 25% | same | Eq. A6, deviations relative to τ_meas | yes |
| B-01 | R 23.5, 34.6, 42.9, 43.0 | same | E/∆E | yes |
| B-06 | E_max 1.34 eV; 33, 37, 41, 51 meV | 1.335; 32.7, 37.1, 41.0, 50.6 | formulae of the paper | yes |

## 3. Quotations

All claim texts in the registry are compared with `plain.txt` by `build_claims.py`; 21 of 26 match exactly. C-08 and D-06 match as words only, and C-01, C-02 and D-02 are not matched; all five were checked by hand against plain.txt: the differences are symbols and hyphens lost at line breaks, and the wording and locations are correct. The sentence of Sec. III A used in the defence pass was read on the page image and in the text.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the changes; the synthesis table was edited to match. `validate_review.py` checks the agreement.

## 5. Defence pass

The paper nowhere discusses the zero-photon widths (searched the text for zero, baseline, random, trigger, drift; page images of Secs. III-V read).

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | ∆E_noise is to be normalized by the captured fraction κ, so the baseline is ∆E_noise/κ | partly | answered with evidence: needs κ 0.55-0.65; confidence High to Medium | — |
| C-03 | Phonon loss widens the baseline through 1/κ, and Fig. 3 shows 25 meV of photon-induced width, so it can still be primary | no | verdict lowered, Contradicted to Unsupported; severity stays Major | Sec. III A, p. 4: noise value "normalized by the fraction of captured energy"; with κ < 1 the figures do not exclude the claim, though they do not show it |
| C-04 | The text says "may achieve" and "might trap"; it is a model estimate | yes | none; faulty alternative corrected. Headline result must be narrowed to a conditional model value: Major | — |
| C-05 | Fig. 7 does place the devices in order of isolation | yes | none; the cut-out step is within the noise difference: Major | — |
| C-06 | The preceding sentence compares membrane devices with the substrate device, and the claim says "it appears" | no | severity lowered, Major to Minor | Sec. IV, p. 7, the sentence before the claim: the membrane-against-substrate conclusion it states is supported by Table I and stands |
| D-01 | The membrane step survives noise subtraction | yes | none: narrower form stands, Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "At most 11 meV" combined widths from two runs at different conditions | Each run treated separately | group_C, synthesis | C-03 | yes, Contradicted to Unsupported |
| 2 | The paper's κ normalization was not weighed against C-03 | Added as the authors' reply | group_C, synthesis | C-01, C-03 | with 1 |
| 3 | κ ≈ 0.6 was offered as giving X 0.3-0.45 | Stated that Eq. 1 then cannot fit 34 meV; added the Fig. 3 agreement in the model's favour | group_C | C-04 | no |
| 4 | "Independent additive noise cannot produce" omitted nonlinearity | Conditions stated; hypothesis added | group_C, synthesis | C-01 | no |
| 5 | Severity of C-06 too high | Major to Minor | group_C, synthesis | C-06 | no |
| 6 | Input inductance left open for τ_calc | Tested: it lowers τ⁻ | group_A, synthesis | A-03 | no |
| 7 | Two sources named in the review were not in the citations table | Added C-008, C-009 as unverified | citations.json, synthesis | C-07, D-05 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (values of κ and J, and TES down-conversion theory: C-03, C-04, C-05); C-006 (hybrid model and bare-Si result: C-04, D-05); C-007 (single-block equations: A-03, checklist); C-008 (bare-Si benchmark: D-05); C-009 (acoustic matching: C-07). No Critical severity and no Contradicted verdict rests on any of them.
