# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open among those a finding rests on. Valid: C-001, C-002, C-003, C-004, C-009, C-010 (6 sources; quotations compared with the copies downloaded in this run, and records looked up).

C-005 to C-008, C-011 and C-013 to C-020: record confirmed by identifier lookup, source not opened, status unverified. C-012 (book) has no identifier and was not opened. No Critical or Major finding and no Contradicted verdict rests on an unverified source (D-06 rests on the paper's own figure and arithmetic).

Record lookup: the 39 reference identifiers hyperlinked in the PDF all match. An earlier intermediate lookup in the work folder had used wrong identifiers for [24], [27] and [42]; the PDF's links are correct. The other background references are listed in Phase 1 for the record check only and are not sources of any statement in the review.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-02 | ΔUth 51.0 meV | 51.03 | Eq. 5 integrated, N = 16, 86 and 159 K | yes |
| I-1, D-03 | ΔSvib 1.631 meV/K | 1.6312 | same | yes |
| I-1, E-01 | 203.9 − 51.0 − 14.9 = 137.9 meV | 137.93 | 125 × 1.6312 = 203.9 | yes |
| I-1 table | Sconf = 0: 153 | 152.9 | 137.9 + 14.9 | yes |
| I-1 table | Tc 120–130 K: 130–146 | 130.4, 145.5 | balance at each Tc | yes |
| I-1 table, E-03 | 86–193 meV | 86.4, 192.9 | (146, 97 K), (172, 75 K) | yes |
| I-1 table | three modes, 3D: 204 | 204.2 | 3D Debye integrals, same ΘD | yes |
| I-1 | ΔUZP = −67 meV | −67.1 | (2/3)(16)(0.086173)(86 − 159) | yes |
| I-1 | ΔEPES 205; 96 meV gives 29 | 205.0; 28.9 | 137.9 + 67.1; 96 − 67.1 | yes |
| I-1 | ΔEPES 131–282 | 131.4, 282.1 | 86.4 + 45.0; 192.9 + 89.2 | yes |
| C-001 use | −104 to +160 meV (four functionals) | −104, +160 | −4 × (26, −40) | yes; the "range of published values" wording was wrong (correction 1) |
| C-002 use | 132 meV | 131.6 | 4 × 32.9 | yes |
| D-06 | 14.9 meV | 14.93 | 0.086173 × ln 4 × 125 | yes |
| D-07 | 115.8 K | 115.8 | crossing with ΔE0 fixed, Sconf = 0 | yes |
| B-03 | about 0.7 L | 0.72 | 1.5×10⁻¹⁰ Torr × 4800 s | yes |
| B-04 | 7 % and 15 % | 7 %, 15 % | 0.30/4.2; 0.50/3.35 (Fig. 2b looked at again) | yes |

## 3. Quotations

All 29 claim texts were matched mechanically against the paper's text: 21 exact, 1 as words only, 7 not found. The 8 not exact (A-01, B-05, C-01, C-02, C-05, D-01, D-04, D-06) were checked by hand against the layout text; the differences are symbols, line breaks, the page break and figure. D-04 and D-06 had dropped the superscript "max" of the paper's Sconf symbol (correction 3). Source quotations in the citations table were compared with the downloaded copies.

## 4. Consistency

The 29 rows of Appendix A of the synthesis agree with the verdict blocks on tier, verdict, severity and confidence; `claims.json` was built from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| I-1 (E-01) | The 2D model is stated and argued (Cp → 2NkB, [42]); the Sconf = 0 limit and the range from ΘD are given; the DFT comparison is said to need zero-point terms; the implied 205 meV is within the spread of published DFT values | partly | answered in I-1 and E-01; verdict and severity kept (Major: the headline value holds only as a model output) | — |
| I-1 (E-04, E-06) | The conclusion says only that the analysis "can provide access" with an appropriate model (p.5) | yes in substance | none; the abstract's "establish" and "direct" are the claims judged, and a headline claim that survives only in narrower form is Major | — |
| I-2 (C-01, C-02) | Spots are "representative"; several were intensity-weighted; the quoted ±13 and ±11 K roughly span the two branches and are propagated to 86–193 meV | partly | answered in I-2; kept Major, since the other spots and the averaging rule are not shown | — |

No severity or verdict changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | −104 to +160 meV was given as the range of published static DFT values; the table in C-001 also lists earlier values reaching +400 meV | Range attributed to the four functionals of that study; wider spread stated; noted that 205 meV lies inside it | 03_scrutiny/group_A.md, group_E.md, 06_synthesis.md | A-02, E-01 | no |
| 2 | B-04 said C-003 and C-009 report that adsorbates broaden the transition | "broaden" removed | 03_scrutiny/group_B.md | B-04 | no |
| 3 | Claim texts of D-04 and D-06 omitted "max" from the symbol | Restored | 02_claims_registry.md, 03_scrutiny/group_D.md | D-04, D-06 | no |
| 4 | Year mismatch on [43] reported; the synthesis said the [7] erratum affects nothing although it was not opened; Phase 1 said [8], [10], [12], [13] were unchecked although [12] has a DOI | Record statements corrected; erratum added as C-020, unverified | 01_checklist_and_references.md, 04_references/ref_43.md, 06_synthesis.md | none | no |
| 5 | I-1 and I-2 did not state what the paper itself already offers in reply | Sentences added | 06_synthesis.md | E-01, C-01, C-02 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 ([14], the 96 meV value, A-02); C-006 ([28], A-04); C-007 ([39], C-04; the 130 K and 80 K from a search summary are marked unverified); C-008 ([23], A-05 rests on the review C-003; D-05); C-011 ([42], the 2D model; its limits were checked by calculation); C-012 ([38], Debye–Waller expression, checked by calculation against the plotted slopes); C-013 and C-014 (A-01, judged on the paper's own description); C-015 to C-017 (A-03); C-018 and C-019 (C-05); C-020 (erratum of [7], no statement rests on it).
