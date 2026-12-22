# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Lee et al. 2024 (arXiv:2403.00530), paper's ref 40 | abstract | error | other | cited in phase 1 and the synthesis without a table entry; the "title differs" finding was misleading (cited title is that of v1). Entry added, finding dropped from the synthesis, triage row corrected |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). Notes:

- Record lookup: C-001, C-004, C-005, C-006 match. C-002 and C-003 mismatch on year only (journal year in the reference, preprint year in the record); journal records for both confirmed on Crossref, as were those for C-001, C-005 and C-004 (now also published as Phys. Rev. Lett. 137, 016402; reference updated).
- Quotations of C-001, C-003, C-004, C-006 match the downloaded text; C-002's quotation is verbatim across a page break; C-005's matches the arXiv abstract. C-003 contains no occurrence of "exciton".
- References 24, 25 and 26 of the paper are mentioned as not read; no verdict rests on them.

## 2. Numbers

Plot values were re-extracted from the PDF's vector paths (pdftocairo SVG) in this phase.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-06, I-3: Fig. 4d | 171, 177, 182, 188, 182, 175, 167 meV | same | error-bar centres, ±5 meV bar = 9.65 pt, anchored at 171 | yes |
| D-06, I-3: Fig. 4c markers | 176, 187, 191, 199, 193, 196, 185 meV | same | x separations 26.9–30.5 pt × 200 meV / 30.67 pt | yes |
| D-06, I-3: Fig. 4c fit maxima | 181, 192, 199, 207, 195, 199, 184 meV | same | maxima of the black paths | yes |
| D-06: largest difference | 21 meV at 10 V | 21 | 196 − 175 | yes |
| D-13: κ–γ from ticks | 0.050 Å⁻¹ | 0.0498 | 14.06 pt / 28.25 pt × 0.1 | yes |
| D-13: required κ–γ | 0.092 Å⁻¹ | 0.0921 | 2 × 1.703 × sin 1.55°; inset checked at 600 dpi: red line runs through a hexagon centre and two opposite corners | yes |
| D-12, I-1: patch energy; occupation | +0.06 eV; 0.09 | ≈0.058 eV; 0.089 | read from Fig. 4b; 1/(e^(60/25.85)+1) | yes |
| I-1: h/e energies | 26–47 meV below E_F | −26, −29, −47 | Fig. 5c markers; 5b ticks give −31, −37, −52 | yes |
| D-07, D-08: h/h | −65 to −145 meV | −65 to −145 | Fig. 5c axis | yes |
| Section 4: Fig. 5b vs 5c | 5–13 meV | 5–13 | tick x positions, 311 pt/eV | yes |
| C-07, I-3: required δ | 108–125 meV | 108, 125 | sqrt(210² − 180²), sqrt(219² − 180²) | yes |
| C-07, I-3: "much or all" of the rise | much or all | 7 to all of 30–39 meV | sqrt(180² + δ²) − 180 for δ = 50–125 | no: reworded |
| C-04: midpoint shifts | 70–80 meV | 67 and 83 meV | fit maxima midpoints −0.439→−0.506, −0.653→−0.736 | no: now 65–85 |
| C-10, section 4: gap ratio | 1.3 to 2 | 1.29 to 1.99 | 180/140, 219/110 | yes |

## 3. Quotations

All 41 claim texts compared by script with a non-layout extraction: 33 exact, 6 matched as words only (B-03, C-03, D-04, D-09, D-13, D-15; symbols), 2 not found (D-12, E-04). D-12 and E-04 are split by a figure or page break; checked by hand against the text on both sides and verbatim. The abstract wording quoted for D-11 and the p.10 wording it is set against are verbatim.

## 4. Consistency

No differences: verdict, severity, confidence and tier of all 41 claims agree between blocks, synthesis appendix A and `claims.json` (rebuilt with build_claims.py). Group summary counts agree.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-10 | Bottom bilayer is electron doped, its calculated CBM aligns with the top band-edge region, and the top CBM is above E_F, so states below must be hybrids of top VB and bottom CB | no | answered in the block and I-1: makes overlap plausible, does not identify the shoulder; Critical kept | — |
| D-12 | "Indicates" is hedged; the CB state is seen at 12 V and thermally populated | yes (one patch, one layer, no hybridisation shown) | none | — |
| D-03 | 300 K population makes the state visible | yes | none | — |
| D-09 | Fits with a Fermi function resolve a second peak at 8–12 V | yes | none | — |
| D-05 | Markers also peak at 6 V and fall by 12 V, so non-monotonicity survives | yes (strongest reading) | none: shape and size still need narrowing | — |
| D-06 | Markers are only guides; panel d holds the fitted values | yes (alternatives); the caption calls them fitted positions | none | — |
| D-07, C-05 | Flat segments are visible by eye and in processed images | yes | none | — |
| C-07 | Peaks and gaps visibly change with gate | yes | detuning estimate reworded; Major kept | — |
| C-11 | Calculation shows gaps only well below E_F; p.6 compares the 0.4 eV splitting with bilayer ARPES | no | answered in the block; measured conduction extrema still not compared, so Major kept | — |
| D-02 | Valence-edge changes are clear and the CB state appears at 12 V | yes | none | — |
| E-01 | The h/h band is shifted by the field | yes | none | — |
| E-02 | "Potentially" and the p.12 speculation caveat hedge the excitation statement | partly | none: "establish combinations" still rests on D-10; headline and partly supported, so Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Detuning said to explain "much or all" of the 6.0° increase; at 50 meV it gives about 7 meV | range stated | group_C.md, 06_synthesis.md | C-07 | no |
| 2 | Midpoint shift "70–80 meV" | 65–85 meV | group_C.md | C-04 | no |
| 3 | The authors' argument for the h/e band was not addressed | added and answered | group_D.md, 06_synthesis.md | D-10 | no |
| 4 | Evidence in the paper for the 6.0° extrema claim was omitted | added and answered | group_C.md | C-11 | no |
| 5 | Ref 40 title listed as a fault; no citation entry | entry C-007; bullet removed; triage row corrected | citations.json, 01_checklist_and_references.md, 06_synthesis.md | none | no |
| 6 | C-004 journal publication not recorded | reference updated | citations.json | none | no |

No verdict or severity changed.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. "Full text" sources were read in the relevant passages, mostly as preprints.
