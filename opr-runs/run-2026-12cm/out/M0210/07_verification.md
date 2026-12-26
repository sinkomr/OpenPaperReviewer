# Verification log

Done in a fresh context: yes
Web access: yes (Crossref and arXiv record lookups, OpenAlex; publisher pages not retried)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Marks et al. 1998 | metadata | could not open | none | stays unverified; C-07 keeps it, and holds on the paper's own "order of 1 ns" (p. 1) |
| C-015 | Wagner et al. 2011 (Ref. 45) | metadata | could not open | none | added in this phase (cited without an entry); marked unverified |

Valid: C-001, C-002, C-003, C-005, C-006 to C-014 (13 sources). All 14 entries present before this phase matched their records. Re-read in this phase: C-001 and C-005 (preprint text), C-002 (abstract fetched again), C-012 (preprint searched). The others were checked against the quotation recorded in Phase 4.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-08, I-1 | radius near 0.9 nm | 0.8 nm | 0.3 nm x (0.667 x 700)^(1/6) = 0.84 nm; SI Eq. S37 gives 0.78 nm | no, corrected |
| D-04, I-2 | 13 to 15 layers, 3.9 to 4.5 nm | 12 and 15 layers, 3.6 and 4.5 nm | p. 7 mean heights x 0.3 nm | no, corrected |
| I-2 | 43 and 20 % of bulk rate (3.9 nm) | 0.43, 0.20 | check.py rerun; sampling density checked against the kernel | yes |
| I-4, C-04 | 57 and 47 % annihilation, 10-50 ps | 0.57, 0.47 | channels.py rerun; 53 and 43 % with the SI's A, B | yes |
| I-4, C-04 | factors 4 and 1.7; ten times at 50 ps | 4.0, 1.7, 9.5 | Fig. S8: 0.23/0.058, 0.92/0.55, 0.55/0.058 | yes |
| Section 2, D-01 | 10 ML 0.23, 0.10, 0.054 | 0.233, 0.103, 0.054 | conv.py rerun, main-text A, B | yes, but only with these A, B (correction 3) |
| I-5 | 6 ML 1.6 to 2 times the data | 1.6, 1.9 | 0.090/0.055, 0.042/0.022 | yes |
| D-02 | 9e-4 cm^2/s; 1.5 ps | 9.0e-4; 1.5 ps | (3e-8)^2/1e-12 | yes |
| D-05 | 6.2e18 cm^-3 | 6.25e18 | 1.9e11/3e-8 | yes |
| D-06 | 0.34 % | 0.34 % | 0.0019/0.56 | yes |
| D-03 | 6.5 nm | 6.5 nm | (6e-4 x 700e-12)^(1/2) | yes |
| C-05 | 380 and 390 ps | 380, 390 ps | (474/24.3)^2, (158/8)^2 | yes |

The model code (sim.py, conv.py, check.py, channels.py) was compared with Eqs. 1, 2 and the k_Q formula; no discrepancy was found. Its boundary, k_CT and normalization are assumptions, as the review states.

## 3. Quotations

All 29 claim texts were matched against the paper's text: 28 exact, 1 (C-03) as words only, checked by hand and verbatim. Phrases quoted in the synthesis from Figs. 2b, 3a and S8 and p. 5 were checked against the pages. The word "purely" (C-04) is on p. 7; the Conclusions restate the point without it, which the block now says.

## 4. Consistency

No difference between blocks and claims.json before correction. After correction, claims.json was rebuilt from the blocks and the synthesis table matches it.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-08 (Critical) | p. 7 gives high crystallinity and overlap, and Theilen's three molecules; "may contribute" survives | partly | answered with evidence; kept: existing delocalization is not shown to matter for transport or annihilation | — |
| D-04 | the claim says only "described fairly well" | yes, I-2 | none: the radius is read physically in the Conclusions | — |
| C-03 | one R_ee fits 6 and 10 ML; Fig. S8 fails without annihilation | partly | answered in the block | — |
| C-04 | dotted curves with doubled D follow the slope; Conclusions say only "well described" | partly | answered in block and I-4; kept | — |
| C-08 | hedged as "attribute"; one species suffices to reproduce the traces | yes, I-3 | none | — |
| C-02 | hedged; Fig. S5 bound shows a fast exciton-window decay; no conclusion rests on charge transfer | partly | severity lowered, Major to Minor | p. 7 ("which we attribute to") and SI p. 4 ("which we assume occurs") state it as an assignment; the Conclusions (pp. 7-8) draw nothing from it, and wetting-layer quenching stands whichever channel is fast |
| D-01 | full derivation, literature inputs, weight test (Fig. S9) | yes, I-5 | none | — |
| E-01 | the coverage series varies distance and the model is layer-resolved | yes, I-6 | none: no lifetime against distance is shown | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Crystallite thickness given as 13-15 layers | 12 and 15 layers, 3.6 and 4.5 nm | group_D, synthesis, methods | D-04 | no |
| 2 | Transfer radius 0.9 nm | 0.8 nm | group_D, synthesis | D-08 | no |
| 3 | Not said that the SI's stated A and B do not reproduce the 10 ML trace | disclosed | group_D, synthesis, methods | D-01, D-04 | no |
| 4 | C-02 rated Major | Minor; issue moved to section 4, later issue renumbered | group_C, synthesis, claims.json | C-02 | severity only |
| 5 | Authors' replies on 6/10 ML, doubled D and p. 7 not addressed | added | group_C, group_D, synthesis | C-03, C-04, D-08 | no |
| 6 | A-02 summary said peak energies agree with the cited source, which were not checked | summary reworded | group_A, claims.json | A-02 | no |
| 7 | 70 nm source described as blaming the point-dipole model alone | both reasons its authors give | group_D | D-04 | no |
| 8 | I-1 pointed to causes "listed in I-2" that were not there | causes written in I-1 | synthesis | D-08 | no |
| 9 | Smallest decisive set did not match the Critical finding | items 2 and 3 named for I-1 | synthesis | D-08 | no |
| 10 | Section numbering skipped 5 | renumbered 5 to 8 | synthesis | none | no |
| 11 | Ref. 45 statement had no citation entry; Mani and preprint readings missing from limits | C-015 added; limits completed | citations.json, synthesis | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (τ_rad = 700 ps; C-07) and C-015 (Ref. 45 concerns Ag(110)). Also unchecked inside a confirmed source: the prefactor Γ from C-003 (C-06) and Varene's 0.9 eV shift from C-002. No Critical or Contradicted finding rests on any of these.
