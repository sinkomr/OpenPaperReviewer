# Verification log

Done in a fresh context: yes
Web access: yes

Model: claude-sonnet-5-6, effort medium (as supplied for this run).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Moon, Riste, Koehler 1969 | abstract | error | unsupported | selection-rule statement now rests on the paper (Sec. III, p. 4); source kept for the method only |

Valid: C-001 to C-010 (10 sources). Records of all 11 looked up with `verify_citations.py`: 11 matches, no notices reported. Quotations of C-001 to C-008 and C-010 found in the downloaded source texts; those of C-009 and C-011 found in the OpenAlex abstracts. C-008's published DOI, volume and article number confirmed on Crossref; the text read is arXiv v2.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07, I-1 | cusp about 1.0e-3 emu/mol | 1.0e-3 | 10.7e-3 minus about 9.7e-3, read from Fig. 1(b) | yes |
| B-05, C-07, I-1 | in-plane AFM response 2.8e-5 emu/mol | 2.85e-5 | 0.03233 x 0.055^2 / 3.43; E = 2 x (-0.3665 + 3 x 0.6591 + 3 x 0.0189 + 0.0472) | yes |
| I-1 | about 36 times smaller | 35 | 1.0e-3 / 2.85e-5 | patched to "about 35" |
| B-05 | free doublet 1.8e-4 | 1.78e-4 | 0.0938 x 0.055^2 / 1.59 | yes |
| B-05 | excess 2.0e-3 to 3.5e-3 | same | 9.2e-3 and 10.7e-3 minus 7.2e-3 | yes |
| C-08, I-1 | 0.004 to 0.010 muB | 0.0036 to 0.0101 | 0.028 x (0.13 to 0.36) | yes |
| D-08, I-2 | 19% above 1/6 | 19.4% | 0.199 x 6 - 1 | yes |
| D-09, I-2 | 1.7e-4 | 1.73e-4 | (0.055 / 4.18)^2 | yes |
| D-03 | optical weight about 75% | 74% | sin^2(2 pi x 0.336) | yes |
| E-05, I-3 | within 2.5 to 8% in J2 | 2.5 to 7.9% | J2c/J1 over J2/J1, Table S11 | yes |
| E-05, I-3 | corrected energies 4 to 20 times measured | 4.2 to 18 | Table S11 corrected energies over measured 0.26-0.28 (F) and 0.18 (q*) | no, patched to about 4 to 18 |
| E-08, I-4 | about five standard deviations | 4.9 | 0.22 / sqrt(0.02^2 + 0.04^2) | yes |
| E-03 | 0.074 and 0.065 meV; 11.2% and 8.9% | 0.0738, 0.0647 | J1 - 6 J2 + Jc1 - 2 Jc2, over J1 | yes |
| E-04 | 0.022 and 0.052 meV, radius 0.33 | 0.0219, 0.0517, 0.328 | review's script rerun | yes |
| E-01, D-05 | E(F), E(q*) for A and A' | 0.302, 0.167; 0.281, 0.211 meV | review's script rerun | yes |
| A-05 | 0.27 to 0.75 muB against about 0.15 | same | 2.09 x (0.13 to 0.36); 0.16 x sqrt(0.52/0.62) | yes |
| D-06 | model energies about a third low at lowest q | 34% low | 0.21 against 0.32 meV | yes |

The sublattice rotation behind C-09 and C-10 was checked analytically (a rotation by pi about c on one sublattice flips J_perp on A-B bonds and leaves S^z unchanged); the review's script rerun gives identical mode energies. The script is the review's own, so its rerun is not an independent code check. The 1/S ratios (E-02) were not recomputed.

## 3. Quotations

All 44 claim texts match the paper text exactly (`build_claims.py --paper`). Quoted strings of 12 characters or more in the synthesis, methods and scrutiny files were matched mechanically against the paper, the listing page and the source texts. Two did not match mechanically: "cuts no ring" (split by a page break, verified by hand in Sec. V, pp. 10-11) and "simplest ... consistent" (an ellipsis of the C-06 text). Shorter quotations were not matched mechanically.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` after rebuilding. The synthesis gave C-008 as the 2025 journal article while `citations.json` gave the arXiv record; both now give the article, with the version read.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | The paper only "suggests" the mechanism; g_perp comes from neutron spectroscopy, so nothing rests on the excess | no | severity lowered (Major to Minor); verdict stays Unsupported | Sec. II, p. 4 (hedged sentence; CEF fit of the same section): every conclusion stands without the attribution |
| C-07 | A ferromagnet would give a diverging chi_perp at TN; none is seen | no | answered with evidence (term is weak at g_perp = 0.055; neither case calculated); stays Major | — |
| C-08 | Most of the remanence is present above TN and crosses TN smoothly, so it is not the ordered moment; its origin is already stated as unresolved | partly | verdict Unsupported to Partially Supported; severity Major to Minor | Sec. S2.2 and Fig. S2(b): 3.4e-3 of 5.5e-3 muB remains at 1.8 K, and the text says the origin is not resolved; a weaker part below TN stays open, and the case for antiferromagnetism is carried by C-07 and C-09 |
| C-09, C-10 | Remanence and cusp disfavour parallel order; parallel in-plane order is physically unlikely | partly | answered with evidence; stays Major, since the spectra are identical and neither datum is quantitative | — |
| D-03 | The text makes the inference conditional on antiparallel sublattices | yes, in the block | none (headline claim, depends on C-09) | — |
| D-08 | The abstract limits the statement to the XXZ models found; Sec. VI and App. B state non-uniqueness and limited reliability | partly | wording made exact; stays Major (headline; no profile or wider ansatz, and the statements of proximity drop the limit) | — |
| D-09 | A metal with localised f moments and long-range couplings leaves RKKY as the natural carrier | yes | none; stays Major (headline rule: partially supported) | — |
| E-05 | Appendix B already states that the corrections limit the exchanges; several parameter sets share the ring | yes | none; stays Major | — |
| E-08 | Sec. V reports the 22% radius difference and offers reasons; the abstract claim is qualitative | partly | none; a headline claim judged Partially Supported is Major at least by the rubric. This is the weakest of the Major ratings | — |
| E-09 | Sec. V says (H,K,0) cuts no ring and that (K,K,L) is a consistency check | yes | none; the abstract wording still does not stand | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-05 rated Major although nothing rests on it | Minor | group_B, synthesis | B-05 | severity only |
| 2 | C-08 judged on a size argument that does not address the claim's own evidence (no step at TN) | Partially Supported, Minor; I-1 and summary rewritten; group C counts | group_C, synthesis | C-08, C-09 | yes |
| 3 | Best reply to C-07 missing (no divergence at TN) | added with its weight | group_C, synthesis | C-07 | no |
| 4 | "4 to 20 times" the measured energies | about 4 to 18 | group_E, synthesis | E-05 | no |
| 5 | "36 times" | about 35 | synthesis | C-07 | no |
| 6 | D-08 said the abstract does not carry any limit | states which limits it carries | group_D, synthesis | D-08 | no |
| 7 | C-011 cited for selection rules its abstract does not state | rests on the paper; status corrected | group_C, ref_54, citations.json, synthesis | C-02 | no |
| 8 | C-008 record inconsistent between table and synthesis | published record and DOI | citations.json, ref_11, synthesis | F-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement it did not support.

## 7. Outcome

Citation verification: all.
Sources still unverified: none. Read in abstract only: C-009 (level energies and beta that the paper attributes to it are not confirmed; no verdict rests on them) and C-011.
Not re-verified in this phase: the 1/S calculation, values digitised from Fig. 3(l) (C-04), the radius extractions, and most figure readings other than Fig. 1(b) and Fig. S2.
