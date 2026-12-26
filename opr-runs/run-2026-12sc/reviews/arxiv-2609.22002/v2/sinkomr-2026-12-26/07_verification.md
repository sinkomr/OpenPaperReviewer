# Verification log

Done in a fresh context: yes
Web access: yes (records looked up with verify_citations.py; source texts read from the copies saved during the review)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Yang et al. 2023 ([26]) | none (record only) | could not open | — | stays unverified; F-03 rests on C-007 and C-008 |
| C-014 | de Leon et al. 2021 ([42]) | none (record only) | could not open | — | stays unverified; F-05 stays Cannot Evaluate |
| C-015 | Skryleva et al. 2016 ([47]) | none (record only) | could not open | — | stays unverified; D-02 rests on the paper's Fig. 4d |

Valid: C-001 to C-012 (12 sources). Each recorded quotation was matched mechanically against the saved text. Statements tied to C-001, C-002, C-003, C-004, C-006, C-007, C-008 and C-009 were also checked by searching the source. The record lookup flagged C-003, C-007, C-008 and C-010 for year only: the record gives the arXiv year, the reference the journal year.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 tan δ | 2.47, 1.53, 2.01, 2.27 e-5 | same | 1/(p Q0), e.g. 1/(0.489 × 8.29e4) | yes |
| A-04 uncertainties | ±0.008, 0.09, 0.02 e-5 (TM AlN, TE AlN, TE LiNbO3) | same | relative errors of Q0 and p added in quadrature; 5.7 % × 1.5 = 0.09 | yes |
| A-04 difference from [29] | 0.73e-5, about 3.5σ | same | 0.73 / √(0.21² + 0.01²) | yes |
| B-03 TLS shares | 23, 13, 10, 13 % | same | Q0/QTLS,0: 0.829/3.59, 1.11/8.52, 0.70/7.2, 0.468/3.64 | yes |
| E-08 gain | 11-30 % | same | 1/(1 − 0.10) and 1/(1 − 0.23) | yes |
| E-01 film loss tangent | 0.1-0.9 (3-10 nm); 1-3e-3 (1 µm) | same | p = 6t/a = 3e-6 to 1e-5; TLS loss 1.2-2.8e-6 divided by p | yes |
| B-09 photon numbers | 4e4 to 1e7 | same, excluding AlN TE011 (axis gives 3e8) | n = 10^((Pc + 140)/10) on the Fig. 2 axes | yes, omission now stated |
| A-03 fractions | about 1e-3 | 1-2e-3 | 0.18 × 1e-7 / 1e-5; 1e-8 / 1e-5 | yes |
| A-06 maximum photons | 0.007 | same | Q0 P/(ħω²) = 7e4 × 1e-19 / 1.0e-12 | yes |
| B-05 Eq. (3b) at -40 dBm | 2.4e3, 2.0e3 | same | 2.39e3 × log10(10); 1.01e3 × log10(100) | yes |
| F-01 Q in cited design | about 5e4 | 5.2e4 | 1/(0.96 × 2.0e-5) | yes |
| C-03, synthesis §2 | agreement within 7 % | 7 % (QTLS,0), 9 % (Qother) | AlN TM010 Qother 1.18/1.08 | no, corrected |

## 3. Quotations

All 46 claim texts were matched by build_claims.py. A-02 and A-06 were not found because of line-break hyphenation; checked by hand on pp. 3 and 12, verbatim. F-04 matches in words; its symbols differ only by extraction. The p. 7 and p. 9 phrases quoted in E-01, E-02 and E-07 are verbatim. B-07 gave the Introduction statement as p. 3; it is on p. 2.

## 4. Consistency

claims.json was rebuilt from the registry and blocks; the validator compares them. Appendix A rows for E-05, E-08 and D-05 were updated with their blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | Polished and unpolished faces, dirty surfaces and a hedged Discussion support a surface origin | partly | answered with evidence | — |
| E-02 | No piezoelectric signature appears in the power or temperature dependence | yes: linear loss would sit in Qother | none | — |
| E-03 | p. 9 says only "may contribute" | yes: abstract and p. 13 drop the hedge. A narrower statement (candidate defects exist) is not corroboration of where the loss arises, so Critical stays | none | — |
| A-04 | Central values follow from Q0 and p; errors and the comparison with [29] are caveats | yes; kept Major under the headline rule, since the values need an error budget they lack | none | — |
| B-03 | The "standard model" includes Qother, stated openly | now | answered with evidence | — |
| B-06 | The excess exceeds the error bars; the visible compression failure lowers Q | now | answered with evidence | — |
| B-07 | Footnotes state the AlN caveat | now: Introduction and Discussion ignore it | answered with evidence | — |
| B-09 | "Low" relative to sapphire in a 3D cavity | now | answered with evidence | — |
| E-04 | The Introduction says "suggesting"; p. 7 allows bulk TLS | yes: that allowance is only for the strongly interacting TLS | none | — |
| E-05 | Hedged: "consistent with", "elusive", further analysis needed | no | severity lowered, Major to Minor | p. 7: "The nature of the behavior of the materials in this regime is elusive" and "Further analysis of these phenomena is needed". No headline conclusion rests on the mechanism |
| E-07 | p. 9 says "may contribute" | yes: p. 13 asserts an origin without the hedge | none | — |
| E-08 | A hedged proposal | no | severity lowered, Major to Minor | p. 13: "suggest that improvements ... could be a viable path". No measured result depends on it; with the caveat on location and TLS share the conclusions stand |
| F-01 | The measured values are within a factor of two of the design assumption | yes | none | — |
| F-06 | A TLS channel is identified | yes: the larger channel is not | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Sweep agreement given as within 7 % for both parameters | 9 % for Qother | 03_scrutiny/group_C.md, 06_synthesis.md | C-03 | no |
| 2 | C-06 said three of four modes are constant; Suppl. Fig. 9a shows LiNbO3 TM010 also rising below -60 dBm | Reading and summary rewritten | 03_scrutiny/group_C.md | C-06 | no |
| 3 | D-05 was Contradicted on absence of 3D data, which is not inconsistency | Unsupported | group_D.md, 06_synthesis.md | D-05 | yes |
| 4 | Severity (defence pass) | Major to Minor | group_E.md, 06_synthesis.md | E-05, E-08 | severity only |
| 5 | AlN TE011 silently left out of the photon-number range | Stated | group_B.md, 06_synthesis.md | B-09 | no |
| 6 | Introduction page for B-07 | p. 2 | registry, group_B.md | B-07 | no |
| 7 | C-003 quotation lost a superscript ("106") | "10⁶" | citations.json | — | no |
| 8 | Author replies not addressed | Short defence paragraphs added | group_B.md, group_E.md | B-03, B-06, B-07, B-09, E-01, E-05, E-08 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 ([26], none; F-03 stands on the two other sources), C-014 ([42], F-05 Cannot Evaluate), C-015 ([47], none). Published versions of the sources read as arXiv copies were not opened.
