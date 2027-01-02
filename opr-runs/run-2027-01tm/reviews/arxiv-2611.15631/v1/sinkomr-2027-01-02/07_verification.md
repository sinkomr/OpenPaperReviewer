# Verification log

Done in a fresh context: yes
Web access: yes (record lookup by identifier; source [21] was read from the copy saved in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Vladimirova et al. 2023, paper's [19] | metadata | could not open | – | left unverified; no verdict rests on it |
| C-005 | Frolov et al. 2020, paper's [17] | metadata | record only | – | added: the review quotes its record (volume 14) but had no table entry |

Valid: C-001, C-002, C-003 (3 sources). All five records match in the identifier lookup (C-003: title compared by hand, it differs only in subscript markup). C-001, on which D-07 and E-01 lean, was searched in its full text: the ~50 meV gap (PBE), the ~50 meV inversion (HSE), the parity indices (000;1) and the Dirac point 290 meV above E_F are there. C-002 and C-003 were checked against the recorded abstract quotations, not reopened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-07, A-08: α | 0.41, 0.32 | 0.408, 0.322 | (0.699−0.294)/0.993; (0.674−0.346)/1.020 | yes |
| A-08: σ(α) | 0.023, 0.025 | 0.023, 0.025 | √((2b σa/s²)² + (2a σb/s²)²), s = a + b | yes |
| D-11: hole-density ratio | 4.3 | 4.27 | 28.6/6.7 | yes |
| B-02: holes from excess Ge | 1.4–1.8 × 10^20 cm^-3 | 1.4–1.8 × 10^20 | (0.04 to 0.05)/277×10^-24 cm^3 | yes |
| B-03: p, µ at 10.5 K | 6.3 × 10^19, 115 | 6.3 × 10^19, 115 | R_H = 3.1×10^-3 × 32×10^-6; 1/(eR_H); R_H/ρ | yes |
| D-08: extrapolated zero | 0.42–0.54 | 0.42, 0.54 | lines through (0.75, 0.128), (0.5, 0.03) and (0.41, 0.10), (0.5, 0.03) | yes |
| D-03: Δ_I, Δ_II from Fig. 2a | 0.64, 0.24 eV | 0.63, 0.24 | a guide extrapolated to Γ (−0.11 eV binding); b1 0.52 and 0.28 | yes |

Figure readings rechecked on new renderings: Fig. 5a–g (all six α at Γ and Z; the Γ and Z labels of panel g are interchanged relative to a–f, and Fig. 4 gives the same Γ value at both of its Γ points); Fig. 2S(a,b); Fig. 2a; Fig. 3a (projected gap about 0.10 eV) and the placement of the overlays.

## 3. Quotations

All 43 claim texts were matched against the unwrapped text: 33 exact, 6 on words only (C-02, C-05, C-07, D-05, E-01, E-07: symbols), 4 not found (C-01: ellipsis; D-02, D-04, E-03: words hyphenated across lines). C-01, D-02, D-04, E-01, E-03 and D-05 were checked by hand against the text or page images and are verbatim apart from these.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; `build_claims.py` reports no problems. Counts and the appendix were updated for D-03 and D-05.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | A shift is expected for p-doped crystals; the upper bands do resemble the calculation | in part | wording added to the block; kept | — |
| D-03 | The definitions or legend are mislabelled and the points still agree | in part | verdict lowered (Contradicted to Unsupported) | Fig. 2S(b): calculated and measured points do agree as plotted; the defect is what the quantities are, so agreement is unshown, not disproved. Severity stays Major |
| D-05 | Signed as an inverted gap, the Z value grows steadily from negative to positive; p.7 says inversion reaches Z only later | no | answered in the block; severity lowered (Major to Minor) | §5, p.7, Fu–Kane paragraph ("first at Γ alone") and the conclusion (enlargement below α ≈ 0.5): correcting the sentence leaves the conclusions standing. Verdict stays, as Fig. 5g shows the gap size falling |
| D-07 | 50 meV in [21] is also narrow; "several meV" is the local avoided crossing | in part | none: a headline claim whose value lacks stated convergence | — |
| D-08 | The path gap is positive at every α; same irreducible representation gives an anticrossing; Wannier results give one class | yes | evidence added (ordering at Z flips; Fig. 3a gap) | — |
| D-11 | The differences are called small and Fig. 2S(b) follows the calculated trend | yes | none (differences are within about the error bars) | — |
| E-01 | Standard calculation; ordered case confirmed by [21] | yes | none | — |
| E-05 | The class comes from Wannier centres independently (§4, p.5) | yes: those results are not shown | none | — |
| E-06 | Fig. 4 shows M1 weight at the gap edges | yes | none | — |
| E-09 | The abstract says photoemission and calculations together | yes | none | — |
| E-10 | The conclusion words it as "suggests" | yes: the abstract does not | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 rated Contradicted although the data do not disprove agreement | Unsupported; summary and synthesis reworded | group_D, 06, claims | D-03 | yes |
| 2 | D-05 omitted the signed-gap reading; Major overstated | defence added; Minor; removed from the I-2 heading, listed under minor points | group_D, 06, claims | D-05 | severity only |
| 3 | "Blocked by" used for claims that fail on their own grounds, two of them on Supported claims (B-04, E-05) | lines removed; dependencies remain in `depends_on` | group_A–E, claims | A-09, A-10, B-04, C-06, D-11, E-02, E-05, E-07, E-09, E-10 | no |
| 4 | E-05 stated an averaged disorder model as fact | made conditional | group_E | E-05 | no |
| 5 | E-07 fix implied [21] was not cited | reworded | group_E | E-07 | no |
| 6 | D-02, D-04, D-08 missed a qualification or supporting observation | added | group_D, 06 | D-02, D-04, D-08 | no |
| 7 | [17] record used without a table entry | C-005 added | citations, 06 | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 ([19]), only the statement that it could not be read; C-005 ([17]), only the note on its volume number.
