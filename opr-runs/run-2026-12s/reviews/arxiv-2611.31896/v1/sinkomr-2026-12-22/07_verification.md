# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or unopenable. Two entries were tidied (section 6). Record lookup: 13 match, C-004 and C-006 differ only in year (arXiv year against journal year, both correct), C-010 lookup rate-limited (HTTP 429; article text read and quotation found). Re-opened in this phase: C-001 (text and Fig. 2A), C-002 (abstract), C-003 (passages in the saved text), C-008 (abstract). Quotations or widths checked in saved text: C-004, C-005, C-006, C-009, C-010, C-011. The others rest on their recorded quotations.

Valid: C-001 to C-016 (16 sources).

C-001 was read as the arXiv preprint; the journal version was not fetched. The preprint is itself a public 2022 report, so the priority finding does not depend on it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, zero-point amplitude | 5.8 pm | 5.8 pm | sqrt(ħ/2μω), μ = 6.10 u, ħω = 102 meV | yes |
| D-01, g·u | 1.3–4 meV | 1.3–3.9 meV | 10–30 meV / 0.045 nm × 0.0058 nm | yes |
| D-01, I-4, half width | 6×10⁻⁵ to 6×10⁻³ meV | 5.9×10⁻⁵ to 5.3×10⁻³ meV | π(g·u)² × (0.04 to 0.4 meV⁻¹)/3600 | yes |
| D-01, I-4, measured extra width | 0.4–0.9 meV | 0.39–0.88 meV | 0.51 and 1.0 minus 0.12 | yes |
| B-01, A-03, I-2 | 825 cm⁻¹ = 102.3 meV; 760 = 94 | 102.3; 94.2 | × 0.12398 | yes |
| E-02 | 10–30 cm⁻¹ = 1–4 meV | 1.2–3.7 meV | × 0.12398 | yes |
| D-06 | 820 cm⁻¹ = 101.7 meV | 101.67 | × 0.12398 | yes |
| F-07 | 1.8–3.6; 1.2–2.4 | same | 1.8 and 1.2 over 0.5–1.0 | yes |

The D-01 estimate rests on assumed, unverified parameters and is labelled so in the synthesis; the D-01 severity rests on the unreported η, not on the estimate alone.

Figure readings behind Major findings and Contradicted verdicts (Figs 2(b,c), 3(a,b)) were rechecked and agree. The assumed parameters themselves were not verified.

## 3. Quotations

All 35 claim texts were matched by `build_claims.py` against plain text of the paper: 33 exact, F-01 as words only, D-07 not found. Both were checked by hand (p. 4) and are verbatim apart from symbols and a column break. F-03 uses a marked elision. Quotations in the G-01 block from p. 2 are verbatim.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt from the blocks afterwards. The synthesis and `run.json` gave citation verification as partial although no entry was unverified; both now read all.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| G-01 | The 2022 study gives one sentence, no line shape or D analysis; p. 2 states the result without "first". | partly | severity lowered (Critical to Major), verdict Contradicted to Partially Supported | p. 2, "we report the observation of a resonance…", with Figs 1(d), 3(b). Nothing answers the objection to "first"; the narrower statement survives, so by the rubric's headline rule it is Major |
| B-01 | "Nominally silent" is qualified to in-plane polarization; the peak and its energy are shown. | no; the objection was about activation, already B-04 and E-01 | verdict raised to Supported (severity Major to none) | p. 2–3 (in-plane condition), p. 3 and Fig. 1(c) (in-plane light, moiré-free comparison); detection does not depend on the activation mechanism |
| B-04 | D dependence and model support the moiré route; a control exists. | yes (I-2) | none | — |
| C-02 | I3 couples at 102 meV in Fig. 2(c). | no | answered with evidence (I3 not flat-band, little dipole) | — |
| D-01 | One calculation reproduces width and energy. | yes (I-4) | none | — |
| E-01 | D changes the bands but not the lattice (p. 4), excluding simple folding. | yes (I-2) | none | — |
| E-03 | Interlayer coupling is normally weak, and moiré-only channels dominate. | yes (I-4) | none | — |
| F-04 | The data are in the supplement, and p. 4 offers it as additional support. | yes | none: p. 2 presents it as an experimental demonstration that the main text does not show | — |
| F-05 | Fig. 4(d) shows tBLG; MLG is in the supplement. | yes (I-5) | none | — |
| F-08 | The paper says it lacks a tBLG picture and builds nothing on the comparison. | no | severity lowered (Major to Minor) | p. 5 ("do not yet have a complete microscopic picture") and summary p. 5–6, which claims only that the coupling is broadly present; no conclusion changes |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Critical rating although a narrower headline statement stands | G-01 Partially Supported, Major; narrower statement given | group_G, ref_uncited_yang2022, synthesis | G-01 | yes |
| 2 | B-01 charged with the activation question already judged in B-04 and E-01 | B-01 Supported; I-2 now B-04, E-01 | group_B, synthesis | B-01 | yes |
| 3 | F-08 severity above what the rubric's test gives | Minor; moved to section 4 | group_F, synthesis | F-08 | no (severity only) |
| 4 | C-02 did not meet the reply from I3's coupling at 102 meV | Reply added and answered | group_C, synthesis | C-02 | no |
| 5 | F-03 did not say the shift falls again below 10 nm | Sentence added | group_F | F-03 | no |
| 6 | C-006 listed as basis for E-02 with a quotation on resolution only; C-005 quotation did not show the width | C-006 removed from that basis; C-005 quotation replaced | group_E, citations.json | E-02 | no |
| 7 | Citation-verification line said partial | all | synthesis, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several are confirmed at abstract level only (C-002, C-007, C-008, C-012 to C-015); [41] and [52] as support for the paper's own statements could not be settled from abstracts.
