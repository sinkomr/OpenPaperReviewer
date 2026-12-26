# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-015 | Author Correction to ref 23 (Nat. Electron. 2018) | metadata | could not open (publisher HTTP 503, two attempts) | none | kept as unverified; the synthesis says it was not opened |

Valid: C-001 to C-014 (14 sources). Records of all 15 entries match the Crossref lookup (`verify_citations.py`). Contradicted A-04 rests on C-001, re-opened in PubMed Central in this phase (supplementary file not read). Abstracts were re-read through OpenAlex for C-002, C-004, C-005, C-006, C-008, C-009, C-010, C-011 and C-014 (C-003 as well); for C-007, C-012 and C-013 the recorded quotation was judged against the statement attached to it. Quotations for C-004, C-005, C-008 and C-009 were extended so that they cover the statement the review attaches to them. The identifier of C-012 was that of a preprint record; it now gives the published DOI (version read is still arXiv:2401.07415v4).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, I-3: mean \|G·P\| (Fig. 2f) | 0.71 and 0.83 (±0.02) | 0.72 and 0.83 | bar heights of 20 bins re-digitized from the 300 dpi page | yes |
| C-05: fraction above 0.9 | 0.29 and 0.52 | 0.30 and 0.52 | top two bins over all bins | yes |
| D-07, I-4: predicted Pr ratio | 1.33 | 1.33 | (0.82/0.72)(0.83/0.71) | yes |
| D-07: measured ratios | 1.63; about 1.9 | 1.63; 1.93 | 32.2/19.7; 57/29.5 (Fig. 1e) | yes |
| D-03, I-3: (020)/(002) maxima (Fig. 3g) | about 70° and 108° | about 70° and 108° | read on an enlarged crop | yes |
| E-05, I-1: narrow-device plateaus (ED Fig. 4e,f) | 3 and 1 µA; 10.5 and 6 µA; high state 7 to 14 µA | same | read from the figure | yes |
| E-03, I-2: read on/off (Fig. 4g-j) | 1.1-1.3; 5-8 | 1.13 and 1.25; 4.7 and 8 | 63.7/56.5, 2.85/2.28; 9.8/2.1, 130/16 | yes |
| E-03: width of an exponential map | f 0.27 to 0.96 (0.69) | 0.26 to 0.96 (0.70) | f = ln(1+7x)/ln 8 at x = 0.1, 0.9 | corrected; conclusion unchanged |
| E-07: grains in 100 × 80 nm | of order 80 | 80 | 8000 nm²/100 nm² | yes |
| D-08: beam footprint length | 4.6 mm | 4.58 mm | 2 µm / sin 0.025° | yes |
| B-04: Pr at 100 s / 500 s | about 77% | 77% | 25.5/33.3 (ED Fig. 1c) | yes |
| B-12: Fig. 1c and ED Fig. 2e field-crystallized loops | same trace | same trace | extent-normalized blue pixels: all sampled pixels within 0.5% of the axis span, both directions | yes |

The roles of the step order in the Methods were checked: top TiN outside the pads is removed before either crystallization (capacitors); the diffraction samples are described separately and the Methods do not say they followed the same order; the transistor process describes field crystallization only.

## 3. Quotations

All 40 claim texts were matched by `build_claims.py`: 36 exact, 2 as words only (C-01, E-01, split by a page break) and 2 not found (B-02, F-01, split by a hyphen at a line end). The four were checked by hand and are verbatim. The exponent in B-12, flattened to "106" by text extraction, is written as 10⁶. Quoted phrases in the synthesis Major findings were checked against the text.

## 4. Consistency

The 40 rows of synthesis Appendix A were compared with `claims.json` by script after the corrections: no difference in tier, verdict, severity or confidence.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | Ref 17 used a thermal step too; no conclusion depends on the description of prior work | partly | severity lowered Major to Minor; verdict unchanged | Abstract and Conclusion (p. 8) claim no priority; they rest on the paper's own measurements, which stand after p. 3 is corrected |
| C-05 | The claim is comparative ("more randomly oriented", p. 5) and Fig. 2f shows the shift | yes; the rating rests on the missing grain count and the non-random annealed sample | none | — |
| D-04 | The wording is "consistent with", and the (111) maxima fit broad [001] fibres | yes | none | — |
| D-06 | Both methods rank the field-crystallized film as more textured | yes; agreement in direction is the stated narrower claim | uncapped-film argument made conditional | — |
| D-07 | The paper itself says phase fraction cannot account for the change (p. 5) | yes (C-04); the remainder is not shown to be orientation | none | — |
| E-03 | Three wide and one narrow device switch steeply at similar amplitude (ED Fig. 4) | yes, now naming the three wide devices | answered with evidence | — |
| E-05 | "Largely reproduced" hedges; some steps are small | yes: plateaus in two of three narrow devices are as marked as that in Fig. 4h | none | — |
| E-06 | All six switch at similar amplitude | yes; that part is accepted | none | — |
| E-07 | Sweeps repeat well within a device | yes; repeatability is not device-to-device spread, and no annealed population is shown | none | — |
| F-01 | "Offering a route" is an outlook | yes; area independence and the record scale are not shown | none | — |
| F-02 | Narrow devices still switch within a similar window | yes; stated as the surviving part | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-04 rated Major though every conclusion stands | Minor; finding I-5 moved to the minor points | group_A, 06, claims.json | A-04 | no (severity) |
| 2 | Ref 17's Hf-rich films called amorphous only | "amorphous or semi-crystalline", as the source says | group_A, ref_17, 06 | A-04 | no |
| 3 | Ref 20 said to report crystallization of films the anneal left amorphous, and judged "Does not support", from an abstract | statement limited to the abstract; citation verdict "Could not access" | group_A, ref_20, 06 | A-04 | no |
| 4 | 450 °C nucleation anneal attributed to refs 17 and 20 | attributed to ref 17 only | group_B | B-02 | no |
| 5 | Uncapped film stated as present in the diffraction signal | stated as conditional on the step order and row count | group_D, 05, 06 | D-06 | no |
| 6 | Rounded endpoint in the read-point estimate | 0.26 to 0.96 (0.70) | group_E | E-03 | no |
| 7 | Short quotations; preprint identifier; exponent in B-12 | as in sections 1 and 3 | citations.json, registry, group_B | — | no |

Final sweep: no source was marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-015, the author correction on ref 23; only the sentence in synthesis Section 6 that such a notice is listed. No verdict rests on it.
