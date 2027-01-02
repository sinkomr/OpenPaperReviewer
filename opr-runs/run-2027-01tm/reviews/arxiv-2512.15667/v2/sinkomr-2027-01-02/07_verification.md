# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records of all 13 sources were looked up with `verify_citations.py`; all 13 match (titles with markup compared by hand).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Swatek et al., Phys. Rev. B 101, 161109 (2020) | full_text (preprint) | could not open (published version) | — | kept as unverified; no verdict or finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011, C-012, C-013 (12 sources). Their quotations were matched against the downloaded text. C-001 was re-read for the transition pressures; the other sources supporting Major findings or Contradicted verdicts (C-002, C-003, C-012, C-013) were checked at the passages that carry the statement.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-2 | 48 % / 60 % / 31 % shielding | 48 / 60 / 31 % | M_ideal = HV/[4π(1−N)], H = 200 Oe; V = 2.88e-7 cm³: 2.29e-5 (N = 0.8), 1.83e-5 emu (N = 0.75); V = 4.5e-7: 3.58e-5; M = 1.1e-5 | yes |
| B-04, I-3 | about 1e-9 mol Mn; 0.5-1.5e-7 emu | 1.0e-9 mol; 0.5-1.5e-7 | 4.5e-7 cm³ × 7.7 / 3386 g/mol; C = 4.38, T = 6 K, θ = 0 to −12 K, H = 200 Oe | yes |
| E-05, I-1 | a ≈ 3.60 Å | 3.597 Å | d = 0.4346/(2 sin 4.9°) = 2.544 Å; a = d√2 | yes |
| E-04, F-05 | Mn 14.3, 8.3, 5.9, 4.5 % | same | 1/7, 1/12, 1/17, 1/22 | yes |
| D-04 | Pauli limit 88 kOe | 88 kOe | 1.84 × 4.8 T | yes |
| B-02, E-06, methods | FM moment 2e-5 emu; resistance ratio about ten | 2.0e-5 emu; 0.2/0.02 | 1.02e-9 mol × 3.5 × 5585; Fig. 2a against 2d | yes |

Figures re-read for Major findings: Figs. 1a, 2, 3, 5, S5, S6, S10.

## 3. Quotations

All 35 claim texts were found verbatim in the paper's text (`build_claims.py --paper`). Short quotations added in this phase were taken from the same text.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` after repair.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (I-4) | "Similar" is qualitative; p. 9 limits the point to high-n members, p. 8 states the MnBi2Te4 exception, and the second MnBi4Te7 transition agrees | no | answered with evidence; confidence High → Medium; severity kept: the headline Conclusion sentence says "members of the Mn-Bi-Te series" and must be narrowed. The most marginal Major | — |
| B-04 (I-3) | The paper hedges ("closely resembles", "likely AFM", asks for neutrons) and DFT favours AFM | partly | answered; Major kept because the abstract ignores the hedge | — |
| B-08 (I-3) | Two-stage MR at 6.3 and 8.4 GPa supports a second AFM state; p. 7 reports the two-step transition in s#2 | no | answered with evidence; Major kept ("three-dome" in the Conclusion) | — |
| D-02 (I-2) | About 50 % shielding, still rising; p. 8 says "on the verge" | partly | answered; Major kept because abstract and Conclusion say bulk | — |
| E-04 (I-1) | p. 16 calls the model agreement qualitative and allows other effects | no | answered; Major kept, the Conclusion does not carry the caveat | — |
| E-05 (I-1) | The sentence is true for layered phases; dilution needs no layers; the indexing is tentative | no | verdict Contradicted → Partially Supported; Major kept (the Conclusion also invokes interlayer coupling) | p. 15, "decreasing the volume density of Mn moments", survives in the cubic phase; layer spacing holds in the layered phases |
| F-05 (I-1) | "Mn-based" names the composition; cubic transition and Mn dilution are stated openly | no | answered; Major kept (abstract claim, narrower form stands) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | I-4 implied both MnBi4Te7 transitions miss the paper's values | Only the first (14.4 GPa; still phase I at 11.7) differs clearly; the upper one is near the paper's window | group_A.md, ref_23.md, 06_synthesis.md | A-02, A-06 | no |
| 2 | E-05 judged Contradicted although its own strongest reading was a narrower form | Partially Supported | group_E.md, ref_bcc.md, 06_synthesis.md | E-05 | yes |
| 3 | B-08 said nothing showed field response above 5 GPa and missed a text/figure mismatch | Added the MR data (p. 12) and the s#2 / Fig. 3(c) mismatch (p. 7) | group_B.md, 06_synthesis.md | B-08 | no |
| 4 | I-1 did not say the paper itself mentions Bi2Te3 superconductivity or that the indexing is unrefined | Added both | 06_synthesis.md | E-05 | no |
| 5 | Methods said no transition criteria at all, though Figs. 6 and S9 give some | Narrowed to MnBi8Te13 magnetic transitions | 05_methods.md, 06_synthesis.md | — | no |
| 6 | Authors' replies not addressed in blocks | Added | group_B.md, group_D.md, group_E.md, group_F.md | B-04, D-02, E-04, F-05 | no |
| 7 | Appendix B gave no titles or identifiers for C-011 to C-013 | Added | 06_synthesis.md | — | no |

Final sweep: no source was found in error, so none had to be removed from the phase files.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (published Swatek et al.): only the remark that the numbers attributed to [41] were not found in the preprint. The paper's references not listed in `citations.json` were not checked for content; the superzone-gap analogy [34-38] is unchecked.
