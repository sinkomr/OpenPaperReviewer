# Verification log

Done in a fresh context: yes
Web access: yes

The checker worked from the phase files, the paper and the fetched sources, with its own scripts for the figure readings and refits.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Mobius, arXiv:1308.1538 | abstract (and parts of Sec. 2) | error | unsupported | The review attributed to it the form expected from quantum corrections; not found. Statement removed, replaced by C-013 for the logarithmic form. Kept for the logarithmic-derivative test. Access lowered from full_text: the review (about 47,000 words) was not read in full. |
| C-011 | Anders, Thin Solid Films 518, 4087 | metadata | could not open | none | Stays unverified; no Critical or Major finding rests on it. |

Valid: C-001, C-003 to C-010, C-012, C-013 (11 sources). Records of all 13 entries match on lookup.

Access levels: the texts of C-001, C-004, C-005, C-007 and C-012 were read in full in this phase (C-001 and C-012 had been recorded as full_text after reading the relevant sections only). C-004, C-005 and C-007 were read as arXiv preprints. C-003, C-006, C-008, C-009 and C-010 are abstracts, and their recorded quotations were matched against the record or abstract.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | R_hop/ξ_loc 0.23, W/kT 0.15 at 5 K, T0 = 0.7 K | 0.23, 0.15 | (0.7/5)^0.25 = 0.612; ×3/8; ×1/4 | yes |
| B-02 | 0.05 at 30 K, T0 = 0.01 K; threshold 253 K | 0.051; 253 K | ×3/8 of (0.01/30)^0.25; 5×(8/3)^4 | yes |
| B-02 | Fig. 7 T0 about 6e-5 to 0.7 K, R from about 15 Ω/sq | same | read from Fig. 7 | yes |
| B-02 | Fig. 5: rms in ln R 0.0016 (T^-1/4), 0.0011 (ln T), 0.0008 (T^-0.1) | 0.0017, 0.0007, 0.0005; √T 0.006 | own digitization of the blue curve, 5.1 to 47 K | same ranking |
| B-02 (added) | 6 sccm film: T0 about 4 K, ratio 0.35 | 3.9 K, 0.35 | R(5 K)/R(90 K) = 1.62; T0^0.25 = ln 1.62/(5^-0.25 − 90^-0.25) = 1.40 | new |
| C-02 | midpoints 1.82, 2.31, 2.70 K at 5, 3, 0.25 T; offsets 0.17 to 0.33 K | 1.83, 2.31, 2.70 K; 0.15 to 0.33 K | dots of Fig. 4a separated by colour, all 20 curves | corrected |
| C-02 | midpoint refit 6.3 T, n = 3.8, Tc 2.73 K | 6.5 T, 3.65, 2.74 K; WHH R² 0.987 | least squares on 20 midpoints | corrected |
| 00_extraction | midpoints 2.43 K (2 T), 2.58 K (1 T) | 2.48, 2.62 K | as above; the earlier readings were one curve off | corrected |
| C-03 | Eq. 1: R² 0.993, 8.7 T | 0.993, 8.7 T | 20 points of Fig. 4b, Tc free | yes; with Tc fixed at 3.06 K 0.972, 9.4 T (added) |
| C-03 | dotted curve follows (1−t²)/(1+t²), not Eq. 1 | at 1.0, 1.5, 2.0 K: Eq. 1 gives 11.7, 10.1, 7.8 T; the other form 10.6, 8.2, 5.6 T; curve 10.8, 8.4, 5.4 T | H(0) = 13 T, Tc = 3.17 K | yes |
| C-04 | WHH R² 0.986, 10.7 T | 0.986, 10.65 T | dirty-limit WHH solved numerically | yes; with Tc fixed 0.950 |
| C-06 | 6.3 T, n = 3.55; (1−t)^0.68 gives 10.5 T | 6.28 T, 3.56; 10.46 T | least squares | yes; zero-slope forms 7.1 and 7.7 T (added) |
| C-07 | 7.2, 5.5, 5.0, 5.6 nm | 7.17, 5.50, 5.03, 5.60 nm | (Φ0/2πH)^0.5 | yes |
| A-06, A-08 | 1.94 decades; factors 1.6 and 25 | 1.94; 1.62, 24.5 | log10(1300/15); 34/21; 1300/53 | yes |
| D-01 | Fig. 8: 11 squares at 3.29 W/cm2 against 5 in Fig. 7; 4.39 group absent from Fig. 7 | same | counted on the figure images | yes |
| B-06 | fit and data join near T^-1/4 0.50 and 0.57 | same within reading | Fig. 6 | yes; 15 K and 8 K are 0.51 and 0.59 |

## 3. Quotations

All 41 claim texts were matched against the paper's text mechanically: 38 exact. B-01 (split by figure captions across pages), D-04 ("field-induced" broken over a line) and E-06 ("IBAS-grown" broken over a line) were checked by hand and are verbatim. The short quotations from the paper in the Critical and Major blocks were found in the text.

## 4. Consistency

claims.json was built from the registry and blocks after the corrections. The synthesis tables were changed for A-02, C-02 and E-05. No other difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The metallic end is shown at higher temperature (Sec. III, p. 4; Fig. 6) | partly | wording corrected: the weak end is the insulating one; Major kept, as "insulating" must be narrowed | — |
| A-02 | Fig. 3 caption gives R□ 747, 215, 52.8 Ω/sq for films of decreasing flow | no | verdict raised to Supported, Major removed | Fig. 3 caption, p. 3: a routine trend stated with values, matching Fig. 1 and ref. 29; flow values are still missing |
| A-04 | Body says only "little change" | yes | none | — |
| B-02 | The statement concerns the insulating regime, where T0 may be larger | partly | answered with the 6 sccm estimate (ratio about 0.35) | — |
| B-03 | The trend line is monotonic and scatter is ordinary | yes | none: T0 is not a hopping temperature | — |
| B-04 | Weak localization is also disorder-driven localization | no | answered in the block: the stated confirmation is the T0 scaling | — |
| B-06 | The numbers are right with the direction worded backwards | no | answered: the join points match, but the lines still miss most of the 15 to 50 K window; Major kept | — |
| C-02 | Refitting true midpoints leaves the conclusions | partly | severity lowered Major to Minor (verdict unchanged) | Fig. 4a, p. 3: its midpoints give 6.5 T, n 3.65 and a WHH misfit, so the conclusions of Sec. III and IV stand after correcting the description or points |
| C-03 | Tc was fixed at the measured value in Eq. 1 | no | answered: Eq. 1 still beats WHH treated the same way, and the plotted curve is not Eq. 1 | — |
| C-05 | The WHH departure is real | yes | none | — |
| C-06, C-07 | The paper states model dependence (p. 4); thermodynamics requires zero slope at T = 0 | partly | answered: zero-slope forms give 7.1 and 7.7 T and orbital WHH 10.9 T; abstract and conclusions drop the caveat, so Major stands | — |
| D-01 | Fig. 8 shows no trend over two decades of T0 | yes | none | — |
| D-02 | Films of very different T0 have similar Tc | yes | none | — |
| D-03 | Offered only as "can be explained by" | yes | none: Sec. III and IV go on to assert that the two are set by different regions | — |
| E-05 | A table entry; text and captions give the real temperatures | no | severity lowered Major to Minor | Sec. III, p. 5 and Fig. 3 and Fig. 7 captions: room temperature, 250 and 500 °C; conclusions stand once Table I is corrected |
| E-06 | Tunable resistance and superconductivity are shown | yes | none | — |

Severity changes: A-02 Major to none; C-02 Major to Minor; E-05 Major to Minor. Critical findings unchanged.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 3 caption overlooked | A-02 rewritten | group_A, registry, synthesis | A-02 | Partially Supported to Supported |
| 2 | Quantum-correction form attributed to C-002 | removed; C-013 added for the logarithmic form | group_B, synthesis, citations | B-02 | no |
| 3 | Access for C-002 overstated | abstract | citations, synthesis | B-02 | no |
| 4 | Two midpoint readings and the midpoint refit inaccurate | values replaced | 00_extraction, group_C, methods, synthesis | C-02, C-06 | no |
| 5 | C-03 did not consider a fixed Tc; C-06 range did not consider zero-slope forms | both added | group_C, synthesis | C-03, C-05, C-06 | no |
| 6 | Severity of C-02 and E-05 too high | Minor | group_C, group_E, synthesis | C-02, E-05 | no |
| 7 | A-01 internal evidence stressed the metallic end | reworded | group_A, synthesis | A-01 | no |
| 8 | Replies to B-02, B-04, B-06 unanswered | answers added | group_B, synthesis | B-02, B-04, B-06 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the statement attributed in error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (ref. 23, structure zone diagram), used in A-09 (Minor) and the reference notes. Refs. 21 and 24 to 27 were not opened; the review states nothing about their content that a Critical or Major finding rests on. That weak localization and interaction corrections are the ordinary candidates in B-02 is field background, not checked against a source. The published versions of refs. 4, 18 and 29 and the supplement of ref. 29 were not read.
