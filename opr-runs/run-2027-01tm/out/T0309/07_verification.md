# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Huang et al., Nat. Commun. 14, 5230 (2023) | abstract | error | unsupported | C-06 block and ref_33 said the surface kagome states were reported by STM; the abstract names non-contact AFM and DFT. Patched; status corrected |

Valid: C-001 to C-012, C-014, C-015 (14 sources). All 15 records matched the DOI lookup (verify_citations.py, 15 matches). C-004 and C-013 abstract only; neither carries a Critical or Major finding. Quotations were compared with the downloaded texts; those broken by two-column extraction (C-001, C-002, C-006, C-014, C-015) were checked by hand. The C-002 quotation had dropped the words "Dirac points" and the C-004 quotation was not verbatim; both restored.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 | weak indices (111) make (001) the 0-or-4 face; pi(Gamma) = pi(M) | same | b1+b2+b3 is parallel to c, so m = nu for (001); pi(Gamma) pi(M)^3 = strong index = +1; rule read in C-002 | yes |
| B-07, I-3 | rectangle k -0.8 to -0.25, 0 to -0.32 eV | seen | embedded image of p. 24, panels d and e, re-extracted with pdfimages | yes |
| D-06, I-2 | EDC separations 81 and 38 meV against plotted 105 and 62 | same | 246-165 = 81; 214-176 = 38; Fig. 3g,h re-read; differences of about 24 meV with ±10 meV per reading | yes |
| D-07, I-2 | 105 meV energy width | 105 meV | hbar x 3.974e5 m/s = 2.62 eV angstrom; x 0.04 = 0.105 eV | yes |
| D-07 | segment about 0.1-0.2 inverse angstrom | 0.095 and 0.19 | 0.6755 - 0.58, and twice that | yes |
| D-04 | 2.6 eV angstrom, 3.9e5 m/s | same | 0.18/0.07 = 2.57; /6.58e-16 eV s = 3.9e5 m/s | yes |
| D-05 | 0.36 and 0.79 | same | 3.97/11.0; 3.97/5 | yes |
| F-02 | carrier densities 1.37e21, 1.36e21 | calculated values, not measured | C-003 two-band fit gives 2.49e21 and 2.42e21; block now gives both | corrected |
| C-02 | -105 to -125 meV, about 20 meV variation | -105 to -111 meV | intensity-weighted column centroids of Fig. 2g, k = -0.06 to 0.18 | no, corrected |

## 3. Quotations

All 38 claim texts were matched against the paper text by build_claims.py: 37 exact, 1 (B-01) as words only (a page break splits "S-terminated"; checked by hand), none missing.

## 4. Consistency

claims.json was built from the registry and the blocks. The synthesis Appendix A was updated for C-02, E-02 and F-02; no other differences found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | Reference 12 computes four Dirac cones on (001) and Fig. 2c shows a surface branch | partly | answered with evidence | — (four is allowed, not required, on this face, C-002) |
| B-06 | Fig. 2c and 2h show a narrow state inside the overlap region | yes, in B-06 | none | — |
| B-07 | STS shows the termination contrast without these data | yes, in I-3 | none | — |
| C-02 | The laser image is flat, and the EDC analysis is in the supplement | no | verdict changed to Cannot Evaluate, severity lowered to Minor | Fig. 2g (p. 24): the feature stays within -105 to -111 meV, so "ultranarrow" survives; what is missing is the analysis, range and uncertainty |
| C-03 | Fig. 1g DOS has a peak in the shaded window; charge density in Supplementary Fig. 4a | partly | answered with evidence (smaller peak at -0.11 eV now stated) | — |
| C-06 | The priority sentence is hedged "to the best of our knowledge" | yes, in C-06 | none | — |
| D-03 | Discussion p. 13 calls it a surface resonance; reference 26 assigns the lines to surface states | partly | answered with evidence | — (the kz data are still not supplied) |
| D-06 | Gaps came from two-component fits | yes, in D-06 (no fit is described) | none | — |
| D-07 | Reference 26 calls these surface states; node arcs in R-3m tetradymites lie along Gamma-M | no | answered with evidence | — (near-degeneracy can occur; exact nodes are still not shown) |
| D-11 | p. 9 describes the dichroism reversal | yes, in D-11 | none | — |
| E-02 | The QPI is a secondary check; other evidence carries the surface assignment | no | severity lowered (Major to Minor) | Fig. 4c,f (p. 26) carry the termination contrast and p. 8 rests surface origin on photon-energy data; no headline conclusion uses QPI |
| F-02 | The link is hedged and does not enter the conclusions | no | severity lowered (Major to Minor) | p. 9 "likely", p. 13 "potentially supports"; Abstract (p. 2) and Conclusion (p. 14) make no transport claim, so they stand without it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 2g flat-band positions misread (-125 meV at k = 0.2) | Re-measured; verdict, severity and text revised | group_C.md, 00_extraction.md, 06_synthesis.md, claims.json | C-02 | yes: Partially Supported, Major to Cannot Evaluate, Minor |
| 2 | E-02 rated Major | Minor | group_E.md, 06_synthesis.md | E-02 | severity only |
| 3 | F-02 rated Major; calculated densities presented as the compensation values | Minor; measured and calculated values both given | group_F.md, 06_synthesis.md | F-02 | severity only |
| 4 | Reference 26's surface-state assignment of the M-point lines omitted from I-2 and D-07 | Added, with the related R-3m node arcs | group_D.md, ref_26.md, 06_synthesis.md, citations.json | D-03, D-07 | no |
| 5 | Two source quotations not verbatim | Restored | citations.json, group_B.md | B-05, A-01 | no |
| 6 | STM given as the method of C-013 | Non-contact AFM and DFT | group_C.md, ref_33.md, citations.json | C-06 | no |
| 7 | Smaller DOS peak in Fig. 1g not mentioned | Added | group_C.md, 06_synthesis.md | C-03 | no |
| 8 | Citation verification recorded as partial although every source relied on was opened | Set to all | run.json, 06_synthesis.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The symmetry argument in D-07 is reviewer judgement, not a source, and is marked as such. The paper's references 27, 28, 37-42 and 58 were not opened and no finding rests on their content.
