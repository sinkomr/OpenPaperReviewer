# Verification log

Done in a fresh context: yes
Web access: yes

Mechanical checks run first: `verify_citations.py` (10 of 10 records match; for C-001 the title is not found in the reference text because the Crossref title carries HTML tags, compared by hand: it is the same title) and `build_claims.py` (46 of 46 claim texts found exactly in the paper text; run again after the corrections below: 0 problems, 0 warnings).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | He et al., Science 365, 1418 (2019) | abstract (Semantic Scholar and OpenAlex records, both read in this run; Crossref gives only the editor's summary) | error | unsupported | The review used the abstract's "hole-doped tin sulfide (SnS) crystals" as showing that the plotted "bulk" curves are a doped crystal and not the paper's "undoped bulk SnS". The abstract says Se alloying "enhanced the power factor from ~30 to ~53 μW cm⁻¹ K⁻² at 300 K", so ~30 is the SnS crystal before alloying, which matches the plotted comparator (≈31, Fig. 5). "Hole-doped" does not say the pristine crystals carry an extrinsic dopant. Status set to corrected; D-01 re-judged (section 6). |
| C-008 | Mohan et al., Nat. Rev. Methods Primers 5, 55 (2025) | metadata | could not open | n/a | status unverified; Crossref and Semantic Scholar hold no abstract; the review uses it only for "TDTR as a method" (A-05, checklist) |
| C-009 | Li and Yang, Physica E 145, 115521 (2023) | metadata | could not open | n/a | status unverified; no abstract in Crossref, Semantic Scholar or OpenAlex; C-05 stays Cannot Evaluate |
| C-010 | Yuan et al., J. Math. Chem. 62, 1209 (2024) | metadata | could not open | n/a | status unverified; Crossref and Semantic Scholar hold no abstract; used only in the reference list check |

Valid: C-002, C-003, C-004, C-005, C-006, C-007 (6 sources; abstract level, each quotation re-read in this run against the OpenAlex or Crossref abstract; the statements the review attaches to them are within what the abstracts say: C-004 "relatively wide band gap of 1.2 eV" and "κ below 0.45 W m⁻¹ K⁻¹ at 873 K" for Ag-doped SnS; C-005 quantum-well superlattice proposal for Bi₂Te₃-type materials; C-002 SnTe films, no mention of energy filtering; C-003 columnar-grained films, in-plane κ).

No Critical finding and no Contradicted verdict rests on an unverified source. The one Contradicted verdict (B-07) rests on Fig. 3 alone. Both Critical findings (D-05, E-01) rest on locations in the paper (Figs. 3, 5, 8, p. 8, p. 13, Eq. (4)) and on C-005, which is valid.

## 2. Numbers

Values were recomputed with a script (inputs: values read off Figs. 3 to 8 at 200 ppi, which I viewed again). Readings re-checked against the enlarged figures: S (Fig. 3) 82 nm 266 to 303, 199 nm 309, 361, 355, 373, 616 nm 318 and 406, comparator 211 and 320; σ (Fig. 4) comparator 69 and 17 (×10³ S/m); κ (Fig. 7) 82 nm 2.1 to 1.0, comparator 3.3, 2.3, 1.7, 1.3, error bars 6 to 11%; ZT (Fig. 8) 616 nm 1.015 at 550 K, comparator ≈0.665 at 550 K. All agree with the review within its stated reading uncertainty.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05 / B-11 (Critical), thick film n ratio at 300 K | 0.54 | 0.54 | Eq. (4), n ∝ S^−3/2: (318/211)^−1.5 | yes |
| B-11, mobility ratio 616 nm at 300 K | 0.90 | 0.90 | (33.5/69)/0.54 = 0.49/0.54 | yes |
| B-11, 616 nm at 600 K: n ratio, μ ratio | 0.70, 1.01 | 0.70, 1.01 | (406/320)^−1.5 = 0.70; σ ratio 12/17 = 0.71 | yes |
| B-11, 82 nm μ ratio 300 and 600 K | 0.68, 0.81 | 0.68, 0.81 | (266/211)^−1.5 = 0.71, σ ratio 0.48; (303/320)^−1.5 = 1.09, σ ratio 0.88 | yes |
| B-11, m* 30% larger: μ ratios "0.6–0.7" | 0.6–0.7 | 0.61 (300 K), 0.68 (600 K) | n = (S/(1.3 S_c))^−1.5, μ = σ ratio / n | yes |
| E-01 (Critical), Bohr radius range | 1.3–26 nm | 1.3 to 26.4 nm | 0.0529 × ε_r/(μ/m₀) for ε_r 10 to 50, μ 0.4 to 0.1 (assumed values, as the review says) | yes |
| E-01, thermal de Broglie wavelength | 3–10 nm | 3.0 to 9.6 nm | h/√(2π m* k_B T), m* 0.2 to 1.0 m₀, 300 to 600 K | yes |
| E-01, ratio of 82 nm to those lengths | 3 to 60 times | 3.1 to 63 | 82/26.4 and 82/1.3 | yes |
| D-03 (Major), ZT ratio to curve, 616 nm at 500, 550 K | 1.52, 1.53 | 1.52, 1.53 | 0.92/0.605, 1.015/0.665 (curve interpolated between its plotted points) | yes |
| D-03, 82 nm ratios 1.02–1.16; 199 nm 1.05–1.33; 813 nm 1.15–1.54 | as stated | 1.02–1.16; 1.05–1.34; 1.15–1.54 | film ZT read from Fig. 8 over interpolated comparator | yes (199 nm maximum 1.34 against 1.33) |
| D-04 (Major), ZT 616 nm at 550 K from Figs. 3, 4, 7 | 1.02 ± 0.04 | 1.014 | S = 392, σ = 18×10³, κ = 1.5: PF 27.7 μW cm⁻¹ K⁻², ZT = 2.77×10⁻³ × 550/1.5; with PF 27.8 from Fig. 5: 1.019 | yes |
| D-04, 11% above neighbours | ≈11% | 10% to 11% | 1.015/0.92 = 1.10; 1.015/0.915 = 1.11 | yes |
| D-02 (Major), ZT uncertainty | 10–20% | 9.8% to 20.4% | √[(2δS/S)² + (δσ/σ)² + (δκ/κ)²] for (3%, 5%, 6%) and (7%, 10%, 11%); the S, σ values are assumptions, flagged as such | yes |
| C-04 (Major), interface model at 300 K | 2.06, 2.64, 3.05, 3.11 | 2.06, 2.64, 3.05, 3.11 | κ = t/(t/3.3 + 1.5×10⁻⁸), conductance 67 MW m⁻² K⁻¹ | yes |
| C-04, second pair and failing pair | 2.9 with 1.0×10⁻⁸ fits; 3.3 with 1.0×10⁻⁸ gives 2.35, 2.83 | 2.14, 2.53, 2.77, 2.80; 2.35, 2.83 | same formula | yes |
| C-03 (Major), κ below curve at 300 K, 82 and 199 nm | 36%, 24% | 36%, 24% | 2.1/3.3, 2.5/3.3 | yes |
| C-03, 82 against 813 nm at 300 K | 2.2 combined error bars | 2.2 | 0.8/√(0.2² + 0.3²) | yes |
| B-04 / D-05, ZT at 500 K by thickness | 0.62, 0.78, 0.92, 0.93 | 0.62, 0.78, 0.92, 0.93 | read from Fig. 8 | yes |
| B-12 (extra), PF 616 nm at 300 K | 34.6 | 34.6 | (318×10⁻⁶)² × 34.2×10³ = 3.46×10⁻³ W m⁻¹ K⁻² | yes |
| D-06 (extra), 616 nm 300 to 600 K | PF ×0.57, κ ×0.46, ZT ×2.47, T share ~75% | same | 19.8/34.5; 1.3/2.8; (19.8×600/1.3)/(34.5×300/2.8); ln 2/ln 2.47 = 0.77 | yes |
| C-02 (extra), κ_e 82 nm at 300 K and 600 K | 0.24 (12%), 0.22 (22%) | 0.24 (12%), 0.22 (22%) | 2.44×10⁻⁸ × σ × T over κ | yes |
| C-07 (extra), PF and κ change 82 against 813 nm | −32% against −28% (300 K); −34% against −29% (600 K) | same | 23.3/34.5 − 1; 2.1/2.9 − 1; 13.8/21.0 − 1; 1.0/1.4 − 1 | yes |
| E-04 (extra), gap over k_B T at 600 K | about 23 | 23.2 | 1.2 eV/(8.617×10⁻⁵ × 600) | yes |

## 3. Quotations

All 46 claim texts match the paper text exactly (`build_claims.py`). Quotations from the paper in the synthesis, scrutiny blocks and methods file were matched mechanically after normalising whitespace, quotation marks and reference numbers; the matches that failed were examined by hand. All quotations used by Critical or Major findings are verbatim and correctly located: "Their carrier transport mechanisms more closely resemble those of bulk materials" (p. 8), "approaches the limit of bulk materials" and "close to those of bulk materials" (p. 13), "inherently constrained" (Abstract), "foundational framework" (Abstract), "significantly lower than the bulk value" (p. 11). Not matched and not verbatim: the short form "all four films … markedly superior" in the synthesis (I-4; the paper has "All four SnS thin films exhibit … markedly superior"), which I corrected; and block headings or summaries that use short forms in quotation marks ("confirm the reliability" for "confirming the reliability", "resemble bulk", "markedly superior, all four"), which are labels, not quotations, and carry no finding. Superscripts and symbols in values from the paper (34.2×10³ S/m, μW·cm⁻¹·K⁻²) differ from the text extraction only in layout. The quotation from [8] ("relatively wide band gap of 1.2 eV") was matched against its abstract and is verbatim. The quotation from [32] now in D-01 and in C-001 is verbatim from its abstract.

## 4. Consistency

Appendix A of the synthesis was compared by script with `claims.json` (built from the scrutiny blocks) for all 46 claims, on tier, verdict, severity and confidence: no difference after the corrections. Before them, none either, apart from the changes of section 6, which were made in the block, Appendix A and `claims.json` together. Group summaries of group D were updated (verdict counts). The headline table in section 9 of the synthesis agrees with the blocks of the six headline claims. `build_claims.py` enforces the rule that a headline claim judged Partially Supported is Major and one judged Unsupported is Critical; it passed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 (Critical) | The films exceed the published SnS crystal by up to 54% in ZT, the comparison is with the same material, and "low-dimensional" means a film; the thickness series is secondary. | partly (internal series, no control); the reply is now written into the block | none (Critical kept) | Nothing in the paper answers it: it calls the best films bulk-like (p. 8, p. 13), the 82 nm film is not distinguishable from the curve in ZT (Fig. 8), no Hall or structure data. No narrower causal form is supported (the observation is D-03). |
| E-01 (Critical) | Each mechanism is a recognised explanation backed by the cited literature, and the Introduction says the aim is "potential mechanisms". | yes (Topic 5, E-01 block) | none | The Introduction wording is hedged, but the Abstract and Conclusion state it as the cause ("This enhancement primarily stems from…", p. 14); nothing measured bears on any mechanism, and S, PF and ZT fall with thinning. |
| D-01 (was Major) | [32] reports the SnS crystal that is the comparator; its pristine PF (~30) is the plotted value, and "hole-doped" only names the p-type. | no (the review read "hole-doped" as the opposite) | verdict lowered (Unsupported to Partially Supported) and severity lowered (Major to Minor) | p. 6 and Fig. 5 of the paper (comparator PF ≈ 31 at 300 K) with the abstract of [32] (PF "~30" before Se alloying). What stands is a caveat: carrier concentration, form and direction of the sample are not stated; the like-for-like gap is carried by D-05. |
| B-05 (was Major) | The paper offers the carrier concentration as what "can be explained", with [41] and Eq. (4); the thickness trend itself is plotted. | partly | severity lowered (Major to Minor) | p. 8: "This phenomenon can be explained by changes in carrier concentration"; the trend is B-04 (Supported); no conclusion listed in Sec. 4 rests on the explanation, so every conclusion stands as written if it is wrong. |
| B-11 | Fine grains (Fig. 1) and defects lower mobility; polycrystalline films commonly have lower mobility than crystals. | yes (the calculation with Eq. (4)) | none | None needed: mobility is not measured, and the paper's own Eq. (4) lets a concentration difference account for S and σ (sensitivity to m* stated). The paper's account of σ (and B-16, E-03) rests on it: Major. |
| B-16 | Fig. 5 shows higher PF than the curve for the thick films; low-dimensionalization is the stated cause. | yes | none | None; the PF comparison is kept as established, the attribution is D-05. |
| C-03 | The paper itself says the thick films approach bulk (p. 13), so the sentence concerns the thin films. | yes (Strongest reading) | none: lowering to Minor was tried and is not allowed, since `build_claims.py` and the rubric rule require Major for a headline claim with a narrower form that stands | The p. 13 passage supplies the narrower form; it does not make the headline sentence stand as written. |
| C-04 | p. 12: most heat is carried by phonons of 10–300 nm mean free path [56]; 82 nm is below it, 616 and 813 nm above; this predicts the trend. | not before; now written into the block | answered with evidence | The p. 12 argument makes boundary scattering plausible but does not separate it from the interface resistance that gives the same trend (calculation recomputed above), and its numbers rest on [56], which could not be read (C-05). |
| D-02 | Temperature dependence is clear; ZT differs by thickness from 500 K up. | yes | none | The review already narrows to ≥500 K; no uncertainty is shown. |
| D-03 | The 616 and 813 nm films are 12–54% above the curve; "all four" is a summary of the sign. | yes | none | The 82 nm film is within 2–16% of the curve (Fig. 8, recomputed above), inside a 10–20% uncertainty: "markedly superior" does not hold for all four. |
| D-04 | The value recomputes and the ratio is 1.53; the paper itself gives "approximately 0.9" for high temperature (p. 13). | yes | none: lowering to Minor was tried and is not allowed (headline claim, narrower form stands: Major) | The p. 13 sentence supports the plateau reading, which is the narrower form. |
| E-02 | The paper ties confinement to localized states at grain boundaries as well, "similar to those in quantum dots" (p. 6), not only to film thickness. | not before; now written into the block | answered with evidence | Fig. 1 shows grains of tens of nanometres and more (scale bar 100 nm), above the 1–26 nm estimate; no density of states is measured. |
| E-03 | Energy filtering at grain boundaries is a known mechanism [33], [36]; S is higher and σ lower, as it predicts. | yes | none | The data are matched by a lower carrier concentration alone (recomputed above); the paper's own [9] (abstract) does not mention filtering. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review read "hole-doped" in the abstract of [32] as contradicting "undoped bulk SnS"; the abstract gives ~30 μW cm⁻¹ K⁻² for the unalloyed crystals, matching the comparator. | C-001 status confirmed to corrected (error: unsupported); D-01 rewritten; wording changed where the review said the comparator "describes hole-doped crystals, not undoped bulk" or "a doped crystal"; "Blocked by: D-01" removed from the eight claims whose verdict does not rest on D-01 failing | citations.json, 03_scrutiny/group_B.md, group_C.md, group_D.md, 04_references/ref_32.md, 05_methods.md, 00_extraction.md, 06_synthesis.md, claims.json | D-01 (also B-03, B-11, B-14, B-16, C-03, D-03, D-04, D-05, wording or blocked-by only) | D-01: Unsupported/Major to Partially Supported/Minor, confidence Medium kept. No other verdict changed. |
| 2 | B-05 rated Major although the explanation is hedged by the paper and no conclusion rests on it. | severity lowered to Minor (section 5) | group_B.md, 06_synthesis.md (Appendix A, section 4), claims.json | B-05 | severity only: Major to Minor |
| 3 | A quotation in the synthesis was not verbatim. | "all four films … markedly superior" corrected to "All four SnS thin films … markedly superior" | 06_synthesis.md | I-4 (D-03) | no |
| 4 | Replies the authors could make were not in the blocks. | Reply paragraphs added to D-05, C-04, E-02; defence notes added to C-03, D-04 | group_C.md, group_D.md, group_E.md | D-05, C-03, C-04, D-04, E-02 | no |
| 5 | The synthesis summary and plain-language text described the comparator as a differently doped material. | Rewritten: the comparator is a literature crystal of unstated carrier concentration, not a control made the same way, and its PF matches the unalloyed crystal of [32]; D-01 and B-05 added to the Minor points in section 4; section 6, Appendix B and Appendix C updated | 06_synthesis.md | none beyond 1 and 2 | no |

Counts after the changes (from `claims.json`): 17 Supported, 14 Partially Supported, 13 Unsupported, 1 Contradicted, 1 Cannot Evaluate; severities 2 Critical, 9 Major, 18 Minor, 17 none.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (the phrases "hole-doped crystal", "doped crystal" and "not undoped bulk" no longer occur as findings; "hole-doped" remains only where it quotes or describes what the abstract says and why the earlier reading was dropped).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (TDTR as a method: A-05, checklist), C-009 (the mean-free-path figures of [56]: C-05, Cannot Evaluate), C-010 (the reference list check only). C-001 to C-007 were read at abstract level only; no outside full text was opened, which is why D-01 keeps Medium confidence.
