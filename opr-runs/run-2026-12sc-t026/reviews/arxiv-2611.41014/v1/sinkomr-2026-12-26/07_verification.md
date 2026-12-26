# Verification log

Done in a fresh context: yes
Web access: yes

Scope: outside sources were checked against the arXiv copies downloaded for this review (quotation match and the passages that bear on their use), records by `verify_citations.py` (9 of 9 matched before the duplicate entry was merged). Figures were re-read from renders at 300 to 450 dpi.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Strohauer et al., APL Quantum 2, 026131 | full_text | error | unsupported | patch: "same relation" statement rewritten (C-02, methods Topic 3); its use for C-05 stands |

C-009 was a second entry for the same work as C-006 and was merged into it.

Valid: C-002, C-004 (quotation replaced by the Table I rows that carry the Tc values used), C-005, C-006, C-007, C-008, C-010 (7 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, B-06, Fig. 2a | Idet 0.535, 0.508, 0.378, 0.381; Isat 0.679, 0.636, 0.489, 0.543 | same | re-read | yes |
| B-01 | Isat rise 500 to 1000 about 1.3 combined bars | 1.3 | 0.054/sqrt(0.035^2+0.021^2) | yes |
| B-06, Fig. 1 | 3.39, 5.19, 8.32 uA; 0.41, 0.62 | same | 3.39/8.36 = 0.405; 5.19/8.36 = 0.621 | yes |
| C-04, Fig. 3a | 55.5/71.8/29.9/48.8 with bars 3.6/6.2/2.0/8.3 | same | re-read | yes |
| C-04 | about 6 combined bars; factor 2.4 | 6.2 and 6.4; 2.40 | 25.6/4.12; 41.9/6.5; 71.8/29.9 | yes |
| C-02 | beta reconstructed 55.4, 71.8, 29.9, 48.9 | same | Iret^2 Rs/[w^2(Tc^4-1)] | yes |
| C-02 | ref. 22 uses the same relation | no: factor 4 | ref. 22 Eq. 2 | no, corrected |
| E-04 | rise 1.7 to 2.2 % instead of 4.5 % | 1.6 to 2.1 % instead of 4.2 % | Fig. 7 line 1.042 at 2000, so thinning 4.06 %; divided by 2.0 and 2.6 | no, corrected |
| D-08 | rr x 2000 = 0.21, 0.18 nm | same | 10.7e-5 x 2000; 8.93e-5 x 2000 | yes |
| E-08 | about 0.3 K against 1.1 K | 0.33 against 1.09 | (0.277+0.065) x 3.4/50 = 0.023; (5.25-4.11)/0.08 = 14 K; 5.26-4.17 | yes |
| D-03 | 29 % (summary said 28 %) | 28.5 %, 37.8 % | 1.50/5.26; 2.38/6.30 | summary aligned to 29 % |
| D-07 | Rs(0) 326.8 ohm/sq at d0 = 5 nm | 326.8 | 1644.49 x 0.9936/5 | yes |
| B-05 | 32, 36, 51, 46 % | same | 1 - Isat,norm | yes |
| E-02 | under 2.4 nm of cap removed | 2.4 | 0.06 x 2000/50 | yes |
| E-05 | about 1 % Tc change from 4 % thinning | 1.0 % | (1-1/4.8)/(1-1/5) | yes |

## 3. Quotations

All 36 claim texts were matched against the plain-text extraction: 29 exact, 3 as words only (C-01, D-09, E-03), 4 not found (B-03, D-08, E-01, E-02). The four differ only by line-break hyphenation in the extraction ("non-irradiated", "irradiation-induced", "He-ion"); their wording and locations agree with the text.

## 4. Consistency

No disagreement was found between blocks, synthesis table and `claims.json` after rebuilding the latter from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | The text itself reports that Idet,norm rises slightly at 1000 ions/nm2 | partly | answered with evidence: abstract and conclusion drop the limit; Major kept | — |
| B-06 | Fig. 1 is one illustrative curve; either set of values shows lower normalized currents than the reference | no | severity lowered Major to Minor: a correction or explanation leaves every conclusion as B-01 states it | Fig. 1 markers give 0.41 and 0.62, below the reference 0.535 and 0.68 of Fig. 2a (Sec. III A); the 500 ions/nm2 point is unaffected |
| C-04 | The bars may not be the whole experimental uncertainty | yes, in the block | answered with evidence (bars are wider than Iret alone gives); kept | — |
| C-05 | The wording is hedged and the thermal role is called less conclusive; beta at 100 ions/nm2 rises while sensitivity does not fall | partly | answered with evidence: the Conclusion still rests the ranking on "only a small variation"; 100-point added; Major kept | — |
| D-08 | The SRIM oxidation model gives about 4 % thinning, matching the fitted rate | yes, under E-04 | none: that route depends on the free cthr; Major kept | — |
| E-04 | cthr = 1 was chosen, not fitted, and is called phenomenological | partly | answered with evidence; confidence lowered High to Medium, verdict and severity kept | — |
| E-08 | The body says other contributors matter and cannot be separated | partly | answered: the Abstract states the attribution without the caveat; Major kept | — |
| E-09 | The paper says throughout that composition comes from SRIM | no | verdict lowered Partially Supported to Supported, severity removed | Abstract sentence 5; Sec. I last paragraph ("we use SRIM simulations to investigate..."); Sec. III C 5 ("according to the simulation"). The sentence states the scope of the study, and no conclusion changes; the lack of a measurement is weighed under E-08 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 22 said to use the same relation as the reconstruction; it has a factor 4 | rewritten; citation marked corrected | group_C, 05_methods, 06_synthesis, citations | C-02 | no |
| 2 | Oxidation-model rise at higher cthr mis-scaled | 1.6 to 2.1 % against 4.2 % | group_E, 06_synthesis | E-04 | no |
| 3 | E-09 judged against a paper that states the limitation | Supported; issue I-4 removed; counts updated | group_E, 05_methods, 06_synthesis | E-09 | yes |
| 4 | B-06 rated above what its test allows | Minor; moved out of I-2; bar meaning and Isat/I0 ratio added | group_B, 06_synthesis | B-06 | no (severity) |
| 5 | Counterpoints and replies missing | added | group_B, group_C, group_E, 06_synthesis | B-01, C-04, C-05, E-04, E-08 | no |
| 6 | Synthesis wording beyond the blocks ("material changes come from a simulation"; "does not keep improving above 500"; composition "does not account" stated flatly; error-bar definitions "missing") | narrowed | 06_synthesis | — | no |
| 7 | D-03 summary said 28 % | 29 % | group_D | D-03 | no |
| 8 | Same work listed as C-006 and C-009 | merged | citations, 01, 05, 06 | A-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All were read as arXiv versions; published versions were not opened. The A-02 literature searches were not re-run.
