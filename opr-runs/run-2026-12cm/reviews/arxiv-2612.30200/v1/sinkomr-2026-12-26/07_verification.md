# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records were looked up with `verify_citations.py`: 11 of 11 match by identifier, first author and year (titles with markup compared by eye). Supporting passages for C-001 and C-002 (which Critical findings rest on) were re-read in the full text; the abstracts behind C-004 and C-006 were re-fetched from OpenAlex and contain the recorded quotations. The other quotations were taken as recorded in Phase 4 and are consistent with the statements attached to them.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Chattopadhyay and Fjellvåg 1987 | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources).

One statement about a source that was never opened (what reference [2] of the paper says about exchange bias, in block D-09) was replaced by a statement resting on C-006.

## 2. Numbers

Values were re-read from panels rendered at 400 to 900 dpi.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-01, methods topic 1 | offset −12 to −16 Oe | −12 to −16 Oe | H(χ₊−χ₋)/(χ₊+χ₋) from Fig. S7 at 95 K; 100 Oe: 100×(1.08−1.50)/2.58 = −16; 200 Oe: 200×(1.16−1.36)/2.52 = −16 | yes; 200 Oe row corrected |
| D-02, I-5 | Δχ·H/2 = 74, 72, 83, 105, 87, 132, 200 ×10⁻⁶ µB | 75, 72, 83, 92, 87, 132, 190 | Δχ at 2 K = 1.50, 0.72, 0.33, 0.18, 0.087, 0.053, 0.038 | no at 1 kOe (105 → 92); conclusion holds |
| D-02 defence | δm by the paper's definition | −70 and −700 ×10⁻⁶ µB | (1.216−1.250)×2000; (1.179−1.251)×10⁴ | added |
| D-09, I-2 | 93 Oe | 93 Oe | 19 / (38/185) | yes |
| D-09 | midpoint of 10 K loop near +86 Oe, −18×10⁻⁶ at H = 0 | same | (60+112)/2 = 86; 86×0.205 = 17.7 | yes |
| D-09 | H_EB(T) follows δm(T) | 0.81 and 0.59 against 0.78 and 0.55 | 15.3/18.8, 11/18.8 (Fig. 1G); 71/91, 50/91 (Fig. 3D) | yes |
| B-03, I-4 | factor 5.7 | 5.6 at 90 K, 5.7 at 200 K | 1.25/(40/182); 1.13/(40/202) | yes |
| B-03 | C ≈ 5.4 emu K/mol, µeff 6.6 µB; 2.7 µB on the other scale | 5.4, 6.6, 2.75 | 210/39; √(8C); C/5.7 | yes |
| B-04 | 3.4 ppm; about 20 ppm rescaled | 3.4; 19 | 20/5.92; ×5.7 | yes |
| E-01, I-3 | 0.6–3 MPa | 0.57–2.9 MPa | (2×10⁻⁵ to 10⁻⁴)/(0.14/4 per GPa) | yes |
| E-01 | wall spacing 0.5 mm, "at most a few walls" | spacing holds only for fully aligned wall moments | partial alignment needs more walls, so "at most" was the wrong bound | no; sentence removed |
| A-04 | inverse ratio | about 7–8×10⁴ at the lowest temperature | 80/10⁻³ (Fig. S2) | yes |
| D-07 | 3.75×10⁻⁵ | 3.75×10⁻⁵ | 30×1.25×10⁻⁶ | yes |

## 3. Quotations

All 37 claim texts were matched against the paper's text. The claim check reports 11 as not found and 4 as matching in words only, because the extraction doubles mathematical glyphs, prints δm as repeated δ, and interleaves margin text. The unmatched Critical and Major texts (B-03, C-03, D-02, D-04, D-05, D-09) were checked by hand against the text and page images: they are the paper's wording with symbols in ordinary notation, at the stated locations. So are the others not matched (B-05, C-04, C-06, D-08, D-10, and the four words-only A-04, D-01, D-03, D-07). No claim text was changed. The short quotations used in blocks E-03, D-04 and D-05 are verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks with `build_claims.py`. Verdicts, severities and confidences agree with the synthesis table. B-03 and D-02 confidence was changed to Medium in block, table and `claims.json` together.

## 5. Defence pass

Each severity was re-rated on the rubric's tests. None was lowered.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Critical) | The sign follows H_w in every write and repeats over cycles; FC branches are unaffected (Figs. 1, S4). A nominal −0.4 Oe read behaves like a 50 Oe one. | yes; the trapped field predicts all of these | answered with evidence; the review's own inference from the −0.4 Oe run was corrected, since that field includes the residual | — |
| C-03 (Critical) | The crystal is warmed far above T_N and the field removed, so only the sample could carry the history. | yes; the magnet carries it too | none | — |
| D-09 (Critical) | The shift appears only below T_N (Fig. S9 caption) and grows with AFM order, as exchange bias should. | yes; a frozen moment with onset at T_N does the same | answered with evidence (10 K loop midpoint) | — |
| E-01 (Critical) | The moment is tiny, onsets with AFM order, and depends on field, as wall moments would (p. 7). | yes; a strain-induced bulk moment also would, and D-02 removes the field argument | none | — |
| E-02 (Critical) | It is worded as a proposal ("We propose"). | yes; the effect it explains and its FM premise are both unshown | none | — |
| E-03 (Critical) | Also a proposal; p. 7 says the microscopic reversal mechanism is unclear. | yes; the caveat concerns how reversal happens, not whether bias selects it | none | — |
| F-01 (Critical) | Even without walls, a field-cooled two-state moment is a memory in a frustrated antiferromagnet. | partly: that form is credited under C-02 and C-07. The claim as made is memory "arising from intrinsic inhomogeneity", and no inhomogeneity is shown, so that content has no narrower form | none | — |
| B-03 (Major) | Fig. 1E shows the stated splitting directly; Figs. 3A and S7 may be another crystal. | partly; a different crystal cannot explain the 5.7 in paramagnetic susceptibility | confidence High → Medium; block states the agreement with Fig. 1E | — |
| B-04 (Major) | "A few tens per million" is right on the Fig. 3A scale. | yes; the paper then has to fix its axes or its number, and magnetometry gives only a net equivalent | none | — |
| C-02 (Major) | The two states are intrinsic to the crystal and persist below T_N. | yes; kept as the narrower form | none | — |
| C-05 (Major) | The written sign survives repeated warming above T_N (Figs. S4–S6). | yes; the same residual field is present each time | wording softened | — |
| C-07 (Major) | A sign set and read by magnetometry is storage, whatever sets it. | yes; narrowed form is a bit set by field cooling | none | — |
| C-08 (Major) | Three crystals show the two-state moment. | yes; S5 and S6 contain no write and show one zfc sign (checked in the figure) | none | — |
| D-02 (Major) | The bifurcation in χ does shrink, and by the paper's definition δm is gone at high field. | now yes | answered with evidence: that δm turns negative, not zero; confidence High → Medium | — |
| D-04 (Major) | XMCD above and below T_N shows Mn moments along the beam. | yes; an applied field was on | none | — |
| D-05 (Major) | A dilute FM minority could hide under the AFM response. | yes; it would not then govern the magnetism | none | — |
| D-06 (Major) | The paper says these values barely exceed the detection limit. | no | block now states the caveat; kept Major because the paper still reads the loops as revealing FM-like clusters | — |
| E-04 (Major) | It is an analogy. | yes; it is stated as a similarity that follows from walls and bias, neither shown | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The nominal −0.4 Oe run was taken to show that very little field sets the moment, which ignores the residual field the review itself invokes | "a few tens of oersted at most" | synthesis, groups B, C, E | B-06, C-01, E-03 | no |
| 2 | Δχ at 1 kOe misread (0.21 for 0.18); small rounding at 100 and 200 Oe and 1 T | values corrected | extraction, group D, methods | D-01, D-02 | no |
| 3 | Wall-spacing estimate drew the wrong bound | sentence removed | group E | E-01 | no |
| 4 | Statement about an unopened reference | rests on C-006 | group D, citations | D-09 | no |
| 5 | "never measured or removed" and "about 30 Oe" after 1 T stated more than is known | "no measurement or removal is reported"; 30 Oe tied to large fields | synthesis, group C | C-01, C-03, C-05 | no |
| 6 | Defences on D-02, D-06, D-09 and B-03 not addressed | added | groups B and D, synthesis | D-02, D-06, D-09, B-03 | no (two confidences lowered) |
| 7 | δm range in Figs. 1 and S4–S6 given as 8–23 | 6–24 | synthesis, group B | B-03 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (the paper's reference 10), listed under D-05 and the references section as not read; no verdict or statement of the review rests on its content.
