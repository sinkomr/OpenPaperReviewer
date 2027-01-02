# Verification log

Done in a fresh context: yes
Web access: yes

Sources were checked against the arXiv texts already downloaded in this run; records were looked up with `verify_citations.py`. Published versions were not opened.

## 1. Sources

No source was found in error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). All six records match, and each recorded quotation was found in the text read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02, D-02, I-1 | \|⟨σ⟩\| 1/3 at node, 0.92 at −0.2 eV, Weyl band 1.00 | 0.345 at k = 0.001 Å⁻¹, 0.922, 1.00 | rebuild compared with SI 2 (H, L matrices, f, λ) and Fig. S2; J = 1/2 doublet gives 1/3 exactly | yes |
| D-04, D-05 | 0.958, 0.862, 0.754; 0.829; 0.911 | same | rerun of `kp.py`, `decomp.py`; area element r² dΩ/cos, response ∮ dS s·v̂ | yes |
| D-05 | cones +0.079, −0.168; \|NECD\| 1.00 to 0.96 | same | same | yes |
| B-02 | kz differ by 0.77–0.94 Å⁻¹ | 0.94, 0.87, 0.77 at V0 = 5, 10, 20 eV | 0.5123·√(hν − 4.7 + V0) | yes |
| C-05 | χ² 3.7, 5.2 (3 dof) | 3.70, 5.15; random only, no 90°: 1.94, 4.23 (2 dof) | weighted mean | yes |
| C-08 | ±6.6°, ±3.9°; 9°, 8° | 16.9°, 17.9°; 9.2°, 8.1° | arctan of Fig. S13 integrals; quadrature | yes |
| C-09 | factors 1.8–2.6 | 2.57, 1.8, 2.5 | Table 1 | yes |
| I-3, C-06 | Γ-X Py 0.035–0.045 against Px 0.06–0.075 | 0.035 against 0.04 (KW window) | Figs. S5, 2c, same energies | no: corrected |
| I-3, C-11 | Pz 0.05, P∥ 0.06, P⊥ 0.03 | KW 0.03, 0.05, 0.01; W 0.06, 0.10, 0.045 | fit lines averaged by eye per window | no: corrected |
| C-06 | out-of-plane angle about 40° | about 25–30° | atan(Pz / in-plane) per window | no: removed |
| I-3, B-05 | Γ-Y Px up to 0.09 against Py 0.09 | same at −0.1 eV | Fig. S6 | yes |

The Γ-X and Γ-Y zeros follow from a twofold rotation combined with time reversal and hold at any kz; the Sz zero holds only on kz = 0.

## 3. Quotations

All 29 claim texts were matched by `build_claims.py`: 26 exact, 2 as words only (C-05, D-06), 1 not found (C-04). The three were checked by hand against the text: each is verbatim, broken by a line-end hyphen or page break.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis table was updated for A-02, B-06, C-03, C-05 and C-07; no other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | NECD is a direction cosine (Fig. 1c), 1 at the node by symmetry, 0.79 measured | no | answered with evidence: 0.8 is 1.2–1.5 σ from 1, no energy scan, initial state open; Critical kept | — |
| D-05 | The model is offered as a general trend; response and NECD do fall together | partly | answered: the co-variation is D-04, not prediction; Critical kept | — |
| C-03 | Signs agree at 20 and 40 eV and with DFT, reverse with k; 90° control small | partly | verdict lowered to Partially Supported, severity to Major | Fig. S10, Fig. 2, Fig. S6: the sign and sense of the initial-state texture survive; sizes do not |
| C-05 | P⊥/P∥ rises toward 22° at 40 eV too | no | verdict lowered to Partially Supported, severity to Major | Fig. S10c: larger deviation at 22° than at 45° and 67° recurs; a steady fall is not resolved |
| A-02 | Parallel locking gives cosine 1; Fig. 1c uses the cosine | no | verdict changed to Partially Supported; Major kept (D-02 starts from this value) | p. 4 symmetry argument and Fig. 1c, for the direction only |
| A-04 | "Normalized" means direction cosine | partly | answered: the paper calls it electron chirality, which carries spin length (Eq. 1); Major kept | — |
| B-05 | Py reverses with ky; Sz null; splittings agree | yes | none | — |
| B-06 | A momentum offset of 1–2° of emission angle is enough to rotate k by tens of degrees | no: the review's argument was wrong | answered with a new argument (an offset keeps Px's sign); confidence Medium | — |
| C-04 | Same sense at 40 eV | no | added; Major kept | — |
| C-06 | 40 eV also gives a large angle at 22° | no | added; Major kept | — |
| C-07 | Control matches the photon energy of the angles; failures are at 40 eV | no | acknowledged; confidence Medium, Major kept | — |
| C-11 | A radial spin at kz ≠ 0 gives Pz; Pz is below P∥ | no | added; Contradicted kept (Pz exceeds P⊥) | — |
| D-01, D-03 | A direction-cosine estimate is still new and useful | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Pz at 20 eV stated as forbidden without condition, although the review argues kz may differ from 0 | Conditional on kz = 0; kz alternative stated | group_C, 05, 06 | C-03, C-11 | no |
| 2 | Γ-X comparison set maxima from different energies against each other | Compared window by window | group_C, 06 | C-03, C-06 | no |
| 3 | Pz, P∥, P⊥ values were plateau values; out-of-plane angle too large | Window averages; angle removed | group_C, 06 | C-06, C-11 | no |
| 4 | "Misalignment of a few degrees" argument ignored that 1° is about 0.05 Å⁻¹; off-plane kz listed as able to give Px | Argument from the sign reversal of Px; kz removed | group_B, 06 | B-06 | no (confidence) |
| 5 | Γ-Y positive lobes compared at different energies | Energies stated | group_B | B-05 | no |
| 6 | C-03 rated as if nothing of it stands | Partially Supported, Major | group_C, 06 | C-03 | yes |
| 7 | 40 eV replication of the 22° rise missed | Partially Supported, Major, blocked by C-03 | group_C, 06 | C-05 | yes |
| 8 | Contradicted although the direction statement and the Weyl band agree | Partially Supported | group_A, 06 | A-02 | yes |
| 9 | "Lacks passing nulls" although Sz is null at 40 eV | Reworded | 05, 06 | none | no |
| 10 | "No calculation" for equal KW and W angles, though Table 1 DFT gives them equal | Reworded | group_C | C-10 | no |
| 11 | KW point placed at −0.05 eV | About −0.06 eV | group_D | D-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
Severity changes: C-03 and C-05 from Critical to Major, with the passages named in section 5. Remaining Critical: D-02, D-05.
