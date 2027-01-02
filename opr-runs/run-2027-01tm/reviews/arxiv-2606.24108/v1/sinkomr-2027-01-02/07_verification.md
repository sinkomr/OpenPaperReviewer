# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened. Records of all 16 entries were looked up (verify_citations.py: 16 match). Recorded quotations were matched against the downloaded preprint texts. Sources behind Major findings (C-001, C-004, C-008, C-009, C-011) were reread at the relevant passages.

Added in this phase: C-015 and C-016, for the article numbers of references [38] and [42], which the synthesis cited without an entry (arXiv abstract and Crossref record).

Missed earlier: C-001 shows no Knight-shift fall for B∥c at 16 T (text and Fig. 5B), which bears directly on D-09.

Valid: C-001 to C-016 (16 sources).

## 2. Numbers

Gap models were recomputed independently: Δ(T) = Δ0 tanh(1.74 √(Tc/T − 1)), isotropic Fermi surface, 1/T1T normalized at Tc, on values read from Fig. 5 (cropped at 600 dpi). rms is of the ln-residual.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-1: 6 T, Phase A, free ratio, point / line | 0.09 / 0.06 | 0.008 / 0.046 | points 5.0, 5.2, 5.41 K; ratios 7.0 / 7.4. The stated pair is reproduced only by adding 5.49 and 5.71 K (0.088 / 0.055), which lie above T* and outside Phase A | no, corrected |
| D-04, I-1: 5 T, Phase A, free ratio | 0.07 / 0.07 | 0.018 / 0.076 | points 4.9–5.54 K; with 5.75 K added: 0.072 / 0.070 | no, corrected |
| D-04: paper's ratios 6.61 / 5.47 | point "somewhat closer" | 6 T 0.056 / 0.168; 5 T 0.138 / 0.283 | same windows | no, understated |
| D-04: sensitivity | — | Tc − 0.1 K: 6 T 0.033 / 0.029; 5 T 0.044 / 0.050 | also Δ(T) coefficient 1.5 to 2.2 | added |
| C-05, I-2: one-gap curve against 6 T data, 2.4–5.49 K | within 22 % (12 % broadened) | within 18 % (10 %) | ratio curve/data 0.89–1.18; broadening 0.02 Δ0: 0.94–1.10 | no, tightened |
| C-05, I-2: point nearest Tc | data 14–22 % below | curve 21 % (6 T) and 19 % (5 T) above data | line-node curve 10 % and 9 % above | roughly; restated |
| D-01, I-2: jump at 3.7 T for abrupt rotation | 0.17 % | 0.16–0.19 % | (1 − Y) × (Kn − 0.21), Y = 0.26 at 4.2 K, Kn 0.43–0.47 | yes |
| D-02: drop at 4.6 K (5 T), 5.0 K (6 T) | 0.15, 0.11 % | 0.14–0.16, 0.10–0.12 % | same | yes |
| D-09: line-node, d∥c, 10 T, 4.5 K | 0.05 % | 0.047–0.056 % | same | yes |
| E-03: Zeeman energy; ratio | 0.75 meV; about 80 | 0.754; 80 | 0.0579 × 13; 60 / 0.754 | yes |
| D-11: Pauli field | 11.4 T | 11.4 T | 1.84 × 6.2 | yes |
| C-01: printed expression in the normal state | 1 | 1 | ∫ f(1−f) dE from 0 = kBT/2 | yes |
| C-02: 13 T, polar best ratio, rms; point rms | 5.9, 0.09; 0.30 | 5.95, 0.08; 0.28 | all points below Tc | yes, approximately |
| C-03: line-node from Tc at 2.4 K, 6 T | up to 8 times | 8.0 | curve/data | yes |
| C-04: 10 T | point 20 % below; line within 6 % | 19–23 %; within 4–8 % | 4.01–4.41 K; 4.41–5.0 K | roughly; "about 8 %" |

## 3. Quotations

All 37 claim texts were matched by build_claims.py: 27 exact, 2 as words only (C-05, D-03; read against pp. 1 and 3, verbatim), 8 not matched (A-02, A-03, A-05, B-03, C-01, C-02, C-03, C-04; symbols, equations and line breaks; none is Critical or Major). Of these, only B-03 and C-04 were also compared with the page images; the other six were not checked by hand.

## 4. Consistency

claims.json was rebuilt from the registry and blocks; no disagreement remains between blocks, synthesis table and claims.json. Group D and E counts were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 (was Critical) | One point-node curve fits through Phase A and T*(K); at 5 T the fit uses Phase A points only; inside the interval it beats a line-node curve | partly, with wrong numbers | verdict Unsupported to Partially Supported; severity Critical to Major | Figs. 4d, 5c, 5d and p. 4 ("can well fit the data"): point nodes are consistent and preferred, so a narrower claim stands; not firmer, because Tc − 0.1 K removes the margin |
| D-03 (was Critical) | With d ⊥ c and point nodes, only the helical states of Table I remain; p. 4 says "consistent with" | partly | verdict Unsupported to Partially Supported; severity Critical to Major | p. 4 and Table I; Fig. 2a: d ⊥ c is shown and helical remains the candidate |
| C-05 | Fig. 5c,d show a bend at T*, and near Tc the line-node curve is closer | yes | none (numbers restated) | — |
| D-01 | K and 1/T1 give three combinations of d direction and gap | partly | none; wording now allows an indicated third regime | — |
| D-09 | Fig. S4 shows no decrease at 13 T, and earlier data agree | no | verdict Cannot Evaluate to Supported; severity Major to none | p. 3 and C-001 (16 T, Fig. 5B) |
| E-03 | "Weak" means the pinning left after averaging over the three-dimensional sheet | partly | verdict Contradicted to Unsupported; severity stays Major | p. 7: averaging argument |
| E-04 | Normal-state isotropy [22] is an independent support and the text is a proposal | partly | severity Major to Minor | p. 7 (isotropy [22]) and p. 1 ([19], [20]): dropping [39] leaves the proposal as stated; its missing energy estimate is counted in E-03 |
| E-06 | Table I states are topological by theory and the phases are tuned by B and T | yes | none | — |

Also changed outside Critical and Major findings: E-01 Unsupported to Partially Supported (the thin-film condition gaps the nodes, which the block had not considered); its Blocked by line was removed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Phase A fit included points above T*, outside Phase A | recomputed; Critical issue replaced | group_D, synthesis, claims.json | D-03, D-04 | yes |
| 2 | 16 T Knight-shift data of C-001 overlooked | added | group_B, group_D, ref_17, citations, synthesis, 05_methods | D-09, B-06 | D-09 yes |
| 3 | 60 meV splitting taken to contradict a claim about effective pinning | verdict lowered | group_E, ref_19, synthesis | E-03 | yes |
| 4 | E-04 severity double-counted E-03 | Minor | group_E, synthesis | E-04 | severity |
| 5 | Thin-film condition not considered | verdict changed | group_E, ref_32, synthesis | E-01 | yes |
| 6 | Model percentages in C-05 and C-04 | restated | group_C, synthesis | C-04, C-05 | no |
| 7 | References [38], [42] had no citation entry; [18] first-author mismatch not listed | added | citations, synthesis | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All were read as preprints; C-015 and C-016 as abstracts and records only. Background references of the paper were checked by record only and no finding rests on them; [4] was not checked. Not verified: Figs. S1 and S4 and the published version.
