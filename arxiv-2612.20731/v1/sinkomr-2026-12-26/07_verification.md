# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | McGuire and Potter 1975 | metadata | could not open | — | unverified; only the paper's reference triage uses it |
| C-010 | Nogués and Schuller 1999 | metadata | could not open | — | unverified; only the paper's reference triage uses it |
| C-011 | Berkowitz and Takano 1999 | metadata | could not open | — | unverified; used only to name the work behind a DOI |
| C-012 | Avci et al. 2015 | metadata | could not open | — | unverified; same use |
| C-013 | Campbell, Fert and Jaoul 1970 | metadata | could not open | — | unverified; same use |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

Records: `verify_citations.py` matched all 13. The venue of C-007 (PRL 106, 077203, 2011) was checked at Crossref and is correct. The eight quotations of C-001 to C-008 were found in the copies read, ignoring spacing and punctuation. The passages behind the Major findings were reread: C-003 (electrical conductivity 8.2×10³ Ω⁻¹cm⁻¹, equal current sharing, T_B = 380 K, and its Fig. 1 for H_EB(T)), C-006 (0.15% AMR; 2 nm layer, 5 K), C-007 (remanent field) and C-008 (Table I, ρ∥ > ρ⊥).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-02: IrMn3 current share | 6–14% | 6.2–14% | 0.0164/(0.0164 + 0.25 or 0.10) | yes |
| I-1: MR needed in IrMn3 | 5–12% | 5.4–12% | 0.75/0.14, 0.75/0.062 | yes |
| D-02: stack resistance ratio | 3–7 expected, 1.5 measured | 3.2–7.3; 1.47 | (0.2664 or 0.1164)/0.0364; 220/150 | yes |
| D-02: ordinary MR | about 50 times too small | 52 | 0.75% / (3×10⁻³ × 4)² | yes |
| I-1, C-03: mismatch at θ = 0 | up to 1.35% | 1.35% | 0.55 − (−0.80) | yes |
| B-03, B-04: shift of 300 K loop | 13 ± 4 Oe | 15 Oe | pixel midpoints of Fig. 2b zero crossings, 4.37 Oe/px | yes, within error |
| B-02: shift of 10 K loop | 62 ± 4 Oe | 64 Oe | same method, Fig. 2a | yes, within error |
| A-03: lattice parameter | 0.3744 ± 0.0013 nm | 0.3744 ± 0.0015 nm | a = λ/sin 24.3°; Δa = a cot θ Δθ, Δθ = 0.1° | error bar corrected |
| E-03: half of Py AMR against 1.4% | "at the upper end" | above the range | 0.5 × (1–2%) = 0.5–1% < 1.4% | no, corrected |
| D-03: peak to peak at 20 and 40 kOe | about 0.75% | 0.78%, 0.74% | 0.43 + 0.35; 0.36 + 0.38; Fig. 4c re-examined | yes |

## 3. Quotations

All 23 claim texts were matched against the paper text: 20 exact, 1 as words only (B-01), 2 not found (B-03, C-01). The three were checked by hand and are verbatim; the differences are extraction spacing ("IrMn 3", "T B"). Locations of the claims behind Major findings were checked against the paper text.

## 4. Consistency

No difference between scrutiny blocks and the synthesis table before the changes below. `claims.json` is built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | Fig. 2c falls to zero by 390 K, as the text says | yes: few-Oe values without uncertainty; 300 K loop differs | none | — |
| C-01 | The peak above the ±240 Oe wings is visible whatever R0 is | yes, in the narrowed reading | none | — |
| C-02 | Fig. 3b shows these signs and they match Py AMR | yes: Fig. 3c orders them the other way | none | — |
| C-03 | The sentence describes Fig. 3c exactly | partly | answered with evidence: offset-free comparison with Fig. 3b and C-008; Contradicted kept | — |
| D-02 | Fig. 4c is plainly twofold | yes: conflict with Fig. 4b, no control | none | — |
| D-04 | The sentence says only that a Py-free stack also shows the pattern | no | verdict lowered to Partially Supported (was Unsupported); severity stays Major | Sec. 3.4, Fig. 4c: the MgO/IrMn3/Au trace is twofold, so the narrow statement is shown; its origin is not |
| E-01 | Three field directions at fixed current give different traces | yes: crystal and current axes not separated; panels conflict | none | — |
| E-03 | "Interfacial configuration" means which top layer is used; changing it changes the result | yes, in the narrowed reading | none | — |
| E-05 | Py has its own AMR, so the contributions must differ | no | answered with evidence; verdict kept | — |
| I-2 (C-01) | R0 was taken in another magnetic state | yes: wings sit at zero, so the plotted reference is not the zero-field value | none | — |

No severity was changed by the defence pass.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 was Supported although it has the same conflict between field sweeps and angle scan that lowered C-02 | Judged as C-02: Partially Supported, Major | group_D.md, 05_methods.md, 06_synthesis.md, claims.json | D-01 | yes: Supported (no severity) to Partially Supported, Major |
| 2 | D-04 was Unsupported although its narrowest reading is what the sentence says | Partially Supported; still Major, blocked by D-02 | group_D.md, 06_synthesis.md, claims.json | D-04 | yes: Unsupported to Partially Supported |
| 3 | [38] was reported as having an author list unlike its DOI record; the record's names are the same people, abbreviated differently | Finding dropped | 01_checklist_and_references.md, 06_synthesis.md | none | no |
| 4 | Paper said to cite [33] only for the lattice parameter; it also appears in grouped citations | Reworded | 06_synthesis.md | none | no |
| 5 | The 0.15% IrMn AMR was quoted without its conditions | Added: 2 nm layer, magnetic insulator, 5 K | 06_synthesis.md | D-02 (support) | no |
| 6 | E-03 called 1.4% the upper end of a 0.5–1% range | Reworded: same order, but larger | group_E.md | E-03 | no |
| 7 | A-03 error bar 0.0013 nm | 0.0015 nm | group_A.md | A-03 | no |
| 8 | Replies to C-03 and E-05 not addressed | Added to the blocks | group_C.md, group_E.md | C-03, E-05 | no |
| 9 | C-007 and C-008 notes lacked published-record details | Added | citations.json | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 and C-010 (the paper's background on AMR and exchange bias, not assessed); C-011, C-012 and C-013 (which works the faulty DOIs of [13], [26] and [31] were meant to name, checked by record only). No verdict or severity rests on them.
