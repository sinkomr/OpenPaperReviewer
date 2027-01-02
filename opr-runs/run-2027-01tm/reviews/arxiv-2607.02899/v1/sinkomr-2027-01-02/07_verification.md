# Verification log

Done in a fresh context: yes (a separate agent with the skill's phase files, the review folder, the paper and copies of the sources, without the reasoning that produced them)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

No source was found in error. No new full text was needed.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Kang et al. 2023 (ref. 55) | abstract | could not open | — | keep unverified; A-04 stays Cannot Evaluate |
| C-011 | Issi 1979 (ref. 64) | abstract | could not open | — | keep unverified; context only in E-03 and E-05 |
| C-015 | Baringthon et al. 2022 (ref. 46) | abstract | could not open | — | keep unverified; context only in F-07 |
| C-016 | Pulizzi et al. 2019 (ref. 39) | metadata | could not open | — | keep unverified; G-02 confidence lowered to Medium |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-010, C-012, C-013, C-014, C-017 (13 sources).

- Records: `verify_citations.py` reports a match for all 17 entries (titles with markup in C-001, C-007 and C-015 compared by eye).
- Quotations found mechanically in the saved copies: C-001 to C-005, C-008, C-010, C-012, C-014. Abstracts of C-006, C-009 and C-013 re-read through OpenAlex.
- C-006 was marked unverified although its abstract states what it is cited for; now confirmed.
- C-017 (corrigendum to ref. 3) was cited in the synthesis and reference triage without a table entry; added, abstract read from the Crossref record.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-05 | 0.82 for S1' | 0.82 | kB² × 80 K × 1.73 me / (2ħ³) × (497 µeV) = 0.816 MW m⁻² K⁻¹; Eq. (3) checked on the page image | yes |
| F-05 | S2 1.48, net −0.66 | 1.48, −0.66 | 0.816 × 3.14/1.73 = 1.481; 0.816 − 1.481 | yes |
| E-03 | total about 23; EF−EC 8.5, EV−EF 2.8 meV | 23.9; 8.5, 2.8 | 0.26+1.3+14+8.3; each G divided by its slope kB²Tm*/(2ħ³) | yes |
| E-04 | 50% predicted rise, 80 to 120 K, against about 1% | data start at 90 K; 33% from 90 to 120 K; measured −1% and +4% | 120/90; Fig. 4B | no, corrected |
| E-04 | occupation 9.5% and 18%; x = 13% onset near 80 K | 9.5%, 18.2%; 81 K | 1/(exp(Eg/2kBT)+1) | yes |
| F-07 | m* about 1.2 me; 18.5% at zero bias; 62% and 64% | 1.22; 18.6%; 62%, 64% | 2W√(2m*ΔΦ)/ħ with ΔΦ 3.05 and 3.55 meV | yes |
| E-01 | ratio 0.91 at 91 K, 1.06 at 270 K | 0.911, 1.056 | 6.88/7.55; 9.42/8.92 | yes |
| D-04 | 10.28 to 11.28 | 9.7% rise; both curves monotonic | Fig. 4C re-rendered at 600 dpi | yes |
| D-02 | averages below 120 K about 1% lower | 0.8–0.9% by point average; smaller when weighted by temperature interval | Fig. 4B | yes, wording qualified |
| F-01 | 1.3% and 4.7% | 1.3%, 4.7% | 0.11/8.5; 0.36/7.7 | yes |
| F-09 | mobility ten times below Fig. 2A | 6.0e5 against 6.25e4 | 1/(n e ρ) with n = 2e16 cm⁻³, ρ = 5.2 µΩ m; Fig. 7A re-read | yes |
| C-04 | at most 0.13 mW | 0.13 mW | 1.8 mV × 72 mA | yes |
| Methods, Topic 1 | about 40 K (illustration) | 38 K | A0/(2√π w0 K) with the assumed values | yes |

Figure readings behind Major findings (Figs. 4B-C, 6, 7B, S7) were looked at again and agree.

## 3. Quotations

All 38 claim texts were matched against the paper's text: 33 exactly and 3 when numbers and symbols are ignored (D-04, E-02, F-05). F-01 and F-07 were not matched because equation glyphs break the extracted lines; both were compared by hand and are verbatim. F-01 spans pp. 12-13 and its location was corrected. Other quotations from the paper in the blocks of Critical and Major findings agree with the text.

## 4. Consistency

`build_claims.py` found no disagreement between registry, blocks and rubric. `claims.json` was built from them, and the synthesis table was updated to the same verdicts, severities and confidences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-06 | Topology differs at x = 3%: S1 changes its connection at M | partly | answered with evidence (the model uses pocket masses and fillings, not the connection) | — |
| E-04 | The account is qualitative; bulk states add scattering | yes | none; numbers corrected | — |
| F-06 | S1' serves one polarity and S2 the other, so the response is even | partly | answered in the block | — |
| G-01 | ARPES, two TI samples and null controls together are direct evidence | yes, Topics I-1 to I-4 | none | — |
| B-02 | Masses enter only order-of-magnitude comparisons | no | severity lowered to Minor | pp. 11 and 13: channel ranking "over an order of magnitude" and "comparable in magnitude"; a larger mass uncertainty changes neither. Verdict unchanged |
| C-02 | Fit inputs vary smoothly and controls show no dip | no | answered in the block; kept | — |
| D-01 | Variation below 1% and two samples show it | yes | none (headline, narrowed form stands) | — |
| D-04 | The claim is only that the controls rise monotonically without an anomaly, and they do | no | verdict raised to Supported, severity removed | Fig. 4C (p. 29): both curves rise at every step with no extremum; the upturn is monotonic and is dealt with under E-05 |
| D-05 | The wording is only "points to" | yes | none | — |
| E-01 | The oxide can also change phonon transmission | partly | verdict Contradicted to Unsupported; severity kept | p. 3 (interlayers and bonding raise G) and p. 12 (a phonon part "cannot be rigorously excluded"): the data therefore do not disprove the premise, though they do not show it |
| E-02 | It is an approximate model | yes | none | — |
| E-03 | Order-of-magnitude estimates | yes | none | — |
| E-05 | A bulk T-band would also act in x = 3% | no | answered in the block; kept Unsupported, Major | — |
| E-06 | The paper limits the statement to the coverages probed | no | answered in the block; kept (estimates ignore the limit) | — |
| F-01 | Two samples, several temperatures, null sweeps elsewhere | yes | none | — |
| F-02 | Matching values at both polarities suggest no drift | yes (no cycling or sweep order) | none | — |
| F-04 | Separate voltage leads span the junction; dV/dI does not follow bulk resistivity | no | verdict Unsupported to Partially Supported; severity Major to Minor | p. 21 and Fig. S6 (geometry), Fig. 7B with Fig. S7: the bulk is not the main contribution, and qV is used as an approximate upper scale; F-05 and F-06 fail on other grounds |
| F-05 | Only one pocket should count for one polarity | yes (0.82 alone already disagrees) | none | — |
| F-07 | P only indicates that L states cannot be neglected | yes | none | — |
| F-08 | Flat sweeps in x = 3% are a clear control | yes | none | — |
| G-04 | "Promising route", with limits discussed on pp. 15-16 | yes | none (headline, narrowed form stands) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 judged the claim on a high-temperature upturn that it does not deny | Supported | group_D, synthesis | D-04 | Partially Supported / Major → Supported |
| 2 | E-01 called the premise contradicted while allowing an untested reconciliation | Unsupported | group_E, synthesis | E-01 | Contradicted → Unsupported (Major kept) |
| 3 | F-04 said the voltage was not a junction voltage and mostly dropped elsewhere; not shown | narrower finding | group_F, synthesis | F-04 | Unsupported / Major → Partially Supported / Minor |
| 4 | B-02 severity above the rubric's test | Minor | group_B, synthesis | B-02 | severity only, Major → Minor |
| 5 | G-02 High confidence with one cited source unopened | Medium | group_G, synthesis | G-02 | confidence only |
| 6 | E-04 compared a rise from 80 K with data starting at 90 K and understated x = 13% | 33% against −1% and +4% | group_E, synthesis | E-04 | no |
| 7 | Replies not answered in D-06, F-06, C-02, E-05, E-06; D-02 weighting not stated | added | group_C to group_F | as named | no |
| 8 | C-006 status; corrigendum without an entry | confirmed; C-017 added | citations.json, 01, synthesis | — | no |
| 9 | F-01 location | pp. 12-13 | registry, group_F | F-01 | no |

Final sweep: no source is marked as an error, so none is in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (what ref. 55 reports on the samples and composition uniformity; A-04 is Cannot Evaluate for that reason); C-011 (the remark that refs. 64 and 67 concern band structure, E-03 and E-05); C-015 (the origin of the barrier width W, F-07); C-016 (ref. 39 as an editorial on graphene, G-02). No Critical severity or Contradicted verdict rests on any of them.
