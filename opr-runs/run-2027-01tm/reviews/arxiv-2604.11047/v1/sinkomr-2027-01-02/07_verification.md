# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-016 | Salis et al., J. Phys.: Condens. Matter 30, 505602 (2018), ref. 12 | none | could not open | — | entry added as unverified; no finding rests on it |

Valid: C-001 to C-015 (15 sources). Records: `verify_citations.py` matched all 15 with an identifier (first author and year; titles absent from some reference strings or differing only by markup). Quotations were searched for in the local preprint texts; those the plain match missed because of line breaks or columns were found by hand search. The C-011 and C-012 abstracts were fetched again from OpenAlex. The journal reference Phys. Rev. B 109, 134507 is on the arXiv abstract page.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04 | 1.39, 1.31, Tc = 1.31 K | 1.393, 1.306, 1.31 | 0.18/(0.08617 Tc) | yes |
| D-05 | Δ/kBTc ≈ 2.1; ratio of gaps 1.8 | 2.13; 1.81 | 0.326/(0.08617×1.78); 326/180 | yes |
| E-01 | 267 nm | 268 nm | 3π²ħ/(ρ0 e² kF²), ρ0 = 1.5 µΩcm, kF = 5.5×10⁹ m⁻¹ | yes |
| E-01 | κ ≈ 0.47, 0.34; ≤ 200 nm | 0.467, 0.341; κ = 0.71 at 195 nm | 39(1/1800 + 1/l)(1 + 1800/l)^1/2 | yes |
| D-01 | χ² ≈ 6, 7.5, 20 | 6.2, 7.5, 19.5 | refit of points re-read from Fig. 3a, Tc = 1.5 K | yes |
| D-03 | 59.3 … 31.0 and 61.2 … 44.2 µm⁻² | same | Δ0 = 0.18 meV, Tc = 1.5 K | yes |
| D-04 | refit ratio 2.1 to 1.3 | 2.13 to 1.27 | same refit, Tc = 1.31 and 1.6 K | yes |
| C-05 | 122 nm, 1.06, 24.9 mT | 122.3, 1.063, 24.9 | ξ = (Φ0/2πµ0Hc2)^1/2 | yes |
| C-06 | residuals; 130 nm, 21.3 mT | +0.13 −0.10 −0.17 −0.22 −0.09 +0.07; 130 nm, 21.4 mT | Eq. 6 on points re-read from Fig. 3b | yes |
| F-01 | 2.6×10²⁷ m⁻³ | 2.64×10²⁷ | 1.58 me/(µ0 e² λ²) | yes |
| F-02 | 7–16 times | 7.1–15.8 | ratios to 1.67 and 2.8×10²⁶ | yes |
| F-03 | 0.026; Tc ≈ 1.2 K | 0.0258; 1.21 K | 1.6/62; 0.0195×62 | yes |

## 3. Quotations

All 34 claim texts were run through `build_claims.py` against the reading-order text. 19 matched exactly. 15 were not matched (B-03, B-04, C-04, C-05, C-06, C-07, C-08, D-03, D-04, D-06, E-01, F-01, F-02, F-03, F-04), owing to symbols and column breaks; they were compared by eye with the text and page images and no wording error was seen. None belongs to a Critical or Major finding.

## 4. Consistency

Scrutiny blocks, synthesis table and `claims.json` agree after the corrections below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (was Partially Supported, Major) | The sample is dirty and Tc is unchanged, so a symmetry-imposed nodal gap is implausible; tunnelling and irradiation work find a full gap | no | verdict lowered to Supported | p. 4 (l = 267 nm), p. 6 (saturation), Sec. IV (Tc = 1.6 K), with C-004 and C-015: the full gap holds although λ(T) alone excludes only a clean nodal form |
| E-02 (was Partially Supported, Major) | The claim says "likely"; clean crystals are type-I, ref. 18 induces type-II by disorder, these crystals have RRR 47 against > 200 | partly | verdict lowered to Supported | abstract (wording), p. 2 (ref. 18, RRR): every alternative the block listed is itself disorder |
| E-03 (was Partially Supported, Major) | Ref. 18 already shows the transition; the new crystals agree | partly | verdict lowered to Supported; confidence High to Medium | p. 2 (ref. 18): the statement is established by the cited work together with this result |
| E-01 (Major) | 267 nm also lies below ref. 18's 375 nm, so type-II is expected | yes (marginal) | severity lowered to Minor; verdict kept, since the attribution to ref. 15 is wrong | p. 2 (ref. 18), abstract ("likely"): the disorder conclusion stands after the comparison is replaced |
| D-04 (Major) | No headline or conclusion uses the ratio | no | severity lowered to Minor | Abstract and Sec. IV give only "fully gapped", "s-wave": they stand with any of the ratios 1.3–1.6 |
| D-05 (Major) | Ref. 14 prints "2Δ/kBTc ∼ 2"; the sentence compares ratios | no | severity lowered to Minor; confidence High to Medium; printed ratio added | Abstract and Sec. IV do not use the comparison; p. 6 needs only a corrected sentence |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 did not weigh the disorder argument or the irradiation study's full-gap result | Supported | group_D, synthesis, citations, claims.json | D-01 | yes |
| 2 | E-02, E-03 narrowed although the cited work establishes them as worded | Supported | group_E, ref_18, synthesis, claims.json | E-02, E-03 | yes |
| 3 | E-01, D-04, D-05 rated Major although no conclusion changes | Minor | group_D, group_E, ref_14, ref_15, synthesis, claims.json | E-01, D-04, D-05 | severity only |
| 4 | Ref. 14's printed ratio "∼2" was not reported | added | group_D, ref_14, citations, synthesis | D-05 | no |
| 5 | D-06 did not say that C-015 prefers an unconventional, fully gapped state | added | group_D, synthesis | D-06 | no |
| 6 | Ref. 12 had no citations entry | C-016 added | citations, synthesis | — | no |

The methods and checklist files needed no change of verdict or severity. No source was marked as an error, so no sweep for a withdrawn source was needed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-016 (ref. 12), on which no statement of the review rests. Separately, the pair-breaking argument in D-01 is recalled textbook theory, and is marked so.
