# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Wilkinson et al. 2016 | full_text | error | unsupported | statement in Methods, Topic 6 narrowed to findable, reusable data |
| C-006 | Munafò et al. 2017 | full_text | error | unsupported | statement narrowed to accessible data, materials and code; replicate naming marked as the reviewer's judgement |

Valid: C-001, C-002, C-003, C-004, C-007, C-008, C-009 (7 sources). C-007 (ref. [5]), C-008 (ref. [17]) and C-009 (ref. [3]) were cited by the review without an entry and were added and checked in this phase. C-005 and C-006 are now corrected.

Record lookup (verify_citations.py, run with a generic User-Agent) on C-001 to C-006: six matches. The record for C-005 carries an addendum (doi:10.1038/s41597-019-0009-6), not a retraction. C-007 and C-008 records were confirmed through Europe PMC and OpenAlex.

## 2. Numbers

Values read from 300 dpi renders of Figs. 3, 4, S2 to S7.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-04: text range of τDU | 24-160 s at a = 1.24 µm/s | 24.2 to 161 s | w/a for w = 30 to 200 µm | yes |
| I-1, D-04: Fig. 4E | 30 to 200 s, a = 1.0 µm/s | line from 30 s (30 µm) to 200 s (200 µm) | a = 200 µm / 200 s = 1.0 µm/s | yes |
| D-04: Fig. 4F at 200 µm | 66 s; text value 55 s | 68 s at a = 1.0; 55.1 s at a = 1.24 | 1/(γ̇ (a/A) (1 + ℓc/w)), γ̇ = 9.8 s⁻¹ | yes |
| I-1, F-02: Eq. (10) switching term | 3.5 to 13.3 ×10³ µm²/s; about 1.6 times Fig. S7 | 3.53, 6.17, 8.20, 10.22, 12.91, 13.32 ×10³ | r (vD + vU)² / [(1 + r)² κ], κ = (a/w)(1 + 1/r), r from A and ℓc | yes; plotted/computed 0.59 to 0.65 |
| I-1: a implied by Fig. S7 | about 2 µm/s | 1.90 to 2.09 µm/s (1.76 to 2.06 with measured r) | 1.24 × computed/plotted | yes |
| F-02: Fig. 4D against Fig. S7 (30 µm) | consistent | Deff = 2.29 ×10³ µm²/s | slope (77 − 30 mm²)/(17.7 − 7 min) / 32 | yes |
| Topic 5, F-02: W²front at 7 min, 30 µm | 55, 45, 28.5 mm² at a = 1.0, 1.24, 2.0 | 55.3, 45.0, 28.4 mm² | Eqs. (1)-(4) solved independently, 4 and 2 µm cells, DD = DU = 0, Eq. (S5) | yes |
| D-03: half-rise time at 3.58 mm | 6.56, 6.52, 6.46 min | 6.56, 6.51, 6.45 min | same solution | yes |
| E-02: identity behind Fig. 4I | J/J0 = Css × veff/Vave within 0.5% | differences −0.42% to +0.49% | Css from Fig. S6A; r, β from S6B-C | yes |
| E-02: product with model r | 15.7, 12.6, 8.1, 5.7, 4.6, 4.2 | 15.78, 12.61, 8.09, 5.70, 4.60, 4.19 | (J/J0)/veff with r from A, ℓc | yes. Fig. 4I plots 16.4 at 30 µm (model r = 0.80 in Fig. S5) |
| E-02: "within about 10%" | 10% | 15% at 30 µm | 16.4/14.3 | no, corrected |
| D-10: Cin below J/J0 (30 µm) | 15-20% | 13-16% | 3.85 to 4.0 against 4.57 | no, corrected |
| D-03: change in error, a = 1.0 to 1.5 | about 1% | 1.0 to 1.5% | (4190 or 4170)/4130 | corrected |
| D-05 | about 20 times shorter | 20 to 22 | (24 to 160 s)/(1.2 to 7.3 s) | yes |
| D-11 | Cin = C0 gives 3.4 to 3.6 | 3.45 (r = 0.77), 3.56 (r = 0.80) | 1/veff×Vave | yes |
| C-06 | 27% spread | 26.8% | 40.7/32.1 − 1 | yes |

## 3. Quotations

All 33 claim texts were matched against the paper's text: 30 exact, F-01 as words only (the formula Wf2ront ∝ t, checked by hand), C-01 and D-10 not found because of words hyphenated across lines ("downstream-propagating", "channel-specific"); both checked by hand and verbatim. Quotations in the synthesis and scrutiny blocks were matched; one paraphrase set in quotation marks in the synthesis ("Several to tens of minutes") was replaced by the paper's words. Citation quotes are within the limit; C-001 and C-004 were compared with the abstracts again.

## 4. Consistency

No claim differed between scrutiny block, synthesis table and claims.json before correction. claims.json was rebuilt with build_claims.py after the changes: 0 problems.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | Fig. S3 has a clear minimum, and large a is excluded | yes (order of 1-2 µm/s accepted; precision and figures not) | none | — |
| D-04 | Fig. 4E is a plotting slip; the text follows from its own a | yes: the paper then disagrees with itself, and Figs. 4C-D suggest a third value | none | — |
| D-05 | Only the 1/w scaling is claimed, and Fig. S2 is linear in width | yes (size 20 times off, different quantity) | none | — |
| D-06 | a, b, ℓc are shared, and the per-run inputs are declared measurements | yes: the plateau does not test a or b | none | — |
| D-07 | The model is said not to reproduce the axial variation; 3.58 mm is stated | yes: the two downstream transients are not compared, and the Abstract is unrestricted | none | — |
| D-08 | The paper says transitions cannot be resolved and proposes forms | yes: the values themselves are inconsistent across figures | none | — |
| D-09 | The forms are openly chosen, not presented as inferred | no | answered in the block; severity lowered Major to Minor | Sec. C, "Modeling exchange rates" ("we model the rates as", "we assume shear-controlled escape"); Abstract ("proposed functional forms"); Conclusions ("We propose expressions"). The limitation is stated and the Abstract and Conclusions do not ignore it; the measured dependence of the ratio stands |
| D-10 | The t = 0 use is declared, and the flush restores the inlet concentration | partly | answered in the block; none | — |
| E-02 | The paper itself states the identity, and Fig. 4I is a decomposition with a model factor | no | verdict lowered Unsupported to Partially Supported; severity Major to Minor | Sec. C, "In steady state, flux conservation gives J = veff Css" and Eq. (11). Fig. 4I holds as a consistency check; E-01 rests on the two measured factors (Figs. 3C-D, 1D) and stands |
| F-02 | Fig. S7 shows Eq. (10) and the front widths agreeing, whatever the rates | partly | answered in the block; none | — |
| F-03 | The Results and Figs. 4C-D say these are model widths | partly | answered in the block; none (the Abstract's sentence is unrestricted) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 4I treated as failing, although Eq. (11) states the identity | verdict and severity lowered; moved from issue I-2 to minor points | group_E, synthesis | E-02 | yes: Partially Supported, Minor |
| 2 | D-09 Major although the paper states that the forms are proposed | severity lowered; issue I-3 retitled; moved to minor points | group_D, synthesis | D-09 | severity only |
| 3 | E-02 "within about 10%" | about 15% | group_E | E-02 | no |
| 4 | D-10 gap "15-20%", without the error bar | 13-16%, within the plotted SD; same caveat in D-06 | group_D | D-06, D-10 | no |
| 5 | E-01 literature sentence merged refs. [1] and [8] | each source stated separately | group_E | E-01 | no |
| 6 | C-005, C-006 cited for replicate naming | narrowed; entries set to corrected | 05_methods, citations.json, synthesis | none | no |
| 7 | Refs. [3], [5], [17] cited with no citation entry | entries C-007 to C-009 added | citations.json, synthesis, group_D | D-07 | no |
| 8 | Rounded change in fit error; a paraphrase in quotation marks | corrected | group_D, synthesis | D-03, C-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement it did not support.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several were read as abstracts or preprints only (see citations.json).
