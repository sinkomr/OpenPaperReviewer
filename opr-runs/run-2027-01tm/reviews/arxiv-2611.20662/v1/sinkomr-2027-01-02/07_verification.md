# Verification log

Done in a fresh context: yes
Web access: yes (some hosts refused by the network policy; those lookups are recorded as failed)

## 1. Sources

No source was found in error.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Ritter et al. 2010 | metadata | could not open | none | stays unverified; A-03 and A-04 verdicts do not rest on it |
| C-014 | Legvold 1980 (book) | none | could not open | none | stays unverified; no statement rests on its content |

Valid: C-001 to C-011 and C-013 (12 sources). Record lookup: 13 identifiers match (first author and year); C-014 has none. Titles in citations.json were set from the records. Corrections on C-006 and C-007 are author corrections.

Quotations were matched against the downloaded copies for C-001, C-002, C-003, C-006, C-007, C-008, C-010, C-011 and (preprint wording of the 613 value) C-004; the C-013 abstract was opened in this phase; for C-005 and C-009 the Phase 4 abstract quotation and URL were accepted. C-006: the text has no anomalous Hall angle, as G-14 says. C-013 had no quotation from earlier phases, so it was opened and an open copy searched for (none found).

Reference-list records looked up only for triage in Phase 1 (for example [16], [45]) support no statement of the review and have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| G-09 shear test | ΔN 0.41; rms 0.2, max 0.4 µΩ cm | 0.41; 0.21, 0.39 | reran shear.py on the Fig. 6a crop, 0.05-1 T | yes |
| G-09 µ0Ms | 0.44 T | 0.437 T | µ0 × 7.8 µB / 208 Å^3 | yes |
| G-09 ratio | 0.32-0.41, 25-65 K | 0.32-0.41 | Fig. 6b peaks / Fig. 4 inset ρA (65 K interpolated) | yes |
| G-10 peak at 50 K | 3.9; 3.4 at 65 K | same | Fig. 6b seen again | yes |
| D-06 field | about 26 T | 26 T | 3.9e-8 Ω m / 1.5e-9 m^3/C | yes |
| D-05 | 9.5e-3 | 0.0095-0.0100 | 0.35 / (3.33 or 3.27)^3 | yes |
| D-05, Fig. S6c | two moment directions | two | figure seen again | yes |
| A-09 | about 12 J/mol-K at TC | about 12 | Fig. S3 seen again at 72 K | yes |
| G-05 | 990; about 900, 1350 S/cm | 996; 909, 1326 | least squares on six re-read Fig. 5c points and subsets | yes, within reading |
| G-05 pointwise | 1030-1510 S/cm | 1035-1514 | ρA / ρxx^2 | yes |
| E-02 | 16 and 8 unpaired | 16, 8 | reran weyl.py (two-fold) | yes |
| E-06 | 500, about 1100 S/cm | 1109 | sqrt(990^2 + 500^2) | yes |
| E-07 | about 20 times | 18.6 | 4.65e21 / 2.5e20 | yes |
| A-05 | 3.75 µB | 3.755 | 2.828 sqrt(170/24.1/4) | yes |
| A-10 | 24.1 states/eV | 24.1 | 3γ/(πkB)^2 | yes |
| G-02 | 6.4-fold | 6.4 | 25 / 3.9 | yes |
| G-04 | 0.42 µΩ cm | 0.42 | 0.024 × 17.6 | yes |
| G-06 | 4.1 S/cm | 4.12 | (e^2/ha) × 0.01 | yes |

## 3. Quotations

All claim texts in the registry were matched mechanically by build_claims.py against the plain text of the paper; its result is given in section 4. The sentences behind D-06, G-10 and E-06 were also read in place (pp. 10 and 15, Sec. V).

Of 49 claim texts, 27 matched exactly, 14 as words only and 8 were not found, all because of symbols, superscripts or line breaks. Checked by hand against the text: A-05, B-02, D-02, D-03, E-05, E-07, F-01, F-02, G-03, G-05, G-09, G-10 agree in wording and location; D-07 differs only by the hyphen lost in "nearest-neighbor". Words-only matches not checked by hand (none Critical): A-01, A-02, A-09, B-01, E-01, G-02, G-11, G-14, G-15.

## 4. Consistency

claims.json was built from the registry and the verdict blocks. The synthesis Appendix A was compared with it field by field (verdict, severity, confidence): no differences in 49 claims. Appendix B held an unfilled placeholder and now lists the citations table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| G-09 | A bar and a separate M sample need not differ much in shape; ΔN is only fitted | yes (block, I-1); the block Summary overstated it | none to the verdict; Summary reworded. Critical: headline, Unsupported | — |
| D-06 | p. 10 says this is not a direct evaluation, only a microscopic basis | partly | answered with evidence (block and I-2). Abstract and Sec. V drop the caveat; Critical stands | — |
| A-04 | DFT and the cited neutron study support canting | yes | none | — |
| B-02 | Overlapping bands would give T^2; DFT shows a gapped channel | partly | answered in block; DFT is not experimental evidence. Major stands | — |
| G-05 | TYJ is standard and the fit gives 990 | yes | none | — |
| G-10 | "Low-temperature regime" includes 25-70 K; residual is large at 40 K | yes: text ties it to departure from the FM state and to correlations below TSR, yet it is larger above | none | — |
| D-01 | [001] is the lowest of the values computed | yes: symmetry makes them equal | none; Major kept because the spread bears on D-04 | — |
| D-02, E-01 | DFT shows a suppressed minority channel and Weyl crossings | yes | none | — |
| D-04 | pp. 9-11 call the states close and competing | yes; abstract and Sec. V say preferred | none | — |
| D-05 | Fig. S6c is schematic; the chirality is finite and called local | yes | none | — |
| E-03 | Fig. 10 shows node projections | yes: they cannot be counted | none | — |
| E-06 | p. 15: the measured density fixes the filling independently | yes: density varies with temperature; one component | none | — |
| E-07 | The intrinsic reading also rests on scaling | yes (G-05, G-06) | none; the stated inference itself still needs narrowing | — |
| F-01 | The momentum-space half stands | yes | none | — |

No verdict or severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | G-09 Summary asserted a demagnetization mismatch as shown | reworded to a fitted shift that reproduces most of the residual | group_G.md, claims.json | G-09 | no |
| 2 | The paper's p. 10 caveat was not answered under D-06 | added | group_D.md, 06_synthesis.md | D-06 | no |
| 3 | The T^2 argument of the cited theory was not answered | added | group_B.md | B-02 | no |
| 4 | Appendix B placeholder | filled | 06_synthesis.md | none | no |
| 5 | [54] and [58] not listed among limits | added | 06_synthesis.md | G-11, D-03 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (Ritter): the paper's description of the earlier neutron result, repeated under A-03 and A-04 as the paper's description. C-014 (Legvold): the previously simulated 3.27 µB quoted in the D-03 claim text; no finding rests on it.
