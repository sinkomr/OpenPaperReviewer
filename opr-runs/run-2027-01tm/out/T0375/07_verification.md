# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them; same model, claude-sonnet-5-6, effort medium)
Web access: yes (Crossref lookups and OpenAlex abstracts; full texts from the copies Phase 4 saved)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Zheng et al., J. Alloys Compd. (Ref. 15) | metadata | could not open | — | stays unverified; Phase 4 logged the search for an open copy |
| C-015 | Deng et al., Nat. Phys. (Ref. 12) | full_text (preprint) | error: the recorded quotation was from Ref. 3, not from this paper | other | quotation replaced with one from arXiv:1603.08508v2; F-07 unchanged |
| C-020 | Barin (Ref. 24) | none | could not open | — | stays unverified |
| C-021 | Ahmed et al. (Ref. 27) | metadata | could not open | — | stays unverified |
| C-022 | Kumar et al. (Ref. 29) | metadata | could not open | — | stays unverified |
| C-024 | Barin, Knacke, Kubaschewski (Ref. 25) | metadata | could not open | — | entry was missing; added as unverified |

Valid: C-001 to C-008, C-010 to C-014, C-016 to C-019, C-023 (18 sources). Records: 24 of 24 match (verify_citations.py). Quotations of full-text sources were matched against the saved copies (C-001, C-002 and C-005 by eye, across column breaks); those of abstract-only sources against the OpenAlex abstracts. The quotations for C-003 and C-011 did not show the specific statement attached to them and were replaced with ones from the same copies that do.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, Eq. 3 | 1.01 and 1.55·10²⁰ m⁻² | 1.02, 1.55 | 4πMs·t·Δα/(gμB), Δα = 0.0417 and 0.0821 | yes |
| C-02, Au limit | 1.2·10¹⁹ m⁻² | 1.20·10¹⁹ | 0.466·10¹⁵ ÷ 3.874·10⁻⁵ | yes, bare value |
| C-02, ratio | 13 times | 13 bare, 6.4 Sharvin-corrected | 1/g̃ = 1/0.466 − 1/(2×0.46) gives 2.44·10¹⁹; 15.5 ÷ 2.44 | incomplete: corrected |
| E-04, E-05 | θ = 1.5%; 1.67% without h_RF; 1.0% after subtraction | 1.50, 1.67, 1.00 | J_c/(J_S·λ·tanh(10/17)) | yes |
| E-06 | 5.6·10⁵ A/m² | 5.60·10⁵ | Eq. S1 with the stated inputs | yes |
| B-04 | α = 16.9, 57, 110, 91 (10⁻³) | 16.9, 57.3, 109, 90 | unweighted refit of Fig. 3B points re-read | yes |
| B-04 | δα of order 10·10⁻³ | 11·10⁻³ | 106 Oe ÷ rms frequency 15.1 GHz, converted to α | yes |
| D-02 | λ ≈ 6 nm, 3–11 nm | 5.9 nm, 3.0–14.5 nm | profiled least squares on α(t) | range no: now 3–15 (6–29 with e^(−2t/λ)) |
| E-02 | 0.0425 and 0.0165; 2.6 | 0.0425, 0.0167; 2.55 | Fig. 4 peaks | yes |
| B-02 | about 978 and 548 emu/cc | 978, 547 | Eq. 1 at 21 GHz, Fig. 2A | yes |
| B-06 | 1.39 and 1.27 kOe | 1.39, 1.27 | Eq. 2 | yes |
| C-04 | 74%, 97%, 53% | 74, 97, 53 | Table 1 | yes |

## 3. Quotations

All 43 claim texts were compared with the paper: 42 match exactly; D-01 differs only in the extraction of the subscript in "MoTe₂" and is verbatim. Page numbers were checked per claim: C-05, C-06 and C-07 are on p. 6, not p. 5 (corrected).

## 4. Consistency

claims.json was built from the registry and the blocks. The synthesis table agrees with it for all 43 claims (validate_review.py).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | The interface limit is for ideal Fe, ignores the Sharvin correction, and ΔH0 is below the quality threshold (p. 5) | partly | answered with evidence: corrected limit (factor 6 still), ΔH0 sentence added; verdict and severity kept | — |
| E-04 | If g is overestimated, θ is underestimated, so the stated value is conservative | yes: rectification, reference subtraction and λ act in either direction | factor updated; kept Critical | — |
| F-01, F-03 | "Competitive" and "comparable" are qualitative, and even 1% is within Pt reports | yes: no θ is established | none | — |
| A-06 | Refers to Ref. 5 for details; TEM from nine areas | yes | none (the device films 6, 10, 22 nm remain undocumented) | — |
| B-04 | Enhancement over the reference is far larger than any revised error; the scatter is acknowledged | no | severity lowered Major → Minor | Table 1 and Fig. 2B, p. 4–5: α of 99.8 against 17.7 survives ±12, so every conclusion stands with a corrected uncertainty; λ is judged separately in D-02 |
| C-03, C-07 | The Au-spacer stack is plainly more damped | yes | none | — |
| D-01, E-03 | The sentences are hedged ("compatible with", "apparent plateau") | yes: θ is built on them | none | — |
| D-02 | The fit agrees with the single-sample g | yes (D-03) | none; λ range corrected | — |
| E-01, E-02 | Both field directions and a reference were measured; lines are symmetric | yes | none | — |
| E-06 | Arithmetic and h_RF are given | yes | none | — |
| E-07 | Hedged side remark ("compatible with", "can be originated by") | no | severity lowered Major → Minor | Conclusion, p. 9: makes no topological claim, so every conclusion stands without the remark (Sec. 4, p. 9) |
| E-08 | Hedged ("likely preserving") and not carried to the conclusions | no | severity lowered Major → Minor | Conclusion, p. 9 and Abstract: neither relies on preserved topology; the enhancement half of the sentence is judged in C-03 |
| F-02 | Damping enhancement is large | yes | none | — |
| F-04 | Sec. 3 gives the correct factor of two, and the conclusions do not repeat "order of magnitude" | yes | none: the Introduction offers it as a main result, which has to be narrowed | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Au limit given only as the bare value; "13 times" | Sharvin-corrected 2.4·10¹⁹ added; "6 to 13 times"; θ factor "6 to 13"; ΔH0 reply added | group_C, group_E, 01, 05, 06 | C-02, E-04 | no |
| 2 | λ range 3–11 nm did not reproduce | 3–15 nm (6–29 nm) | group_D, 06 | D-02 | no |
| 3 | B-04 rated Major | Minor; I-4 retitled | group_B, 06, claims.json | B-04 | no (severity) |
| 4 | E-07, E-08 rated Major | Minor; former I-6 moved to section 4, I-7 renumbered I-6 | group_E, 06, claims.json | E-07, E-08 | no (severity) |
| 5 | C-015 quotation taken from another paper | replaced; status corrected | citations.json, 06 | F-07 | no |
| 6 | Quotations for C-003, C-011 did not show the statement | replaced | citations.json | C-02, F-05 | no |
| 7 | Ref. 25 had no citation entry | C-024 added, unverified | citations.json, 06 | C-05 | no |
| 8 | C-05 to C-07 located on p. 5 | p. 6 | 02, group_C, ref_26, ref_28, claims.json | C-05, C-06, C-07 | no |

Final sweep: after corrections, no source is marked as removed, and the only erroneous item (the C-015 quotation) appears in no phase file.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-009 (Ref. 15): the paper's comparisons of g, λ and θ with it could not be checked (D-06, D-07, F-04, F-06). F-04 rests on the paper's own inconsistency.
- C-020, C-024 (Refs. 24, 25): Mo–Au thermochemistry (C-05, Cannot Evaluate).
- C-021, C-022 (Refs. 27, 29): Co–Te formation energy (C-06).

Not verified: published versions of the sources read as preprints; full texts of the abstract-only sources; the erratum cited as Ref. 34.
