# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Van Hove, Phys. Rev. 89, 1189 (1953) | metadata | could not open | none | kept as unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-011, C-012 (10 sources). All 11 records match (`verify_citations.py`). The recorded quotations were found in the downloaded copies; published versions were not opened. The id C-010 is not used. P-22 and P-23 name C-012, P-24 names C-001, P-25 names C-011; P-26 is marked as unverified reviewer judgement. The reference-triage record checks concern the paper's own list and support no statement beyond record matching.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, B-09 | {2-8} (0;000); {10,12} (1;000); {14,16} (0;000); {10-16} (1;000) | same | parity products from Table I; ν0 = Γ·X³·L·F³, νi = L·F | yes |
| B-08 | every row's own parities nontrivial, band 8 (1;111) | same | same formula per row; L ≠ F on all eight rows | yes |
| A-02, B-04 | \|∇E\| = 0.50\|t\|a at U, K; 0 at L | same; transverse curvatures of opposite sign (−1.21, +0.25 and −0.25, +1.21) | nearest-neighbour model, finite differences | yes; the sign result led to correction 1 |
| I-2, C-06 | marker rows 0.38-2.47 eV in Fig. 2f; extra row 0.07 eV in Fig. 2g | 0.40, 0.91, 1.45, 1.83, 2.45; extra 0.08 | 600 dpi render | yes, within 0.03 eV |
| C-06 | 0.26 eV from band 16 | 0.26 | 0.38 − 0.12 | yes |
| D-07 | overlays about 0.2 eV deeper at L | 0.21 | 3.22 − 3.01 | yes |
| C-08 | k_B T_c ≈ 0.4 meV | 0.39 meV | 0.0862 meV/K × 4.5 K | yes |
| D-03 | shift about one seventh of width | 0.14 | 0.07 / 0.5 | yes |

## 3. Quotations

All 38 claim texts were matched against the paper's text: 36 exact, 2 as words only (C-01 and D-01, which contain symbols or an ellipsis), none missing. The short quotations used in the defence arguments ("a noncritical SP", "only band 8 is trivial", "for the occupied bands", "is supported by") were checked against the text.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the corrections; verdicts, severities and confidences match the synthesis table. Blocked-by entries were removed from B-09, C-07, C-08, E-02 and E-03, which do not fail only because of the claim they named.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-09 (Critical) | rows 12 and 16 are (1;000), so the gap above U16-K16 is nontrivial; SM §5 | no | answered with evidence: conditional on an unshown gap, and the L4-W4 bridge in the title and conclusion (iii) stays trivial | — |
| C-06 (Critical) | Fig. 2g markers at 0.07 eV are fits (SM §9); Fig. 2h has a shoulder there | partly | answered with evidence; Critical kept, confidence Medium | — |
| A-02 | p. 7 calls such a point noncritical; ref. [62] calls K an in-plane saddle | no | verdict lowered to Partially Supported, Minor | p. 7, last paragraph before the implications; p. 3 definition. L and W carry the type-I/II conclusions |
| B-04 | same | no | verdict lowered to Partially Supported, Minor | same; conclusion (ii) stands with L and W |
| B-05 | hedged by "might"; only an enhancement is concluded | no | severity lowered to Minor (verdict kept) | abstract and conclusion (pp. 2, 8) claim an enhancement, not a logarithm; p. 3 says 3D saddle points typically give no divergence |
| B-02 | Fig. 1e purple arrow and Fig. 1f hump share an energy | yes | none; Major | — |
| B-08 | the indices are for filled bands, as "occupied bands" and the table header say | partly | answered; confidence Medium; Major (input to B-09) | — |
| B-11 | SOC visibly changes the flat segments (Fig. 1c,d) | yes | severity lowered to Minor | conclusion (pp. 2, 8) claims no necessity of topology, so it stands without "essential" |
| C-04 | paper says "reasonably" and notes differences at 1.0 eV | yes | none; Major, as the identification needs the evidence | — |
| C-07 | a peak cut by the Fermi edge looks like a shoulder | yes | none: the curve is level through the predicted 0.12 eV | — |
| D-02 | L is a TRIM point, so opposite curvature (D-01, Supported) is a saddle | no | verdict changed to Supported | Fig. 3c3, d3 and p. 7: smooth opposite trends; zero gradient at L by symmetry. Errors and k_z remain unstated |
| D-03 | the paper says only "supported by"; both trends have the calculated sense; W has no linear term | no | verdict changed to Supported | Fig. 3e3, f3 and p. 7. The W-U shift is marginal |
| D-06 | only "consistent with" is claimed and a peak is there | yes | none; Major, as it is the only experimental support for E-01 | — |
| E-01 | Fig. 1f arrows and the TB model show peaks near these points | yes | none; Major | — |
| E-02 | coexistence of these features is new for this compound | yes | none; Major | — |
| E-03 | the L-W level band (Fig. 3g) is Bi-p (Fig. 1f) | no | verdict raised to Partially Supported; Major (priority claim must be narrowed) | Fig. 3g and D-05, C-09; priority still untested |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | U and K called "not saddle points" without saying they are in-plane saddles, as ref. [62] and the model show | verdicts and wording revised | group_A, group_B, group_D, ref_62, synthesis | A-02, B-04 | yes, Contradicted to Partially Supported; Major to Minor |
| 2 | Severity of the logarithm and "essential" findings above what the rubric's tests give | lowered | group_B, synthesis | B-05, B-11 | severity only |
| 3 | Saddle confirmation rated below what D-01 and symmetry give | re-judged | group_D, synthesis | D-02, D-03 | yes, to Supported |
| 4 | E-03 ignored the level band at 3.2 eV | re-judged | group_E, synthesis | E-03 | yes, to Partially Supported |
| 5 | I-1 and B-09 did not state the reply from rows 12 and 16 | added; "two of the four named segments' band sets" reworded | group_B, synthesis | B-09 | no |
| 6 | Shoulder near 0.07 eV in Fig. 2h not mentioned in the synthesis | added with the authors' reply | group_C, synthesis | C-06 | no |
| 7 | "Dispersions absent" too strong for one row of Fig. 2f | softened | group_C, synthesis | C-04 | no |
| 8 | Main problems renumbered; the saddle-point and U/K problems removed from Major, E-03 given its own entry | rewritten | synthesis | — | — |

Final sweep: no source was found in error, so none had to be removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Van Hove 1953); no verdict or severity rests on it. It is the paper's ref. [3], mentioned as not read in B-05 and the reference notes.
