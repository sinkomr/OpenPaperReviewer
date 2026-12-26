# Verification log

Done in a fresh context: yes
Web access: yes (the record lookup script ran; sources were re-read from the copies downloaded in this run)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Whangbo et al. 2004 | metadata | could not open (HTTP 403 in Phase 4; no open copy) | none | stays unverified; B-07 rests on C-003 at Medium confidence |
| C-009 | OPARA data deposit | none | could not open (no registry record) | none | stays unverified; reported under E-06 |
| C-010 | ILL data deposit | metadata | could not open (landing host unreachable) | none | stays unverified; reported under E-06 |
| C-011 | Rousse et al. 2002 | metadata | could not open | none | stays unverified; C-01 rests on the account in C-003 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). The full text of C-001 and C-004, on which the finding on C-06 and the D-04 point rest, was checked at the passages used (Boventer Eqs. 2-3; Gitgeatpong introduction and fitted D1a). Quotations of C-001 to C-007 were matched against the source text; C-002 and C-003 by hand, because of hyphenation.

The record lookup confirms the other identifiers. C-009 and C-010 are "not found" in the registry the script queries.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1 | H_E = 3.15 meV; H_a = 17.4 µeV; 0.33 meV | 3.15; 17.4; 0.331 | 2 × 2.5 × 0.630; 2 × 2.5 × 4.34 × 0.8; sqrt(2 × 3.15 × 0.0174) | yes |
| I-1 table | zone-centre branches for no D, computed axis (both signs), axis along a | 0.405/0.527, 0.400/0.417, 0.410/0.618, 0.524/0.623 | independent linearised equations of motion, same geometry and dipole sums | yes |
| Methods, Topic 1 | J1-J5 and J11 distances | 4.809, 5.163, 5.522, 6.280, 6.311, 9.394 Å | from the reconstructed cell | yes |
| Methods, Topic 1 | dipole sum | Ewald and damped direct sum agree to 2% of the largest element at (0 1/2 1/2) | | yes |
| D-04 | max E(q) - E(-q) = 15 µeV | 14.9 | random search plus local optimisation | yes |
| B-02 | offsets 0.03-0.04 meV | 0.030-0.047 | Fig. 2 annotations, calculated minus measured, eight peaks | no, corrected |
| C-05 | 66% of anisotropy energy | 66% | (3.5/4.3)² | yes |
| C-08 | total splitting 26 µeV | 26 | 6 × 4.34 | yes |
| C-09 | below 1 µeV | 0.76 µeV | θ = 0.024/5; sqrt(0.6² + 0.030²) - 0.6 | yes |

The spin-flop fields in the I-1 table were not recomputed independently; the reviewer's scripts were read and their Hamiltonian normalisation (each bond once, g²µ0µB²/4π dipole prefactor, 1 - 1/2S anisotropy factor) is consistent. They also match Δ/gµB.

## 3. Quotations

All 33 claim texts were matched against the plain text of the paper: 23 exactly, 7 as words only, 3 not found. The three not found (A-01, A-04, B-09) were checked by hand and are verbatim apart from hyphenation and fraction layout. The words-only matches C-03, C-04, C-05, D-04 and E-03 were checked by hand for their numbers.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table rows for C-05, C-06, C-08 and D-04 were changed to match the blocks. The headline table row for C-05 was changed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 | The 80% is stated as a share of the spin-flop field, which is correct, and dipoles remain predominant as a share of energy; the rest is openly unexplained | no | verdict lowered from Partially Supported (Major) to Supported | p. 4: "about 80% of the observed spin-flop field" and "The ∼0.8 T discrepancy requires an additional anisotropy contribution". At about 66% (energy) dipoles are still the larger part, and with D of the computed size along a they are about 60% |
| C-06 | "Negligible" means negligible as the missing anisotropy; the SM says "an unlikely origin" and the text says D "would, if anything, slightly lower the spin gap" | partly | verdict changed from Contradicted to Partially Supported; severity kept Major; confidence Medium | p. 4 and SM p. 11 give the narrower statement, which holds for the computed axis read as easy. Severity kept: the term is left out of the model, and read as easy it widens the zone-centre discrepancy that the gap statement (C-02) calls minor |
| D-04 | It is a conditional outlook ("would"), and the paper's fit errors of 3-5 µeV are smaller than the 15 µeV effect | partly | severity lowered from Major to Minor; verdict unchanged | p. 4: the conclusion of the paragraph, that the nonreciprocity is "intrinsic and switchable by domain selection", rests on the model result (D-02, Supported), not on observability; the statement is not in the abstract. It needs the size of the effect stated |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-05 faulted the paper for a field ratio that the paper states as a field ratio | Supported; energy-share note moved to the minor points | group_C, synthesis | C-05 | yes |
| 2 | "Contradicted" ignored the context of "negligible" | Partially Supported with the narrower statement; I-1 rewritten; sign-convention cases shown | group_C, synthesis, ref_32 | C-06 | yes |
| 3 | "Total zero-field splitting" is a wording slip, not a contradiction of a result | Partially Supported, Cosmetic | group_C, synthesis | C-08 | yes |
| 4 | D-04 rated Major for an outlook statement | Minor; former I-2 moved to the minor points | group_D, synthesis, ref_19 | D-04 | no (severity) |
| 5 | Half-integer offsets given as 0.03-0.04 meV | 0.03-0.05 meV | group_B, synthesis | B-02 | no |
| 6 | "Five points" for eight annotated peaks | "four high and four low points" | group_A | A-04 | no |
| 7 | C-003 quotation was the first half of a conditional sentence; C-001 quotation was cut before "easy-axis anisotropy" | replaced with complete statements | citations.json, ref_9 | D-03, C-06 | no |
| 8 | C-002 carried the preprint identifier against the journal year | journal DOI given; note records that the arXiv version was read | citations.json | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (agreement with spin-dimer analysis, B-07), C-009 and C-010 (data availability, E-06), C-011 (moment direction from neutron diffraction, C-01, through C-003). No Major finding rests on an unverified source.
