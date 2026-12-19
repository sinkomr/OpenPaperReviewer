# Verification log

Done in a fresh context: yes. Phase 7 was done by a separate agent (Claude Sonnet 5.5, claude-sonnet-5-5) that was given the phase files, the output folder, the paper text and PDF and the saved outside sources, and that had not seen the reasoning behind phases 0 to 6.
Web access: yes (arXiv API and Crossref for records; the saved outside source texts were re-read, and their PDFs re-converted with `pdftotext` into a separate folder for quotation matching).

## 1. Sources

Records: `verify_citations.py` on `citations.json` (39 entries): 32 match (first author, year, title where the reference text gives one), 7 have no identifier to look up (C-016 the book [41], whose only Crossref record is a 2014 reprint and gave a year mismatch, so its identifier was removed; C-019, C-020, C-022, C-023, C-026, C-032), 0 mismatches left. No record carries a correction or retraction notice. The arXiv records of C-003, C-004, C-005, C-006, C-007, C-008 give the authors and titles used in `citations.json` (C-003 has Nordblad as fourth author; the Yuan preprint title reads "roadmap", the journal title "road map").

Sources opened for Critical and Major findings, and what was found:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Sasaki et al., PRB 71, 104405 (arXiv v2) | full_text | valid; all quotations in the review found in it. The review's reading is right: "All the experimental results reported by Sun et al. are qualitatively reproducible", "not a sufficient proof for the existence of spin-glass dynamics", the positive-temperature cycling of the model leaves the TRM "constant at a much smaller value", ZFC memory "peculiar only to superspin glasses", superspin glass "well interpreted by the so-called droplet theory" | none | none |
| C-002 | Rivadulla et al. PRL 93, 167206 (read as arXiv v1 cond-mat/0403686, a different title, no journal reference on its record) | full_text | quotations found, but D-08 and the references note described the source as showing a "constant n" in the range the paper probes. The source gives n only at about 0.2 T* (n = 1.01(1); n ≈ 1 at 10 and 200 Oe) and at 0.69 to 0.72 T* (1.24, 1.50), nothing in between; it also reads "n≥1" as the spin-glass signature | other (overstated) | text corrected in D-08, ref_56 and I-3; D-08 stays Unsupported / Major because the test window is not shown to separate the classes; whether the preprint is the text of the PRL was not confirmed (kept in the note of C-002) |
| C-003, C-004, C-008 | three Comments on Sun et al. | full_text | valid; quotations found (C-003, C-004: all curves, "all the phenomena in Ref. [1]" reproduced with isolated or dilute Co particles; C-008: memory "more prominent" in the non-interacting NiFe2O4 sample) | none | none |
| C-005 | Jönsson, Yoshino, Nordblad PRL 89, 097201 (arXiv v2) | full_text | quotations found, but the review used it as if it covered the paper's regime and as if it showed that the paper's droplet statement holds only without chaos. The source studies |ΔT/Tg| < 0.012 only (the paper: |ΔT|/Tf = 0.22), says a standard droplet picture "does allow a novel dynamical memory due to the existence of 'ghost domains'" and gives no prediction for a +10 K step with return | other (overreach) | I-1(b), F-04 and F-05 text corrected; F-05 confidence Medium → Low; F-04 confidence High → Medium (verdict and severity unchanged: the Critical finding rests on C-001, C-003, C-004 and on Fig. 11) |
| C-006 | Vincent et al., arXiv cond-mat/9607224 | full_text | valid ("µ = 0 corresponds to the case of no tw-dependence (no aging)"; μ in 0.8 to 0.9; inflection near log tw; 0.3 < T/Tg < 0.9) | none | none |
| C-007 | Yuan et al. Nano Lett. 25, 4260 (arXiv 2405.07156) | full_text | valid ("When x = 0.28, TC decreases to ~ 50 K"; Ni3 then Fe2, Fe1 from x ≈ 0.75) | none | none |

Not opened, so the statements that rest on them stay unverified: C-009 ([63]), C-010 ([62]), C-011 ([40]), C-012 ([35]), C-013 ([55]), C-014 ([48]), C-015 ([19]) and the further references named in phases 1 to 6 (C-016 to C-039). No Critical or Contradicted verdict rests on any of them.

Valid: C-001, C-003, C-004, C-006, C-007, C-008 (6 sources); C-002 and C-005 valid as sources, with the corrections above to how they are used.

## 2. Numbers

Reading from figures: pages rendered at 600 dpi with `pdftoppm`, axis ticks located from the black tick marks, markers and the red fit line located by pixel colour (files `v7_f3bw-04.png`, `v7_f3cw-04.png`, `v7_f11-09.png`, `v7_f2b-03.png` in the work folder).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05 / I-2: Fig. 3(b) line slope | −8.5 ± 0.3 | −8.52 | red-line pixel fit, 0.9931 px/px; scale 1628.6 px per unit of log t, 189.9 px per unit of log τ: slope = −0.9931 × 1628.6/189.9 = −8.52 | yes |
| C-05: τ0 from the drawn line | 5×10−15 s | 5.2×10−15 s | line gives log τ = +0.021 at log t = −1.68; log τ0 = 0.021 + 8.52 × (−1.68) = −14.29 | yes |
| C-05: τ0 with slope 8.1 through the same point | 2.5×10−14 s | 2.6×10−14 s | 0.021 − 8.1 × 1.68 = −13.59 | yes |
| C-05: printed τ0 would need | log τ = +0.9 at log t = −1.68 | +0.91 | log(2×10−13) + 8.1 × 1.68 = −12.70 + 13.61 | yes |
| C-05: least-squares line through the seven plotted points | zν = 9.3, τ0 = 3×10−16 s | zν = 9.4 (9.3 using log τ = log(1/f)), τ0 = 2×10−16 to 4×10−16 s | polyfit of the seven marker centres | yes |
| C-05: TSG implied by the plotted t values and the Fig. 3(c) Tf values | 45.3 ± 0.1 K | 45.33 ± 0.09 K (per point 45.23 to 45.48) | TSG = Tf/(1 + t), t = 10^(log t read) | yes (spread is above the 0.03 K reading error) |
| C-05: TSG grid with the review's Tf values | zν between about 3 and 50 at nearly equal fit quality | zν = 50 (TSG 40 K), 28.5 (43), 13.9 (45), 11.6 (45.3), 7.8 (45.8), 4.4 (46.2), 3.3 (46.3 K); rms of log τ 0.33 to 0.25 decade; Monte Carlo (TSG 40 to 46.3 K, Tf noise 0.05 K) gives zν 6 to 47 (5th to 95th percentile), 1.5 to 59 overall | grid and Monte Carlo script | yes ("nearly equal" is a loose phrase: rms varies by 30% over the grid, and no TSG gives a rms below 0.23 decade, no better than the scatter of the plotted points about their own line, 0.17 decade) |
| C-05: τ = 1/(2πf) convention | factor 0.16, 0.8 decade | 0.159, −0.798 decade | 1/(2π) | yes |
| C-08: Tf values read | 46.41 … 47.40 K | 46.42, 46.60, 46.65, 46.70, 46.80, 47.00, 47.40 K | y ticks 47.0 K at 375.0 px and 46.5 K at 653.0 px: 556 px per K | yes (within ±0.03 K) |
| C-08: implied f0 | 5×10^12 Hz | log10 f0 = 12.70 ± 0.01 (5.1×10^12 Hz) | x axis value x = 1/log10(f0/f), f0 = 10^(1/x + log10 f), per point | yes |
| C-08: refit with Eq. 4, f0 = 5×10^12 Hz | Ea/kB = 81 K, T0 = 43.6 K | 80.5 K (my readings), 81.5 K (review's readings); T0 = 43.65 K, 43.61 K | linear fit of Tf against 1/ln(f0/f) | yes |
| C-08: dependence on f0, log10 f0 = 9 / 12 / 14 / 16 | Ea/kB = 36 / 72 / 102 / 137 K; T0 = 44.7 / 43.8 / 43.2 / 42.7 K | 36.1 / 71.5 / 101.6 / 136.9 K; 44.67 / 43.81 / 43.24 / 42.68 K; Ea/kBT0 = 0.81 / 1.63 / 2.35 / 3.21; rms 0.078 to 0.090 K | same fit | yes |
| C-08: Monte Carlo (f0 from 1e9 to 1e16 Hz, Tf noise 0.05 K) | Ea/kB 39 to 132 K, Ea/kBT0 0.9 to 3.1 | Ea/kB 39.5 to 131.5 K, Ea/kBT0 0.89 to 3.08, T0 42.7 to 44.6 K | 4000 draws | yes |
| C-08: slope of the drawn red line (not in the review) | — | slope 31.7 K per unit of x, intercept 43.9 K; if x = 1/log10(f0/f), Ea/kB = 31.7 × ln 10 = 73 K, T0 = 43.9 K | line pixels, 20 550 px per unit of x | the drawn line gives Ea/kB = 73 K and T0 = 43.9 K, not exactly the printed 81 K and 43 K; the printed values are those of a least-squares fit to the points. Does not change the finding. |
| C-03: δTf | 0.0071 (paper 0.0072) | 0.0070 (my readings 46.42, 47.40), 0.0071 (review's) | (47.40 − 46.41)/(46.41 × log10 999) = 0.99/(46.41 × 2.9996) = 0.00711; using 47.397 − 46.422 = 0.975: 0.00700; with Tf(999 Hz) in the denominator 0.0069 to 0.0070 | yes, within the ±10% the review states |
| C-10 (random) α | 0.055 (0.073 with ac Tf) | 0.0549 (0.0735) | (45.5 − 43)/45.5; (46.41 − 43)/46.41 | yes |
| C-09 Ea/kBT0 | 1.88 | 1.884 | 81/43 | yes |
| A-01 x | 0.472; (Fe+Ni):Ga:Te = 2.95:1:2.04 | 0.4715; 2.946:1:2.042 | 23.2/(26.0 + 23.2); 49.2/16.7; 34.1/16.7 | yes. The nominal flux x = 0.33/(0.67 + 0.33) = 0.33 also holds |
| D-05 τ ratio and exponent | ratio 1.22; μ = 0.05; 50^0.85 ≈ 28 | 1.2195; 0.0507; 27.8 | 3411/2797; ln 1.2195/ln 50 = 0.1985/3.912; 50^0.85 = e^(0.85 × 3.912) | yes |
| D-05 maximum of S(t) at t = τ | at t = τ for any tw | confirmed | M = M0 − Mg exp(−x), x = (t/τ)^β: S = dM/d ln t = Mg β x e^(−x), dS/dx = 0 at x = 1 | yes |
| E-05/E-06 Fig. 11 ZFC (20 K → 30 K → 20 K) | t1: +0.065 (23%); t3: −0.002 (0.4%); ZFC 0.345 at end of t1, 0.537 at start of t3 | t1: +0.044 from 0.304 (t = 0.34 ks) to 0.348 (5.4 ks), i.e. +0.068 from the first point at about 0.28 (24%); t3: 0.5362 → 0.5356 = −0.0006 (0.1%); end of t1 0.348; start of t3 0.536 | pixel traces, 2030 px per emu/g, 85.7 px per ks | yes (the 0.4% is the upper end of the reading; the finding, t3 flat, stands) |
| E-06 Fig. 11 FC (field off) | t1: −0.054; t3: < 0.001 | t1: 0.263 → 0.2245 = −0.039 (−0.054 from the first point at 0.28); t3: 0.0394 → 0.0399 = +0.0005 | same | yes |
| Topic 6: ZFC + TRM at 20 K against FC(20 K) | 0.56 to 0.57 against 0.40 | 0.348 + 0.2245 = 0.573 against FC(20 K) = 0.396 | Fig. 11 ends of t1; Fig. 2 FC at 20 K, 0.396 (ZFC(20 K) 0.236, ZFC(5 K) 0.080, FC(30 K) 0.455, all ±0.01) | yes; the 45% excess is as stated (not shown to be an error: protocols and cooling histories differ) |
| B-04 (random) 1/χ(350 K) | 79.8 against about 82 read | 82.5 | 1/(χ0 + C/(T − θCW)) = 1/(−4.068×10−4 + 3.402/271.4) = 1/0.012128; 79.8 is the value without χ0 | the stated 79.8 left out the paper's χ0; corrected to 82.5, which agrees with the reading |
| B-04 (random) μeff | 5.2 µB per f.u., 3.0 per atom | 5.217; 3.012 | √(8 × 3.402); 5.217/√3 | yes |
| B-05 (random) ratio of moments | about 7 | 7.4 | 3.01/(1.217/3) | yes |
| B-02 | 1.22 µB per f.u. | 1.217 | M = 1.65 × 55.845 + 1.35 × 58.693 + 69.723 + 2 × 127.60 = 496.30 g/mol; 13.7 × 496.30/5585 | yes |
| B-03 (random) dc Tf from the ac data | about 45.7 K | 45.74 | 46.4 − 0.0072 × 46 × 2 | yes |
| A-03 (random) c from (002) at 10.9° | about 16 Å | 16.2 Å | λ/(2 sin 5.45°) = 8.12 Å; ×2 | yes |

Numbers that did not recompute exactly: only B-04 (79.8 stated, 82.5 with χ0; corrected). The review's statement that the printed Ea/kB and T0 are "reproduced" holds for a least-squares fit with f0 = 5×10^12 Hz; the line drawn in Fig. 3(c) itself corresponds to Ea/kB = 73 K and T0 = 43.9 K (recorded here, no change to the finding).

## 3. Quotations

All 40 claim texts match the paper's text (`paper_raw.txt`) exactly (`build_claims.py`: 40 exact, 0 as words only, 0 not found). Locations were checked page by page against the PDF: one was wrong, E-03 (given as p. 8, the sentence is on p. 9), corrected in the registry. F-03's exact sentence is only in the abstract (p. 1); the introduction and conclusion carry paraphrases (left as written in the registry, whose location line lists them). Quotations from the outside sources used in the review (those of C-001, C-003, C-004, C-005, C-006, C-007, C-008 and the n values of C-002) were matched against the source texts with a whitespace- and punctuation-insensitive comparison: all found; two quotations in the F-03 and F-04 blocks (C-001's "peculiar", and its mention of the ZFC protocol with stops as the appropriate protocol) were read in context. Quotations from the paper in the synthesis (the abstract's "well within the range", "possible spin-glass-like phase", "around the range 2-3") were found in the text. Not matched mechanically: none that belong to a Critical or Major finding.

## 4. Consistency

Verdict, severity, confidence and tier of the 40 claims were compared between the scrutiny blocks (through `claims.json`, built from the registry and the blocks), and the Appendix A table of `06_synthesis.md`: after my changes there is no difference (a script compared tier, verdict, severity and confidence of every row of the Appendix A table with the rebuilt `claims.json`; the earlier draft `claims.json` was discarded, not compared). The headline table in section 9 agrees (D-05 is not a headline claim). Counts in the group summaries were updated for D-05; claim totals: 21 Supported, 15 Partially Supported, 3 Unsupported, 1 Cannot Evaluate; severities 10 Minor, 8 Major, 1 Critical.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-04 (Critical) | "The Comments concern non-interacting nanoparticles. Our ZFC memory dips (Fig. 8) show cooperative interactions, so the protocol does discriminate in our crystal; the asymmetric response is the textbook hierarchical signature, and 'favors' is hedged." | yes, in I-1 (a), (c), (d): C-001 reproduces the positive-cycle outcome and interprets its interacting system with the droplet theory; Fig. 11 t3 is flat; one T and one ΔT. The reply that C-005 shows a symmetric restart is weaker than written (shifts below 0.012 Tg only) | answered with evidence; I-1(b) corrected; confidence High → Medium (the opened sources are on nanoparticle systems and small shifts; whether an expert would accept the transfer to model discrimination in an interacting crystal is a judgement). Verdict and severity kept: a discriminating claim has no narrower form that its evidence supports | — (no lowering of verdict or severity) |
| C-05 (Major) | "A linear fit of log τ against log t is standard; the values lie in the canonical ranges; the line is within the scatter." | yes, in I-2 | none | — |
| C-08 (Major) | "f0 is conventional, T0 and Ea are reproduced by the fit." | yes, in I-2 (f0 not stated; Ea and Ea/kBT0 follow from it; T0 robust, accepted) | none | — |
| F-01 (Major) | "δTf, τ0, zν, T0, α, memory and relaxation all point to a spin glass; canonical means no cluster-size dependence, which none of our data show." | yes, in I-3 | none | — |
| D-08 (Major) | "[56] states that n is constant for a spin glass and changes with T and field in a cluster system; Fig. 6 shows n constant." | partly; the source's n is reported only at 0.2 T* and at 0.69 to 0.72 T*, so the review's "also constant" was overstated | wording corrected (D-08, ref_56, I-3); verdict kept: constancy over T/Tf ≤ 0.33 is not shown to separate the classes, the model is one for interacting particles (paper p. 6), n < 1 here against the source's n ≥ 1 reading | — |
| F-03 (Major) | "The sentence says only 'not from superparamagnetism', which [58] and Fig. 8 establish." | yes, in F-03 and I-3: the review accepts that exclusion; the verdict is Partially Supported because the sentence also asserts "cooperative spin-spin interaction" in a paper whose own definition of canonical (Sec. I, p. 1) is individual atomic spins, and C-001's interacting example is a nanoparticle system | none | — |
| D-05 (Major) | "Fig. 5(b) shows the S(t) maximum at 3000 s for tw = 3000 s, and M(t) depends on tw (Fig. 5(a))." | yes, in D-05 and I-4: Eq. 5 puts the maximum at τ for any tw, fitted τ changes by 22% for a 50-fold tw change, one tw only | verdict lowered Unsupported → Partially Supported; severity stays Major | Sec. III.D.2, p. 5, Fig. 5(a) and Eq. 5: slow stretched-exponential relaxation at 5 K (β ≈ 0.35) establishes a non-equilibrium state, so the claim holds in that narrower form; aging and tw-memory remain undemonstrated, so the aging conclusion must still be dropped or supported (Major) |
| E-06 (Major) | "Hierarchical rejuvenation means t3 does not continue t1; the paper says the t1 and t3 curves 'look quite different'." | yes, in E-06: renewed relaxation would look like t1, the t3 curves are flat (−0.0006 to −0.002 emu/g against +0.044 to +0.065 in t1); C-001 gets the same flat TRM from non-interacting particles | none | — |
| F-05 (Major) | "The sentence is the ghost-domain prediction of [60] (and C-005 says the droplet picture allows memory); it is the premise of the comparison." | partly: the review's "holds only without chaos" was not supported by C-005, which says fully accumulative aging without chaos, a restart for either sign with chaos, and memory through ghost domains, and is silent on a +10 K step | text corrected in F-05, F-04 and I-1(b); confidence Medium → Low; verdict Partially Supported and severity Major kept: no opened source states the prediction for the variant the paper needs, and F-04 needs it (headline claim given evidence it lacks) | — |

Severities re-rated on the rubric tests alone (headline rule applied by the scripts): no change except as listed. D-08, D-05, E-06 and F-05 are non-headline claims whose failure forces a stated conclusion to be narrowed or dropped while the headline claim survives in narrower form (F-01) or fails on other grounds (F-04): Major by the rubric test, not Minor.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-04 recomputation left out the paper's χ0 (79.8) | 82.5 with χ0, agrees with the reading; text corrected | 03_scrutiny/group_B.md | B-04 | no |
| 2 | E-03 location "p. 8"; the sentence is on p. 9 | location corrected | 02_claims_registry.md, claims.json | E-03 | no |
| 3 | δTf = 0.0072 described as "near the upper end/top" of the quoted canonical values 0.0045 to 0.01; it is mid-range (above three of the four listed alloys) | wording corrected | 03_scrutiny/group_C.md (C-07), group_F.md (F-01), 06_synthesis.md (I-3) | C-07, F-01 | no |
| 4 | D-08 and ref_56: C-002 said to show a "constant n" in the paper's temperature window; it reports n only at about 0.2 T* and at 0.69 to 0.72 T* | corrected to what the source reports | group_D.md (D-08), 04_references/ref_56.md, 06_synthesis.md (I-3) | D-08, F-01 | no (D-08 stays Unsupported, Major) |
| 5 | F-05, F-04 and I-1(b): "the droplet statement holds without chaos only" and C-005 used as if it covered large shifts; C-005 studies |ΔT/Tg| < 0.012 and says the droplet picture also gives memory (ghost domains) | text rewritten; F-05 confidence Medium → Low; F-04 confidence High → Medium | group_F.md, 06_synthesis.md (I-1, Appendix A), claims.json | F-04, F-05 | confidence only |
| 6 | D-05 judged Unsupported for a sentence whose first clause (non-equilibrium state) the data establish; the rubric asks for a narrower statement or a split | D-05 Partially Supported, Major | group_D.md, 06_synthesis.md (Appendix A), claims.json | D-05 | yes: Unsupported → Partially Supported (severity Major unchanged) |
| 7 | `citations.json` did not exist in final form | written, 39 entries (C-001 to C-015 as in Appendix B, plus C-016 to C-039 for the paper's other references named in phases 1 to 6, all unverified); Appendix B and Appendix C of the synthesis extended | citations.json, 06_synthesis.md | — | no |
| 8 | `claims.json` was a draft | rebuilt with `build_claims.py --write` from the registry and blocks | claims.json | all | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 ([63]) and C-010 ([62]), the original statements of the cycling protocol and of the droplet and hierarchical predictions (F-04, F-05 are judged on C-001, C-003 to C-005, C-008 and on the paper's Fig. 9 to 11); C-011 ([40]) and C-016, C-017 ([41], [42]), the canonical δTf values (C-04, judged on arithmetic only); C-012 ([35]), the novelty statement (G-01, Cannot Evaluate); C-013 ([55]) (D-06, D-08); C-014 ([48]) (C-08); C-015 ([19]), C-019 to C-022 ([44] to [47]) (C-06, ranges of τ0 and zν, Low confidence); C-023 to C-026 ([49] to [52]) (C-09, C-10, Low or Medium confidence); C-027, C-028 ([53], [54]) (D-04); the rest are background. C-002 and C-007 were read as arXiv preprints; whether the Rivadulla preprint is the text of the published letter was not established.
