# Verification log

Done in a fresh context: yes (a separate agent, same model and effort as Phases 0 to 6, with the phase files and the review's files but not the reasoning behind them)
Web access: yes

## 1. Sources

All twelve sources were re-opened or re-checked in this phase. Records were checked with `scripts/verify_citations.py` (11 match; C-007 has no identifier). Full texts of C-001 and C-002 were downloaded from arXiv and the quoted sentences were matched in the extracted text; abstracts of C-003 to C-006 and C-008 to C-010 were read from OpenAlex, of C-011 from arXiv, and of C-012 from the arXiv preprint (arXiv:2309.03278, same author list).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Efetov, JETP 49, 905 (1979) | none | could not open | none | Stays unverified. A web search found only later papers that describe it. E-03 rests on the abstract of C-003 and keeps Medium confidence; nothing Critical or Contradicted rests on it. |
| C-008 | Blatter et al., Rev. Mod. Phys. 66, 1125 (1994) | abstract | could not open (abstract does not address the cited statements) | none | Stays unverified. The abstract (opened now; the first pass had the record only) says nothing on ξ ≈ 1 nm, γ or decoupling. B-04 does not depend on it (10 nm is far above any coherence length) and E-02 is judged on C-002. `04_references/ref_9.md` updated. |
| C-009 | Ambegaokar et al., Phys. Rev. B 21, 1806 (1980) | abstract | error | unsupported | The review said this source shows that vortex dynamics rounds the universal jump at finite frequency. The abstract treats the linear response of a helium film to an oscillating drive near the transition and the diffusive motion of vortices, but does not state the rounding. Wording changed in 01, 03_scrutiny/group_D.md (D-03), 05_methods.md and 06_synthesis.md (I-1) to say only what the abstract supports. The argument survives: it rests on D-03's own point that a static jump is compared with a 26 GHz stiffness, and on C-010. Status corrected. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-010, C-011, C-012 (9 sources). C-012 moved from record-only to abstract-confirmed in this phase (A-06 text and Appendix B updated; its verdict Supported is unchanged). C-004 and C-001 are Supports in part for what the paper uses them for, as already stated in 04_references.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03, 00 | 8.6/6.6 = 30% | 1.303 | 8.6/6.6 | yes |
| A-03 | Fig. 1e slopes 8.8 and 6.5 km/s | 8.78 and 6.54 | (16.6 − 4.05) µm / (2.15 − 0.72) ns; (16.6 − 4.05) / (2.68 − 0.76) | yes (points read from the plot) |
| 00, text p. 2 | 8.2 km/s | 8.2 | (9.6 − 5.5) µm / 0.500 ns | yes |
| C-08 | 7.63 km/s from 0.541 ns | 7.634 | 4.13 µm / 0.541 ns | yes |
| E-02 | B* = 0.198 T (γ = 700); 0.23 T (γ = 600); γ = 460 gives 0.3 T | 0.1982; 0.2313; 0.3017 | Φ0/(2πγd²), Φ0 = 2.0678e-15 Wb, d = 1.54 nm | yes |
| C-06, C-01 | ρs/kB = 54.5 K corresponds to λL = 420 nm; 100 K to 10.5 µm⁻² | 420.0 nm; 10.40 µm⁻² (310 nm) | ρs = ħ²c²d/(16πe²λL²) in Gaussian units | yes |
| C-06 | Λ = Φ0²/(16π²kBT) from Eq. 6 | same | ρs = ħ²c²/(8πe²Λ) with Λ = 2λL²/d, (π/2)ρs = kBT, Φ0 = πħc/e | yes |
| D-02 | 0.02 Tc = 1.2 K; (2/π)T = 38.5 K at 60.5 K, 39.5 K at 62 K | 1.24 K; 38.5 K; 39.5 K | 0.02 × 62; 0.6366 × T | yes |
| C-01, D-03, I-1 | 1% velocity gives about 7% in ρs; 3% in bare velocity about 18%; 10% beam width about 15%; 5% in h or L about 3% | +6.7% and −6.4% for ±1%; −18% for +3% bare; −15% for +10% σ; h ±5% gives ∓3.4 to 3.7%, L ±5% gives ±2.0%; d doubled gives ×2.0 | the first pass's script `work/R0011/chk3.py` (copy run in `work/R0011/p7/`): base ρs/kB = 59.5 K, λL = 402 nm | yes, except "about 3%" for h or L, changed to "about 2 to 4%" in C-01 and I-1 |
| C-01, C-08 | inversion reproduces Fig. S3c within about 0.15 km/s | 59.5 K at 7.62 km/s against the paper's 54.5 K | same script | yes in velocity (1.7%); note that this is 9% in ρs, the size of the paper's 10% tolerance, and the review's own sensitivity figures show why |
| C-07 | σ1/σ2 < about 10% until ρs/kB < about 2 K | 0.098 at 2 K | σ1/σ2 = σ1 µ0 ω λL², σ1 = 1e5 S/m (assumed), ω = 2π × 26 GHz, λL² = (310 nm)² × 100/2 | yes |
| Fig. S2b | ratio 0.935 at ρs = 0, maximum 1.036 near 20 K, 0.966 at 125 K; Fig. S2a bound 9 to 33 µm against Δs ≈ 4.1 µm | read at 200 dpi: 0.935, 1.036 at about 22 K, 0.966; 9 to 33.5 µm | plot reading | yes |
| B-01 | enhancement 30 to 47% | Fig. 2d 8.35 / 5.4 to 5.8 = 1.44 to 1.55 at 10 K; Fig. 2e, f 8.8 / 6.3 = 1.40; Fig. 1e 1.30 | ratios | yes (the upper end is nearer 47 to 50% at 10 K; not changed, as it is read to ±0.2 km/s) |
| B-02 | convergence at about 66 to 71 K | one heterostructure point above the bare scatter at 66 K, a small excess to about 69 K, together by 70 to 71 K | plot reading at 600 dpi | yes |
| E-02 (C-002) | λL,ab ≈ 400 nm at 0.5Tc gives γ ≈ 600 | quoted sentence found in the full text | text match | yes |

## 3. Quotations

All 34 claim texts were matched mechanically against `paper.txt`: 34 exact, 0 as words only, 0 not found (`build_claims.py --paper`). Every other quotation in files 00 to 06 (about 100 quoted strings) was matched against the paper text and, for outside sources, against the texts and abstracts opened in this phase. Mismatches found and fixed: D-02 omitted "(T )" inside "smooth evolution of ρs (T ) at low fields"; B-06 quoted "vanishing net magnetization" where the paper says "vanishing equilibrium net magnetization"; the table cells of `ref_4.md` and `ref_5.md` abbreviated "universal jump predicted for a Berezinskii–Kosterlitz–Thouless (BKT) transition" to "BKT" inside quotation marks. The abstract quotation of Abstract 5 appears in the pdftotext output as "parallelfield-induced" because of a line break; the printed text is "parallel-field-induced". Locations of the claims were spot-checked against the main text pages (pp. 1 to 7) and were correct.

## 4. Consistency

`build_claims.py` reported no claim without a block, no value outside the rubric, no headline-severity problem and no difference between blocks and the registry. The synthesis table (Appendix A) and the totals (18 Supported, 14 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate; 4 Major, 12 Minor) agree with the blocks and with `claims.json`. One wording inconsistency was fixed: F-01's summary said "locality ... not shown" while C-09 gives Supported to "local" on the basis of micrometre-scale strips; F-01 now says that the spatial resolution is not characterised and no map is shown.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Major) | The SI gives every step (Eqs. S96, S129, S130, Fig. S3c), the model follows a published precedent (Ref. [3]) that was validated against independent λL, the dependence on the bare velocity is a measured input and there are no fitted parameters (p. 5). | yes: the review recomputes the chain, finds it reproducible, and then shows the sensitivity (1% in velocity is 7% in ρs) and that the precedent was validated in a different system and regime; the paper states no uncertainty and no independent check. | none | not a lowering. The Major rating stands on the rubric's test: the headline claim of a quantitative extraction survives only with an uncertainty and a validation it lacks. |
| D-03 (Major) | Fig. 4b, d show the data crossing the dashed line at both devices, and the plateau in Fig. 4d lies within 5 to 30% of it, so "within 10%" is a fair reading of the step height. | yes: the review reads the same figures (top of the step 40 to 46 K against 38.5 to 39.5 K, 4 to 20% above), notes the crossing is weakly discriminating for a steep fall, and shows that a 10% tolerance needs a velocity systematic under about 1.5%. I re-read Fig. 4b and 4d at 300 dpi and agree with these readings. | none | not a lowering. The paper's p. 2 sentence needs an uncertainty it does not give; a narrower form (same order as 2T/π) stands, so Major, not Critical. |
| E-01 (Major) | The paper itself says the question is open (p. 5), shows the velocity step sharpening from 0.15 to 0.4 T in two devices (Fig. 4a, c), compares the crossover field with B* = Φ0/(2πγd²) (Eq. 7) and gives the vortex-solid to smectic-liquid mechanism of [22] (pp. 5 to 7). | yes: the review notes the sharpening is shown in the velocity only, ρs is not shown below 0.3 T, B* depends on an unmeasured γ and agrees only to about 50%, and the opposing result of [21] is not engaged. | none | The only passages that bear on the objection are p. 5 (Eq. 7, Fig. 4a, c) and pp. 6 to 7; they leave the zero-field control, interlayer coherence and the rounded 3D alternative open, so "demonstrates" is narrowed, not dropped. Major stands. |
| F-01 (Major) | The Abstract and Conclusion present a demonstration on one pair as a proof of principle; "establishes" in a Conclusion is customary, and the sentence is a prospect about low-dimensional materials. | yes: the review keeps what is shown (detection of the superconducting state of a micrometre-scale strip and a model-dependent λL) and calls the rest prospects. | none | not a lowering. The sentence as written ("establishes ... local probes of superconducting electrodynamics and phase-coherent phenomena in low-dimensional quantum materials") is not stated by the paper as a limitation, and its scope depends on C-01 and E-01, which are only partly supported. The narrower statement survives, so Major, not Critical. |

No severity or verdict was changed by the defence pass. Severities of the Minor findings were also re-read against the rubric's tests (a caveat or clarification after which every conclusion stands as written); none is higher than Minor and none of the Supported claims needed a severity.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-009 (Ambegaokar et al.) was said to show that vortex dynamics rounds the jump at finite frequency; its abstract does not say so | reworded to what the abstract supports; status corrected, error unsupported | 01_checklist_and_references.md, 03_scrutiny/group_D.md, 05_methods.md, 06_synthesis.md, citations.json | D-03, E-01 (basis) | no |
| 2 | C-012 (Sun et al.) was recorded as metadata only | abstract of the arXiv preprint opened; supports optical readout of propagation through spin-exciton coupling; status confirmed | 03_scrutiny/group_A.md, 06_synthesis.md, citations.json | A-06 | no |
| 3 | C-008 recorded as metadata only | abstract opened; does not address the cited statements; stays unverified | 04_references/ref_9.md, 06_synthesis.md, citations.json | B-04, E-02, E-04 (no verdict rests on it) | no |
| 4 | Sensitivity to h or L stated as "about 3%" | "about 2 to 4%" (h ±5% gives 3.4 to 3.7%, L ±5% gives 2.0%) | 03_scrutiny/group_C.md, 06_synthesis.md | C-01, D-03 (text only) | no |
| 5 | Three quotation slips (section 3) | restored to the paper's wording | 03_scrutiny/group_B.md, group_D.md, 04_references/ref_4.md, ref_5.md | B-06, D-02 | no |
| 6 | F-01 summary said locality is not shown while C-09 accepts "local" | summary reworded | 03_scrutiny/group_F.md | F-01 | no |
| 7 | Synthesis header said citation verification was provisional and listed C-012 as unopened | set to the final value and listed C-007 and C-008 | 06_synthesis.md | none | no |
| 8 | `run.json` and `prompt.md` incomplete | finished date, verification fields, Phase 7 model entry, run note | run.json, prompt.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of C-009 as showing that finite-frequency vortex dynamics rounds the jump, and no remaining claim that C-007, C-008 is verified.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (Efetov, original not reached): E-03 (what Efetov predicted; supported at Medium confidence through the abstract of C-003) and the form of Eq. 7 in E-02 (arithmetic recomputed, 0.198 T). C-008 (Blatter et al., Rev. Mod. Phys.): the coherence length of about 1 nm in B-04 (the argument does not need it), γ in E-02 (judged on C-002) and one of three references for the "no consensus" statement in E-04 (which stands on C-003 and C-004). No Contradicted verdict and no Critical severity exists in the review.
