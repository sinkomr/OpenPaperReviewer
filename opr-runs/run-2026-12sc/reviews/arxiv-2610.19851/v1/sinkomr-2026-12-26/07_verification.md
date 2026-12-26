# Verification log

Done in a fresh context: yes
Web access: yes

Scope note: record lookups were run live for all entries. Source quotations were matched mechanically against the text copies downloaded earlier in this run; no source was fetched again. The review's fitting scripts (not part of this folder) were rerun and checked.

## 1. Sources

No source has the result error or could not open in the sense of a wrong record. The record lookup matched 15 of 15 entries; shortened or formula-bearing titles were compared by hand.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-011, C-012 (10 sources). Not opened beyond the record, and marked unverified: C-013, C-014, C-015, C-016. C-007 stays unverified: the preprint was read, the published text was not reached.

Sources behind the Major findings (C-001, C-003, C-004, C-005) were checked in their preprint text for the statement attached to them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 table, x / y / z | rms 0.0052 / 0.0016 / 0.0055 with the listed Ω, Γ, Z | same | scripts rerun; five starting points give the same minima | yes |
| D-02 table, s-wave | 1.765, 0.428, 0.356, rms 0.0008 | same | rerun; 3D s-wave also 0.0008 | yes |
| 05_methods, best normal | θ = 90°, φ = 90°, 0.0013 and 0.0016 | same | 15-entry scan rerun | yes |
| 05_methods, grid convergence | 0.00001 | up to 0.00004 (x) | 24 against 40 points | no, corrected |
| D-02, asymmetry, max residual, up to 3.5 mV | 0.0014, 0.004, 0.0096 and 0.0082 | 0.00142, 0.0037, 0.0096, 0.0082 | rerun | yes |
| Appendix C, code against paper's curves | rms 0.0005 (s), 0.003 (nodal) | 0.0005; 0.0029 (x), 0.0033 (z) | nodal residual is a nearly constant offset of about 0.003; removing it gives 0.0052, 0.0015, 0.0058 | yes |
| C-01 refit, three windows | Δ 1.75–1.77 meV, Γ 0.42–0.43 meV, Z 0.36 | same | rerun | yes |
| Gap form | gap along the normal 0.55Ω (x), 1.45Ω (y) | same | sin 90° ∓ 0.45 | yes |
| C-06, onset voltages | 2.4 mV and 0.3 mV | 2.4 and 0.29 mV | 0.19 mA / 0.079 S; 0.019 mA / 0.066 S; Ic read from Fig. 7b | yes |
| C-06, size near onset | order 1% of RN | not derivable | dip depth is about 9% at 4.37 K and does not fix the value near onset | no, removed |
| C-04 | 5.19, ±0.22, 5.07, 5.03–5.42 | 5.19, 0.22, 5.07, 5.03, 5.42 | 2Δ/(0.0861733 T) | yes |
| C-03 | about 1.87 meV; BCS fraction 0.94 | 1.85–1.88; 0.943 | Eq. 2 at 4.37 K | yes |
| C-02, C-05 | 0.08 meV below; curve 1.70 at 5.06 K | 0.08; 1.697 | Eq. 2 | yes |
| E-01 | 4.28, 4.37 | 4.28, 4.37 | 2Δ/(kB 8.4 K) | yes |
| A-01 | ρ 12.9 g/cm³, −6.2×10⁻³ | 12.97, −6.14×10⁻³ | a = 5.7927, c = 5.3729 Å, Z = 2 | no, corrected |
| A-05 | about 4 nm | 4.3 nm | 7×10⁻⁸ Ω m / 16.4 Ω | yes |
| B-02 | Vdip/RN ≈ 0.2, 0.4, 0.3, 1.4 mA | 0.21, 0.45, 0.29, 1.4 | Fig. 2 | yes |

## 3. Quotations

All 23 claim texts were matched by script: 14 exactly, 3 as words only, 6 not found because of the two-column layout. The six (B-02, C-05, C-06, C-07, D-01, D-02) and the three word-only matches (A-03, B-05, E-02) were checked by hand against the text and page images: verbatim and correctly located. The quotations in synthesis issue I-1 are verbatim.

## 4. Consistency

`claims.json` was built from the registry and the blocks. No difference in verdict, severity or confidence against the synthesis table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Major) | A sign-changing gap would give a zero-bias peak at tilted interfaces; soft contacts sample many | no | answered with evidence: five tilted normals at Z = 0.33 keep a zero-bias value below the maxima; severity kept | — |
| D-02 (Major) | The paper says the direction is unknown and that oriented facets are needed (p.2, p.10) | no | answered: the conclusions still state incompatibility, so the caveat does not cover them; severity kept | — |
| D-02 (Major) | PC1 and PC2 give the same gap, unlikely for an anisotropic gap on random facets | no | answered: facets are not stated, and only PC2 was tested against the nodal form; noted in the block and I-1; severity kept | — |
| D-02 (Major) | A y normal is a special choice | partly | answered: a = b, so x and y are both in-plane directions, and several neighbouring normals also fit closely | — |
| D-03 (Major) | The sentence is hedged ("does not appear compatible") | yes | none: the reason given, wider spectra, holds only for the directions tried | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Grid convergence overstated | 0.00004 | 05_methods.md | D-02, D-03 | no |
| 2 | Offset of the nodal code, 3D s-wave check and near-y normals not reported | added | 05_methods.md, group_D.md, 06_synthesis.md | D-02 | no |
| 3 | Γ and Z "equal to" the s-wave values | "close to" | group_D.md | D-03 | no |
| 4 | Unsupported "order 1% of RN" | removed; paper's own onset criterion added | group_C.md | C-06 | no |
| 5 | 8.35 K label not connected to the Fig. 5b band (8.3, 8.4 K) | explained; summary reworded | group_A.md, 06_synthesis.md | A-02 | no |
| 6 | Density and susceptibility slightly off | 13.0, −6.1×10⁻³ | group_A.md | A-01 | no |
| 7 | Replies on tetragonal axes, stated limitation, PC1/PC2 and tilted normals missing | added | group_D.md, 06_synthesis.md | D-01, D-02 | no |
| 8 | Recorded quotations did not show the statement cited (C-005) or only part of it (C-001, C-003, C-009); two titles truncated | replaced or completed | citations.json | C-04, D-02, E-01, A-05 | no |
| 9 | Empty "Blocked by" line in D-02 made claims.json list a citation as a blocking claim | line removed, claims.json rebuilt | group_D.md, claims.json | D-02 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (published ref. [11]; E-02, Cannot Evaluate); C-013 and C-016 (general condition for a zero-bias peak, background in D-01, whose verdict rests on Fig. 8); C-014 (dip mechanism, B-03 and checklist item P-19); C-015 (checklist item P-16). No Critical or Major verdict depends on an unverified source.
