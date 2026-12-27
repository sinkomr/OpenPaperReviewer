# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Zhou et al. 2007 (ref. 45) | full_text | error | other | the review wrongly said it does not address the buffer layer; F-03, ref_45 and synthesis redone |
| C-010 | Nicotra et al. 2013 (ref. 32) | abstract | error | unsupported | B-01 wording and basis corrected |
| C-013 | Hébert et al. 2006 (ref. 41) | metadata | could not open | | kept, marked unverified |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009, C-014 (9 sources). Record lookup (verify_citations.py): all 12 records match; C-001 and C-010 titles compared by hand. Supporting passages for C-001, C-002, C-005, C-006, C-007, C-008, C-009, C-014 were found again in the saved texts; the C-003 abstract was re-read through OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-14 | 0.11 within θE; half beyond about 13 mrad | 0.107; 12.7 mrad | ln2/ln(1+(66/2.55)²)=0.693/6.508; θ=θE·√(e^3.254−1) | yes |
| D-14 | \|q\| 0.46 Å⁻¹ (paper) | 0.465 | √2·129·0.00255 | yes |
| C-01, methods | weights 0.44 / 0.56 | 0.447 / 0.553 | Monte Carlo of the dipole integral, α 30, β 66 mrad, relativistic longitudinal term | yes |
| D-02 | one on-axis site impossible | yes | 6a+3b=337 has no integer solution; with two: a=44, b=24 | yes |
| B-02 | 2.0-2.5 eV high; separation 6.5 vs 6.0 | 2.1-2.6; 6.5 vs 6.0 | 287.6−285.5; 294.1−291.5; 296−293.5 | yes |
| D-06, D-12 | π* ratio 0.5 (sim), 0.8 (exp) | 0.49; 0.79 | pixel heights Fig. 3b; 1.21/1.54 | yes |
| C-02 | qoop σ*/π* 0.7; pz 0.2 | 0.70; about 0.2 | Fig. 2b,c at 450 dpi; unweighted qoop/qip σ* also about 0.7 | yes |
| E-02 | px/py 0.3 eV (±0.1) | 0.3-0.5 eV | Fig. 3e at 450 dpi: edge offsets 0.43, 0.34, 0.26 eV at 25, 50, 75% height; peaks about 0.5 | no, corrected |
| E-02 | CB site 0.1-0.2 eV | 0.1-0.2 eV | Fig. 3d at 450 dpi | yes |

## 3. Quotations

All 47 claim texts were matched by build_claims.py: 45 exact, D-08 as words only (a page number splits it), B-04 not matched (hyphenated "near-edge" across a line). Both were checked by hand against the text and are verbatim. Source quotations were spot-checked as in section 1.

## 4. Consistency

Before the changes, no difference between blocks, synthesis table and claims.json was reported. claims.json was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | pz states exist at 295 eV (Fig. 2c); matrix elements | partly | answered with evidence; Major kept | — |
| D-05 | the CB statement is about a calculation, and the abstract says so | no | severity lowered | Abstract ("Ab initio calculations... covalent bonding... induces partial sp3") and Fig. 3c; the sp3 conclusion (F-05) does not use the word "direct" |
| D-06 | the text says "reproduces", and acknowledges the π* overestimate | no | severity lowered | Results pp. 7 and 9; the trends stand; "quantitatively" is charged to D-12 |
| D-09 | the paper offers a joint effect and says no one cause suffices | no | severity lowered | Results p. 11 ("not... the sole origin"); no conclusion uses the apportionment; the splitting link is judged in E-05 |
| D-10 | only "consistent with" is claimed | no | severity lowered | Results p. 9; the ratio rests on ref. 40; overreach judged in D-12 |
| D-11 | the ratio comes from DFT and prior work | partly | verdict Unsupported to Partially Supported; severity lowered | Results p. 9 (ratio "obtained independently from DFT") with C-008; the distribution stands, only who established it changes |
| D-12 | discrepancies are stated on p. 9 | yes | none; Major kept, conclusion says "quantitatively" | — |
| E-02 | any CNB next to CB is asymmetric; CB site shows less | partly | severity lowered; value corrected | Fig. 3c-e; Results p. 10; splitting exists and exceeds the CB site's |
| E-05 | Fig. 3e shows the px edge lower | no | verdict Unsupported to Partially Supported; Major kept | Fig. 3e shows the direction; the share of the shoulder is not shown |
| F-02 | refs 1 and 45 support the sublattice argument | yes, F-02 and F-03 | none | — |
| F-03 | conventional buffer layers show no π bands (ref. 45; earlier ARPES) | no | answered with evidence [C-002]; ref. 45 description corrected; confidence High to Medium | — |
| F-04 | "insight" claims less than an explanation | yes | none | — |
| F-06 | lifting is calculated, local, and follows from the asymmetric bonds; averaging sites does not remove it | no; the earlier ensemble-average objection was mistaken | verdict Partially Supported to Supported | Abstract ("site-resolved", "site-specific"); Results pp. 9-10; Fig. 3c,e; Fig. S10 |
| F-07 | the abstract means an orbital description | yes | none | — |

Severity changes: D-05, D-06, D-09, D-10, D-11, E-02 Major to Minor; F-06 Major to none.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 45 described as not addressing the buffer layer | It states the absence of π orbitals, second-hand | group_F, ref_45, citations.json, synthesis | F-03 | No (confidence lowered) |
| 2 | Ref. 32 cited for a planar buffer/graphene separation | Abstract concerns delaminated buffer on facets | group_B, citations.json, synthesis | B-01 | No |
| 3 | Unshifted measured σ* maximum treated as contradicting the calculated shift | The GL maximum is an excitonic spike outside the calculation | group_D, synthesis | D-06, D-07, D-09, D-12 | No (severities of D-06, D-09 lowered) |
| 4 | px/py splitting given as 0.3 ±0.1 eV | 0.3-0.5 eV | group_E, 00_extraction, synthesis | E-02, E-04, E-05 | E-05 |
| 5 | Site averaging said to remove the splitting | It does not remove it locally | group_F, synthesis | F-06 | Yes |
| 6 | D-05, D-10, D-11, E-02 rated above what they do to conclusions | Re-rated (section 5) | group_D, group_E, synthesis | as listed | D-11 |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: ref. 41 (C-013, record only): the origin of the orientation-weighting formalism used in C-01 and the methods; the weights themselves were recomputed independently. Several sources were read by abstract only (C-003, C-009, C-010).
