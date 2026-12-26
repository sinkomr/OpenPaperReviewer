# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-004, C-005, C-007, C-008, C-009, C-010, C-011 (9 sources).

Records: `verify_citations.py` reported 9 matches (the C-009 title, which the lookup returns with markup, was compared by hand). Quotations for C-001, C-002, C-007, C-008, C-010 and C-011 were matched against the preprint copies; C-004 against the publisher abstract as deposited at Crossref, which also carries the finite-momentum proposal that E-06 attributes to it. The quotations for C-005 and C-009 (abstract only) were taken as recorded; no Major finding rests on them.

For the Major findings: C-007 contains no diode or nonreciprocity measurement (text search of arXiv:2211.07745v2) and reports upturns of Bc2(T) and Jc(B) and six-fold anisotropy. C-002 cites the Nb/V/Ta diode work as a case its mechanism may explain.

## 2. Numbers

Figure values were re-read from pages rendered at 300 dpi.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-1: largest critical field at 0.95 Jc | 0.145 T | 0.145 T | highest point of Fig. S3 | yes |
| B-03, E-01: ΔBc2 predicted from current data | −14 ± 3 mT | −14 mT | 2.0/140 T; Fig. S8 ΔJc, Fig. S7 slope | yes |
| B-03: measured ΔBc2 at 0° | −11.7 mT (J>0), +17 mT (J<0) | same | Fig. S4 | yes |
| I-1: Ic change for 0.1° | 20–28% | 21%, 28% | 1 − 2.65/3.36; 1 − 2.42/3.36 | yes |
| C-04: tilt values at −0.2 T | 1.3, 1.7, 2.8, 3.5, 4.9 | same | Fig. S9 | yes |
| C-04: error for 0.1° | 0.2 kA/cm² | 0.18 | (4.9 − 1.3)/2 × 0.1 | yes |
| E-05, C-07: high-field lobes | 8.6, 4.0, 3.3 | same | Fig. S9 | yes |
| C-09: field scales | 0.14 T, 0.96 T | 0.144 T, 0.958 T | Φ0/d², Φ0/(dξ), ξ = 18.0 nm | yes |
| B-05: odd-part maximum | 2–3° | 3° (J>0), 2° (J<0) | Fig. S5; Figs. 1d and S6c near 2.5° | yes |
| A-03: ξ(0) | 12.8 nm | 12.78 nm | √[Φ0/(2π × 2.02 T)] | yes |
| A-04: Tinkham values | 1.93, 1.84, 1.70, 1.22 T | 1.933, 1.840, 1.704, 1.217 | root of the Tinkham equation | yes |
| E-07: field from formula | 0.53 T | 0.528 T | Φ0√3/(π d ξ) | yes |
| C-03: offset effect | 0.9 kA/cm² | 0.91 | 2 × 1.3 mT × 350 | yes |

## 3. Quotations

All 35 claim texts were matched against the paper's text: 31 exact, 2 as words only (A-02, C-06, numbers and symbols differ in extraction), 2 not found by the script (C-04, D-03). C-04 and D-03 were checked by hand on pp. 4–5 and are verbatim across column and page breaks. Other quotations of the paper in the review files were matched mechanically; the only paper quotation not matched is the C-06 claim text, for the reason above.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the changes. The synthesis table was updated to match. Two stray claim references in Group C were wrong ("C-10", which does not exist, in C-02; "E-06" for E-05 in C-03).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | The sentence is about ΔBc2, which Fig. 1d separates; ΔBc2 is the low-field diode effect; the diode data are tilted in Fig. S9. | partly | confidence High → Medium; severity kept Major | — (none of these reaches the signal near Bc2, which the title and abstract put at the centre) |
| E-03 | A protocol need not be applied to every data set, and ΔBc2 is a diode quantity. | partly | wording corrected; severity kept Major | — |
| C-04 | The peak is largest at the calibrated zero and keeps its sign with tilt; the conclusions say only "not solely" and that vortex contributions are not excluded. | no | severity lowered Major → Minor | Sec. III, p. 5–6 ("diﬀicult to explain solely by out-of-plane vortex rectification"; "vortex-related and other orbital mechanisms cannot be excluded"). The limit is stated and the conclusions do not ignore it. |
| C-09 | A second argument (the sign reversal) is independent of the field scale; the sentence is hedged and the paper says vortex contributions are not excluded. | no, the sign argument was left out | verdict Unsupported → Partially Supported; severity Major → Minor; confidence High → Medium | Sec. II, p. 5 ("not naturally expected within this picture"; "while vortex-related contributions cannot be excluded") and Sec. III, p. 6. No conclusion needs narrowing. |
| E-01 | The paper says that the quantities use one criterion, that ΔBc2 is at 0.95 Jc, that ΔTc and ΔJc are the same response and that ΔTc is not an equilibrium shift; it claims no independence. | no | verdict Partially Supported → Supported; severity Major → none; confidence High → Medium | Sec. II, p. 2 (criterion), Fig. 1d caption, Sec. II, p. 5, Sec. III, p. 5. The abstract sentence holds as written under the paper's definitions. |
| E-02 | The claim is only a resemblance and Sec. III says the state is not established. | yes (I-2) | none | — ("These observations" include the diode peak and Tc, which the cited experiment does not report) |
| E-04 | Sec. III says the nature of the state is open; Sec. I words it as probes of high-field responses. | partly | severity kept Major | — (the abstract still says "unconventional superconducting states") |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 faulted a point the paper states itself | Supported; issue removed; relation moved to Section 2 | group_E, synthesis, claims.json | E-01 | yes |
| 2 | C-09 omitted the paper's sign-reversal argument | Partially Supported, Minor; moved to Section 4 | group_C, synthesis, ref_9, claims.json | C-09 | yes |
| 3 | C-04 rated Major against a limit the conclusions state | Minor; moved to Section 4 | group_C, synthesis, claims.json | C-04 | no |
| 4 | B-03 confidence too high for a judgement on scope | Medium; reply weighed in the block | group_B, synthesis, claims.json | B-03 | no |
| 5 | E-03 said the method was not applied to the diode data at all | Limited to the data near Bc2 | group_E, claims.json | E-03 | no |
| 6 | Wrong claim references in C-02 and C-03 | C-09, E-05 | group_C | C-02, C-03 | no |
| 7 | Issues, summary, open questions and counts followed the old ratings | Rewritten: I-1 (B-03, E-03), I-2 (E-02), I-3 (E-04) | synthesis, group_C, group_E | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-004, C-005 and C-009 were read as abstracts only, and preprints stand in for the published versions of C-001, C-007, C-008, C-010 and C-011.
