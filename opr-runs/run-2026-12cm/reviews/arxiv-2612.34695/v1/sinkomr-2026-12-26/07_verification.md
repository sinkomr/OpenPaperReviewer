# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Zhong et al., Research 2025 | full_text (published, PMC) | error | other: the deep-dive reported only "above 2000" and missed fits of up to 2400 W/m·K, and a verdict leaned on that | patched; A-06 re-judged; source now confirmed on the published version |
| C-012 | Wu et al., Nat. Commun. 2025 | abstract | could not open (abstract does not address B 1s) | none | stays unverified; C-14 rests on C-010 and Fig. 2e |
| C-021 | Kang et al., Nat. Electron. 2021 | metadata | could not open | none | stays unverified; A-10 Cannot Evaluate |
| C-022 | King et al., Mater. Today Phys. 2026 | abstract | could not open (numbers blank) | none | stays unverified; C-12 judged on C-006 and C-007 |

Valid: C-001, C-003 to C-011, C-013 to C-020 (18 sources). Records: `verify_citations.py` reports 22 of 22 matching. Re-read in this phase: C-001, C-002, C-003, C-006, C-007, C-008, C-010 (downloaded copies), and the abstracts of C-005, C-006, C-009, C-011, C-018, C-019 (OpenAlex). The other recorded quotations were compared with the statements they support, without reopening. The record lookup of the paper's 43 references was not repeated.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Methods topic 2, C-02 | powder ratios to (111): 0.40, 0.40, 0.40, 0.095, 0.063, 0.17 | 0.399, 0.399, 0.398, 0.095, 0.063, 0.168 | m·\|F\|²·LP, Cromer–Mann coefficients from recall, a = 4.78 Å, Cu Kα | yes |
| C-02, synthesis I-1 | measured (222)/(111) 0.45 | 0.45 | peak heights in Fig. 2a image, 183/410 px | yes |
| I-2, E-03 | lower bound 0.54; 6/6 at 90% "about half" | 0.541; 0.531 | 0.025^(1/6); 0.9^6 | yes |
| E-01, I-3 | 26.5 ± 2.5 mg | 26.45 ± 2.46 mg | six masses, sample SD | yes |
| E-02 | 149.1 mg; 15.5–20.2%; 17.7 ± 1.7% | 149.10; 15.49–20.19; 17.74 ± 1.65 | 18.8/10.81 mmol × 85.73 | yes |
| B-01 | 1.739 mmol B, 0.300 g As, 1.040 mmol NH4I, 20.2 mg/cm³ | same | molar masses; π·0.4²·13 cm³ | yes |
| D-03 | 5.9 and 6.0 MPa, +2% | 5.89, 6.01 | ideal gas, 1123 K | yes |
| C-16 | B KLL at 1299 eV or higher (Al Kα) | 1486.6 − 188 = 1298.6 | Auger kinetic energy below the K binding energy | yes |
| C-07 | lines within 0.15° | largest difference 0.13° | Bragg law | yes |
| C-04 | mean red 178 off particle, 100 on it | 102 and 104 | image pixels, mask from the As map, white labels excluded | no: corrected |
| D-08 | 0.21, 0.35, 0.52, 0.66 mg per day | 0.23, 0.35, 0.52, 0.66 | mass / days | no: corrected |

The As LMM assignment in C-16 rests on recalled energies and is marked so.

## 3. Quotations

All 45 claim texts were matched by `build_claims.py --paper` against a non-layout extraction. A-03, A-04, A-05 and D-07 were not matched exactly; each was checked by hand against the text and is verbatim apart from extraction breaks and superscripts. Other quoted strings in the scrutiny, synthesis, methods and extraction files were matched mechanically; the unmatched remainders were matching artefacts or short notes on table labels, none under a Major finding.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. `validate_review.py` checks it against the synthesis table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | Fig. 1f and 1g show single-crystal order; XRD of several single crystals would also give several families | partly | kept Unsupported, Major; wording on XRD narrowed | — |
| E-03 | p. 7 defines a success rate and the abstract gives the mass yield separately | yes | kept Major (headline rule); criterion reading corrected | — |
| E-04 | Narrow (111) line, sharp diffraction spots, band-edge PL, no impurity phase | yes for XRD; PL added | kept Partially Supported, Major | — |
| E-05 | Tables 1–2 show size rising from about 100 µm to about 1 mm as the three parameters were adjusted; the claim states no optimum | yes | verdict lowered to Supported, severity Major to none | Tables 1 and 2 (p. 11), text pp. 6–7: the claim is that adjusting these parameters gave >1 mm crystals, which the series and six repeats show; the one-tube screen is a caveat |
| E-06 | Six tubes within 9% in mass show a robust recipe (Table 2) | yes | none; repeatability in one set-up is the narrower form | — |
| E-07 | The breakthrough meant is reliability; p. 3 already cites 7 mm crystals | yes, I-3 | none; no success rate or quality is compared | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-06 called Contradicted by a 2100 W/m·K report, although the cited work itself shows spots up to 2400 | Supported, Medium; C-001 noted as a missing citation | group_A, synthesis, ref_19, citations.json | A-06 | Contradicted (Minor) to Supported |
| 2 | A-09 joined a supported part and an unchecked part; Partially Supported rested on an abstract's silence | split into A-09 (Supported) and A-11 (Cannot Evaluate, Minor) | registry, group_A, synthesis, citations.json | A-09, A-11 | yes |
| 3 | C-13 judged B 1s and As peaks Contradicted along with the B KLL label | split into C-13 (Supported) and C-16 (Contradicted, Minor) | registry, group_C, methods, synthesis | C-13, C-16 | yes |
| 4 | B-map levels included the white label and scale bar; "vacuum" may be support film | levels corrected; wording "off the particle" | group_C, methods, synthesis | C-04 | no |
| 5 | Success criterion read as contradicting success | it defines a failed batch; the point is the 1 µm threshold | group_E, synthesis, methods | E-03 | no |
| 6 | E-05 lowered in the defence pass | Supported; moved to minor points; I-3 retitled | group_E, synthesis | E-05 | Partially Supported (Major) to Supported |
| 7 | XRD said to show the body has several orientations | sample form unstated, so it shows only that single-crystallinity is not demonstrated | group_C, synthesis | C-02 | no |
| 8 | D-08 first growth rate 0.21 | 0.23 | group_D | D-08 | no |
| 9 | Limits listed [33] as read; [39] not linked to its entry | [33] removed; [39] is C-009 | synthesis, citations.json | C-10 | no |
| 10 | Zhong listed as read only as preprint | published version read | synthesis, ref_19, citations.json | A-05, A-06 | see 1 |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (what ref [42] says about B 1s; no verdict rests on it), C-021 (A-10, Cannot Evaluate), C-022 (the numbers in ref [40]; A-01 and C-12 rest on C-006 and C-007). Recalled and not source-checked: As LMM and elemental-As energies (C-15, C-16), X-ray form factors (Methods topic 2), diborane stability (B-03), diffractometer line width (C-08).
