# Verification log

Done in a fresh context: no (the tool offered no sub-agents, so the whole method, including this phase, was run by the same agent in one context; the phase was done as a separate pass over the finished files, but it did not have fresh eyes)
Web access: yes

## 1. Sources

`scripts/verify_citations.py` was run on `citations.json` (17 records): 17 match. Two first runs showed a year mismatch for C-008 and C-009 because their arXiv identifiers carry the preprint year (2015, 2000) against the journal years cited (2016, 2001); the identifiers were changed to the journal DOIs (which match) with the arXiv page kept as the URL read.

Sources whose result is error or could not open:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Liu et al., Chin. Phys. B 28, 077403 (2019) | metadata | could not open (record confirmed only) | n/a | A-03 kept Supported with Medium confidence; stays unverified |
| C-011, C-012, C-013 | Wollman 1993; Tsuei 1994; Tsuei and Kirtley 2000 | metadata | could not open | n/a | E-03, E-07 Supported with Medium confidence; stay unverified |
| C-014, C-015 | Kimura 2008; Joo 2019 | metadata | could not open | n/a | E-05 rests also on C-008 and C-002; stay unverified |
| C-016 | Graham, Morr, PRL 123, 017001 (2019) | metadata | could not open | n/a | E-06 rests on C-007 for its finding; stays unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-017 (10 sources). No citation error was found: no source was misattributed, unsupported or nonexistent. Ref. [43] (Ivanchenko and Zil'berman) was not located and is not in the citations table; B-05 rests on C-001 Eq. (2). No Contradicted verdict and no Critical severity exists, so none depends on an unverified source.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, Phase 1 | R_J from 3.00 to 0.20 MΩ | 3.00, 0.20 MΩ | 30 mV / 10 nA = 3.0e6 Ω; 30 mV / 150 nA = 2.0e5 Ω | yes |
| B-01 | 1/R_J from 0.33 to 5.0 µS; 1/R_J² 0.11 to 25 µS² | 0.333, 5.00; 0.111, 25.0 | 1/3.0 MΩ = 0.333 µS; 1/0.2 MΩ = 5.0 µS; squares | yes |
| B-08 | 1/R_J² at 85 nA = 8.03 µS² | 8.03 | (85 nA/30 mV)² = (2.833 µS)² = 8.03 µS² | yes |
| B-08 | line gives 12.5 nS at 85 nA (slope about 1.55) | 12.47 | digitised points (14 points, 1/R_J² >= 1.77): least squares through origin, slope = Σxy/Σx² = 1.553; 1.553 × 8.03 = 12.47 nS; Fig. 2(b) maximum 12.51 nS | yes (my reading of the image) |
| B-03 | exponent about 1.8 in 1/R_J | 1.81 | log-log fit of the same points: slope 0.904 in x = 1/R_J²; ×2 = 1.81 | yes (reading uncertainty of order ±0.1) |
| B-03 | roughly 16 percent of the top point in a linear term | 0.164 | two-term fit a·x + b·√x: a = 1.257, b = 1.233; b·5/(a·25 + b·5) = 6.17/(31.4 + 6.17) = 0.164 | yes |
| A-05 | 19 + 1.4 = 20.4 meV | 20.4 | Δ0 + Δt from Fig. 4 caption | yes |
| A-04 | floor about 40 percent of the peak in the Fig. 1(c) inset | 0.40 | floor about 15 nS, peak about 37 nS (read from the image) | approximate |
| C-01 | O/Cu contrast about 3 to 4 | 3.4 | mean A-path O maxima (6.9 + 7.9 + 5.6 + 9.9)/4 = 7.6 nS; Cu markers about 2.25 nS; ratio 3.4 | yes (image reading) |
| C-02 | A against B mean O values 7.6 against 5.5 nS | 7.58, 5.50 | (4.3 + 6.4 + 5.8)/3 = 5.5 | yes |
| Topic 3 | k_B T at 1.6 K = 138 µeV | 137.9 µeV | 8.617e-5 eV/K × 1.6 K = 1.379e-4 eV | yes |
| B-04 (illustrative, not from the paper) | E_J/k_B T about 0.002 to 0.01 | 0.0019, 0.0054, 0.0107 for Z_env = 50 Ω, 377 Ω, 1.5 kΩ | From [C-001] Eq. (2): dI/dV(0) = Ic² Z/(2 Vp²) with Vp = 2e Z k_B T/ħ, so Ic = sqrt(8 e² Z (k_B T)² g0)/ħ; with g0 = 38 nS, T = 1.6 K: Ic = 0.13, 0.36, 0.72 nA; E_J = ħ Ic/2e, divided by k_B T | yes (assumed Z_env; the paper gives none) |

## 3. Quotations

All 36 claim texts were compared with the paper's extracted text after removing punctuation and line breaks. Thirty-three matched directly; B-02, C-01 (page breaks inside the sentence) and B-06 (printed mathematics) were matched in pieces and by hand: the words are verbatim. Two claim texts contain an ellipsis (E-05, E-07) where printed formulae do not extract; they were matched piece by piece. Quoted phrases from the paper inside scrutiny blocks ('a residual quasiparticle tunneling background', 'slowly varying', 'complementary evidence', 'ideal reflection-symmetric junction' and others) were checked the same way. Quotations from outside sources were checked against the text of the opened sources. One quotation of [31] was corrected (the source reads 'quasiparticle tunneling current background', and my first draft omitted 'current'); see section 6. Locations are page numbers of the arXiv PDF.

## 4. Consistency

Verdict, severity and confidence in the scrutiny blocks, the Appendix A table of the synthesis and `claims.json` come from the same data file and were compared after generation; no claim differs. Headline severities follow the rubric (headline Partially Supported is Major: B-04, D-07, E-01).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| A-04 / M-1 (floor in g0) | The paper says the diagonal values are a quasiparticle background and the map is mainly about contrast; the Josephson peak is clearly resolved in Fig. 3(c,d). | yes: the contrast above the floor is still 3 to 4 and the review keeps C-01 and C-03 Supported | none; the verdict addresses only the label 'Josephson response' |
| B-04 (regime not shown) | The claim is hedged as 'consistent with'; Fig. 1(d) is the standard test used in the field and the companion paper uses it for FeSe. | yes, in B-04: scaling is accepted as support for pair tunnelling; only the phase-diffusive wording and the exponent are narrowed | none |
| C-08 (registry) | The Bi-above-Cu registry is standard and the overlay agrees with the topography and with the independent study. | yes: acknowledged with C-003; the verdict is Partially Supported, not Unsupported, and C-01 stays Supported | verdict kept after weighing (see section 6, row 2) |
| C-02 / M-3 (one window) | The text only says several unit cells; an independent group sees the same pattern; the effect is fixed by symmetry. | yes in C-02: C-003 is credited; the narrower statement is stated | none |
| D-07, E-01 / M-4 (no alternative state) | The paper never claims uniqueness: it says 'complementary evidence' and 'consistent with', d-wave is established, and the calculation has no adjustable parameters. | yes: E-01 and D-07 keep Major with the narrow form established, and the Supported D-04, D-05, D-06 are credited | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The quotation from [31] omitted the word 'current' ('does not account for the quasiparticle tunneling current background') | Restored the word | 03_scrutiny/group_A.md, 04_references/ref_31.md | A-04 | no |
| 2 | Draft verdicts: C-08 first drafted as Unsupported and C-01 as Partially Supported blocked by C-08; revised on the merits after reading [46], which states the same registry (Bi above Cu) | C-08 Partially Supported (Major), C-01 Supported (Medium); no blocked-by | 02, 03 group C, claims.json | C-01, C-08 | before delivery only |
| 3 | A statement in 05_methods.md cited two sources (FAIR principles, a reproducibility manifesto) that this run had not opened | Removed the citation | 05_methods.md | none | no |
| 4 | Access level for [32] (C-004) was first written as full text in the deep-dive; only the abstract and selected passages were read | Recorded as abstract in the deep-dive, `citations.json` and Appendix B | 04_references/ref_32.md, citations.json | E-04 | no |
| 5 | C-008 and C-009 identifiers gave the arXiv year against journal years | Switched to the journal DOIs; arXiv URL kept as where read | citations.json | E-02, E-05, E-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked), and none of the quotations in item 1 remains in its first form.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (A-03), C-011, C-012, C-013 (E-03, E-07), C-014, C-015 (E-05), C-016 (E-06). Reference [43] was not opened (B-05 rests on C-001).
