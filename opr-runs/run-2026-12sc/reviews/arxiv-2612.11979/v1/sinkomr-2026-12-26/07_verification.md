# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-013 (13 sources).

Record lookup (`verify_citations.py`): the first pass gave 8 matches, 4 time-outs and 1 year mismatch (C-008, preprint year 2016 against Science 2017). C-001, C-003 and C-008 now carry the published DOI, confirmed by DOI lookup. The C-009 record was confirmed on its arXiv abstract page and by DOI lookup; its title lacked the subtitle and was completed. Quotations for C-001 to C-008, C-010 and C-012 match the downloaded texts mechanically; C-009 was checked by hand (a page number splits it); C-011 and C-013 were checked against abstracts fetched again.

Source descriptions checked: twin boundaries lie along the tetragonal [100] and [010] directions, at 45° to the Fe–Fe (orthorhombic a, b) directions (C-001, C-003, C-006); d < √5 λ is the second-order-transition condition (C-009); a dip of resistance at fixed field (C-006) corresponds to a maximum of the field needed to reach a fixed resistance.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-04, I-2 | ξ 36–22 nm from 0.25–0.7 T; widths 50–100 nm | ξ_ab 44–72 nm; widths about 100–200 nm | √(Φ0/2πH) = 36 and 22 nm is √(ξ_ab ξ_c) for in-plane field. The slab formula needs ξ_ab = that × √(ξ_ab/ξ_c) ≈ × 2 (ratio about 4, C-006). d = √12 ξ_ab/r, r = 1.3–1.6 | no; corrected |
| E-04 | no enhancement at 450 nm | √12 × 72/450 = 0.55 < 1 | upper end of ξ_ab | yes |
| C-03 | γ = 1.54 | 1.54 | √(2×1.3² − 1) | yes |
| C-04 | 1.2 gives 1.37; γ = 2 needs 1.58 | 1.37; 1.58 | same relation | yes |
| Fig. 3c,d (C-01, C-04, I-4) | origins 0.22 and 0.66 T; max/min 1.5–1.6 and 1.27–1.34 | 0.22, 0.66 T; about 1.6 and 1.32 | radii read again from the embedded image against the axis ticks | yes |
| E-02, D-06 | half widths 13°, 15° and 26°, 24° | 13.4°, 15.1° (γ = 0.74, 0.55) and 26.4°, 24.0° (γ = 1.59, 2.03) | Eqs. (1), (3), (18) evaluated | yes |
| D-04 | β = 0.41 at γ = 1.54 | 0.41 | (γ²−1)/(γ²+1) | yes |
| B-01, I-5 | 22 %, 7 %, 1.26 | 22.6 %, 7.2 %, 1.26 | from the Fig. 2a readings | yes |
| B-06, I-3 | about a hundred or more domain periods | 77–250 | 100 µm / (0.4–1.3 µm) | yes |

## 3. Quotations

All 31 claim texts were compared with the text extraction: 27 exact. A-01 (split by the Fig. 1 caption), B-01 (a figure axis label falls inside the sentence), C-04 and D-03 (formulae) were checked by hand or against the PDF text. D-03 keeps the extraction's ordering of Eq. (4). The source quotations are covered in section 1.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis appendix was updated for the three severity changes. D-03 had a Contradicted verdict with no Basis line; one was added. The citation-verification line was `partial` although every entry in the table is confirmed; it is now `all`, after removal of the one statement that relied on unopened sources (titles of the paper's [18] and [23], in E-07).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 (Critical) | Sec. IV.4 postpones the quantitative description and cites [52] for large enhancement | yes | none | — (Sec. V still says "quantitatively described") |
| E-04 (Critical) | Close to Tc both ξ and λ are large; FeSe's in-plane ξ exceeds the value from in-plane fields | partly | length estimate corrected; verdict and severity kept: the allowed width stays below half of 450 nm | — |
| B-06 (Critical) | Sec. III.1 says the quantitative study remains to be done | yes | none | — (Sec. V presents finite size as important to explain the data) |
| B-01 (Major) | One common structure removes temperature and process differences | yes (A-03, B-01) | none | — |
| C-01 (Major) | A resistive criterion is the usual definition, and both criteria show four lobes | yes | none | — |
| D-02 (Major) | x, y are the tetragonal axes, along which the boundaries do run | yes (Alternatives) | none | — |
| D-04 (Major) | The shape argument excludes the mechanism anyway | yes | none | — |
| D-05 (Major) | Sec. V says order-parameter anisotropy "is not excluded" and relies on shape | partly | kept: the abstract still says the value is insufficient | — |
| D-07 (Major) | Shape alone is enough | yes | none | — |
| E-05 (Major) | STM shows suppression and vortex accumulation at boundaries | yes | none | — |
| E-02 (Major) | The text claims only a much better description, and the cusp is much closer to the data | yes (Strongest reading) | severity lowered to Minor | Sec. IV.4, p. 9, and Figs. 7, 8: half widths 13–15° against 24–26° for ellipses and about 10° measured. The comparison stands with a caveat; the failure of a quantitative account is counted in E-03 |
| E-06 (Major) | Sec. IV.4 offers it as a possibility | no | severity lowered to Minor | Sec. IV.4, end, p. 8: comparison "may give important information"; with that wording in Sec. V every conclusion stands |
| E-07 (Major) | The sentence is a side remark in the introduction | no | severity lowered to Minor | Abstract and Sec. V: no conclusion mentions or rests on the other materials |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Effective ξ from in-plane fields used in the thin-slab formula, which needs the in-plane ξ_ab | widths about 100–200 nm or less; "order of magnitude" and "tens of nanometres" removed | group_E, synthesis | E-04, E-03 | no |
| 2 | Thin-slab formula attributed to C-005 alone | C-012 added | group_E, synthesis, citations | E-03, E-04 | no |
| 3 | E-07 relied on titles of unopened references | statement removed | group_E | E-07 | no |
| 4 | Severities of E-02, E-06, E-07 | Major to Minor; main problem I-8 moved to minor points | group_E, synthesis, claims.json | E-02, E-06, E-07 | no |
| 5 | D-03 lacked a basis | added | group_D, claims.json | D-03 | no |
| 6 | Records: identifiers of C-001, C-003, C-008; title of C-009; note of C-006 | updated | citations.json | — | no |
| 7 | Verification line and list of preprint sources | `all`; C-002, C-009, C-012 added to the preprint list | synthesis, run.json | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-011 and C-013 were read as abstracts only.
