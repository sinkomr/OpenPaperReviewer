# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open.

Valid: C-001 to C-007 (7 sources). All records matched (`verify_citations.py`). Quotations were matched against the source text for C-001, C-002, C-004, C-006 and C-007, and against the OpenAlex abstract for C-003 and C-005. C-003 and C-005 remain abstract-level; OpenAlex lists no open copy of either. C-004's quotation was replaced with the passage on two-dimensional states, which is what D-01 and D-02 use it for.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-06 surface parity | Γ̄ −1, X̄ +1, M̄ +1 | same | δ = +1, −1, −1, −1 at Γ, X, M, R; Γ̄=ΓX, X̄=XM, M̄=MR | yes |
| E-04 | Z2 = 1 | same | (+1)(−1)³(−1)³(−1) = −1; lower 36 bands give the same product at every TRIM | yes |
| E-06 SS3 separation | about 0.05 eV | 0.049 eV | 1200 dpi crop of Fig. 4 | yes |
| D-02 measured SS2, kz ∼ 0 | 0.6–0.72 Å⁻¹ near −0.8 eV | 0.72, 0.70, 0.68, 0.66 at −0.6 to −0.9 eV | ridge peaks in Fig. 2(d), overlay and arrow pixels excluded | no: earlier overlay points scattered, one fell on the arrow |
| D-02 measured SS2, kz ∼ π | 0.61 at −0.86 eV | 0.57, 0.55, 0.53 at −0.8 to −0.9 eV | ridge peaks in Fig. 2(e) | approximately |
| D-02 calculated SS2 | 0.41, 0.32, 0.26 at −0.6, −0.74, −0.85 eV | 0.41, 0.35, 0.30, 0.24 at −0.6 to −0.9 eV | red line traced in Fig. 4 at 600 dpi, Γ̄–M̄ = 0.875 Å⁻¹ | yes |
| D-02 misfit | 0.3–0.4 Å⁻¹ | 0.27–0.42 Å⁻¹ | differences of the two rows above | yes, range restated |
| D-02 energy shift needed | about 0.5 eV | about 0.5–0.7 eV | linear extension of the calculated line, 0.5 Å⁻¹/eV | restated |
| F-02 electrons to +0.30, +0.55 eV | 1.6–1.8, 2.7–3.0 | 1.9–2.1, 3.0–3.2 | digitized total DOS; integral over −2.7 to 0 eV gives 10.6–10.7 for 10 | restated as about 2 and 3 |
| A-03 kz | 3.90, 4.47, 5.05 × 2π/c | same | 0.5123 √(hν − 4.3 + 13) / 1.237 | yes |
| B-03 DOS at EF | about 8.7 | 8.9 | digitized | yes |

## 3. Quotations

All 30 claim texts were compared with the paper by `build_claims.py`: 29 exact. A-03 was checked by hand (line break in "free-electron", spacing at "Å ,") and is verbatim.

## 4. Consistency

After the changes, `claims.json` was rebuilt from the registry and blocks, and the synthesis table was edited to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Critical) | Matrix elements suppress one branch (p. 2); the left-hand X shows weight near −0.5 eV where DFT puts the saddle; the conclusion states only "a saddle point at −0.5 eV" | partly | answered with evidence: the weak maximum is now acknowledged. It shows no dispersion of both signs, so no narrower form of "directly observed" stands. Severity kept | — |
| E-06 (was Critical) | Each SS3 pair and SS4 cross at M̄, so they are Dirac points; the index is nonzero, so topological surface states exist; paths from Γ̄ that must be crossed end at M̄, so these branches may be the ones | no | verdict Contradicted → Partially Supported; severity lowered to Major; confidence Medium | Fig. 3(b) parity table with p. 5 (Z2 = 1), and the Fig. 4 insets: surface states with Kramers crossings exist above EF in a material whose index requires topological surface states. Only the identification of SS3 and SS4 is lost |
| D-02 | The dashed arrow says SS2 mixes with bulk at kz ∼ 0; surface calculations can be shifted by the surface potential | partly | answered with evidence: the solid arrow at kz ∼ π is also off, and the slopes differ. Verdict and Major kept | — |
| D-01 | Position matches at both photon energies | yes | none | — |
| D-03 (was Major) | Mixed terminations are common on cleaves, and both are calculated | yes (strongest reading) | severity lowered to Minor | Conclusion, p. 5, and Fig. 4: both terminations are computed separately and no stated conclusion depends on which are present |
| C-02 | γ crosses EF on both sides of R (p. 3), so its top passes EF | yes | none | — |
| C-07 | The statement is limited to kz ∼ 0 and the kz ∼ π discrepancies are stated | yes | none; the DFT overlay carries the VHS energy, so Major kept | — |
| E-07 | Both terminations host states at M̄; the energy difference is stated as tunability | partly | answered in the block; kept | — |
| F-01 | The wording is "likely", and ref. 16 calculates the coupling | yes | none | — |
| F-02 | "Promising platform ... exploring" is an outlook | yes (strongest reading) | none; no route is shown | — |
| F-03 | Each ingredient appears in the paper | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "The parity table puts the required topological states around a different surface momentum" overstated the Fu–Kane rule: the required crossings lie on paths ending at M̄ | Restated; E-06 re-judged | group_E, synthesis, ref_37 | E-06 | yes: Contradicted/Critical → Partially Supported/Major, High → Medium |
| 2 | "No band ... can be followed", "not discernible": a weak maximum is present near the left-hand X | Described it | group_C, synthesis | C-01 | no |
| 3 | SS2 positions and overlay figure partly wrong | Redigitized; figure regenerated; numbers restated | group_D, synthesis, figures/ss2_positions.png | D-02 | no |
| 4 | D-03 severity above the rubric's test | Lowered | group_D, synthesis | D-03 | no (Major → Minor) |
| 5 | Electron numbers slightly low; "gating cannot" and "pressure adds no electrons" too flat | Restated | group_F, synthesis | F-02 | no |
| 6 | Checklist P-22 attributed a two-direction requirement to Damascelli et al., which was not found there | Marked as reviewer's judgement | 01_checklist_and_references | C-01 (checklist) | no |
| 7 | C-004 quotation did not state what D-01 and D-02 use it for | Replaced | citations.json | D-01, D-02 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all (every source in the citations table is confirmed; the draft said partial).
Sources still unverified: none among those the review cites. Not covered by that line: the paper's refs. 10–12, 14, 15 and 35 were not opened and have no entry in the citations table, since the review cites none of them as support. The series ranking inside A-01 (Supported, Medium) rests partly on them. The remarks on the SOC formula (E-02), on core-level binding energies (A-02) and on how common nontrivial parity indices are (F-03) are the reviewer's recollection, marked as such or as textbook results.
