# Verification log

Done in a fresh context: yes
Web access: yes (some hosts are blocked by the network settings; none of the blocked pages is cited)

## 1. Sources

No source was found to be misattributed, unsupported for the statement attached to it, or nonexistent, and none was left unopened. Draft entries that were incomplete were completed (section 6).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-022 (22 sources). Full text: C-001, C-002, C-007 to C-013, C-016, C-021, C-022. Abstract: C-003 to C-006, C-014, C-015, C-017 to C-020.

Records: `verify_citations.py` on `citations.json` matched all DOI entries (the draft arXiv entries differed only because the reference text lacked a year or used another spelling, now fixed; the added correction notices C-021 and C-022 match after their authors were put first). The same script on the paper's 37 references gave 35 matches and 2 year mismatches ([2], [7]), as the review states.

Quotations: all 22 source quotations in `citations.json` were matched mechanically against the source text or abstract.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, Topic 1 | η from switching pair 0.00, −0.01, −0.02 | 0.004, −0.012, −0.025 | (12.3−12.2)/24.5; (4.0−4.1)/8.1; (11.6−12.2)/23.8 | yes |
| I-1, Topic 1 | ± 0.04, ± 0.13 | 0.042, 0.125 | 1/(2×12); 1/(2×4) | yes |
| I-1, C-04, C-08 | 0.71, 0.16, 0.85 as switching/return ratios | 0.714, 0.159 (or 0.143), 0.846 | 10/14; 1.1/6.9 (or 1/7); 11/13 | yes |
| I-1 table, Topic 1 | Mo CCR return −2.4 / +2.5 mA | −2.0 / +2.0 | re-traced `img-006.png` | no, corrected |
| I-1 table, Topic 1, C-01 | Mo 14 T return +3.4 mA | about +3.0 | re-traced | no, corrected |
| I-2, C-02, Topic 2 | retrap power 29 and 28 µW | 29 and 24 µW | (2.0 mA)²×7.3 Ω; (3.0 mA)²×2.7 Ω; ±0.5 mA gives 16–46 and 17–33 µW | no, corrected |
| Summary, C-03 | resistance 2.7 times lower | 2.70 | 7.3/2.7; slopes re-read: 0.145 V and 0.0545 V at 20 mA | yes |
| Summary | switching current threefold lower | 3.05 | 12.2/4.0 | yes |
| C-07, C-08 | NbN power 0.24 mW and about 10 mW | 0.24 and 9.6 mW | 4 mA×0.06 V; 12 mA×0.8 V | yes |
| C-02 (speculative scaling) | 4 mA near 5.3 K | 5.3 K | 17→12 mA over 0.5 K gives −10 mA/K | yes (wording of the caveat was garbled and is fixed) |
| D-02 | about 1 mW | 1.05 mW | (12 mA)²×7.3 Ω | yes |
| E-04 | diffusion time about 0.5 s | 0.52 s | (2×10⁻⁴)²×1420×1090/0.12 | yes |
| E-01 | 0.1–0.2 W at 4.2 K | about 0.1 W | re-read load map of C-010: 0.1 W near 4 K, 0.2 W near 5 K | tightened |

Also re-read from the figures: switching currents in Figs. 1b and 4a–c, the zero-voltage edges of Fig. 1c, and the point symmetry of Fig. 4d (mirror points agree within about 1 mV).

## 3. Quotations

All 41 claim texts, and the claim quotations heading the scrutiny blocks, were matched against the paper's text. `build_claims.py` reports B-03, C-03, D-04 and D-07 as not found and C-04 and C-08 as matching only without symbols. All six are verbatim: the first four differ by line-break hyphenation only (matched after joining), and C-04 and C-08 were checked by hand (the symbol η). Location fix: C-09 is on p. 7, not p. 6 (registry).

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before or after the edits (`claims.json` is built from the blocks; appendices A and B were regenerated from the two tables). Noted, not changed: the Phase 0 headline list includes the simulation result and the NbN η values from the conclusion and results, while the registry, which follows the Phase 2 rule (title and abstract), does not mark E-04 or C-08 as headline. Under the headline rule, marking E-04 as headline would make it Critical.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 (Critical) | Within one up-sweep the two "switching currents", as the paper defines them, do differ; §3.2.4 already disclaims intrinsic nonreciprocity | partly | answered with evidence: the difference follows sweep direction | — |
| C-05 (Critical) | Eq. 1 is stated openly and measures a "diode-like shift", not a diode efficiency | yes | none; it is non-zero for symmetric hysteresis and carries the headline asymmetry | — |
| C-02 (Critical) | Helium vapour around the sample is expected to thermalize it better; the loop narrows and the return current rises | partly | answered with evidence; retrapping-power argument corrected; confidence High → Medium | — |
| D-01 (Critical) | Self-heating hysteresis is established and the loop nearly closes in the 14 T run | yes, C-02 and D-01 | confidence High → Medium (rests on C-02) | — |
| F-02 (was Critical) | The claim says "apparent" diode-like transport: a look-alike, not a true diode | no | verdict Unsupported → Partially Supported; severity Critical → Major | Conclusion ("apparent"), §3.2.4 ("rather than as direct evidence that the intrinsic critical current differs"), Fig. 2b: hysteresis does make a single sweep look diode-like, so the warning survives; nonreciprocal transport does not (B-02) |
| B-03 (Major) | The branches that evolve with field are the up and down traces | yes | none | — |
| C-01 (Major) | Fig. 4b is visibly more symmetric | yes | none | — |
| C-03 (Major) | The same instruments were used | yes | none; the resistance difference is unexplained in the paper | — |
| C-04, C-06 (Major) | The values and the hysteresis are as reported | yes | none | — |
| C-07 (Major) | The one 12 K trace is point-symmetric, so it shows no hysteresis | no (the review said one sweep cannot show this, which was wrong) | reasoning corrected; verdict and severity kept because the claim holds only to ±4 mA at 12 K and the conclusions use it more widely; confidence High → Medium | — |
| C-08 (Major) | For a symmetric trace Eq. 1 gives zero with any voltage criterion | no | verdict Unsupported → Partially Supported; severity stays Major; confidence High → Medium | §3.2.4 and Fig. 4d: the trace is symmetric; the comparison with 0.84 still is not like for like |
| C-09 (Major) | The native oxide is a thin surface layer and NbN is comparatively oxidation-resistant | no | answered in the block and I-3; kept | — |
| C-10 (Major) | "Identical electrical conditions" means the same wiring and instruments | yes | none; ranges of ±20 and ±4 mA are electrical conditions | — |
| D-03, D-04 (Major) | The mechanism is textbook, and sweep history is what the paper says | yes | none | — |
| E-03, E-04 (Major) | §3.2.5 states the model's limits | yes | none; the Conclusion goes on to use the simulation as support | — |
| A-04 (was Major) | The film is metallic and superconducting, and the phase mixture is used only as a "possible" basis | no | severity Major → Minor | Conclusion ("provides a possible structural basis") and §3.2.1 ("GIXRD results alone do not establish…"): no conclusion depends on how much crystalline Mo there is, so all stand with a caveat |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Return currents mis-stated (Mo CCR −2.4/+2.5; 14 T +3.4), inconsistent with the power calculation and Phase 0 | −2.0/+2.0 and −3.0/+3.0; dependent ratios updated | 00, 03 C, 05, 06 | C-01, C-02, C-04 | no |
| 2 | "No difference in cooling is resolved" assumed equal T_c − T_bath, which the review itself doubts | Stated that the comparison neither shows nor excludes better cooling | 03 C, 05, 06 | C-02 | no (confidence) |
| 3 | "One smooth sweep cannot show absence of hysteresis" is wrong for a point-symmetric full sweep | Reasoning rewritten for C-07, C-08, I-3 | 03 C, 05, 06 | C-07, C-08 | C-08 yes |
| 4 | F-02 judged against a stronger claim than written | See defence pass | 03 F, 06 | F-02 | yes, and severity |
| 5 | A-04 rated above what the rubric's test supports | See defence pass | 03 A, 06 (issue I-6 removed, moved to minor points) | A-04 | severity only |
| 6 | F-04 was Cannot Evaluate because [16] was not read; its abstract is available | Read; verdict Partially Supported | 03 F, 06 | F-04 | yes |
| 7 | [27], [32], [33], [15], [16], [5], [8] recorded as unread or without quotation | Opened ([27] full text, others abstracts); entries confirmed; statements in F-03, D-02, D-06, Phase 4 and synthesis updated | citations, 03 D, 03 F, 04, 06 | F-03, D-02, D-06 | no |
| 8 | Correction notices for [23], [25] cited without table entries | Read and added as C-021, C-022 | citations, 06 | — | no |
| 9 | [31] deep-dive named the first author as F. Wu | H. Wu | 04 | A-05 | no |
| 10 | Phase 1 said [14] and [18] were checked against the statements citing them; only records and titles were seen | Wording corrected | 01 | — | no |
| 11 | Smaller items: C-009 is not independent of the paper (overlapping author list); "continuous film" for a microbridge source; 0.2 T edges not resolvable; C-09 page; garbled caveat in C-02; reference texts without titles or years | Noted or corrected | 02, 03, 06, citations | A-01, A-09, B-03, C-02, C-09 | no |

Final sweep: no source was marked as an error. A search of the phase files found no remaining statement that a source now in the table was not opened or is unverified.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources cited. Ten were read as abstracts only (section 1), and the bodies were not read. The E-04 remark on cryogenic specific heats is labelled as recollection and no verdict rests on it. The Ando et al. 2020 paper (F-05) was not opened; F-05 rests on a review [C-013].
