# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found to be in error. Valid: C-001, C-002, C-003, C-004 (4 sources; records looked up and matched, supporting quotations found in the preprint texts opened in Phase 4, not in the published versions). C-005 and C-006 matched on record only; C-007 has no identifier to look up.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Skocpol et al. 1974 | metadata | could not open | | keep as unverified; no verdict rests on it |
| C-006 | Bardeen et al. 1959 | metadata | could not open | | keep as unverified; see section 7 |
| C-007 | Swift thesis 2025 | none | could not open | | keep as unverified; only D-02 (Cannot Evaluate) rests on it |

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07 implied coupling | 1.6 x 10^10 | 1.61 x 10^10 | 10 x 4 x 7.9 x 1.309^3 = 709 W/(m^2 K); 709/(5 x 3 nm x 1.309^4) | yes |
| C-07 temperature step | 31 mK | 31.2 mK | Te^5 = 1.309^5 + 23.2/(3 nm x 1.61 x 10^10) | yes |
| C-06, C-07 Kardakova conversion | 1 x 10^8 | 1.09 to 1.15 x 10^8 | gamma = 235 J/(K^2 m^3); gamma/(5 tau T^3) at 5.5 ns, 4.2 K and 88 ns, 1.7 K | yes, but the inference drawn from it was wrong (section 6) |
| C-06 coupling needed by the data | about 2 x 10^9 | 2.0 to 2.2 x 10^9 | 23.2/(3 nm x Te^5), Te = 1.309 or 1.28 K | yes |
| C-06, C-07 (added) | Tph 1.14 K, coefficient 14 at 4 x 10^9 | 1.138 K, 13.8 | Tph^5 = 1.309^5 - 23.2/(3 nm x Sigma); 23.2/Tph^4 | added here |
| D-01 kappa(Tc) | 19.8 | 19.84 | 2.44e-8 x 1.2/(492 x 3e-9) | yes |
| D-01 averages | 11; 7.4; 8.6 | 11.2; 7.37; 8.63 | numerical integral of the BRT ratio times L0 T/(R t), recalled BRT expression | yes |
| D-01 1 um data in Eq. (1) | about 8 | 8.3, 7.5 | (I l/4W)^2 R/(t (Ths - Tb)) | yes; with Eq. (4)'s half amplitude it is 4 times larger |
| D-05 l* | 3.45; 2.2; 4.4 um; fit 5.0, 4.75 | same | Eq. (5); refit of Fig. 5 markers | yes |
| B-01, B-02, C-08 refits | rms and Ths values | same | refit of the 62 Fig. 3 markers, rerun | yes |
| B-05 | 7.97, 8.04 | 7.97, 8.04 | I^2 R/(W^2 (Ths^4 - Tb^4)) | yes |
| D-06 | 5-7 %; 11-14 % in SigmaK | 5.5-6.4 %; 12-14 % | 0.103/0.109, 0.205/0.219 and squares | yes |
| D-09 | 5.5, 4.6 | 5.55, 4.56 | sqrt(243/7.9), sqrt(164/7.9) | yes |

The refit and integral scripts are those left by the writing phases, rerun; they are not an independent implementation. The C-07 and Kardakova numbers were recomputed separately.

## 3. Quotations

All 32 claim texts were matched against the paper's text: 25 exactly. A-03, B-01, B-02, B-03, C-01, C-05 and C-08 did not match because of page breaks, figure text, superscripts and symbols; each was compared by eye and is verbatim. The quoted phrases in C-06 and C-07 are on p. 5.

## 4. Consistency

No verdict or severity differed between blocks, synthesis table and `claims.json`. D-01 confidence was changed (section 5) in all three.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 | Length series excludes contacts; p. 3 says the exponent does not identify the bottleneck; SigmaK is called an effective stack-level coefficient; p. 5 estimates near equilibrium | partly | answered with evidence; Partially Supported, Major kept | none: the p. 2-3 description of the effective coefficient does not include electron-phonon transfer, and the summary names the stack |
| C-07 | Called an order-of-magnitude consistency check; published TiN times vary (p. 5) | partly | answered with evidence; Unsupported, Major kept | none: a tenfold lower coupling, within that caveat, reverses the conclusion |
| D-01 | p. 4 labels the value kappa(Tc); l* is order-of-magnitude; thesis value of similar order | no | answered in the block; Major kept, confidence High to Medium | p. 4 answers only the labelling; the abstract omits it and Eqs. (3), (5) use the value as the average |

On severity: D-01 is Major because the abstract's number has to be narrowed to its value at Tc. The crossover conclusion survives (D-05 Supported), so an expert could rate the finding Minor.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The converted TiN coupling (1 x 10^8) was said to make electron-phonon transfer the dominant resistance. The paper's own data rule out a coupling that low for this film: it could not carry 23 W/m^2 at about 1.3 K | Replaced by the lower bound of about 2 x 10^9 from the data; the converted value is evidence for neither side | group_C.md, 05_methods.md, 06_synthesis.md, ref_30.md, citations.json | C-06, C-07 | no |
| 2 | The 1 um data were offered as support for kappa of about 8; that depends on the assumed profile | Stated as not deciding; removed from the synthesis | group_D.md, 06_synthesis.md | D-01 | no |
| 3 | The D-01 finding did not mention that p. 4 labels the value kappa(Tc) | Added, with the reply | group_D.md, 06_synthesis.md | D-01 | confidence High to Medium |

Final sweep: no source is marked as an error. A search found no remaining statement that the converted value shows electron-phonon dominance.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (checklist item P-28, methods Topic 5); C-006 (checklist item P-26; the BRT averages of 7.4 to 8.6 in D-01 use the expression from recall, while the average of 11 without suppression does not and already supports the finding); C-007 (D-02). The supplement of C-001 was not reached (C-01, C-02, C-04). The sound speeds in C-01 and the expression for gamma are from the reviewer's knowledge.
