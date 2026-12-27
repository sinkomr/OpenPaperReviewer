# Verification log

Done in a fresh context: yes (a sub-agent that had the phase files and the paper but not the reasoning behind the review)
Web access: yes

## 1. Sources

Nine sources are in `citations.json` (C-001 to C-009), built from Appendix B of the synthesis plus the outside sources found by searching phases 1 to 6 (C-005 to C-009 are the paper's own references [41], [22], [20], [21], [36], which the review mentions). `verify_citations.py` run: 5 records match, 1 reports a year mismatch (C-006: the paper gives the journal year 2026, the arXiv record is 2025; a preprint-versus-journal difference, not an error in the review), 3 have no identifier.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Hillier et al., Muon spin spectroscopy, Nat. Rev. Methods Primers 2, 4 (2022) | abstract (landing page via doi.org; body behind a paywall; no open copy found) | could not open in full | n/a | stays unverified; used only for standard-practice items (P-24 to P-27, γµ); no Contradicted or Critical rests on it |
| C-004 | Blundell et al., Muon Spectroscopy: An Introduction (2021) | none | could not open | n/a | stays unverified; same use as C-003 |
| C-005 to C-009 | The paper's [41], [22], [20], [21], [36] | metadata (C-005 to C-007), none (C-008, C-009) | could not open | n/a | stay unverified; the review reports them only as what the paper cites |

Valid: C-001, C-002 (2 sources), both opened again in this phase.

- C-001 (MEOWN, arXiv:2609.17063, full PDF re-fetched): Table II rows for Ba3HoRu2O9 (Ho 4.952, Ru 0.524 µB, k1 = (0.5,0,0); sites 24l 1678.30 G and 12j 1447.80 G; comparison "~1300–1700 G distribution [58]") and Ba3GdRu2O9 (Gd 7.94, Ru 1.70 µB, k1 = (0.5,0,0); two 24l sites, 3247.90 and 5095.20 G; "Strong static Gd3+ dipolar field [58]") are as the review states. Reference [58] of the source is "Homogeneous to multi-scale inhomogeneous ... arXiv:2610.12726", i.e. the paper under review. The other benchmark rows: BaFe2As2 site 1 1489.20 vs "2130 G total", LaFeAsO site 1 799.41 vs "1700 G total", site 2 1011.27 vs "220 G total" (ratio 4.6), MnSi 1260.87 vs 920–2070 G: as stated. Quotation within 40 words and verbatim. Verdict "supports in part" holds.
- C-002 (Basu et al., arXiv:2005.10861v2, full PDF re-fetched): TN1 ~ 50 K, K1/K2 coexistence, "no clear anomaly" at TN1, "weak in nature", the "~10.1 µB" sentence, and Table 1 (K1 8.1 K Ho 4.952/Ru 0.524; 1.5 K 5.856/0.574; K2 8.1 K 4.127/1.105; K1 30 K 1.042/0.817; K1 11.3 K 1.486/1.586) all as stated. K1 + K2 Ho at 8.1 K = 4.952 + 4.127 = 9.08 µB, not 10.1, as the review says.

No source is marked as an error.

## 2. Numbers

γµ = 2π × 135.5 MHz/T = 2π × 0.01355 MHz/G = 0.085137 rad µs⁻¹ G⁻¹. Eq. 4 zero-field limit λ(0) = 2γµ²Hloc²τc.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, I-2: 5 K | 690 µs⁻¹ | 690.3 | 2 × 0.085137² × 1488.2² × 0.0215 | yes |
| 10 K | 362 | 361.5 | 2 × 0.085137² × 1412.5² × 0.0125 | yes |
| 30 K | 107 | 107.5 | … 1102.4², 0.0061 | yes |
| 50 K | 57 | 56.5 | … 842.1², 0.0055 | yes |
| 60 K | 47 | 46.9 | … 781.4², 0.0053 | yes |
| Without 2π, 5 K / 60 K | 17.5 / 1.2 | 17.49 / 1.19 | γ = 0.01355 | yes |
| Hloc needed for λ = 0.62 at 5 K | ≈ 45 G | 44.6 G | sqrt(0.62 / (2 × 0.085137² × 0.0215)); for the other rows 68, 66, 62, 59 G | yes |
| Decoupling field 1/(γµτc) | 0.5–2.2 kG | 546, 940, 1926, 2136, 2216 G | 1/(0.085137 × τc) | yes |
| Plateaus read off Fig. 7 (re-read pg-08.png) | 0.62, 0.85, 0.39, 0.31, 0.27 µs⁻¹ | curves at ≈ 0.61, ≈ 0.83, ≈ 0.39, ≈ 0.31, ≈ 0.27 (axis ticks 0.6, 0.9, 0.4, 0.3, 0.3) | read from the plot | yes within ±0.03 |
| Table I ν = 1/τc | (not stated) | 1/0.0215 = 46.5 MHz; 1/0.0125 = 80.0 | table's ν equals 1/τc | consistent |
| E-03: Gd σ/γµ | 1.2–3.1 G | 0.105/0.085137 = 1.23 G; 0.133 → 1.56 G; 0.26 → 3.05 G | σ is the Gaussian rate in exp(−σ²t²/2) (Eq. 3), so σ/γµ is the rms field | yes |
| E-03: ratio to computed fields | ~10³ | 3248/3.05 ≈ 1060; 5095/1.23 ≈ 4100 | | yes |
| E-03: precession of 3247.9, 5095.2 G | 44 and 69 MHz, 23 and 14 ns | 44.0 and 69.0 MHz; 22.7 and 14.5 ns | 0.01355 MHz/G × B | yes |
| B-05: precession of 777–1678 G | 10.5–22.7 MHz, 44–95 ns | 10.53–22.74 MHz; 44.0–95.0 ns | | yes |
| E-02/E-03: ratios 1678.3/1447.8, 5095.2/3247.9 | 1.16 and 1.57 (16 %, 57 %) | 1.159 and 1.569 | | yes |
| E-04: 1678/777 | 2.2× | 2.16 | | yes |
| D-01: Gd asymmetry loss (Fig. 3c re-read) | 16.9 → 5.1, ≈ 70 % | 11.5 + 5.4 = 16.9 (50 K); 1.45 + 3.55 = 5.0 (5 K); loss 70 % | 1 − 5.1/16.9 = 0.70 | yes |
| D-03: Gd A1/A2 at 5–12 K | 0.35–0.55 | 1.45/3.55 = 0.41, 1.3/3.8 = 0.34, 1.6/3.55 = 0.45, 1.87/3.42 = 0.55 | read from Fig. 3c | yes |
| D-01: σ at 5, 15, 50 K, λ peak (Fig. 3d) | 0.133, 0.26, 0.105; 2.3 | 0.133, 0.261, 0.105; ≈ 2.3 | read from the plot | yes |
| B-03: Ho asymmetry loss | ≈ 78 % (20 K to 2 K); ratio 0.20 at 100 K | 1 − (2 + 2.4)/(9.5 + 10.6) = 0.78; 4.4/22 = 0.20 | | yes |
| C-02: unrecovered fraction at 3000 G, 5 K | 55 % | 1 − 9.8/22 = 0.555 | | yes |
| C-03 ZF "Gd 7.94 µB is effective, not saturation" | gJ·J = 7 µB; 7.94 | 2 × 3.5 = 7.0; 2√(3.5 × 4.5) = 7.94 | | yes |
| Ref [18] K1 + K2 Ho at 8.1 K | 9.08 µB | 4.952 + 4.127 = 9.079 | | yes |

No number needed correcting.

## 3. Quotations

`build_claims.py`: 28 of 30 claim texts exact, 2 as words only, none missing. The two warnings (B-07, F-04) were checked by hand against the paper text: B-07 matches except for the subscript spacing "A1 /A2" and "TN 2" from the text extraction; F-04 matches, with a line break inside "[42–46]". All "Claim (verbatim)" blocks of the Major findings were also matched by a normalised search of the paper text, as was every other quoted phrase in the scrutiny blocks, methods and synthesis. Quoted phrases that were not verbatim were corrected (section 6, items 1 to 4). The synthesis's "stability index" and the block text "violated" were corrected.

## 4. Consistency

Verdict, severity and confidence of all 30 claims were compared between the scrutiny blocks, Appendix A and `claims.json` (built by `build_claims.py --write`): no differences after the correction of C-06 below (before it, the blocks, Appendix A and the registry agreed with each other). Section 3 of the synthesis lists each of the 14 Major claims in exactly one issue heading: I-1 (F-01, B-02, B-08, C-02), I-2 (C-03, C-04, C-05), I-3 (E-03, E-04, E-05), I-4 (D-01, F-02, F-03), I-5 (B-06). No Critical claims.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Two components in the ordered state show different regions evolving at different rates (p. 3) | yes: the same two components persist to 100 K and p. 8 attributes them to two sites | none | p. 8 "naturally" suggests two or more inequivalent stopping sites; Fig. 3a,b 20–100 K |
| B-06 | A 46 K feature is seen in A1, A2 and λ1 at 46 K (Fig. 3a,b) | yes: single-point excursions between neighbours, no change of slope in λ2 | none | Fig. 3a,b; text p. 3 "persists up to nearly TN1" |
| B-08 | The ratio is tested against a 2:1 geometry rule, and neutrons predict coexistence [18] | yes: ratio swings in the paramagnetic range, sum conserved, covariance conceded on p. 8 | none | Fig. 4; p. 8 "partial covariance" |
| C-02 | Their own computed fields and Hloc (≈ 0.8–1.7 kG) are below 3000 G, so static order should decouple | not fully: added to the C-02 block (one value per site and no distribution, 8.1 K moments used, 55 % unrecovered at 3000 G) | answered with evidence | p. 9 (776–1678 G), Fig. 5 and Fig. 6 at 5 K |
| C-03 | Different unit or definition of Hloc in Table I | yes: the review says so and that 2π omitted does not repair it | none | Eq. 4, Table I, Fig. 7 |
| C-04 | Finite Hloc above TN1 shows correlations ([18] reports short-range correlation above TN1) | yes | none | Table I ("Paramagnetic"), Fig. 7d,e |
| C-05 | Redfield fits give strong fields and finite τc; two components give a distribution | yes: one τc per temperature, one component | none | Eq. 4, p. 7 |
| C-06 | The covariance is stated and the conclusions rest on rates and fields, which are robust (p. 8) | partly: the rate-based result (10 K) stands without the amplitudes; the amplitude-based conclusions are rated under B-08 | severity lowered, Major to Minor | p. 8 (the paper states the covariance caveat; "clear anomalies at the magnetic transitions" are in λ(T), Fig. 3b), and why the conclusion survives: the 10 K transition does not need A1/A2 |
| D-01 | Gaussian relaxation plus the 1:2 ratio show a static homogeneous state | yes: 1–3 G width, 70 % lost, no LF on Gd | none | Figs. 2b, 3c,d; p. 4–5 |
| E-03 | The larger, more discrete fields explain the lost signal and the residual Gaussian | yes, in D-01 and E-03 (computed fields would remove nearly all of the ordered-state signal; the 1–3 G width is not their scale) | none | Fig. 3d; p. 9 |
| E-04 | Computed 0.8–1.7 kG matches Hloc 1.4–1.5 kG | yes: range overlap, static vs dynamic, Hloc amplitude inconsistent | none | Table I; p. 9 |
| E-05 | Calculation plus neutron structures show domain-specific fields | yes: no distribution, no dynamics, circular benchmark | none | p. 9–10 ("purely geometric multi-site scenario does not account for the persistent spin dynamics") |
| F-01 | Four features together, plus neutron coexistence | yes | none | Figs. 3–8; p. 8 |
| F-02 | Anisotropy contrast of Ho vs Gd, 4d–4f competition | yes | none | pp. 2, 10 |
| F-03 | "Not just anisotropy" and "amplified by anisotropy" are consistent | no: the review had called the two passages contradictory | answered with evidence: the contradiction statement was removed from the F-03 block and I-4; the verdict stays (the shares of each cause are not measured) | p. 10 "not just a basic result of Ho being anisotropic"; p. 11 "heavily amplified by the strong crystal-field-induced rare earth anisotropy" |
| B-02, B-06, B-08, C-02, C-03, C-04, C-05, D-01, E-03, E-04, E-05, F-01, F-02, F-03 | Severity re-rated on the rubric's tests | n/a | kept Major: each, if right, forces a headline claim or substantial conclusion to be narrowed, and none is a caveat the paper states itself, except C-06 | |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Quotation not verbatim: "genuine phase coexistence" | "genuine magnetic phase coexistence" | 03_scrutiny/group_B.md | B-08 | no |
| 2 | Quotation not verbatim: "nearly 2/3" | "nearly a 2/3 drop"; "violated" changed to plain text | group_B.md | B-03, B-07 | no |
| 3 | Quotations altered: "Strong local fields", "align perfectly", "multi-scale inhomogeneity", "such a phenomenon", "stability index" | "strong local magnetic fields", "aligns perfectly", "multi-scale inhomogeneous", "such a unique phenomenon", "field stability plots" | group_C.md, group_E.md, group_F.md | C-05, E-03, E-05, F-04, E-02 | no |
| 4 | Synthesis quotations altered: "tunes", "narrow static distribution", "distribution of timescales", "dynamic rms", "confirm domains", "competing 4d-4f forces" | made verbatim or unquoted | 06_synthesis.md | F-02, D-01, C-05, E-04, E-05 | no |
| 5 | F-03 and I-4 said the paper asserts both that anisotropy is not the cause and that it is; p. 10 says "not just" and p. 11 says competition is "amplified" by anisotropy, which are consistent | Contradiction statement removed; finding limited to the untested shares of each cause | group_F.md, 06_synthesis.md (I-4) | F-03 | no (Unsupported, Major, High kept) |
| 6 | C-06 rated Major: the paper states the covariance caveat itself and the amplitude conclusions are already rated under B-08 | Severity Minor (reason in the block); removed from heading I-1; added to section 4 of the synthesis; Appendix A updated | group_C.md, 06_synthesis.md, claims.json (rebuilt) | C-06 | no (severity Major to Minor) |
| 7 | C-02: the authors' obvious reply was not answered | Reply and answer added | group_C.md | C-02 | no |
| 8 | Citations table lacked sources the review mentions ([41], [22], [20], [21], [36]) | Added C-005 to C-009 as unverified | citations.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 and C-004 (standard-practice items: the LF decoupling criterion, missing fraction at a pulsed source, γµ; in C-02, C-03, P-24 to P-27 and Topics 1 and 3 of the methods); C-005 to C-009 (the paper's own references; the review does not rely on them for any finding). No Contradicted verdict or Critical severity rests on an unverified source: C-03 (Contradicted) rests on Eq. 4, Table I and Fig. 7; E-03 (Contradicted) on Fig. 3d and p. 9 of the paper and C-001, which was opened.
