# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, not the reasoning that produced them)
Web access: yes (the downloaded copies of the sources were re-read; records looked up with verify_citations.py)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Grytsiv et al. (2003) | metadata | could not open | — | stays unverified; only A-04 (Cannot Evaluate) refers to it |

Valid: C-001 to C-008 (8 sources). All nine records match (first author and year; for C-008 and C-009 the title comparison is defeated by markup in the record). Each recorded quotation of C-001 to C-008 was found in the downloaded text. Preprint versions were read; published versions were not opened. For C-001 the φ3D sign rules and the relation φ = −1/2 + φB/2π + φ3D were read in the text. For C-003 the statement that the two frequencies are unchanged below TN was read in context. No new search for reference 24 was made (Phase 4 logged one).

## 2. Numbers

Values were re-read from renders at 300–900 dpi.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-08, Fig. 3(c) ratios 3 K/0.3 K | α 0.47, α′2 0.21 | 0.47, 0.21 | 0.35/0.745; 0.075/0.36 | yes |
| B-08, Fig. 3(d) curve/label matching | α/α′2, β/β′ exchanged | same | each (d) series = 1.25 × one (c) peak at 0.3 K; ratios at 2, 3, 4 K agree | yes |
| B-08, LK refits, B = 9.55–10.43 T | α′2 0.86–0.94, α 0.50–0.55 me | α′2 0.86–0.94, α 0.50–0.54; β 0.47–0.51; β′ 0.65–0.71 | least squares of A·X/sinh X, X = 14.69 mT/B | yes |
| B-08, 2β′ "should equal β′" | 0.55 against 0.70 | p = 2 fit gives 0.50–0.55 | the tabulated value is what the points give | reworded |
| B-07, Fig. 3(a) α′1 heights | 0.11–0.18 a.u., non-monotonic | 0.11 (2.5 K), 0.14, 0.18 (3.5 K), 0.16, 0.08 | pixel reading | yes |
| B-07, fit to Fig. 3(a) heights | 0.26 ± 0.08 me | 0.24 ± 0.14 | B = 9.33 T | corrected |
| B-07, fit to Fig. 3(b) points | 0.37 within 0.04 | 0.34 | same | yes |
| B-07, periods | 2.1 | 2.14 | 30 × (1/7 − 1/14) | yes |
| B-06, Fig. 4(c), φ = 4° | 0.12, 0.35, 0.70, 1.17, 1.29 kT | 0.13, 0.35, 0.70, 1.16, 1.29 | pixel reading | yes |
| B-06, Fig. 4(d), θ = −1° | 0.10, 0.30, 0.6, 1.46, 1.59 | 0.09, 0.31, 0.6, 1.46, 1.60 | same | yes |
| D-09, Fig. 8(b) gap, right square | 1.5 meV | 1.4 meV | 6.5 px at 4.5 px/meV; left square merged | yes |
| D-06, fan points intercept | 0.39 ± 0.05 | 0.35 ± 0.07 (F = 322 T) | linear fit to marker centres | corrected |
| D-07/D-08, phase of fit curve | not read | Δf ∝ +cos[2π(F/B − 0.31)], F = 324 T; minima give n0 = 0.21 | fit to red pixels of Fig. 7(a) | new |
| D-08, Berry phase, fan | 0.65π (e), 0.15π (h) | same | 2π(0.30 + 0.5 ∓ 1/8) | yes |
| D-08, Berry phase, LK fit | not computed | 0.85π (e), 0.35π (h) | φ = 0.5 − 0.31 in the convention of C-001 | new: the review's "not 0.85π" was wrong for the fit |
| A-03 | RRR ≈ 35 | 34.7 | 68/1.96 | yes |
| B-03 | α falls by about a third | 34 % | (0.106 − 0.07)/0.106 | yes |
| B-06 | β differs by about 8 % | 7–9 % | 1.59/1.46, 1.71/1.60 | yes |
| D-03 | about 13 % spread | 13 % | 135/1010 | yes |
| D-06 | ∂n0/∂F ≈ −0.05 per T | −0.05 | −mean(1/B) | yes |

## 3. Quotations

The 41 claim texts were matched against the reading-order text with build_claims.py. B-01 began with a word fragment left by a page break and was completed to "showing clear …"; it, C-07 (ligature) and D-10 (page break) do not match mechanically and were checked by hand. A-07, C-01 and E-02 match when symbols are ignored. No other quotation from the paper was found to be mislocated.

## 4. Consistency

No disagreement between scrutiny blocks and the synthesis table was found on entry; claims.json did not yet exist. It was built from the registry and blocks after the changes below. Group B and D summaries and the synthesis were updated with them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-13 | Non-zero phase, Weyl crossings and negative LMR together support topology | yes | none; remains Critical: carrier type unstated, no orbit tied to a node, LMR not discriminating (Sec. 3.3 says so) | — |
| D-08 | The fit was made to Δf, where the sign supplies the Onsager term; the red curve gives the quoted value for the α minimum | no | verdict Unsupported → Partially Supported; severity Critical → Major | Sec. 3.3 and Fig. 7(a) (formula applied to Δf); Sec. 3.2 (α minimum). "Non-zero" (Abstract) follows from the fit for either carrier type; "close to π" only for electrons |
| D-07 | The plotted curve reproduces 0.83π | no | verdict Unsupported → Partially Supported; stays Major (carrier type and parameters missing) | Fig. 7(a); Sec. 3.2 |
| D-05 | The formula was applied to the TDO signal, whose sign supplies the half period | no | severity Major → Minor; verdict unchanged for the formula as written | Fig. 7(a): the fitted Δf curve returns the standard magnitude for an electron-like minimum, so the omission alone changes no value; the carrier-type gap is D-07/D-08 |
| D-09 | The gap is a plotting effect, or the node lies off the line | yes | none; Major | — |
| B-06 | The same frequencies recur; differences are labels or field-dependent splitting | yes | none; Major: the in-plane entries of the main table need reassignment | — |
| B-07 | The headline comparison uses the high-field data, and all masses are light | no | severity Major → Minor (label conflict counted once, in B-06) | Sec. 3.1–3.2 and Fig. 5(a), (b): the angular comparison uses the high-field frequencies, so dropping the in-plane α′1 entry leaves every conclusion standing |
| B-08 | All masses remain below about 1 me, so localization stands | partly | none; Major: the stated mass range and two entries of the main quantitative result are wrong | — |
| C-01 | The claim is only comparative, and the paper states its discrepancies | no | verdict Partially Supported → Supported; severity Major → none | Sec. 3.2 (splitting, missing orbits, out-of-plane α, volumes, paramagnetic state) and Fig. 5(a)–(h): β sheets and branch count make the localized case "more compatible", which is all the claim says |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The Berry-phase analysis did not check which signal the formula was fitted to, and said the phase was "not 0.85π" | Fit curve digitized; values given by route and carrier type | group_D, synthesis, ref_39 | D-05, D-07, D-08, D-13 | D-07, D-08 yes |
| 2 | D-07 said the maximum-cross-section correction was used for a minimum; applied to Δf, −1/8 matches an electron minimum | statement removed; blocked-by links on D-07, D-08, D-13 removed | group_D | D-07, D-08, D-13 | as above |
| 3 | Fan intercept and Fig. 3(a) fit values | updated | group_B, group_D | B-07, D-06 | no |
| 4 | 2β′ remark | reworded | group_B | B-08 | no |
| 5 | C-01 held narrower than its comparative wording | re-judged | group_C, synthesis | C-01 | yes |
| 6 | B-07 severity double-counted B-06 | lowered | group_B, synthesis | B-07 | no |
| 7 | B-01 claim text began mid-word | completed | registry | B-01 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (reference 24), only the note under A-04 that the earlier crystal quality could not be compared. Not outside sources in the table, and marked as unchecked in the synthesis: the Kramers-degeneracy point (A-06) and the TDO signal–resistivity relation (D-05, D-07, D-08), both from established physics.
