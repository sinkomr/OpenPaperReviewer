# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened in a way that changed its status. C-005 was confirmed as a record only (status unverified). C-001, C-004, C-006, C-007 and C-008 quotations were matched in the downloaded copies; C-002 and C-003 against the publisher abstract as served by OpenAlex; all eight records matched by `verify_citations.py`.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Rodríguez-Carvajal, Physica B 192, 55 (1993) | metadata | could not open | — | kept, unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008 (7 sources). C-002 was opened in full on PubMed Central in this phase (Phase 4 had the abstract only), which changed G-04.

## 2. Numbers

Recomputed with independent scripts (numpy); Fig. 7 points were re-read.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, D-07, I-1: Cu ligands, 300 K | O 1.92; Cl 2.26, 2.31, 3.19, 3.52 Å; short square perpendicular to layer | 1.920, 1.924; 2.261, 2.305, 3.189, 3.516 Å; long bonds alternate between neighbours; same at 100 K | symmetry expansion of Tables I and II | yes |
| A-02, A-03, A-05 | Cu-Cu 5.435/5.711, 5.371/5.781 Å; 3.19 Å; angle-distance pairing inverted | same; 5.438 Å path has 172°, 5.774 Å path 165° | same | yes |
| D-07: in-plane long-axis g | ≈2.38 | 2.381 | 2 × 2.208 − 2.035 | yes |
| D-02: saturation prediction | 1.4 %, 2.5 % | 1.35 %, 2.61 % | A × 1.04 µB / 63 kOe | yes |
| D-02: low-field χ prediction | 7 %, 14 % | 8.1 %, 15.6 % | A χ/(N_A µB), χ = 0.55 cm³/mol | no; corrected to 8 %, 15 % |
| D-02: demagnetization | ≈0.5 % | 4πM = 450 G, shift 0.48 % | 8 Cu per cell; (4π − 4π/3)M/H | yes |
| D-03: Zeeman energy at 64 kOe | ≈9 K | 8.94 K | gµBH/kB, g = 2.08 | yes |
| D-03, D-04: fits to Fig. 7 | exponents 4.2, 5.4, 6.1; gaps 16, 21, 23 K | 4.2, 5.3, 6.2; 15.6, 21.0, 22.9 K; rms(ln) activated 0.10, 0.06, 0.06 against power 0.07, 0.08, 0.22 | least squares on re-read points | yes |
| C-04: lattice entropy 0.4-17 K | 11.3 J/mol K; 8-9 % and 3 % of R ln 2 | 11.33; +8.0/−8.8 % and ±3.1 %; sign is ± not ∓ | Eqs. S2-S3 integrated | magnitude yes; sign corrected |
| C-02: lattice Cp at 3-5 K | 0.25-0.7 J/mol K | 0.16-0.74 J/mol K | same model | no; corrected |
| E-01: χ² of 4 K fit | ≈860 | 864 | (14.7/0.50)² | yes |
| A-06, A-13 | 0.6 %; 8.68 Å | 0.58 %; 8.68 Å | Eq. 1; c/4 | yes |

## 3. Quotations

All 54 claim texts were matched mechanically against `paper_raw.txt`: 51 exact. B-07, C-05 and E-06 were not matched because of a line-break hyphen or an interposed figure caption; they were checked by hand and are verbatim. I-1 cited Sec. III A for the orbital assignment; the planar CuCl4 wording is in supp. I and the orbital assignment in supp. VII (corrected).

## 4. Consistency

`claims.json` was built from the registry and blocks with `build_claims.py`; no problems reported. The synthesis table was updated for every changed claim.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-07 (I-1) | No headline result uses the orbital assignment, and the mechanism is worded "may favor" | partly | answered with evidence: it fixes the exchange paths behind the paper's central mechanism question; [11] states the alternating-bond route; stays Major | — |
| A-04 | The corner-sharing Cl net and elongated octahedra are stated and shown | partly | severity lowered to Minor | Sec. III A ("elongated CuO2Cl4 octahedra") and Fig. S2d: the quasi-square net survives; the orbital consequence is carried by D-07 |
| E-05 (I-2) | χ peaks at 2.8 K, µSR freezes by 2.6 K, NPD has intensity at 2.2 K; the difference is small | yes | none: headline claim holds only in a narrower form, so Major by the rubric | — |
| G-01 | Cm, ESR linewidth and µSR λ all change on this scale without a large field, and the sentence says "suggests" and "around" | no; the review called ESR field dependent and saw no slow dynamics at 8 K | verdict raised to Supported (was Partially Supported, Major) | Fig. 4b; Fig. S9b (linewidth at ≈0.5 K Zeeman energy rises steeply below ≈10 K); Fig. S13b (zero-field λ rises): a gradual crossover near 8 K is shown |
| D-02 | The 8 K scale and the hyperfine magnitudes do not need the 16 K deviation | no | severity lowered to Minor; verdict stays Unsupported | Sec. III C with Fig. 4b and supp. VII with Fig. S9b: correlations are shown without the K-χ plot |
| D-03 | Sec. III D already notes field-induced polarization, and correlations are shown at zero field | partly | severity lowered to Minor | Sec. III D ("consistent with field-induced spin polarization"), Fig. 4b, Fig. S9b: the scale survives without the NMR support |
| E-03 | The supplement says IR3 is only slightly better; Abstract and Sec. V do not state the b axis | partly | severity lowered to Minor | Supp. VIII ("slightly better overall refinement") and Sec. V: ferromagnetic layers and A-type stacking survive |
| A-10 | EDS is called semi-quantitative; composition is supported by other data | partly | severity lowered to Minor; verdict stays Contradicted | Supp. III, supp. I (Rietveld, Fig. S1) and Fig. 3b (saturation near g/2 per nominal Cu): no other conclusion depends on the table, and TN2 rests on Fig. 4b and Fig. 11 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | [11] treated as abstract only; 7 K "could not be checked" | Full text opened: ordering at around 10 K, 7 K is the χT peak | ref_11.md, group_G.md, citations.json, synthesis | G-04 | Cannot Evaluate → Partially Supported (Minor, High) |
| 2 | [11]'s statement of the alternating-bond ferromagnetic route was missed | Added as support and noted in References | group_A.md, group_D.md, synthesis, citations.json | A-04, D-07 | no |
| 3 | G-01 objection overlooked low-field ESR and zero-field µSR | Block rewritten | group_G.md, synthesis | G-01 | Partially Supported, Major → Supported |
| 4 | Severities of D-02, D-03, E-03, A-04, A-10 did not meet the Major test | Lowered to Minor; former I-3, I-4, I-5 moved to minor points | group_A.md, group_D.md, group_E.md, synthesis | A-04, A-10, D-02, D-03, E-03 | severity only |
| 5 | Low-field χ prediction 7 %, 14 % | 8 %, 15 % | group_D.md, synthesis | D-02 | no |
| 6 | Entropy sensitivity sign ∓ | ± | group_C.md, synthesis | C-04 | no |
| 7 | Lattice Cp range at 3-5 K | 0.16-0.74 J/mol K | group_C.md | C-02 | no |
| 8 | Location of the orbital statements in I-1 | supp. I and supp. VII | synthesis | D-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (framework for magnetic refinement; used in the checklist item P-13 and methods Topic 5 only; no verdict rests on it).
