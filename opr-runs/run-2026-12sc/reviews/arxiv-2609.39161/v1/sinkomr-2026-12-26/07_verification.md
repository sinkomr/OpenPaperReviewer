# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`) on C-001 to C-018: 17 matches; C-006 differs in year only (record 2025 is the online date; volume 17 is cited as 2026, as in the paper). Not an error. C-019 was added in this phase.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-019 (19 sources). Supporting passages re-read in the downloaded texts for C-001 (dichroism, 74 meV), C-002, C-003, C-004, C-005, C-008, C-017, C-018; abstracts re-read for C-006, C-013, C-014, C-015, C-016. For C-009 to C-012 the recorded quotation was accepted as recorded.

Two descriptions were wrong although the sources are sound: C-004 studies bulk crystals, not films; C-017 was attached to a sentence about bulk bands showing little dispersion, while its passage concerns kz not being conserved (the sentence is the reviewer's own argument and C-017 stays only for kz).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | mismatch about 0.2% | 0.18% | 2×3.80 = 7.600; √3×4.38 = 7.586 | yes |
| A-03 | 20 Te planes, about 6.3 nm, 10 UC | about 6.0 nm, 9.6 UC | 927 px for 19 spacings, 2 nm = 309 px; 6.0/0.627 | yes, within stated ±0.3 nm |
| A-06 | 0.31 y; 1.5%, 3% | 0.31 y; 1.5%, 3.1% | (26/52)^1.7 | yes |
| A-06 | field about 5 nm wide | Fig. 2b about 11 nm; Fig. 2d profiles 5 nm | 1655 px / 309 px × 2 nm | no, corrected |
| B-06 | ε minimum +0.17 eV | +0.17 eV | −0.13 + 0.30 | yes |
| C-01 table | distances from Γ | same | kz = 0.5123 √(hν − 4.5 + V0), c = 6.27 Å | yes |
| C-01 | contiguous set about half of Γ–Z | 0.54–0.58 before folding | same | yes |
| C-01 (added) | 45–78 eV span; folded coverage | 1.9–2.1 Γ–Z; 0.35–0.6 | same | added |
| D-02 | Z2 = 1 | (−1)^5 × 1 = −1 | Table I | yes |
| D-04 | about 70 meV | 72 meV | +60 − (−12) | yes |

## 3. Quotations

All 28 registry claim texts were matched against the paper's text: 26 exact. A-03 is in the Fig. 1a image (checked by eye); D-03 is split by a page break and figure caption and was checked by hand. Source quotations for C-001, C-004, C-005, C-018 were re-found verbatim (line breaks aside).

## 4. Consistency

No difference between blocks and synthesis table was found before the changes below; `claims.json` was rebuilt from the blocks.

## 5. Defence pass

No Critical findings. Severity was re-rated on the rubric's tests; none changed.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Conclusion credits Te-rich growth too and hedges the template (pp. 2, 6) | partly | answered in block; Major kept (stoichiometry unmeasured) | — |
| A-06 | Hedged wording; 13 K onset as in stoichiometric FeTe; Fig. 2b wider than stated | no | answered with evidence; field size corrected | — |
| B-04 | Fig. 3d peaks against published broad spectra | partly | answered with evidence (C-019) | — |
| C-01 | 45–78 eV covers a full kz period | no | answered with evidence | — |
| C-02 | Matrix elements hide a branch; V shape in Fig. 4b | yes | none | — |
| C-03 | Same feature reported in FeTe/SrTiO3 | yes | alternative added (C-019) | — |
| D-03 | Fig. 4e may be a close-up of the ~10 meV gap; Z2 = 1 implies a surface state | no | wording narrowed ("gap the bulk bands do not allow" removed); confidence High to Medium; verdict and Major kept | — |
| D-04 | DFT–ARPES shifts of tens of meV are ordinary | no | answered; confidence High to Medium | — |
| E-01 | Claim is hedged; "candidate" state and future tests (p. 6) | no | answered in block; Major kept | — |
| E-03 | Superconductivity part is shown | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 4e said to show a gap the bulk bands do not allow; a zoomed window could produce it | "cannot be matched as drawn", with the reply | group_D, 05, 06 | D-03, D-04 | no; confidence lowered |
| 2 | FeTe1−xSex crystals of C-004 called films | crystals and films, with sample caveat | group_D, group_E, ref_19, 06, citations | D-02, E-01 | no |
| 3 | STEM field understated as about 5 nm | about 11 nm field, 5 nm profiles | group_A, 06 | A-06 | no |
| 4 | Full-period span of 45–78 eV not addressed | added | group_C, 06 | C-01 | no |
| 5 | [15] cited by the paper as incoherent reports sharp peaks; not noticed | added as C-019 | group_B, group_C, group_E, 01, 06, citations | B-04, C-03, E-04 | no |
| 6 | D-01 summarised C-005 as a transition "near the FeTe limit" for stoichiometric FeTe | restated as Fe(Se,Te) on Te enrichment | group_D | D-01 | no |
| 7 | C-001's eDMFT passages on inversion in as-grown FeTe and on bulk Z2 not noted | added | group_D | D-02, D-06 | no |
| 8 | [35] listed among full-text-supported references; only its abstract was read | marked abstract only | 06 | — | no |
| 9 | c stated as an uncited literature value | tied to the Te-plane spacing in Fig. 2b | group_C | C-01 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-006, C-013 to C-016 were read as abstracts only.
