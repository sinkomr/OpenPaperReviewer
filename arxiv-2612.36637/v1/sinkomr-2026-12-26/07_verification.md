# Verification log

Done in a fresh context: yes
Web access: yes (record lookups run in this phase; source texts read from the copies downloaded in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Binder et al. 2019 | full_text | error | unsupported | The B-07 block cited it for nanobubble-related changes, which it does not discuss. Replaced there by C-010. Its use under B-04 stands; B-07 verdict unchanged. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011 (10 sources). `verify_citations.py`: 11 of 11 records match (titles are not given in the references, so were compared on the record only). All 11 recorded quotations were found in the text of the version read (arXiv versions). For C-002, on which the C-03 comparison rests, the R-type and H-type gap values were reread in the text.

Refs. 40 and 41 of the paper, cited with ref. 42 for the C-03 sentence, were not opened; the review attaches no statement to them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-2 | 0.62, 0.15, 0.014, 7×10^-5 at w = 1, 2, 3, 4.5 nm | 0.622, 0.150, 0.014, 6.7×10^-5 | q = 4π/(3×4.3) = 0.974 nm^-1; exp(−q²w²/2) | yes |
| D-02 | 4.5×10^-4 (L = 4.8 nm), 0.076 (L = 8.3 nm) | 4.5×10^-4, 0.076 | same, w = 4.5 nm | yes |
| A-02 | Fig. 2c period 4.8 ± 0.2 nm | about 4.7 nm | scale bar 2 nm = 69 px; mean nearest-neighbour spacing about 162 px | yes |
| B-06, I-1 | Fig. 1c period about 8 nm; heights 196, 94, 121, 58 pm | same | spacings against the 5 nm bar; colour bars of Figs. 1c, 4a, 3a, 2c | yes |
| B-06, B-08 | compact protrusion dark in Fig. 2b; large structures bright | same | Fig. 2a and 2b cropped and compared at matching positions | yes |
| C-07 | VBM line at −1.46 V, CBM at 0.17 V | −1.45, 0.17 | 115 px per volt; lines at 216 and 403 px, 0 V at 383 px | yes |
| C-08 | 0.37 eV | 0.37 eV | 1.63 − 1.26 | yes |
| C-03 | about 0.7 eV below R-type | 0.70 eV | 2.01 − 1.31 | yes |
| D-06 | population about e^-35 | e^-35 | 27 meV / 0.776 meV | yes |
| D-09 (new) | below about 1.21 eV; or K gap about 1.36 to 1.46 eV | same | 1.31 − 0.1; 1.26 to 1.36 + 0.1 | yes |

## 3. Quotations

All 46 claim texts were matched against the paper's text by `build_claims.py`: 46 exact. The Methods quotations used under D-02, D-03 and D-09 were checked by hand against pp. 19 to 20.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after all changes; no claim differs between block, Appendix A and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | Figs. 1 and 4 may be on nanobubbles; the Conclusion says "predominantly" | partly | answered in the block; verdict and severity kept | — |
| B-08 | The sentence says bright regions are on nanobubbles and flat areas are dim, not that every bubble emits; the map shows that | no | verdict lowered from Partially Supported (Major) to Supported | Results p. 4 and Fig. 2a, b: the sentence is what the map shows, and the next sentence only "suggests" and "may be associated". The dark protrusion stays as a caveat and under I-1 |
| C-03 | "Broadly consistent" concerns the alignment; STS onsets are not the K edges; nothing rests on it | partly | severity lowered Major to Minor | Results p. 6 ("broadly consistent"), pp. 6 to 7 and 9 (apparent edges set by Γ and Q and do not translate into exciton energies); the Conclusion does not use the comparison |
| D-02 | A tip cavity field is nanometres wide; w is stated; offered as a possible explanation | no | severity lowered Major to Minor | Methods p. 19 (w = 4.5 nm stated); Results p. 5 ("possible explanation"). The statement holds for that width; the sensitivity finding remains Major under D-03 and D-04 |
| D-03 | Condition disclosed; w also fits Fig. 2f | partly | verdict Unsupported to Partially Supported; severity kept | Methods pp. 19 to 20. A compatible width exists. Severity stays Major because Results and Conclusion present the outcome as support |
| D-04 | Wording is hedged; other factors allowed | partly | answered in the block; kept | — |
| D-09 | The model leaves K edges largely unchanged with separation | no | verdict Unsupported to Partially Supported; severity kept | Results p. 7. It supports a small relative shift only; the absolute energy is still an input, so the argument against an out-of-range exciton needs evidence |
| F-02 | "Highlight the importance" is mild; Fig. 3e shows local variation | partly | answered in the block; kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-009 cited for nanobubble changes | replaced by C-010; status of C-009 set to corrected | group_B.md, citations.json | B-07 | no |
| 2 | B-08 faulted the claim for something it does not say | verdict Supported; group counts, I-1, section 2, Appendix A updated | group_B.md, 06_synthesis.md, 05_methods.md | B-08; F-02 no longer blocked by B-08 | yes |
| 3 | C-03 severity above the rubric's test | Minor; old I-4 moved to section 4 | group_C.md, 06_synthesis.md | C-03 | severity only |
| 4 | D-02 severity above the rubric's test | Minor; removed from I-2 heading | group_D.md, 06_synthesis.md | D-02 | severity only |
| 5 | D-03 judged Unsupported although a narrower form stands | Partially Supported | group_D.md, 06_synthesis.md | D-03 | yes |
| 6 | D-09 omitted the paper's K-edge result (p. 7) and what the flat STS gap implies | block and I-3 rewritten; Partially Supported | group_D.md, 06_synthesis.md | D-09 | yes |
| 7 | E-04 check had the Γ and K ordering reversed | corrected | group_E.md | E-04 | no |
| 8 | Fig. 1c called a periodic lattice without the paper's caveat (p. 3) | caveat added | group_B.md, 06_synthesis.md | B-06 | no |
| 9 | `used_for` lists incomplete | rebuilt from the blocks | citations.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement it did not support.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All sources were read as arXiv versions, not the published ones.
