# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Bell and Bloom 1961 | metadata | could not open (publisher HTTP 403; no abstract or open copy in OpenAlex) | — | stays unverified; marked in the synthesis |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-012 (8 sources). Records only, content not read (unverified, no error): C-009, C-010, C-011. C-009 to C-012 were used in Phase 1 without table entries and were added. C-001, C-002, C-003, C-006: the relevant passages were re-read in the fetched preprints; Fig. 3F of C-002 was re-read from a rendered page (about 0.13 µs at 4.8 dBm, 0.31 µs at −6.5 dBm; agrees). The C-001 quotation could not be matched mechanically because of equation layout and was checked by eye. Records of C-001 to C-008 match (C-006 on a second try after rate limiting).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 floor | 115–145 nT | 115–142 nT | (650 to 800) × 0.17/0.96 | yes |
| A-04 calibration end | ~630 nT | ~625 nT | end of dashed curve, Fig. 1b | yes |
| A-06/F-02 retuning | up to ~6 MHz | 6 MHz | 0.2% × 3 GHz | yes; wording changed to "total variation" |
| D-03 rate | 1.2 MHz | 1.22 MHz | 1/(2π × 130 ns) | yes |
| D-02 build-up in C-002 | 0.13, 0.3 µs | 0.13, 0.31 µs | 0.56−0.43; 0.74−0.43 | yes |
| E-07 90% and 10% | 16.0, 19.8 µs | 16.0, 19.7 µs (RF 16.0, 19.7) | Fig. 4c image digitised | yes; text now 19.7 µs |
| E-08 span | about 4 dB | 4.1 dB | 2.7 − (−1.4) | yes |
| E-08 Fig. 4e ratio | ~2, 6 dB | ~1.6–2, 4–6 dB | 20 log10 of colour readings | partly; softened |
| E-05 (random) | max 0.08, rms 0.03 | 0.09, 0.026 | digitised, each normalised to own range | yes |
| E-06 (random) | 9.4 µs | 8.8–9.0 µs | digitised 10% and 90% crossings | no; changed to about 9 µs ± 0.5 |
| A-02 (random) | 3.2 and 5.1 MHz | 3.18, 5.13 MHz | 0.233 × √186.3; 0.233 × √484.3 | yes |
| A-05 (random) | 8×10^18 | 7.9×10^18 | 1.4×10^5 × 5.24×10^-10 / 9.27×10^-24 | yes |
| B-02 (random) | 1.16–160 Hz = 1/(2T) | 1.16, 161 Hz | 1/(2 × 0.4313 s), 1/(2 × 0.0031 s) | yes |

## 3. Quotations

All 30 claim texts were matched against the paper's text. Not matched mechanically (symbols, hyphenation, column or page breaks): A-01, A-04, B-02, B-04, C-04, E-01, E-07; those of Major findings (A-04) and B-02, B-04, C-04, E-01, E-07 were compared by eye and agree apart from typography; A-01 matches apart from symbols. Two quotations had line-break hyphens removed wrongly ("targetfield" in A-04, "threedimensional" in C-04) and were corrected. Locations were checked by page: A-03, A-05, A-06 (p.1), C-04 (p.3) and E-01 (p.5–6) were wrong and were corrected. Quotations from outside sources match their texts.

## 4. Consistency

No difference in verdict, severity or confidence was found between blocks, synthesis table and claims.json before the changes below. claims.json was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 (Major) | B0 is stated; the conversion may be in Supplementary Note 1 or 3; the text claims spectral calibration, not traceable accuracy | partly | answered with evidence; Major kept | — |
| A-06 (Major) | The sentence only says the resonance is tuned to the target; everything is stated at about 3 GHz and no band is claimed | no | severity lowered to Minor | p.1 (the sentence), p.2 and p.3 (3 GHz), p.6 conclusion (no band claimed): a stated frequency limit is a caveat after which the conclusions stand |
| D-02 (Major) | 130 ns is a damping estimate, and the few-MHz linewidths in Fig. 2a make that order plausible | partly | plausibility added; kept Partially Supported, Major (headline: only a weaker timing statement is established) | — |
| D-03 (Major) | Linewidth is the usual limit on a resonant sensor's response | yes, D-03 (earlier work shows drive-dependent formation) | kept; the conclusion states "set by the magnon linewidth" | — |
| E-07 (Major) | The number is a correct 90–10% time within this cycle and no conclusion uses it | no | severity lowered to Minor (verdict unchanged: it is not established as a device fall time) | p.6 conclusion and abstract contain no transition time; Fig. 4c shows field and RF output together, so the envelope comparison (E-05) stands without the number |
| E-08 (Major) | The paper defines G explicitly as a ratio of B² at P2 and P1 | yes, E-08 | kept: p.6 also calls it gain and the conclusion relies on "time-dependent gain" | — |
| F-02 (Major) | "Scalable route" is forward-looking and field of view does follow the scan range (p.6) | yes, F-02 | kept: resolution, scan time and fixed-frequency operation are not shown | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-06 rated above the rubric's test | Major → Minor | group_A, synthesis, claims.json | A-06 | no (severity) |
| 2 | E-07 rated above the rubric's test | Major → Minor; synthesis problem moved to minor points | group_E, synthesis, claims.json | E-07 | no (severity) |
| 3 | E-06 digitised rise time not reproduced | about 9 µs | group_E, synthesis | E-06 | no |
| 4 | Fig. 4e colour ratio stated too firmly | range and caveat | group_E | E-08 | no |
| 5 | Two claim quotations and five locations wrong | fixed | registry, group_A, extraction, ref_11, claims.json | A-03 to A-06, C-04, E-01 | no |
| 6 | "Retuned at each position by up to 0.2%" | "total variation below 0.2%" | synthesis, group_F | F-02 | no |
| 7 | "49 records match" rested on a lookup file with 15 rate-limited failures | looked up again; statement holds, note added | checklist | — | no |
| 8 | Notices judged irrelevant without being read | reworded | checklist | — | no |
| 9 | Sources missing from the citations table | C-009 to C-012 added | citations.json, checklist, synthesis | — | no |
| 10 | F-01 statement on an unverified source not marked | marked | synthesis | F-01 | no |
| 11 | Authors' replies for A-04, A-06, D-02, E-07 not addressed | added to blocks | group_A, group_D, group_E | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-005: F-01's remark that the cited 1961 letter cannot establish the gap statement (title and year only).
- C-009: reference [18] year difference. C-010, C-011: existence of an erratum and a publisher's note. None affects a verdict.
