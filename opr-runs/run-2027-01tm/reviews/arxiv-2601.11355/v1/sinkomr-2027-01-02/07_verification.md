# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review's files, not the reasoning behind them)
Web access: yes

## 1. Sources

No source had the result error or could not open among those the review relies on.

Valid: C-001 to C-011 (11 sources). Records of all 13 entries matched (`verify_citations.py`). Quotations of C-001 to C-005, C-007 and C-009 to C-011 were matched verbatim against the downloaded copies; those of C-006 and C-008 against the OpenAlex abstracts. C-012 and C-013 stay unverified (record only); no verdict rests on them. Every outside source named in the review files has an entry or belongs only to the reference-list record check.

## 2. Numbers

Curves were re-extracted from the PDF's vector paths (Figs. 2, 4, 5) and recalibrated on the axis ticks.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, Fig. 4 | zero bias 2.26–2.78 mS; hump 2.3–3.6 % | same | value at 0 minus chord between ±2 mV | yes |
| D-04, I-4 | spacings at −135 V: 0.35, 0.52, 0.22, 0.30, 0.15 mV; "range over more than a factor of two" | 0.33, 0.30, 0.24, 0.22, 0.29, 0.15 mV | a weak peak at 3.66 mV (3.62–3.75 at other gates) had been left out | no: corrected |
| 00, peak table | 5–6 peaks per gate | 7–9 | same extraction, weak peaks listed | no: corrected |
| E-01 | first-to-last 1.54, 1.33, 1.82 mV | 1.53, 1.33, 1.82 | 4.56−3.03; 4.06−2.73; 4.55−2.73 | yes |
| E-03 | L = 194 and 259 nm; LN needs 2.25–1.24 mV | same | h·3e5/(4e) = 3.10e-10 V m, divided by ΔV or L; πħ = h/2 | yes |
| E-03 (added) | 1.1 µm | 1.11 µm | 3.10e-10 / 0.28e-3 | new |
| E-05 | thermal width 0.51 mV; FWHM 0.046–0.14 | 0.51; about 0.044–0.14 | 3.5 × 8.617e-5 × 1.7; half prominence | yes; "about ten times" restated as mostly six to ten |
| F-01, Fig. 5 | hump 3.2, 1.1, 1.9, 2.1, 0.1 %; no peaks at 5, 7.5, 15 K | 3.2, 1.1, 1.9, 2.0, 0.1 %; none (only ripples of prominence about 0.02 mS) | as for D-01 | yes |
| B-06 | InO shunt lowers R by about 10 % from 2 to 10 K | 990 → 901 Ω | 1/(1e-3 + 1e-5) and 1/(1e-3 + 1.1e-4) | yes (geometry assumed) |
| 00, methods, B-03, I-5 | bare-flake R(T) starts at 4.0 K | about 2.7 K | leftmost curve point on the tick scale of Fig. 2a | no: corrected; still above the 2 K onset |

## 3. Quotations

All 34 claim texts were compared with the paper by `build_claims.py`: 32 exact, 2 not found by the script (C-01, E-06; column breaks and symbols), both checked by hand and verbatim. The short quotations in the synthesis ("remains undetermined", "Both effect disappears", "purchsed") are verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; the synthesis appendix was edited to match for C-05, D-04, E-06 and F-01.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | features appear only with InO and vanish on warming | yes | none | — |
| B-05 | 2 K onset above a global TC is what fluctuations give | yes | none | — |
| C-04 | doping shift shows charge exchange with InO | yes | none | — |
| C-05 | the sentence only says when the features appear, and Figs. 2, 4, 5 show that | no | verdict lowered to Partially Supported, severity to Major | Fig. 2a (surface-dominated below about 40 K) with Fig. 2b inset and Figs. 4, 5: the coincidence stands; dependence on the surface states does not |
| C-06 | the features change with gate voltage (Fig. 4) | no | answered in the block and I-2 | — |
| D-01 | a maximum is visible at all gates | yes | none | — |
| D-02 | disorder can enlarge the InO gap | partly; no test identifies Andreev reflection in any case | none | — |
| D-04 | counting the weak peaks, the ladder is nearly periodic | no: the weak peaks had been omitted | evidence corrected; verdict and severity kept (extra peaks, no analysis); confidence High → Medium | — |
| E-01 | "spacing" means an end-to-end distance | yes | none | — |
| E-03 | vF,N differs from vF | yes: only one value is given | none | — |
| E-04 | thickness argument | yes | none | — |
| E-05 | bias is shared among series junctions | yes | none | — |
| E-06 | "predominantly" above 2Δ, not exclusively | no | verdict Contradicted → Partially Supported (Minor kept) | Eq. (1), p. 4: eV ≥ Δ allows the statement when the level spacing is large; the threshold alone is wrong |
| F-01 | the peaks do weaken and the hump is gone at 15 K | partly | severity Major → Minor | Fig. 5 and p. 4 ("ZBC vanish at T = 15 K"): only "progressively" fails, for the hump; the temperature conclusions are judged under F-02 to F-04 |
| F-02 | a zero-bias maximum is still there at 7.5 K | yes | none (Critical kept: the oscillations are gone at 5 K and nothing shows either feature up to 10 K) | — |
| F-03 | hump persists to 7.5 K and is gone by 15 K | yes | none | — |
| F-04 | the body hedges that T* is undetermined | yes: the abstract does not | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Weak peaks omitted, inflating the spacing scatter | peak table and D-04 evidence redone; related text updated | 00, group_D, group_E, 06, claims.json | D-04, E-01, E-03 | no (D-04 confidence Medium) |
| 2 | Bare-flake R(T) start given as 4.0 K | about 2.7 K | 00, 05, group_B, 06 | B-03 | no |
| 3 | C-05 rated as having no narrower form although the block stated one | Partially Supported, Major | group_C, 06, claims.json | C-05 | yes |
| 4 | E-06 Contradicted despite "predominantly" | Partially Supported | group_E, 06, claims.json | E-06 | yes |
| 5 | F-01 rated Major for a non-monotonic hump | Minor; listed among minor points | group_F, 06, claims.json | F-01 | no (severity) |
| 6 | Point-contact source reports dips, synthesis did not say so | stated | 06 | E-05 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (Tomasch) and C-013 (McMillan and Anderson), cited by the paper for its resonance formulas; no verdict rests on them. C-006 and C-008 were read as abstracts only. F-05 rests on the preprint of Ref. [30]; the published version was not opened.
