# Verification log

Done in a fresh context: yes
Web access: yes

Model for this phase: as recorded in run.json.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-016 | Kapitulnik, Kivelson, Spivak, Rev. Mod. Phys. 91, 011002 | full_text (arXiv v1, searched) | error | unsupported | Methods Topic 3 and checklist P-16 had cited it for superconductivity tests it was not found to set out; the tests are now stated as the reviewer's judgement and C-016 is cited only for the anomalous metal |

Valid: C-001 to C-013, C-015, C-017 (15 sources). Record lookup: 16 of 16 records match. C-009 was record-only before this phase; its open copy (arXiv:2312.11632v1) was opened. C-017 (the paper's [45], cited by the review for a changed title) had no entry and was added.

C-002 supports what is attributed to it: it argues that overheating gives hysteretic current jumps, for disordered InO, TiN and YSi films; the wording now says so. C-015 also addresses heating, which the review had not said.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, Topic 4, synthesis | C_eff 2.93, 3.47, 4.04 (Fig. 2b) | 2.94, 3.48, 4.02 | dashed-line pixel fits dx/dy = 1.329, 1.575, 1.818; C = 1 is 0.2418×10¹¹ cm⁻²/T × 110 px / 58.8 px = 0.452 | yes |
| D-04, synthesis | C_eff 2.62 (Fig. 4c,d) | 2.62 | dx/dy = 0.766; C = 1 is 0.2418 × 62.4 / 51.5 = 0.293 | yes |
| D-04 | departures 13-19% | 13%, 19%, 13% | 3.47/4, 4.04/5, 2.62/3 | yes |
| D-10 | about 50-67% | 53, 60, 51, 67% | C·B·2.418×10¹⁰ / n for (4.6 T, 4, 8.4×10¹¹), (8, 3, 9.6), (10, 2, 9.4), (10, 3, 10.8) | yes |
| A-05, I-1 | about 1×10⁻¹⁰ W | 9.6×10⁻¹¹ W | 40 µS × (1.55 mV)² | yes; it is the power after switching on, not at the threshold, and the wording was changed |
| C-06, I-3 | Rxx ratio about 0.5 | 0.52 | 390/750 (Fig. 3b); 400/770 (Fig. 3d) | yes |
| I-3, C-06 | B = 0 Rxx 0.7-0.9 kΩ | 0.70 kΩ at n = 6.28×10¹¹, 0.93 at 6.0×10¹¹ | colour-bar match on Fig. 1b at D = 1.05 V/nm | yes |
| B-04, extraction | negative lobe 0.3-2.5 T in Fig. 1e | 0.3 T to at least 2 T | Fig. 1e spans only ±2 T; the 2.5 T end is visible in Fig. 2b | no; corrected |
| I-3, C-06 | region III Rxy "collapses" with raised Rxx | 0.31 of 0.8 kΩ at 1.5 T | Fig. E4d,e | overstated; corrected |

## 3. Quotations

All 37 claim texts were matched against the paper's text: 35 exact. B-02 and D-07 were checked by hand (page images): they are interrupted by a line-break hyphen or a figure and are verbatim. B-02 as registered before this phase was verbatim but cut off mid-sentence, which changed its meaning (see 6). All source quotations in citations.json were matched against the downloaded texts where a copy was held (C-001 to C-007, C-015, C-016); the OpenAlex abstract quotations (C-008, C-010 to C-013) were not fetched again.

## 4. Consistency

No difference between blocks, synthesis table and claims.json after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | Threshold and hysteresis are standard signatures, with cited precedents [38-43] | partly | answered with evidence: [43] also excludes heating by sweep rate, which the paper does not | — |
| A-06 | An independent report finds the same in pentalayer devices [44] | yes | none | — |
| B-02 | The sentence describes the metallic crystal as theory defines it; it is not a measurement claim | no | verdict changed to Supported; the unmeasured coexistence is kept under B-03 | §I, pp. 2-3, the whole sentence, ending "depending on the details of the system [27, 31–33]" |
| B-03 | [44] shows the same sign reversal and confirms it with two-carrier fits | yes (other devices; analysis not repeated) | none | — |
| C-06 | The paper states that Rxx is finite, cites superconductors with finite resistance [46-49] and calls for tests | partly | answered in the C-06 block; the abstract and conclusion still state superconductivity | — |
| D-09 | The claim is hedged, alternatives are named and the Conclusion says "potential realization" | no | severity lowered Major → Minor; verdict kept | Conclusion p. 7 ("can be interpreted as emerging from the Landau levels of an electron-doped mWC phase, revealing the potential realization"); §IV p. 7 ("Alternatively, these states may be consistent with … topological Wigner crystal scenario"). The conclusions stand without "most likely" |
| E-01 | The maps in Fig. 3e show both boundaries; the paper calls the line a guide | yes | none; the Conclusion states continuity as a result | — |
| E-02 | Melting of the underlying WC is read from the mWC trace (§I, p. 3) and [44] sees them collapse together | partly | answered with evidence in the block | — |
| E-03 | The states are adjacent, and the Discussion says the observations only "suggest" a connection | yes | none; the Abstract states it without that hedge | — |
| E-04 | The Discussion words the role of the crystal as a suggestion | yes | none; the Abstract says "establish" | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 quoted half a sentence and judged a description as a measurement claim | full sentence; type citation, tier 1; Supported | registry, group B, synthesis, methods, claims.json | B-02 | yes: Unsupported (Major) → Supported |
| 2 | D-09 severity did not allow for the Conclusion's hedged wording; the hexalayer alternative was described without its likeness to the paper's picture | Minor; I-5 moved to the minor list; C-003 described fully | group D, synthesis, ref_53 | D-09 | severity only |
| 3 | Negative-lobe field range attributed to Fig. 1e, which ends at 2 T | cite Figs. 1e and 2b | group B, extraction | B-04 | no |
| 4 | "Input power at switching" | power once switched on; C-015's heating test added | group A, synthesis, ref_43, checklist, methods, citations | A-05, A-06 | no |
| 5 | Region III Rxy "collapses" | falls to about 40% at 1.5 T | group C, synthesis | C-06, C-08 | no |
| 6 | C-016 cited for tests it was not found to set out; C-004 and C-016 read as independent | restated; quotation replaced | checklist, methods, group C, citations | C-06 | no |
| 7 | [9] judged by title only | open copy read | ref_3, group D, synthesis, citations | D-08 | no |
| 8 | [45] record check had no citation entry | C-017 added | citations, synthesis | none | no |
| 9 | C-06 did not answer the [46-49] reply; E-02 did not answer the E1b-as-proxy reply | answered | group C, group E | C-06, E-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source for a statement marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The paper's references [46]-[49], [51] and [54] and most background references were not opened; the review makes no statement about what they contain.
