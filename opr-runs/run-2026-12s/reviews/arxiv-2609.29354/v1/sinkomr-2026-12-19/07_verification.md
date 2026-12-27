# Verification log

Done in a fresh context: yes
Web access: yes

Method: `verify_citations.py` on `citations.json` (record lookup), `build_claims.py --write` (claim texts matched against the paper's text; `claims.json` built from the registry and the scrutiny blocks), then the judgement steps. Sources C-001 to C-005 were re-read from the opened texts under the work folder (`refs/`); no fresh fetch was needed. Figures 3e, 3f and 6a were re-cropped at 600 dpi to re-check the values read from them.

## 1. Sources

Collect: every outside source named in phases 1 to 6 was searched for. Four had no entry and were added (C-012 to C-015). The record lookup gave 12 matches and 3 entries without an identifier (C-011, C-014, C-015); the title check of C-007 and C-013 differs only by MathML markup in the record.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Shang et al. (ref. [12]) | full text | error (statement) | unsupported | Review said phase-pure σ-type Re–Mo needed controlled solidification and that earlier samples (σ-type) contained two phases. The source says the β-CrFe sample was obtained as-cast by interrupting the heating after melting, and that "most of the obtained samples" in earlier studies of the whole Re–Mo diagram contained at least two phases. Statement patched in A-02, I-1, ref_12 and citations.json (status corrected). The argument survives: the point is only that phase purity depends on the synthesis path. |
| C-012 | Chen et al. (ref. [52]) | full text | missing entry; recorded in Phase 3 as "not opened" although its arXiv text was in `refs/` | other | Added and confirmed. It supports G-07 more directly than [53] (VEC 6.45–6.81, Tc 4.20–5.11 K), so G-07 was re-judged: Partially Supported (Minor) became Supported. |
| C-006 | McMillan 1968 (ref. [34]) | metadata | could not open | n/a | stays unverified; C-03 rests on the paper's Eq. 2, whose arithmetic was recomputed |
| C-007, C-013, C-014 | refs. [46], [47], [48] (surface superconductivity) | metadata, metadata, none | could not open | n/a | stay unverified; D-05 (Minor) rests on C-004 and the paper, not on them |
| C-008, C-009, C-010, C-011, C-015 | refs. [2], [27], [29], [30], [28] | metadata, metadata, metadata, none, none | could not open | n/a | stay unverified; A-04 (Minor, Low) and the literature part of C-07 remain marked unverified. C-011 (Roberts) has no identifier; a guessed DOI returned another work and was not used |

Valid: C-002, C-003, C-004, C-005 (4 sources). For each, the recorded quotation was found in the opened text and supports the statement it is attached to: C-002 "the VEC of Re0.35Os0.35Mo0.10W0.10Zr0.10 is 6.85" and ΔC/γTc 1.403–1.518 in its Table 1; C-003 "there is a small demagnetizing factor (n < 0.077)" and the Hc1 formula with the +0.5 term; C-004 "superconductivity becomes extinguished from the bulk, yet it can nucleate at the surfaces" and Hc3 = 1.695 Hc2; C-005 "Correcting results of magnetic measurements … is not trivial". C-001's quotation "the alloy adopts a β -CrFe-type structure and exhibits a Tc = 6.07 K" is also correct (status corrected for the reason above).

No Critical severity or Contradicted verdict exists in the review, so none rests on an unverified source. The statements that rest on unverified sources are listed in section 7.

## 2. Numbers

Recomputed independently (Python, `-I`, constants R = 8.3145 J mol⁻¹K⁻¹, μ0 = 4π×10⁻⁷, Φ0 = 2.0678×10⁻¹⁵ Wb). The first block is what the Major findings and the Partially Supported (headline) verdicts rest on; the second is five others.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1 / A-02 / D-04: resistive Tc above heat-capacity Tc | +8 %, +62 %, +74 %, +58 % (V, Nb, Ta, MEA) | +7.8 %, +62.3 %, +73.9 %, +57.9 % | (4.81−4.46)/4.46; (3.70−2.28)/2.28; (3.06−1.76)/1.76; (2.59−1.64)/1.64, with the resistive Tc from the paper's text (pp. 6, 9) | yes |
| I-2 / C-08: jump from the α-model | 1.44 (α = 1.79), 1.25 (1.67), 0.94 (1.45); BCS 1.40 | 1.47, 1.28, 0.96; BCS 1.426 | the jump at Tc is proportional to d(Δ²)/dT, so ΔC/γnTc = 1.426 (α/1.764)². The scaling reproduces C-002 Table 1: 2Δ0/kBTc = 3.49, 3.51, 3.63 → 1.395, 1.411, 1.510 against 1.403, 1.417, 1.518. The review's own script (`alpha2.py`, run: 0.943, 1.25, 1.395, 1.436) used an interpolated gap evaluated at t = 0.9995 and is 2–3 % low | partly: the inconsistency is confirmed, the values are corrected to 1.47, 1.28, 0.96 everywhere |
| I-2 / C-08: α implied by the quoted jumps | not stated | 1.82, 1.83, 1.83, 1.51 (V, Nb, Ta, MEA) | α = 1.764 √(ΔC/γnTc / 1.426) for 1.52, 1.53, 1.54, 1.05. Against fitted 1.79(2), 1.67(2), 1.67(5), 1.45(4): differences of 1.6, 7.9, 3.3 and 1.6 standard errors | new; the review's "uncertainties smaller than the differences" holds for Nb (and Ta at 3σ) but not for the V alloy or the MEA, and the text now says so |
| I-2 / C-08: jump of the fitted curve, Fig. 3e (600 dpi) | ≈ 1.3–1.4 (Nb) | 1.31 (Tc = 2.42 K), 1.39 (2.28 K) | y-scale 45.2 px per mJ mol⁻¹K⁻¹ (0 → 860 px, 5 → 634 px); curve top 15.2, curve bottom at Tc 6.68; step 8.52 over γnTc = 2.68 × 2.42 = 6.49 (or × 2.28 = 6.11) | yes |
| same, Fig. 3f | ≈ 1.35 ± 0.1 (Ta) | 1.35 | scale 65.9 px per unit; top 10.25, bottom 4.45; step 5.80 over 2.44 × 1.76 = 4.29 | yes |
| same, data of Fig. 3e / 3f | Nb data step 0.45–0.6; Ta data ≈ 1.1 | Nb: peak 10.7, falls to 9.8 at 2.40 K and 6.9 at 2.5 K; Ta: 9.8 → 5.0 | (10.7 − 6.9)/6.5 = 0.58; (9.8 − 5.0)/4.29 = 1.12 | yes |
| I-1 / G-01 / F-05: MEA, Fig. 6a | data ≈ 4.5 below the fit (text of I-1); data step ≈ 0.6 γnTc; fit step ≈ 1.0 | data peak 6.6 vs fit peak 8.0 (≈ 1.4–1.5 below); data step (6.6 − 4.25)/4.25 = 0.55; fit step (8.0 − 3.9)/4.25 = 0.97 | read at 600 dpi, scale 46.7 px per unit (0 at the left data point) | step values yes; the "≈ 4.5" applies to the Nb alloy only (Fig. 3e: 15.2 vs 10.7 = 4.5). I-1 corrected |
| I-1 / G-01: κ from the thermodynamic Hc, all four samples | κ ≈ 60–75 | V 66, Nb 61, Ta 63, MEA 77 | κ = Hc2/(√2 Hc), Hc from the next row | yes |
| E-04, E-06: thermodynamic Hc (independent) | 70 and 29 mT (V, Nb); 22, 21 mT (Ta, MEA) | 70.5, 29.1, 21.5, 20.7 mT | Hc = [2μ0 · 0.2365 γV Tc²]^½ with the BCS condensation energy 0.2365 γV Tc² = (3γ/4π²kB²)(1.764 kBTc)²; γV = γn/Vm, Vm = Vcell NA/30 per mole of atoms = 8.80, 9.75, 9.71, 9.63 cm³ mol⁻¹; γn = 3.70, 2.68, 2.44, 2.59 mJ mol⁻¹K⁻²; Tc = 4.46, 2.28, 1.76, 1.64 K | yes |
| E-06: Table I Hc | 92.6 and 67.9 mT; factors 1.3 and 2.3 | 92.6, 67.9; 92.6/70.5 = 1.31; 67.9/29.1 = 2.33 | Hc = (Hc1 Hc2/ln κ)^½ = (0.0051 × 6.57/ln 50)^½ and (0.0060 × 2.50/ln 26)^½ | yes |
| E-04: Eq. 7 and the κ = 61 statement | λ = 3555, 2990 Å; "κ = 61 gives λ ≈ 7000 Å, i.e. Hc1 ≈ 14 Oe" | Hc1 = Φ0 ln κ/(4πλ²) = 5.11 mT for λ = 3550 Å, κ = 50; for κ = 61, ξ = 114 Å: λ = 6950 Å and Hc1 = 1.4 mT = 14 Oe | direct evaluation | yes |
| G-03 / G-04: VEC | 6.52, 6.12, 6.20, 6.12 | 6.52, 6.12, 6.20, 6.12 | 7·0.76 + 5·0.24; 7·0.56 + 5·0.44; 7·0.60 + 5·0.40; 7·0.56 + 5·0.38 | yes |
| G-03 / G-04: Re content | 74, 57, 62 at.% | 74.0 (paper), 57.3, 61.8 | EDS Re = 100 − V 26.0; − Nb 42.7; − Ta 38.2 (p. 3). These are EDS values, not nominal (76, 56, 60); the text now says "by EDS" | yes (label added) |
| Other 1 (C-01): ΘD | within 1 % | 397.3, 378.0, 359.0, 364.9 K vs 394, 377, 358, 365 | (12π⁴R/5β3)^⅓ with β3 = 0.031, 0.036, 0.042, 0.040 mJ mol⁻¹K⁻⁴ | yes (the V value needs β3 = 0.0318, inside 0.031(7)) |
| Other 2 (C-03): λe-ph | 0.574, 0.499, 0.480, 0.472; μ* range | 0.575, 0.500, 0.480, 0.472; μ* = 0.10–0.16 gives V 0.52–0.64, Nb 0.44–0.56, Ta 0.43–0.54 | Eq. 2 with ΘD, Tc from the paper | yes |
| Other 3 (E-03): ξGL | 70.8, 114.7, 130.9, 121.2 Å | 70.8, 114.7, 130.9, 121.2 Å | (Φ0/2πHc2)^½ with Hc2 = 6.57, 2.50, 1.92, 2.24 T | yes |
| Other 4 (F-01): mixing entropy | 1.1246R | 1.1246R | −Σ x ln x for (0.56, 0.19, 0.19, 0.06) | yes |
| Other 5 (E-02): Pauli fields | 8.3, 4.2, 3.3, 3.1 T; 8.4 and 4.5 correspond to Tc = 4.52 and 2.42 K | 8.30, 4.24, 3.27, 3.05; 1.86 × 4.52 = 8.41; 1.86 × 2.42 = 4.50 | 1.86 Tc | yes |
| C-02: mean masses and scaling | 153.7, 145.2, 184.1 g/mol; 405 K and 335 K | 153.75, 145.15, 184.1; 394 √(153.7/145.2) = 405.4; 377 √(145.2/184.1) = 334.8 | atomic masses Re 186.207, V 50.942, Nb 92.906, Ta 180.948 | yes |

## 3. Quotations

All 51 claim texts were matched with the paper's text by `build_claims.py`: 49 exact, 1 as words only (C-04: the symbols in "λel−ph" are encoded differently in the text layer; the words were compared by hand with the PDF and agree), 1 not found (G-09: the text layer has "weakcoupling" for the line-broken "weak-coupling" on p. 9; it agrees on the page). The quoted passages of the paper used in section 3 findings and in the new Phase 7 text were also matched mechanically (hyphenation and spacing ignored); the exceptions were three wrong quotations, which were repaired: "possible deviations from conventional single-gap behavior" (the paper has "may suggest deviations from conventional single-gap behavior", p. 8), "complete shielding" (the paper has "complete magnetic shielding", p. 3) and the issue heading that put review wording in quotation marks as if it were the paper's. Quotations from outside sources (C-001 to C-005, C-012) were matched against their texts under `refs/` and found. Locations of the Critical/Major claims were checked by hand: A-02 and G-01 are in Sec. IV p. 9 and the abstract; C-11 in the abstract and p. 5; G-05 in the abstract; all agree with the registry.

## 4. Consistency

After the changes in sections 5 and 6, `claims.json` was rebuilt from the registry and the blocks, and every row of the Appendix A table in `06_synthesis.md` was compared by a script with it (verdict, severity, confidence, tier): 0 differences. The registry headline flags (A-02, C-11, D-04, G-01, G-05) are unchanged. The rule that a headline claim judged Partially Supported is Major was applied by the build script and forced C-11 back to Major (see section 5).

## 5. Defence pass

Each of the seven findings rated Major in the first draft was re-rated on the rubric's tests alone.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | XRD shows only σ-phase reflections and small residuals (Figs. 1, 5a); EDS is within about 2 at.% of nominal; the broad resistive transitions "may reflect intrinsic disorder associated with the σ-phase structure" and the two-step transition suggests "inhomogeneous superconducting regions", not secondary phases (p. 6); for the MEA a uniform EDS map (Fig. 5b) and uniform SEM microstructure (p. 8) | partly: the review had the p. 6 quotations but not the MEA map or SEM statement | answered with evidence: both added to the A-02 block and to I-1 (a surface map does not exclude a few at.% of composition variation, to which Tc is sensitive). Major kept | none lowers it: the abstract and Sec. IV (p. 9) state "single-phase" without the p. 6 caveat, so a headline claim narrows to "no secondary reflections at laboratory-XRD sensitivity" |
| G-01 | Each sample has at least two probes (zero resistance plus a specific-heat anomaly); Hc2(0) = 1.92 and 2.24 T from heat capacity (p. 7, p. 8), far above any thermodynamic Hc, which shows type-II; the missing magnetization is disclosed (pp. 3, 8) | yes, in I-1 (the reviewer's κ ≈ 60–75 from γn, Tc, recomputed above) | none; Major kept | the disclosure of the missing magnetization (p. 3, p. 8) is a stated limitation, but the abstract and Sec. IV ignore it ("in all compounds"), so the rubric's limit for stated limitations does not apply; the Nb and MEA anomalies are reduced and rounded (Figs. 3e, 6a) |
| C-11 | The abstract says "consistent with", not "demonstrates"; the paper says gap symmetry needs µSR (p. 5) and that the MEA "may suggest deviations" (p. 8); the Nb and Ta data reach T/Tc ≈ 0.17 with no visible residual γ | yes, in the block | none; Major kept | p. 5 and p. 8 answer the gap-symmetry and MEA points in the body, but the abstract applies the statement to the whole family, so only the narrowed form is established; a headline claim that survives only narrowed is Major (the rule applied by `build_claims.py`). Briefly set to Minor during this pass and returned to Major when the rule was applied |
| C-08 | The jumps are "estimated" from the data (Tc construction), not taken from the fit; the one-parameter α-model need not reproduce them | partly: the review listed this as an alternative | severity lowered to Minor. Numbers corrected (see section 2): the discrepancy stands (quoted jumps correspond to α ≈ 1.83 vs fitted 1.67; curves step ≈ 1.3–1.4) | p. 5: "slightly larger than the weak-coupling BCS prediction … suggesting weak to moderate coupling" and p. 9: "weakly coupled"; the fitted gap ratios 1.67–1.79 (p. 5) independently support weak coupling, so with jumps of ≈ 1.3–1.4 every conclusion stands; the rounded Nb anomaly is carried by C-06, A-02 and G-01 |
| D-06 | The sentence is hedged ("suggests") and the paper adds that the absence of extra reflections "does not support the presence of secondary phases" and that the origin "cannot be established" | partly | severity lowered to Minor; verdict stays Unsupported (persistence in field does not separate a minority phase from inhomogeneity) | p. 6: "the precise origin cannot be established from the present measurements alone"; no abstract or Sec. IV conclusion is drawn from the sentence. Its consequence for single-phase and bulk status is carried by A-02 and G-01 (I-1 keeps D-06 in its heading) |
| G-04 | The authors do not claim that SOC is the only cause: the conclusion lists SOC, VEC and disorder together | yes, the review quotes the confound but rated it Major | severity lowered to Minor; verdict stays Partially Supported | p. 9, Conclusion: the Tc suppression "may be associated with change of the spin–orbit coupling strength, variations in valence electron concentration, and chemical disorder". The consequence for "model systems" stays in G-05 |
| G-05 | "Attractive family … for investigating" is a statement of potential; the authors state that µSR is needed (p. 9); the compounds exist as a tunable σ-phase family | yes | none; Major kept | the potential claim needs a controlled variation of one parameter and homogeneous samples (I-1, I-3); nothing on pp. 8–9 supplies them |

No Critical findings exist. Four claims remain Major, all headline claims: A-02 and G-01 (issue I-1), C-11 (I-2) and G-05 (I-3).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-001 misdescribed: "earlier samples" were said to be σ-type and "phase-pure only after controlling solidification" | Reworded to what the source says (σ sample obtained as-cast by interrupting the heating; the earlier two-phase samples were of the whole Re–Mo diagram) | 03_scrutiny/group_A.md, 06_synthesis.md (I-1), 04_references/ref_12.md, citations.json (C-001 corrected, error unsupported) | A-02, G-06 (context only) | no |
| 2 | Ref. [52] recorded as not opened although its text was available | Read; added as C-012 (confirmed), ref_52.md; G-07 rewritten on [52] and [53] | citations.json, 04_references/ref_52.md, 03_scrutiny/group_G.md, 01_checklist_and_references.md, 06_synthesis.md (Appendix A, B, references) | G-07 | yes: Partially Supported / Minor → Supported / none, Medium |
| 3 | α-model jumps stated as 1.44, 1.25, 0.94; MEA quoted jump said to be 12 % above the model | Exact scaling gives 1.47, 1.28, 0.96; MEA agrees within 1.6 standard errors; "uncertainty smaller than the differences" restated by implied α (Nb 7.9σ, Ta 3.3σ; V and MEA 1.6σ) | group_C.md (C-08), group_F.md (F-06), 05_methods.md, 06_synthesis.md (I-2, Appendix C) | C-08, F-06, C-11 | no |
| 4 | I-1 said the MEA data lie up to 4.5 mJ mol⁻¹K⁻¹ below the fit | 4.5 is the Nb alloy (Fig. 3e); the MEA is ≈ 1.5 (Fig. 6a) | 06_synthesis.md | A-02, G-01 | no |
| 5 | Severities lowered after the defence pass | C-08, D-06, G-04: Major → Minor; passages and reasons in section 5 | group_C.md, group_D.md, group_G.md, 06_synthesis.md (I-1, I-2, I-3 text; Appendix A) | C-08, D-06, G-04 | severity only |
| 6 | Four outside sources named in the review had no entry in the citations table | Added C-013 ([47]), C-014 ([48]), C-015 ([28]), all unverified; C-012 as in 2 | citations.json, 06_synthesis.md (header paragraph, Appendix B, references) | D-05, A-04 | no |
| 7 | Missing acknowledgement of the paper's own replies | MEA uniform EDS map and SEM statement (p. 8), "intrinsic disorder" (p. 6) added | group_A.md, 06_synthesis.md (I-1) | A-02 | no |
| 8 | Three quotations were not the paper's wording | "may suggest deviations from conventional single-gap behavior", "complete magnetic shielding"; heading reworded | 06_synthesis.md | C-11, B-02, G-05 | no |
| 9 | "Re content (74, 57, 62 at.%)" read as nominal | labelled "by EDS" | group_G.md, 06_synthesis.md | G-03, G-04, G-05 | no |
| 10 | Group G verdict count; counts in the synthesis header | updated (1 Supported); six sources opened, nine unverified | group_G.md, 06_synthesis.md | n/a | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error: the C-001 wording about earlier σ-type samples no longer appears in any file, and C-001 is used only for what it reports (σ-type Re–Mo alloy, Tc 6.07 K, specific heat, synthesis route).

Points noticed but not changed: (a) in `prompt.md` the "Request" section is a one-line summary, not the whole request message verbatim as the request itself asks; (b) `run.json` has no model entry for phase 7 (to be added by the parent); (c) the Nb alloy's Tc appears as 2.28, 2.42 and 4.44 K in different places of the paper (already in section 4 of the synthesis); (d) values read from plots have a reading uncertainty of ≈ 0.3 mJ mol⁻¹K⁻¹, so the figure-based numbers in I-1 and I-2 are indicative.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-006 (McMillan: the form of Eq. 2, recomputed from the paper's inputs); C-007, C-013, C-014 (surface superconductivity as the origin of the resistive Tc excess, D-05, Minor); C-008, C-009, C-010, C-011, C-015 (narrow σ-phase window, A-04 and F-02 context; "in good agreement with … literature [30]", C-07). None of these supports a Critical severity or a Contradicted verdict; the Major findings rest on the paper's own data and on C-001 to C-005 and C-012, which were opened.
