# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open. Citation ids C-001 to C-010 are valid (10 sources). The record lookup (`verify_citations.py`) gave 10 matches; the only notice is the acknowledgements-only correction on C-006.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Re-opened in this phase because a Major or Contradicted finding rests on them: C-003 (B-08, E-01, E-02), C-005 (D-07), C-006 (D-05; main text read to the end, supplementary notes not read), C-009 (E-02; abstract through OpenAlex). The abstracts of C-002 and C-007 were also re-read. For the others the recorded quotation was checked against the statement attached to it. The review's "averages of 90–110 meV" for C-003 was narrowed to "above 90 meV", which is what the text read here says.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | 0.396, 0.406 eV | 0.396, 0.406 | 1239.84/634 − 1239.84/795 (and /800) | yes |
| B-02 | 0.361 eV | 0.361 | 1239.84/639 − 1239.84/785 = 1.940 − 1.579 | yes |
| B-04 | 2.38 eV, 521 nm | 2.38, 521 | 1.579 + 0.8; 1239.84/2.379 | yes |
| B-05 | about 1.5 % | 1.4–1.5 % | 38/(38×70), peaks read from Fig. 1f | yes |
| B-08 | about 50 meV | 50 | 360 − 310 | yes |
| C-03 | excess 4–6 over background | about 4–7 | points of 2.5–3.7×10⁴ over a dashed line near 5×10³ | restated as 4–7 |
| C-03 | points at 770–773 nm "as high as the peak" counted against it | the exponential itself is about 3×10⁴ there | Fig. 2c fit line | no; removed |
| C-04 | about 19 meV | 18.9 | 93 meV / ln(2.6×10⁵/1.9×10³) | yes |
| D-01 | ratio about 2 (3c) and 3–4 (3d) | about 2–3 and about 6 | histogram bars of Fig. 3d digitised: σ 2.04 and 0.32 kcts | no; corrected |
| D-05 | 2.3 | 2.33 | 2.1/0.9 | yes |
| D-05, C-006 | radiative ratio 1.1–1.3 | 1.11–1.33 | (kX⁻ − kAuger)/kX from Table 1 | yes |
| D-06 | 9.1 kcts/s threshold cannot give 69 % on the map scale | confirmed by eye | Fig. 4b against 4c | yes |
| E-02 | 8×10⁻⁷ | 8.3×10⁻⁷ | exp(−360/25.7) | yes |

## 3. Quotations

All 39 claim texts were matched against the text extraction: 35 exact, 1 as words only (C-01, the exponent is rendered in a math font), 3 not found (D-06, E-02, G-01). The three were checked by hand: each is verbatim and correctly located, and the mismatch is a line break with a hyphen (D-06 "fluorescence-/lifetime", G-01 "sub-/gap") or math-font symbols (E-02). The quotations of p. 6 in E-06 and I-1 and of p. 9 in E-02 are verbatim.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated for D-01, D-05, E-03, F-03 and G-01. The synthesis header said citation verification "partial" while every entry in the citations table was confirmed; it now says "all".

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-06 (Critical) | p. 6 already says the data do not determine the sign, and the text says "trion-like". | yes: the title states initialisation of trions without that limit, and no narrower form keeps it | none | — |
| B-06 | The control is shown, in SI Fig. S1a, "under our measurement conditions". | yes: it cannot be read here and the main text gives no limit or factor | none; severity conditional on the unseen SI | — |
| C-03 | A run of consecutive points, also seen in one nanocavity (Fig. 2b), is not noise; error bars may be particle spread shared by all wavelengths. | partly | text rewritten to credit this and to drop the invalid 770 nm argument; verdict and severity kept (particle-to-particle reproducibility and filter artefacts not addressed) | — |
| D-01 | Fig. 3d compares both pumps at matched 130 µW/µm²; the factor of ten is not used by any conclusion. | no | severity lowered Major → Minor | p. 6, item (5), and Fig. 3e use only the rise with power; neither the Abstract nor the Conclusions use the factor, so they stand |
| D-04 | The decay extends well beyond the response, so it is not pump leakage alone. | partly | answered in the block; kept Major because the 780 nm source and filters are absent | — |
| D-05 | The text says only "consistent with" and "can have", and p. 6 says the sign is undetermined. | partly | severity lowered Major → Minor; headline set to no, since the sentence is on p. 4 and the Abstract's "shorter prompt decay" is judged in E-01 | p. 4 "consistent with" and "different emitting populations or relaxation pathways"; p. 6 "do not uniquely distinguish". The pathway conclusion is judged separately (E-01, Major) |
| D-06 | Delays of 1–2 ns are "comparable" at this resolution; the map may use a different count measure. | partly: no such definition is stated, and no per-state mean | none | — |
| D-07 | The claim is hedged, and changes of pump coupling are changes of access. | no for the second point | alternatives rewritten (collection efficiency, not access as such); hot-carrier argument removed; verdict kept | — |
| E-01 | The claim says "support", not "prove". | yes: the three observations do not discriminate the pathway | none | — |
| E-02 | The Boltzmann factor alone argues against thermal promotion, and SI S13 shows the trend. | yes: a single Boltzmann factor does not exclude multi-phonon routes, and S13 is unseen | none | — |
| E-03 | It is labelled a proposal, and p. 7 says reverse transfer is unproven. | yes: neither priming nor reset is measured | confidence High → Medium | — |
| F-03 | It is offered only as support for "a role". | no | severity lowered Major → Minor | Abstract and p. 8 claim only an environmental influence (F-04, Supported); the proposed cycle (p. 6–7) keeps vibrational reset as an alternative and does not rest on Fig. 6e, so every conclusion stands |
| G-01 | The sentence says "explore", and p. 8 calls for direct tests of charge-state selectivity. | no | verdict raised from Partially Supported (Major) to Supported (no severity) | Abstract "explore selective optical access"; p. 8 "motivating direct tests of charge-state selectivity and spin preservation" |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 3d ratio understated; the 100-fold power difference was applied to Fig. 3d, which is matched | ratio restated, severity Minor | group_D, 05_methods, 06_synthesis, claims.json | D-01 | no |
| 2 | 770–773 nm points counted against the resonance although the background is equally high there; Fig. 2b recovery not mentioned | block and I-2 rewritten | group_C, 06_synthesis | C-03 | no |
| 3 | Severity and headline status of a claim worded "consistent with" | Minor, not headline | registry, group_D, 06_synthesis | D-05 | no |
| 4 | "one-component amplitude" wording; response comparison missing | rewritten | group_D, 06_synthesis | D-04 | no |
| 5 | D-07 treated any coupling change as contrary to "access" | rewritten; note that the Abstract says "indicating" | group_D, 06_synthesis | D-07 | no |
| 6 | Severity of an inference no conclusion uses | Minor | group_F, 06_synthesis | F-03 | no |
| 7 | A prospect judged as an assertion of charge access | Supported; depends on B-01 | registry, group_G, 05_methods, 06_synthesis | G-01 | yes |
| 8 | Not noted: Fig. 3e has no sPL data though p. 6 cites it for "not sPL"; Fig. 3d axis label | added | group_D, 06_synthesis | D-01, D-02 | no |
| 9 | Average gain for ref. 28 given as 90–110 meV | "above 90 meV" | group_B | B-08 | no |
| 10 | Citation verification "partial" with all entries confirmed | "all" | 06_synthesis, run.json | — | no |
| 11 | "Control is not shown" for a control in the unsupplied supplement | "only in the unavailable supplement" | 06_synthesis | B-06 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-002, C-007 and C-009 were read as abstracts only; C-006's supplementary notes were not read, so the statement that the factor of two is absent applies to its main text.
