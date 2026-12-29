# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Xu et al., Metals 3, 298 (2013) | abstract | could not open (full text; abstract does not address H_µ) | — | stays unverified; E-06 stays Cannot Evaluate |
| C-011 | Konoplyuk et al., Scripta Mater. 154, 60 (2018) | metadata | could not open | — | stays unverified; E-05 stays Cannot Evaluate |
| C-012 | Sepehri-Amin et al., Acta Mater. 147, 342 (2018) | metadata | could not open | — | stays unverified; A-04 stays Cannot Evaluate |

Valid: C-001 to C-009 and C-013 (10 sources). All 13 records match by DOI (`verify_citations.py`, this phase). Re-opened in this phase: C-001, C-002, C-004 and C-009 (the preprint copies, quotations and attributed statements searched), and C-003 (abstract via OpenAlex). C-005 to C-008 and C-013 were not re-opened; no Critical, Major or Contradicted finding rests on them, and their recorded quotations support the statements attached.

Note: the preprint of ref. [19] reports fields up to 56 T, while the paper's ND curves reach about 60 T and its ND fields differ from the preprint's by 0.2–0.3 T. No finding depends on this.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06: second-application marker, Fig. 2b | 28.2 ± 0.3 T | 28.1 T | marker centre in the embedded figure image, linear axis from the 0, 20, 40 T ticks; other markers 38.7, −26.2, −26.1, 13.7, 14.4 T | yes |
| B-07: W at 13 K and reductions | 24.7, 11.8 T; 52%; 44% | same | 38.5 − 13.8; 26.1 − 14.3; 1 − 11.8/24.7; 1 − (28.2 − 14.3)/24.7 | yes |
| B-07: second red peak | 67% | 67% | 1 − (22.5 − 14.3)/24.7 | yes |
| B-07, B-14, I-1: uncertainty on reductions | ±15 points | ±16 (13 K), ±19 (97 K) | independent errors equal to bar half-widths | no, corrected |
| B-09 | 22.2, 4.0 T; 82% | same | 39.0 − 16.8; 20.4 − 16.4; 1 − 4.0/22.2 | yes |
| B-14 | 52, 54, 61% | same | Fig. 4 values; with the marker the range is 44–61% | yes (summary's "45–60%" corrected) |
| B-12 | 12.4, 13.1, 12.9 T; 10.3 T | same | first minus second H↑ | yes |
| D-05, I-2 | −0.5, +5.7, +7.8 T; 6 ± 4 T | same | 6.2 T (8.3 T with marker); errors 2.5, 2.5, 1.25, 1.25 T in quadrature give 4.0 T | yes |
| D-04: r0 bound | about 2×10^9 T/s (0.8–4×10^9) | 2.2×10^9 (0.75–3.7×10^9) | ln(r0/r_STC) < 4.2 ln(r_STC/r_ND)/(13 − 4.2) | yes |
| Methods Topic 2: heating | 39–50 K (first leg), 47–59 K (loop) | same | q = ΔM·W (half per leg), ΔM = 60–90 J/(T·kg), M = 59.57 g/mol, C = γT + 1944(T/Θ)³; reversible entropy term neglected (about 0.5 J/mol at 13 K, under 15 J/mol at 40 K, from C-002's γ and Θ) | yes |
| B-01: eddy heating | (0.7–1.6)×10^10 W/m³, ≤10 J/kg, 1–2 K | (1.5–3.3)×10^10 W/m³, 9–20 J/kg, 2–6 K | a sphere has p = a²(dB/dt)²/(10ρ), not /(20ρ); 5 µs; density 8000 kg/m³; same heat capacity | no, corrected |
| I-1: shape of the red curve | "26 T lies near a dip" | dip at about 25 T; 26 T on the flank of the 28 T peak | red curve sampled in the figure image | no, corrected |
| C-03 | about 12 T | 12.4 T | 38.5 − 26.1 | yes |

## 3. Quotations

All 39 claim texts were compared with the paper's text by `build_claims.py`: 31 exact, 3 as words only (A-02, B-01, E-04; checked by eye), 5 not found because of symbols and elisions (B-06, B-08, B-09, B-12, C-02). The five were checked by hand against pp. 4–6 and are verbatim apart from the marked omissions. B-03 had lost its superscripts in text extraction ("107", "103–104"); restored in the registry.

## 4. Consistency

No claim differs in verdict, severity or confidence between its scrutiny block, the synthesis table and `claims.json`, which was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 (Major) | Text and Fig. 3 agree on 26.1 T; the triangle is misplaced, or 26.1 T represents the whole 22–28 T feature | yes, in B-06 (the paper says peak positions, p. 4, and Fig. 2 marks 28 T) | none. Kept Major: with the marker value the abstract's range must be widened downward | — |
| B-07 (Major) | 52% follows from the stated fields and "approximately" covers the spread | yes, in B-07: the stated field conflicts with Fig. 2b, and 44% is 8 points lower with no uncertainty quoted | none | — |
| B-14 (Major) | Two of three temperatures give 54% and 61%, and suppression is large on any reading | yes, in B-14 and B-15: the large reduction is accepted; the quoted range lacks the 13 K support and uncertainties | none | — |
| D-05 (Major) | The paper says "suggests", makes it conditional on equal H_0 and H_µ (p. 7) and offers a different H_µ (Conclusions) | partly | the reply and its answer added to D-05; severity kept, since specimen form and mounting are not covered by those conditions | — |

Severity was re-rated on the rubric's tests; none changed. B-06, B-07 and B-14 are one underlying problem, and Major rather than Minor is a judgement close to the boundary: the broad conclusion survives, the quoted range does not if the marker is right.

Contradicted verdicts: B-06 confirmed from the figure. C-02 (Minor) holds as a statement about peak positions (26 T against 28 T) and depends wholly on B-06; the difference is within the peak widths. Fig. 2(a) arrows: reading confirmed (the blue loop shows the increasing branch on top at high field; the red arrows imply the opposite).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Eddy-current formula off by a factor of 2; temperature rise understated | 2–6 K | 03_scrutiny/group_B.md | B-01 | no |
| 2 | Uncertainty on reductions given as ±15 points; bars not identified as widths | ±15–20 points, half-widths taken as errors | group_B.md, 06_synthesis.md | B-07, B-14 | no |
| 3 | 26 T described as near the dip | dip about 25 T, 26 T on the flank | group_B.md, 06_synthesis.md | B-06 | no |
| 4 | "±2.5 T per field" applied to ND too | ±2.5 T STC, ±1.3 T ND | group_D.md, 06_synthesis.md | D-05 | no |
| 5 | B-14 summary "about 45–60% at best" | "span about 44–61%" | group_B.md, claims.json | B-14 | no |
| 6 | Superscripts lost in B-03 quotation | restored | 02_claims_registry.md, claims.json | B-03 | no |
| 7 | D-05 did not state the authors' reply | added | group_D.md | D-05 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (E-06), C-011 (E-05), C-012 (A-04). Each of those claims is Cannot Evaluate. Refs. [24] and [25] were not opened and are not relied on beyond ref. [23] in A-03.
