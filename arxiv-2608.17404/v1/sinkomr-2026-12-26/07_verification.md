# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found to be in error and none failed to open.

Valid: C-001 to C-008 (8 sources). verify_citations.py matched C-001, C-002 and C-004 to C-008; the Zenodo DOI (C-003) is not in the registry it queries, so the record was opened through the Zenodo API (10.5281/zenodo.21988907, concept 21988906, description as quoted). The quotations of C-001, C-002 and C-005 to C-008 were matched mechanically against the source texts, and those of C-003 and C-004 against the Zenodo record and the Europe PMC abstract. The statements attributed to C-001, C-002 and C-005 were checked against their text: diode effect in a trivial interferometer; gap 0.9 meV, transparency 0.76, v_F = 5.5×10⁵ m/s; time-reversal pinning, current-bias caveat, skewness threshold, efficiency 0.3. Access levels recorded as "abstract" for C-006 to C-008 are no higher than what was used.

Added: C-009, the paper's reference [9]. The synthesis reports its expression of concern, which rests on the Crossref record only, so it is entered as metadata, unverified. The record-only triage of the paper's other references in Phase 1 supports no finding and is not entered.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 tunnel resistances | A 18-37 kΩ; B 65 and 150-250; C 16-17 and 35 | A 18-37; B 65-70 and 154-251; C 16-17 and 35-38 | 25.813 kΩ / median G (e²/h) at bias above 90 % of range, deposited maps | yes; "35" for C TJ2 widened to 35-38 |
| A-06 | 0.4, 1.2, 3.6 µm | 0.40, 1.21, 3.62 µm | ħv_F = 362 meV·nm, divided by 0.9, 0.3, 0.1 meV | yes |
| D-04 both-negative against product | within 0.03; correlation -0.14 to +0.05 (±20 µV) | largest difference 0.028; -0.135 to +0.050; -0.18 to +0.27 over ±10 to ±50 µV | review's script rerun on the CSV maps | yes |
| D-04 against Fig. 4l, S3l | "within a few points" | up to 5.4 points | B 1 T: 63 against 57.6 | wording changed to "about 6" |
| D-03 | 13 %, 3 %; majority from 1 T up except 3 and 4 T | 12.6, 2.8; 3 T is 51.0, 4 T 47.0; device C never above 50.0 | Fig4l.csv, FigS3l.csv | corrected |
| D-02 | 57 and 59 % | 57.6 and 60.6 % | Fig4l.csv | corrected |
| B-01, A-04 | periods 2.31, 1.00, 2.4 T; area ratio 1.71 | Ic minima give the same; 2520/1470 = 1.71 | Fig1e, Fig3a, FigS2a; h/2e over area | yes |
| B-02 | 0.216, 0.27 | 0.216, 0.269 | maximum of eta column | yes |
| B-04 | median ΔIc at or below 6.5 nA against 40 nA | 0 against 40 nA | FigS4a.csv | yes |
| B-08 | I_cR_N 16-22 mV | about 15-22 mV | 3.2-4.5 µA × 4.7-4.9 kΩ | yes (≈ 20 mV) |

The correlation figure was viewed and matches the script output. Fig. 4 was rendered to check the curvature axis (×10⁻³ e²/(hV²), D-09) and the shaded topological windows of panel l.

## 3. Quotations

All 33 claim texts were matched against the paper's text. D-06 was not verbatim: "(MBSs)" had been dropped; corrected in the registry, its block and the extracted abstract. A-02 and D-05 are not matched only because of line-break hyphenation and were confirmed per page. Locations corrected: A-05 p.6 to p.5; A-07 p.8 to p.7; B-02 and B-03 p.3 to p.2; E-02 p.3-4 to p.4; the matching rows of ref_21 and ref_28.

## 4. Consistency

Before the changes below, scrutiny blocks, synthesis table and claims checks showed no differing verdict. E-01 is listed among the headline claims in Phase 0 but marked not headline in the registry; a note there now says why (the abstract carries only the hedged form, B-05). claims.json was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Major) | Three devices, half-flux reversal and spectral jumps measured without a current through the junction all match the model; the wording is "strongly suggest" | yes: a trivial skewed two-junction SQUID gives the same periodicity and reversal, and nothing measured separates the two | none; Major stays, since "realised" must be weakened to "consistent with" | — |
| A-05 (Major) | "Typically"; no conclusion uses the tunnel limit, and a multichannel contact can have G near e²/h with modest transparency per channel | partly | severity lowered to Minor | Discussion p.5 and Figs. 3b,c, 4: conclusions rest on where jumps and zero-bias features occur, read from conductance maps shown with their scales; a less tunnel-like contact adds trivial origins, which the paper's caution already allows |
| A-06 (Major) | With the induced gap (0.9 meV) and v_F, which the paper names, ξ ≈ 0.4 µm; if ξ were longer, isolation would be still less assured | partly | verdict Unsupported to Partially Supported (the narrower conditional holds); severity lowered to Minor | p.5: "does not guarantee the isolation of topological boundary modes" stands for any ξ; the inputs are named on p.5 |
| D-04 (Major) | The statistic is used only to show no positive correlation, which the chance comparison confirms | yes, the review says so | severity lowered to Minor | p.5-6: "showing no clear relation"; the baseline is a missing quantity and every conclusion stands |
| D-06 (Major) | The body limits the statement to "the higher lobes" and SM S1.E reports the increase at the first transition; zero-bias features are present at 0 T and 2 T | no | verdict Partially Supported to Supported; severity removed; confidence Medium | p.5 (higher lobes) and SM S1.E (p.5 of the supplement); the conclusion that a combined approach is needed does not depend on the first step |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Severities of A-05 and D-04 above what the rubric's test gives | Minor | group_A, group_D, synthesis | A-05, D-04 | no |
| 2 | A-06 verdict and severity | Partially Supported, Minor | group_A, synthesis | A-06 | yes |
| 3 | D-06 counted a stated scope as a failure | Supported | group_D, synthesis | D-06 | yes |
| 4 | D-03 majority statement imprecise; "on either end" reading not addressed | Numbers corrected, reading discussed, confidence Medium | group_D, synthesis | D-03 | no |
| 5 | Chance agreement stated for all higher lobes and for the 1.0 to 1.2 T step, though maps exist for six fields only | Limited to those fields | group_D, synthesis | D-05, D-08 | no |
| 6 | Small numbers (D-02, D-04 reproduction, C TJ2 resistance) | As in section 2 | group_A, group_D, synthesis | A-05, D-02, D-04 | no |
| 7 | Claim text of D-06 not verbatim; five page locations | As in section 3 | registry, extraction, blocks, ref_21, ref_28 | D-06, A-05, A-07, B-02, B-03, E-02 | no |
| 8 | Reference [9] mentioned without a citations entry | C-009 added as unverified | citations.json, synthesis | none | no |

Synthesis: the former issues I-2 to I-4 moved to the minor points; the figure moved with D-04.

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (the paper's [9]), for the sentence in synthesis section 6 that it carries an expression of concern. No verdict rests on it.
