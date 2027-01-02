# Verification log

Done in a fresh context: yes
Web access: yes

Date: 2027-01-02. Model and effort as in `run.json`.

## 1. Sources

No source had the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-016 (16 sources).

- Records: `verify_citations.py` first reported 12 matches and 4 mismatches. The mismatches (C-004, C-005, C-014, C-015) were a year missing from the reference text; after adding it, 16 of 16 match.
- Quotations: all 16 recorded quotations were found in the text of the version read (C-013 by eye, because of line-end hyphenation).
- Statements attached to sources were checked by text search in the passages concerned. One went beyond its source: C-013 supports that the tip acts as a local gate, not that the gating varies from site to site (corrections 4).
- Published corrections on record for C-006 and C-008 were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, F-03 | exp(−Gd) 0.5–0.6 (14.4 nm), 0.33–0.44 (8.8 nm) | 0.51–0.60, 0.33–0.44 | G = 4π/(√3λ) = 0.504, 0.825 nm⁻¹; d = 1.0, 1.34 nm | yes |
| I-1, F-01 | strain ratio 1.6 for physical periods | 1.6 | 14.1/8.8 (14.4/8.8 = 1.64) | yes |
| I-1, F-01 (added) | plotted-cell ratio about 4 | 4.4 | 46/10.5 | yes |
| I-1, F-09 (added) | RG/hBN period 14.1 and 8.8 nm | 14.05, 8.78 | (1+δ)a/√(2(1+δ)(1−cos θ)+δ²), a = 0.246 nm, δ = 0.017 | yes |
| I-1, F-09 (added) | no-mismatch period 47 and 10.8 nm | 46.98, 10.84 | a/(2 sin(θ/2)) | yes |
| I-1, F-09 | offsets 12–21 mV | 12.2, 19.6, 21.3 mV near 14.2–14.4 nm | read from Fig. 2O | yes; wording narrowed to periods near 14 nm |
| D-06 | 20 V changes D by about 0.1 V/nm | 0.13 V/nm | D = CV/(2ε0), 300 nm SiO2 (assumed) | yes |

Figure readings checked: Fig. 5A, B, E, F (corrugations at 1.3 degrees at least as large as at 0.3 degrees: holds); Fig. 5C, G; Fig. 5 axis extents (about 69 × 40 nm and 15.6 × 9.1 nm, i.e. rhombi about 46 and 10.5 nm on a side); Fig. 2D and 2I; Fig. 2O; Fig. 4B against Fig. 2D; Fig. 4D–F; Fig. 3B, D.

## 3. Quotations

`build_claims.py --paper`: of 44 claim texts, 38 matched exactly, 6 as words only (B-02, B-07, C-03, C-04, F-03, G-04), none were missing. The one among these carrying a Major finding (F-03) agrees with the paper by eye. Other quotations inside blocks were not all matched mechanically.

## 4. Consistency

`claims.json` was rebuilt from the blocks. The only change of value is B-02's severity, applied to the block, the synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-09 | The model is only an attribution; it gives meV-scale variation at small angle | yes, I-1 | none (Critical kept: no narrower form is established while the cell, size, pattern and angle dependence are open) | — |
| A-03, A-04 | The degeneracy is the textbook single-particle picture | yes, A-03 | none | — |
| B-02 | Empty-band modulation is also shown by maps and remote bands; the line is too short to show a return | no | severity lowered, Major to Minor | Fig. 4D–F and pp. 6–7 (moiré contrast at empty filling, device B3); Fig. 2J (site-dependent remote band). The conclusion that modulation exists at both fillings survives |
| B-06, B-08, D-05, E-05 | A local potential offset implies a filling order | yes, I-2 | none | — |
| C-02 | The series covers 7.7–14.4 nm | yes, I-4 | none | — |
| C-05, G-01, G-02 | Only a correlation is claimed ("strongly suggests") | yes, I-3 | none | — |
| F-01 | Fig. 5 shows different patterns at the two angles | yes, F-01 | none | — |
| F-02 | Fig. 5G returns zero | yes, F-02 | none | — |
| F-03 | A substrate potential is present at all angles | yes, I-1 | none | — |
| F-07 | Screening may be partial | yes, F-07 | none | — |
| F-08, G-03 | The HF result stands for the side observed in transport | yes, I-6 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Missed in the review: Fig. 5 cell sizes do not match RG/hBN moiré periods | Added | group_F.md, 06_synthesis.md | F-01, F-08, F-09 | no |
| 2 | B-02 rated Major although Fig. 4D–F carries the empty-band point; the block implied a return should have appeared within a 22 nm line | Severity to Minor; wording fixed; main problem I-6 removed, old I-7 renumbered I-6 | group_B.md, 06_synthesis.md | B-02 | verdict no; severity Major to Minor |
| 3 | I-3 read "only below 0.66 degrees" and did not say the 9.9 nm device is pentalayer | Reworded | 06_synthesis.md | C-05 | no |
| 4 | Site-dependent tip gating attributed to C-013, which says only that the tip acts as a local gate | Reworded as this review's inference | group_B.md | B-01, B-06 | no |
| 5 | Reference years missing | Added | citations.json | — | no |
| 6 | Related calculation in C-009 (a C = 1 band on the moiré-proximal side) not mentioned | Added | group_G.md, citations.json | G-03 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
