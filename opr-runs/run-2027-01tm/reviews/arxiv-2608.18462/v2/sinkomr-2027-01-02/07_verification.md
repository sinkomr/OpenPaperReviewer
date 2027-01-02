# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by verify_citations.py; source texts taken from the copies downloaded earlier in this run)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Wernick et al., J. Appl. Phys. 32, 2495 | metadata | could not open | — | stays unverified; G-03 rests on C-002 for content |
| C-010 | Motizuki et al., JMMM 104, 1923 | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009 (8 sources). All 10 records match (verify_citations.py). C-003 was checked against its abstract: it states that the measured αxy(T) of stoichiometric films cannot be explained by any chemical-potential shift, and that the conventional calculation is insufficient. It says nothing about composition dependence; the synthesis now says so where it uses it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01 | x = 0.5 maps to +0.065 eV | 0.064 | 0.02 + 0.08 × 0.55 | yes |
| E-01 | σ at μ = 0.155 eV: 250–300 S/cm | about 130 | pixel reading of Fig. 4b | no, corrected |
| E-03 | μ = 0.18, 0.26, 0.31 eV | 0.18, 0.26, 0.32 | 0.20 − 0.03 × 0.55; 0.20 + 0.08 × 0.785; 0.20 + 0.15 × 0.785 | yes |
| E-03 | signs of Fig. 4d there | +, −, − | zero crossings read at 0.015, 0.206, 0.356 eV | yes |
| E-04 | window for x = 0.5 | 0.23–0.25 | a ≤ 0.206 and c ≥ 0.356 | new |
| C-02 | 0.03 eV (0.40–0.65), 0.04 eV (0.35–0.70) | 0.028, 0.043 | −1217.224 to −1217.252; −1217.210 to −1217.253 | yes |
| E-08 | 10×; 17–80× | 9.6; 49, 17, 80 | 700/73; 3.8/0.078, 1.6/0.092, 1.6/0.02 | yes |
| E-09 | σxx 2000–3300 S/cm | 2100–3300 | 1/√(ρyx/σxy) at x = 0.70, 0.42 | yes |
| E-06 | 160 meV | 160 | 267 × 0.24/0.40 | yes |
| D-05 | 7, 1.4, 1.8 | 7.0, 1.36, 1.76 | Fig. 3 | yes |
| F-02 | 3.7 | 3.7 | 13.3/3.6 | yes |
| A-01 | 0.125, 0.875 | 0.125, 0.875 | quarter sectors in Fig. 1a | yes |

Sign convention of the offset (E-01, E-03). The paper assigns x = 0.5 to region b′ (about +0.3 eV), so the intended sense is μ = +0.2 eV at x = 0.5. The reverse sign puts the σ maximum far from α′. Matching a to a′ instead of α to α′ gives +0.13 eV; matching the measured and calculated sign crossings gives about +0.24 eV. None yields a match of both σxy and αxy.

## 3. Quotations

All 39 claim texts were compared mechanically: 31 exact. The other 8 (B-01, D-01, D-05, D-07, E-04, E-08, E-10, E-12) were checked by hand and are verbatim apart from hyphenation and symbol extraction. Many page numbers did not match the PDF pages (for example A-01 given as p.5, on p.3; E-10 as p.11, on p.10); they were corrected in the registry, blocks, reference notes and checklist. `00_extraction.md` was left as the record of Phase 0.

## 4. Consistency

No verdict, severity or confidence differed between blocks and the synthesis table before the changes below. `claims.json` was built from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 (Major) | The magnetization data are in the supplement | no | answered: shows where, not what; Major kept as an unchecked headline number, not a demonstrated error | — |
| C-02 (Major) | The "relevant range" is all measured films, over which Ge 2p moves 0.12–0.15 eV | partly | answered with evidence | — |
| C-03 (Major) | The paper says one core level cannot be equated with the shift | partly | answered with evidence | — |
| E-01 (Major) | "Approximately +200" fits the sign reversal, not the σ peak | no | answered: about +0.24 eV, not the stated alignment, and σ then fails | — |
| E-03 (Major) | An offset within "approximately" fixes the signs; the claim is only qualitative | partly | answered: no single offset matches σ and α | — |
| E-04 (Major) | Regions, not peaks, correspond | no | reasoning corrected; confidence lowered to Medium; verdict and severity kept | — |
| E-09 (Critical) | Calculation gives both signs and ample magnitude; suppression explained by spin fluctuations (p.10) | partly | answered; Critical kept | — |
| E-10 (Critical) | Suppression acknowledged and agreement called qualitative (p.8) | partly | answered; Critical kept | — |
| E-12 (Major) | Worded as "suggests" | yes | none | — |

Re-rating. The two Critical ratings survive: what the evidence leaves is "intrinsic Berry curvature is a possible explanation", which does not state the attribution in E-09 or the confirmation in E-10. This is the most debatable judgement in the review; a reader who counts "possible origin" as a narrower form of E-09 would rate it Major. No Critical or Major severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | σ at the mapped α point read as 250–300 S/cm | about 130 S/cm | group_E | E-01 | no |
| 2 | Sign count presented without its sensitivity to the offset | sensitivity and the σ/α incompatibility stated | group_E, synthesis, methods | E-03 | no |
| 3 | E-04 said the assignment needs a′–c′ spanning 0.33 eV, although regions need only 0.15 eV | rewritten; confidence High to Medium | group_E, synthesis | E-04 | no |
| 4 | E-05 rated Contradicted although the x = 0.65 point lies above its neighbours' line | Partially Supported; confidence Medium | group_E, synthesis | E-05 | yes |
| 5 | E-02 marked down for a use the sentence does not make; the sentence matches reference 13 | Supported, no severity; size gap stays under E-01 | group_E, synthesis, ref_13 | E-02 | yes |
| 6 | G-02 confidence High on an abstract-only source | Medium | group_G, synthesis | G-02 | no |
| 7 | G-03 rated Minor for a citation-form fault | Cosmetic | group_G, synthesis | G-03 | no |
| 8 | Blocked-by on E-10 and E-12, which fail on other grounds too | removed | group_E | E-10, E-12 | no |
| 9 | Figure caption said the x axis was cut off; only its title is | caption fixed | synthesis | — | no |
| 10 | "0.15 eV only between 0.2 and 0.83" (0.12 eV also from 0.2 to 0.69) | reworded | group_C, synthesis | C-02 | no |
| 11 | Ku at x ≈ 0.53 said to have no uniform film (0.51 is within its error bar) | only x = 0.58 named | synthesis, methods | A-05 | no |
| 12 | Wrong page numbers | PDF page numbers | registry, blocks, references, checklist, synthesis | several | no |
| 13 | Garbled sentences (D-01, methods Topic 4); basis "None" on D-01, F-01 | rewritten; bases given | group_D, group_F, methods | D-01, F-01 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (the remark in G-03 about reference 15; synthesis Section 6 says it could not be read), C-010 (reference 14 as a source for the origin of anisotropy; no verdict rests on it). References 12, 16, 21, 23 and 24 were read as abstracts only.
