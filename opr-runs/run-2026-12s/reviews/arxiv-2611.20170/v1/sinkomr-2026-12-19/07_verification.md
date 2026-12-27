# Verification log

Done in a fresh context: yes (a separate sub-agent that had the method files, the review folder and the paper text, and not the reasoning behind the review; Claude Sonnet 5.5, effort 10)
Web access: yes

## 1. Sources

Collected by searching the phase files for citation ids and for sources named without one: C-001 to C-010 were all present in the scrutiny blocks, the synthesis and the reference files. C-010 (Eremets et al.) had no reference file; it is used in C-01 and in the methods file only. Three sources relied on from recall had no id (the Werthamer–Helfand–Hohenberg factor, the Allen–Dynes strong-coupling factors, the Scherrer constant); they now have ids C-011 to C-013, status unverified, and the blocks that use them cite them.

`verify_citations.py` on `citations.json`: 13 records match (first author, year, title). C-006's published title carries HTML markup, so the script could not match the title by machine; compared by hand, it is the same article.

I re-opened the five arXiv full texts in `refs/` and compared each recorded quotation with the text (differences of line breaks and ligatures only): C-001, C-002, C-003, C-005, C-006 and C-008 are verbatim and support the statement the review attaches to them. C-004, C-007, C-009 and C-010 were checked against their Crossref or arXiv abstract records, which I fetched again. Specific statements checked in the full texts: C-001 Tc 244 K (145 GPa), 245 K (135 GPa); C-002 243 K at 138 GPa, 191 K at 120 GPa, V = 34.3 Å3 at 138 GPa, "systematically overestimated by 15-20 GPa", decomposition at 109 to 92 GPa in the earlier study; C-003 146 K and 159–161 K, fcc-ThH10 stable from 85 GPa; C-005 stable at 95–130 GPa, 190 K at 120 GPa, 200 K at 130 GPa, Raman-edge scale about 18 GPa above the vibron scale; C-006 210 K at 200 GPa, no "20–30 K" statement in v2; C-008 the validity wording ("weak-link-free thin films") and the statement that, where Jc is low because of weak links, the inferred λ0 exceeds the measured one.

No source is marked as an error. Sources that could not be opened beyond the abstract or the record, so that statements resting on them stay unverified or abstract-level:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Bi et al. 2022 | abstract | valid at abstract level | none | full text not opened; used only for the abstract's 148–178 K |
| C-007 | Wang et al. JACS 2026 | abstract | valid at abstract level | none | the paper's "68 K at 67 GPa" is not in the abstract; E-04 stays Unsupported (Fig. 5c plots points consistent with it, added to E-04 as a note) |
| C-009 | Du et al. 2025 | abstract | valid at abstract level | none | abstract gives 2Δ ≈ 60 meV; no Tc of the sample |
| C-010 | Eremets et al. 2022 | abstract | valid at abstract level | none | now also the source of the H3S Tc ≈ 200 K in D-07 (it was marked recollection) |
| C-011, C-012, C-013 | WHH 1966; Allen and Dynes 1975; Patterson 1939 | metadata | unverified | none | formulas recalled; stay unverified |

Valid: C-001, C-002, C-003, C-005, C-006, C-008 (full text, arXiv versions), and C-004, C-007, C-009, C-010 (abstract). 10 sources confirmed, 3 unverified.

## 2. Numbers

All recomputed independently (script outside the repository: kB = 8.617333×10^-5 eV/K, Φ0 = 2.0678×10^-15 Wb), not by rerunning `calc/`; the Eq. S1 inversion was also rerun from `calc/lam_area.py` because the equation as printed is garbled.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | −12 K (134 GPa), −38 K (140 GPa), −25 K (173 GPa); 5%, 16%, 10% | 11–13 K; 38–39 K; 25 K; 4.9%, 15.6%, 10.0% | 244 (245, 243) − 232; 244 (243) − 205; 250 − 225; ÷ 244, 244, 250 | yes |
| B-03 | +17 to +25 K at 115–125 GPa | +17, +25 | 208 − 191; 216 − 191 | yes |
| B-03, Fig. 5a/5c readings | 232 K (134), 205 K (140), 225 K (173), 216 K (123), 208 K (115), 207 K (132) | same on re-reading Fig. 5a and 5c (±3 K) | image read again | yes |
| B-04 | +26, +32, +15 to +19 K | +26, +32; at 102 GPa +10 to +24 K | 216 − 190; 232 − 200; (190, 195, 200) − (176, 180); the paper gives 190–195 K (text), 195–200 K (Fig. S23a), about 190 K (Fig. 5c) | no: low end corrected to +10 K, range +10 to +32 K |
| B-05 | 25 K between 132 and 134 GPa; 27 K from 232 to 205 K | 25 K; 27 K | 232 − 207; 232 − 205 | yes |
| D-03 | 2Δ/kTc = 4.9 at Tc = 175 K; 4.5 at 190 K | 4.907; 4.520 | 2 × 0.037 / (8.617×10^-5 × 175) | yes |
| D-03 | Δ for 4.9 at 175 K = 37 meV | 36.9 meV | 4.9 × kB × 175 / 2 | yes |
| B-09 | ξ = 1.66 nm (120 T), 2.73 nm (44 T); WHH 86 T, ξ 1.96 nm | 1.656, 2.735, 1.956; 86.1 T | √(Φ0 / 2πB); 0.69 × 206 / 1.65 | yes |
| D-06 | vF = 4.8×10^5 m/s | 4.82×10^5 | π × 0.037 eV × 2.73 nm / ħ | yes |
| D-07 | Eq. 1: 40.9 and 36.5 meV | 40.95, 36.51 | 3.53[1 + 12.5 (Tc/ωlog)² ln(ωlog/2Tc)] kB Tc / 2 at Tc = 175 K, ωlog = 707, 1075 K | yes |
| D-07 | 41 vs 30 meV, 37% | 36.7% | 11/30 | yes |
| D-07 | H3S 2Δ/kTc ≈ 3.7 (Tc 190–200 K, recalled) | 3.5 at 200 K (3.66 at 190 K) | 60 / (8.617×10^-2 × 200) | no: corrected to ≈ 3.5, Tc from C-010's abstract |
| D-08 | Bc1 = 166 G | 166.1 G | Φ0/(4πλ²)(0.497 + ln(λ/ξ)), λ = 220 nm, ξ = 2.73 nm | yes |
| D-08 | with λ = 168 nm, 285 G | 269 G (284 G at 163 nm) | same formula | no: corrected |
| D-08 | Bp = 0.12–0.29 T; Bc1 7–15 times smaller | 0.12–0.29 T; 7.2–15 | Bmax Tc/(2ΔT) with 200–400 G, 203–214 K, 14–17 K; 0.12 T / 0.0166 T; 0.25 T / 0.0166 T | yes |
| D-05 | λ = 204 nm for Jc = 1.95×10^10 A/m²; 168 nm and 163 nm for the stated areas; area 18.2–18.5 µm² | 204, 168, 163 nm; 18.2, 18.5 µm² | rerun of the Eq. S1 inversion; 0.358 A / 1.97×10^10, 0.286 A / 1.55×10^10 | yes |
| D-05 | ΔC/C ≈ 2.7 for ratio 4.9 (assumed scaling) | 2.76 | 1.43 × (4.9/3.53)² | yes (assumption recalled, C-013 note) |
| D-09 | Allen–Dynes: 175 K plain; 205–223 K with f1 f2 | 175.1 K; 205, 216, 223 K | λ = 2.45, ωlog = 1075 K, μ* = 0.1 | yes (factors recalled, C-012) |
| E-01 | Scherrer 4.8 nm and 5.6–5.7 nm | 4.76 and 5.58 nm | 0.9 λ / (β cos θ), β = 0.45°, 2θ = 8.1° | yes (K recalled, C-013) |
| F-01 | Tc/P 1.73, 1.86, 1.30 | 1.731, 1.863, 1.301 | 232/134; 190/102; 225/173 | yes |
| F-02 | bound 140 K (b = 0), 180 K (b = 40 K) at 70 GPa | 140, 180 | 2 × 70 (+ 40) | yes |
| F-03 | growth 1.39 vs 3.6; linear over power law by 70% (150 GPa), 100% (250 GPa) | 1.39 vs 3.57; 77% and 157% | ((1 + 0.05 P)/(1 + 0.05 × 70))^0.3 against P/70 | no: 250 GPa value corrected |
| A-03 | 35.17 − 34.3 = 0.87 Å3; differences up to 3 Å3 between DACs at similar pressure | 0.87; 3.1 Å3 (31.78 at 123 GPa against 34.86 at 126 GPa, Table S2) | subtraction | yes |
| B-08 | 1.7 K/T | 1.69 | (206 − 179) / 16 | yes |

## 3. Quotations

Mechanical check with `build_claims.py --paper paper_raw.txt`: 41 of 45 claim texts exact; B-09, E-03, A-05 and D-01 differ only by line-end hyphens lost in `paper_raw.txt` ("100-120" prints as "100120", "La-Th", "record-high"). I confirmed all four by hand against `paper.txt` (abstract lines 33 to 39; p. 2; p. 5): they are verbatim as printed. A second script matched every other double-quoted passage in the phase files against the paper text, the arXiv full texts and the Crossref abstracts; the passages it did not match were extraction artefacts (ligatures, column breaks, markup in abstracts) or run-together quote marks, and I checked those that matter by hand: "Tc, 2Δ(0)/kBTc and a are fitting parameters" (SI Eq. S4), "Bp(0) ≈ 0.18 ‒ 0.25 Tesla" (p. 9), "close to that recently obtained gap for H3S (≈30 meV [34]) using tunneling spectroscopy" (p. 6), "weak-link-free thin films" and the "weak links or misalignment" sentence of [32], and the abstract quotations of [8], [26], [34]. Locations: all Major findings are located on the correct printed page except C-02 and C-05 (Sec. 2.4), which were given as p. 8 and are on p. 9 (corrected in the registry and the blocks). Unmatched list: none left.

## 4. Consistency

`build_claims.py --write` built `claims.json` (45 claims, 0 problems). The Appendix A table of the synthesis (tier, verdict, severity, confidence) was compared row by row with `claims.json`: 45 rows, no difference. Section 9 (headline table) agrees with the blocks for the 10 headline claims; Section 3.2 (I-1 to I-5) covers all nine Major findings (A-01, A-03, B-04 in I-1; B-03 in I-2; D-02, D-03, D-04 in I-3; E-03 in I-4; F-02 in I-5); group summaries in the scrutiny files match the counts. The headline rule holds (no headline claim is Unsupported; the Partially Supported headline claims are Major with their narrower form stated). No Critical severity and one Contradicted verdict (D-08), which rests on locations in the paper (p. 7 and p. 9). No inconsistency found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The cubic phase persists to 93–95 GPa and has Tc = 216 K at 123 GPa, which is above the distorted C2/m LaH10 (191 K at 120 GPa [7]); ThH10 is stable only above about 85 GPa, so the La–Th phase is a stabilised ternary | yes, in the block (Literature, Alternatives): pressure scales differ by 15–20 GPa; the earlier decomposition range of pure LaH10 is on a scale 15–20 GPa high; no control | none; Major kept (headline narrowed to "cubic La–Th hydrides form and persist to 93–95 GPa") | — |
| A-03 | The cell volumes of XH10 and XH9 follow the La–Th hydrides' DFT trend and the Tc differs from both end members; the arc-melted alloys are La2Th, La3Th, La5Th | yes (volumes cannot show < 0.5 Å3/atom against 3 Å3 scatter; no phase-resolved composition; the paper's own p. 9 numbers) | none; Major kept | — |
| B-03 | "Minimally" is relative to the best data point: 232 K at 134 GPa is 4–5% below 243–245 K, and the abstract speaks of the maximum | yes (−12 K at one pressure, −25 to −38 K at 140 and 173 GPa, +17 to +25 K at 115–125 GPa against the distorted phase) | none; Major kept | — |
| B-04 | The comparison is on the paper's Fig. 5c over 100–140 GPa, where the La–Th points lie above the La–Ce points of [8, 9] | yes; the matched-pressure range was +15 to +32 K and is now +10 to +32 K (102 GPa readings 190–200 K) | numbers corrected; verdict and severity unchanged (the 20–40 K claim is narrowed to 10–32 K at nominal pressures, without isolating the Th effect) | — |
| D-02 | XRD at 173 GPa shows XH9 "on edges of laser heated spots" and XH10 "in the center" (p. 3), so the current must cross XH9; XH9 has the lower Tc; the step at 190 K is attributed to XH9 (Fig. 3b caption) | no (the block gave the alternatives only) | answered with evidence, added to the block: the p. 3 geometry makes XH9 a plausible limiter, as the block already says, but XH6 and unassigned phases are in the same XRD (Fig. 1c) and the paper itself names grain boundaries as limiting Jc (p. 6); verdict and severity unchanged | p. 3 (XH9 at the edges of heated spots) and p. 6 (Jc limited by intergranular barriers) |
| D-03 | The paper already says Jc is an underestimate by intergranular barriers and that λL and κ are upper limits (p. 6), that sample degradation may explain the deviation (p. 7), and SI p. S3 says the area makes Jc a lower bound; the gap follows from the shape of Jc(T), not its amplitude | partly: the block covers shape and amplitude; the wording "obtained under conditions that the cited method itself excludes" in the synthesis summary and "assumptions that the cited method requires" went beyond what [32] says (it states the validated domain and says weak links raise the inferred λ0) | wording lowered in the synthesis summary, I-3 and the block summary; verdict and severity unchanged: the abstract and the conclusions give Δ(0) ± 4.5 meV without these caveats and the ± has no stated origin | p. 6–7 (limits stated for λL and κ only) and the abstract (Δ(0) given without them) |
| D-04 | The paper says the two-gap model fits "somewhat better" but that the deviation "can also be caused by partial degradation" (p. 7), so it does not claim to exclude two gaps | yes (block) | none; Major kept: the rule that a limitation stated in the text is at most Minor does not apply, because the abstract and the conclusions (p. 11) state "single" without it | p. 7 against abstract and p. 11 |
| E-03 | The anomaly appears at all four frequencies (Fig. 4e, S27) on a sample with H contents of 5.75–6.25 that the paper expects to superconduct at 70 GPa (p. 5), and 83 K is in line with 78 K at 89 GPa for (La,Ce)4H23 | yes (no field series, no resistance, background-subtracted step of order 10^-4 of the signal; the block states the narrower RF-anomaly reading) | none; Major kept | — |
| F-02 | The paper gives b = 0 as the basis of its main conclusion "even by setting b = 0" (p. 11) and says b = 40 K belongs to MgB2, not to hydrides | partly: the block gave b = 40 K as a contradiction without stating that the paper presents b = 0 as its basis | answered with evidence: block, summary and I-5 reworded ("would loosen", not "contradicts"); the finding stands because the paper gives no reason for b = 0 for hydrides, the rule is an envelope of data at ≥ 100 GPa with 15–20 GPa scale differences, and there are almost no data below 70 GPa; verdict Unsupported and severity Major kept (the claim is the paper's stated "main conclusion" of its Discussion and would have to be narrowed, so the Minor test does not apply) | p. 11 (Eq. 3 paragraph) and Fig. 5c |

Severity re-rated on the rubric tests alone for all nine Major findings and for the Contradicted verdict D-08 (Minor: a numerical inconsistency between two statements that leaves every experimental conclusion standing). No severity or verdict changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The Appendix B source list had no entry for the sources behind recalled formulas (WHH, Allen–Dynes factors, Scherrer constant); no `citations.json` existed | C-011 to C-013 added as unverified, cited in B-09, D-09, E-01; `citations.json` written | `citations.json`, `06_synthesis.md`, group_B, group_D, group_E | B-09, D-09, E-01 | no |
| 2 | Low end of the matched-pressure Ce→Th increase at 102 GPa: "+15 to +19 K" used ≈ 195 K, but the paper gives 190–195 K (text), 195–200 K (Fig. S23a), about 190 K (Fig. 5c) | "+10 to +24 K at 102 GPa"; overall range "+10 to +32 K" | group_B (B-04), ref_9, synthesis I-1 | B-04 | no |
| 3 | D-08: with λL = 168 nm, Bc1 = 285 G | 269 G (284 G is for 163 nm) | group_D | D-08 | no |
| 4 | F-03: linear form overestimates the power law by "100% at 250 GPa" | about 157% (77% at 150 GPa) | group_F | F-03 | no |
| 5 | D-07: H3S ratio 3.7 rested on a recalled Tc of 190–200 K | ≈ 3.5, with Tc ≈ 200 K from the abstract of C-010 (opened); the recalled H3S Tc removed from Appendix C | group_D, ref_34, synthesis, `citations.json` | D-07 | no |
| 6 | Wording that overstated [32]: "conditions that the cited method itself excludes", "gives results that depart from the intrinsic ones", "assumptions that the cited method requires" | reworded to what [32] says (validated for weak-link-free thin films; weak links raise the inferred λ0) | synthesis (summary, I-3), group_D (D-03 summary) | D-03 | no |
| 7 | F-02 block and I-5 treated b = 40 K as contradicting the paper without stating that the paper gives b = 0 as the basis of its conclusion | the authors' stated position added; "contradicts" replaced by "would loosen" | group_F, synthesis I-5 | F-02 | no |
| 8 | Locations of C-02 and C-05 given as p. 8; the passage is on p. 9 | corrected | registry, group_C | C-02, C-05 | no |
| 9 | D-02 block did not give the paper's p. 3 geometry (XH9 at the edges of the heated spots) | added as the authors' best reply with the limits of that argument | group_D | D-02 | no |
| 10 | E-04: Fig. 5c plots (La,Ce)4H23 points that were not used | note added (≈ 68 K at 67 GPa read from the plot, consistent with the abstract's 78 K at 89 GPa) | group_E | E-04 | no |
| 11 | Synthesis section 6 gave [14]'s prediction without saying it is the arXiv version | "in the arXiv version read" added | synthesis | F-04 | no |
| 12 | Model row of the synthesis header did not name the Phase 7 agent | row extended; `run.json` models entry for Phase 7 added | synthesis, `run.json` | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked), no remaining "+15 to +32", "285 G", "100% at 250", "recollection" or "excludes" wording, and no source cited by id that is missing from `citations.json`.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (the 0.69 factor in the Bc2(0) estimate, B-09), C-012 (the f1, f2 correction factors, D-09), C-013 (K = 0.9, E-01), and the recalled gap-ratio scaling of ΔC/γTc in D-05 (no source identified). Sources read at abstract level only (C-004, C-007, C-009, C-010) and the journal versions of C-001, C-002, C-003, C-005, C-006, C-008 (arXiv versions read) are listed in Appendix C of the synthesis; the paper's references [3], [10], [31], [33], [35]–[37], [39], [48]–[52], [63], [15] were not opened by the review and no finding rests on them except as stated in the blocks.
