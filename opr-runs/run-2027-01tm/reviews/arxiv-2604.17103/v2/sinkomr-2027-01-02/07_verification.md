# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 15 of 15 records match. The titles of C-006 and C-014 contain MathML in the record and were compared by hand. Every recorded quotation was found in the local copy of its source by a text match. Publisher versions were not opened; preprints were used where `citations.json` says so.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Avers et al., arXiv:2402.14006 | full_text | error | unsupported | patch: synthesis I-5 no longer attributes perpendicular anisotropy on crystals to it; quotation replaced |
| C-008 | Hori et al. | metadata | could not open | — | stays unverified (Phase 4 search log kept) |
| C-012 | Glushkov et al. | metadata | could not open | — | stays unverified; B-02 rests on the paper's two descriptions |
| C-014 | Porter et al. | metadata | could not open | — | stays unverified; F-02 rests on C-011 and units |
| C-015 | Paschen et al. | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009, C-011, C-013 (10 sources). C-004 (σ_∥ − σ_⊥ > 0), C-007 (no arcs near E_F), C-001 (surface state not Weyl; ferromagnetic, out of plane), C-011 (σ_xy set by node separation; zero under time-reversal symmetry) and C-002 (Berry phase linked to polarisation) were re-read at the relevant passages.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, E-03: ρ at 0.8 T, φ = 0° and 90° | 6.748, 6.741 mΩ·cm | 6.7477, 6.7404 | pixel reading of Fig. 4a | yes |
| E-03: offset referenced to a common zero | ≈ +6 µΩ·cm | 5.8 at 0.7 T | Fig. 4b: −8.9 − (−14.7) | yes; zero-field readings differ by about 2.6, now stated |
| E-03: same, each curve's own zero | added | −12 (0°), −17 (90°) µΩ·cm at 0.8 T | 6.7599→6.7477; 6.7573→6.7404 | sign unchanged |
| F-02 | 0.36 | 0.361 | 14e-6 / 3.874e-5 | yes |
| F-02 | 5.6×10⁻³ nm⁻¹; 0.0025; 145× | 5.56×10⁻³; 0.00249; 145 | 0.361/65 nm; × 0.447 nm; 0.361/0.00249 | yes |
| F-02: a | 0.447 nm | 0.447 | (210) at 45.3°, Cu Kα: d = 2.000 Å, × √5 | yes |
| D-01, C-07 | 12.7 µS at 1.7 K | 12.7 | 145e-6/(8.6e-3)² × 6.5e-6 | yes |
| D-04 | ≈135 and ≈2 µS | ≈130 and 2.0 | 0.0205/12.6²; 66/5700² | yes, within stated ±30% |
| E-07 | 6.76 against 4.5 mΩ·cm | 4.5 | Fig. 2a marker; also Fig. 3d: 6.5e-6/1.45e-3 | yes |
| I-6, D-02 | 5 mA matches the film near 40 K | ≈42 K | Fig. 2d at ρ_xy = 44 µΩ·cm | yes |
| B-04 | 8.58 mΩ·cm at 1.7 K | 8.57 | 1/(209.6 − 101.7·1.7^−0.168) | yes |
| B-06 | a = b/2.6 gives 1.26 | a = b/3.1 | (1+r)/√(1+r²) = 1.26 | no; corrected |
| E-06 | 2.6×10³, 4×10⁵ A/cm² | 2564, 3.7×10⁵ | 5 mA/(0.3 cm × 65 nm or 0.447 nm) | yes |
| C-02 | factor ≈1800 | 1812 | 145/0.08 | yes |

Sign and angle convention: Figs. 1c and S1e and the Fig. 1 caption define φ from the current, so φ = 0° is B ∥ I. The ρ_xx anisotropy needs no other convention. The planar Hall sign depends on lead polarity and rotation sense, which the paper does not state.

## 3. Quotations

All 36 claim texts were matched against the extracted text: 16 exactly, 17 on words only (symbols lost in extraction), 3 not found (B-07, E-02, F-02). The three were found by hand across line breaks and symbols. The Critical and Major claim texts matched on words only were checked by hand. Source quotations: all found.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table, group summaries and issue headings were updated for D-02 and E-07.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 | Planar Hall sign (negative at 45°) is that of the anomaly; the AMR zero may be off; ρ falls with B ∥ I | partly | answered with evidence; stays Contradicted, Critical | — |
| F-01 | Nodes exist away from E_F (p. 9 asks how to bring E_F to them) | no | answered with evidence; stays Contradicted, Critical | — |
| F-02 | 0.36 holds for one atomic conducting layer (p. 8) | no | answered with evidence; stays Contradicted, Critical | — |
| C-06 | No AHE parameter follows M (p. 9); coercivities differ | partly | answered; stays Unsupported, Major | — |
| D-02 | The claim is about σ_xy, and Fig. 3d shows the three currents agree | no | verdict raised to Supported, severity removed (was Partially Supported, Major) | Fig. 3d and p. 8: σ_AHE ≈ 14 µS at all three currents, so the claim holds as written; the change in ρ_xy at fixed nominal temperature is carried under E-07 |
| D-03 | Films of different disorder share one sheet Hall conductance | no | answered; stays Partially Supported, Major | — |
| D-04 | Eight decades collapse onto ρ_xx²; off-stoichiometry exclusions are stated | partly | wording on amorphous points narrowed; stays Major | — |
| D-05 | Collapse in sheet but not bulk units over 10 nm to 1 mm | no | answered; stays Major | — |
| E-05 | The paper calls for further study of the exotic scaling (pp. 8–9) | no | answered: the caveat concerns origin, not existence; stays Major | — |
| E-07 | Second cryostat and holder (pp. 19–20) could rescale ρ while 43 K is right | no | verdict lowered from Contradicted to Unsupported, confidence Medium; severity stays Major (the temperature and power law still need evidence) | SI pp. 19–20: a different set-up is described, so the mismatch does not by itself refute 43 K; it leaves it unshown |
| F-04 | Hedged "to the best of our knowledge"; [7] already invokes a Zak phase | yes, in F-04 | none; the predicted quantity differs | — |

No severity was lowered apart from the removal under D-02, which follows its verdict.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 judged against ρ_xy, but the claim concerns σ_xy | Supported; heating note moved to E-07 and I-6 | group_D, synthesis, claims.json | D-02 | yes |
| 2 | E-07 Contradicted although a second set-up could explain the mismatch | Unsupported, with the reply and Fig. 3d's pairing added | group_E, synthesis, claims.json | E-07 | yes |
| 3 | PHE sign and zero-field offset not addressed | added to E-03 and I-1 | group_E, synthesis | E-03 | no |
| 4 | Authors' replies missing | added to C-06, D-03, D-05, E-05, F-01, F-02 and I-2 | group_C, D, E, F, synthesis | as listed | no |
| 5 | Amorphous-point criticism did not separate the paper's stated exclusion | reworded | group_D, synthesis | D-04 | no |
| 6 | C-010 credited with perpendicular anisotropy on crystals | reworded; source marked corrected | synthesis, citations.json | C-06 | no |
| 7 | B-06 ratio wrong | b/2.6 changed to about b/3.1 | group_B | B-06 | no |
| 8 | Blocked-by on claims that also fail on their own | lines removed (registry dependencies kept) | group_E, group_F, claims.json | E-05, F-03, F-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was in error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Hori et al.; Fig. 3 MBE data as the paper states them), C-012 (Glushkov et al.; crystal data in Fig. 3 and the gap attributed to [23]), C-014 (Porter et al.; the paper's citation of the Weyl formula), C-015 (Paschen et al.; crystal values and negative AHE in crystals).
