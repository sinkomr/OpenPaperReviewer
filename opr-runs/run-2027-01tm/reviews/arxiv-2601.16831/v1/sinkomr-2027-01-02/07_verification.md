# Verification log

Done in a fresh context: yes
Web access: yes (partial: some hosts blocked by the session network policy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Shannon, Acta Crystallogr. A 32, 751 (1976) | metadata | could not open | none | Added to the table: the A-05 block recalls radii from it without an entry. Marked unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (12 sources).

Record lookup (verify_citations.py): 13 records match. Where it could not match a title against the reference text (formula markup), author, year and venue agree. The quotation of each of the 11 sources with a local arXiv copy was found in that copy by a text match. C-003 was re-read as the OpenAlex abstract, which states superconductivity in the amorphous and bcc phases of Ge2Sb2Te5. Statements behind Major and Contradicted findings were checked in the source text: C-002 (TN = 14.8 K; order suppressed above 8 GPa; superconductivity from about 30 GPa; 2.2 K at 50.7 GPa), C-001, C-004, C-005, C-008 and C-009.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05: Fig. 2b readings, 14 pressures | 99 %, 50 %, zero temperatures | same within 0.01 K | independent extraction of the PDF vector paths; levels relative to median resistivity at 8.2-10 K | yes |
| B-05: Fig. 4, x = 0 | 12 points; maximum 7.65 K at 19.2 GPa; zero 6.28 K | same within 0.01 K and 0.1 GPa | marker centres in a 600 dpi render; back plane: 16.85 px/GPa, 58.8 px/K | yes |
| B-05: 18.5 GPa zero; 57.8 GPa | 3.8 K; 4.8/4.25 K | 3.82; 4.78/4.24 | vector paths | yes |
| A-08: Fig. 4 TN | 11.0 K, 6.0 K | 11.0, 6.0 | marker positions with the oblique-axis offset | yes |
| B-09: 1.86 Tc | 9.15, 12.8, 11.05 T | 9.15, 12.78, 11.05 | 1.86 x 4.92, 6.87, 5.94 | yes |
| B-10 | about 0.25 | 0.244 | 3.12 / 12.78 | yes |
| B-08: WHH | 1.8, 2.1, 1.6 T | 1.73, 2.09, 1.56 | 0.69 x Tc x (0.51, 0.44, 0.38 T/K) | yes |
| C-04: Hc2(0)/Tc | 0.50; 0.53, 0.45, 0.38 | 0.504; 0.526, 0.454, 0.384 | 1.14/2.26; 2.59/4.92, 3.12/6.87, 2.28/5.94 | yes |
| D-03: TN ratio | about 2.5 | 2.47 | 14.8 / 6.0 | yes |
| A-04: c from (009) | 17.36, 17.27, 17.22 Å | 17.37, 17.29, 17.23 Å | paper's wavelength 1.5418 Å, not 1.5406 | no, corrected |
| A-02: cation sums | 4.02, 3.95, 3.98 | same | 1.91+2.11; 1.77+2.18; 1.81+2.17 | yes |
| C-06 | 3.27 to 0.177, about 18 | 18.5 | 3.27/0.177 | yes |
| B-01, methods Topic 1: pressures with zero resistance | nine | ten | 11.1, 14.2, 18.5, 23.0, 26.3, 28.9, 33.2, 40.1, 47.3, 57.8 GPa | no, corrected |

## 3. Quotations

All 41 claim texts were matched with build_claims.py: 16 exact, 20 as words only, 5 not found (A-09, A-10, B-05, B-06, D-03). The 5 not found were compared by eye with the extracted text and are verbatim; they are broken by columns, symbols or hyphenation. The texts behind the Major findings (D-01, D-02, E-06), D-04 and the Contradicted claims (B-05, B-09, D-03, E-02) were also read against the paper. The numbers in B-09 and the subscript in A-02 were checked on a rendered page. Other words-only matches were not checked symbol by symbol.

## 4. Consistency

claims.json was rebuilt from the registry and the blocks. The synthesis table was updated for D-04 and E-06. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Major) | Three compositions give a monotonic suppression; Mn moments break pairs with or without order; at x = 0.25 the resistivity under pressure is no higher than the parent's, so disorder is not the cause | partly: the resistivity comparison was missing and the synthesis listed resistivity as a difference for all doped crystals | answered with evidence; Major kept, because growth method, cation content and structure under pressure remain uncontrolled and the abstract says "demonstrating" | — |
| D-02 (Major) | The sentence says "suggest"; higher TN goes with lower Tc | yes: there is no order data at any pressure, and order in relatives vanishes before superconductivity | none | — |
| D-04 (was Major) | The sentence places AFM at ambient pressure only and claims no coexistence; both states are measured; Table I counts MnSb4Te7 as magnetic in the same sense | no | verdict raised to Supported, severity removed, confidence Medium | Sec. III, p. 4 ("AFM ground state at ambient pressure"), Figs. 1c and 3b, Table I: each part of the sentence is shown as worded |
| E-06 (Major) | "Platform for investigating" is an outlook and asserts no topological superconductivity | partly | answered with evidence; Major kept; confidence High to Medium, as experts might weigh an outlook sentence differently | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The paper prints Ge_Bi (Ge on Bi sites); the review treated it as Bi on Ge and missed that the printed defect runs opposite to the Bi excess | Notation point added; summary rewritten | group_A, 06 | A-02 | no |
| 2 | "Nine pressures" with zero resistance | Ten | group_B, 05 | B-01 | no |
| 3 | Wrong X-ray wavelength in the c recomputation | Recomputed | group_A | A-04 | no |
| 4 | D-04 judged for something the sentence does not claim | Supported, no severity; I-1 reworded; Section 2 updated | group_D, 05, 06, claims.json, citations.json | D-04 | yes: Partially Supported (Major) to Supported |
| 5 | Resistivity difference stated for all doped crystals | Qualified: comparable at x = 0.25 under pressure, higher at x = 0.49 | group_D, 06 | D-01 | no |
| 6 | E-06 defence not addressed; confidence too high | Reply added; Medium | group_E, 06 | E-06 | confidence only |
| 7 | Recalled radii had no citation entry | C-013 added as unverified | citations.json, 06 | A-05 | no |
| 8 | B-05 rested partly on chosen Tc criteria | Added a criterion-independent comparison (9.7 against 9.2 GPa); the mismatch in pressures and in the position of the maximum against the text also holds without digitized Fig. 2b values | group_B | B-05 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013, the recalled Mn2+ and Ge2+ radii in the A-05 block and its synthesis bullet; no verdict rests on them. C-003, on which E-02 rests, was read as an abstract only. Two other recollections (diamagnetism expected for the parent in A-11; no source) remain marked unverified.
