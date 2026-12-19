# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 was done by an agent that had the phase files but not the reasoning behind the review. Mechanical checks first (`verify_citations.py`, then `build_claims.py --paper paper_raw.txt --write`), then the judgement steps.

## 1. Sources

No source was found in error. Two points were recorded and one entry added.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Lin et al., Nano Lett. 20, 7572 (2020), arXiv:2205.10988 | full_text | valid; `verify_citations.py` reports "year" because the arXiv record is dated 2022 | none: the arXiv page gives the journal reference Nano Lett. 2020, 20, 7572-7579 | kept as confirmed; note added to the entry |
| C-010 to C-021 | paper refs [25], [32]-[35], [38], [40], [41], [44], [46]-[48] | metadata | could not open (not opened beyond the record) | none | stay unverified; records match; no Contradicted or Critical rests on them |
| C-022 | correction notice on paper ref [1] (doi:10.1038/s41563-020-00917-w), named in Phase 1 but missing from the table | metadata | Crossref record confirmed ("Author Correction: Graphene bilayers with a twist", 2021) | none | entry added, unverified; no verdict rests on it |

Valid, opened and quotation checked: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources). C-002, C-003, C-005, C-007 and C-008 were re-opened on their arXiv abstract pages and as the versioned PDFs (v1, v2, v3, v2, v2); a byte comparison showed them identical to those the reviewer had saved. C-001, C-004, C-006 and C-009 were re-fetched as versioned PDFs (v1) and compared byte for byte with the saved copies (identical). Every recorded quotation is verbatim in its source and supports the statement it is attached to:

- C-002 (Uri et al., v1 PDF; title in v1 is "Mapping the twist angle and unconventional Landau levels in magic angle graphene", differing from the published one, as the entry says): "spans a range of 0.13° (1.05° to 1.18° with standard deviation 0.025°) in device A". The same text also gives "typical gradients of ~0.05°/µm" and a change from 1.124° to 1.169° over a 2.7 µm path. The review's E-06 had called the span "not a variation over comparable distances"; that was too strong (see 6, item 2).
- C-003 (Kazmierczak et al., v2): "standard deviations in θm to be approximately constant around 0.03º", for 100 nm × 100 nm regions, which the source calls short-range disorder; "For θm < 0.5°, AB reconstruction dominates" and "AB domains exhibit no intralayer strain" (0.26°) also verbatim. The source reports no 0.1° variation.
- C-005 (Al Ezzi et al., v3): "lattice relaxation effects are expected to be important for θ ≲ 1◦ in tBG" (the words are split across two columns in the text extraction). The abstract states the single-parameter theory holds for graphene bilayers at about 0.7° and above, as Phase 4 recorded.
- C-007 (Wang et al., v1 29 Sep 2026, v2 13 Oct 2026) and C-008 (Fuller et al., v1 6 Oct 2026, v2 16 Nov 2026): quotations verbatim; the dates agree with "5 and 4 weeks before" the paper (2 Nov 2026). Author overlap with the paper's author list was stated wrongly in G-06 and the synthesis ("two authors in common" with C-008); the paper's list shares three names with C-008 (Fuller, Berdyugin, Fal'ko) and two with C-007 (Fuller, Fal'ko). Corrected.

## 2. Numbers

All calculations use h/e = 4.1357×10^-15 Wb, a = 0.246 nm, hexagonal cell area A = (√3/2)λ², θ = a/λ.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 (Fig. 1c flux 1) | θ = 0.182° (0.177°-0.188°) from B = 0.80 ± 0.05 T | 0.1824° (0.1766°-0.1880°) | A = Φ0/B = 5.17×10^-15 m²; λ = √(2A/√3) = 77.3 nm; θ = 0.246/77.3 rad = 3.18×10^-3 rad | yes |
| A-03 (ED2b) | 4.3 T gives 0.42° | 0.423° | A = 9.62×10^-16 m²; λ = 33.3 nm | yes |
| A-03 | n0 = 4/S ≈ 7.5×10^10 cm^-2 | 7.7×10^10 cm^-2 | 4/(5.17×10^-11 cm²) = 7.7×10^10 | yes (7.5 is rounded from 77 nm) |
| A-03 | heterostrain 2×10^-3 against θ = 3.1×10^-3 rad | 3.14×10^-3 rad against 2×10^-3 (0.2 %) | 0.18° × π/180 = 3.14×10^-3 | yes |
| C-01 | 110/5 = 22; 18-34 for 3.2-6.0 meV | 22.0; 18.3-34.4 | 110/6.0 = 18.3; 110/3.2 = 34.4 | yes |
| C-02 (Eq. 1, Dresselhaus set: v = 1.02×10^6, γ1 = 0.39 eV, v3 = 1.02×10^5, v4 = 1.43×10^4 m/s, γ2 = −0.020, γ5 = 0.038 eV) | virtual −22.4, direct +4.5, γ̃ = −5.9 meV, ratio 5.0 | −22.35, +4.50, γ̃ = −5.95, ratio 4.97 | virtual = −2γ1(v3−v4)/(3v) = −2(390 meV)(0.877×10^5)/(3 × 10.2×10^5) = −22.35 meV; direct = ¼(γ2+γ5) = +4.50 meV; γ̃ = (−22.35+4.50)/3 | yes |
| C-02 (Yin set: v4 = 2.27×10^4, γ2 = −0.017 eV; Table I of [42]) | virtual −20.2, direct +5.3, γ̃ = −5.0, ratio 3.9 | −20.21, +5.25, −4.99, 3.85 | same formula | yes; the block named γ2 = −0.020 for both sets, but the Yin row of Table I has −0.017 and the printed numbers already used it. Wording fixed |
| C-02 (direct term ½(γ2+γ5), as in the text) | −4.4 and −3.2 meV | −4.45 and −3.24 | direct = ½(γ2+γ5) = +9.0 and +10.5 meV; γ̃ = (−22.35+9.0)/3, (−20.21+10.5)/3 | yes |
| C-03 | ħvδK = 35 meV at 0.18°, 196 meV/°; θ_magic = 0.044° (0.028°-0.052°) | 35.2 meV; 195.6 meV/°; 0.0433° (0.0277°-0.0520°) | ħv = 0.6582 eV nm; 4π/(3a) = 17.03 nm^-1; 0.6582 × 17.03 × π/180 = 0.1956 eV/°; θ = 5/(0.59 × 195.6) | no for the third figure: 0.043°, not 0.044°; corrected in group C and 05_methods |
| C-03 / G-07 | paper's own "≈ 350 nm" at 0.04° | 352 nm | 0.246/(0.04 × π/180) | yes |
| E-01 | (1.1/0.18)² ≈ 37 | 37.3 | (sin 0.55°/sin 0.09°)² = 37.34 | yes |
| E-01 | exp(−g × 0.335) ≈ 5×10^-5, g = 29.5 nm^-1 | 5.1×10^-5; g = 29.49 | g = 4π/(√3 × 0.246) | yes |
| E-02 | 141 nm at 0.1°, 88 nm at 0.16°, area ratio 2.6 | 140.9 nm, 88.1 nm, 2.56 | 0.246/(0.1° in rad); 0.246/(0.16° in rad); (0.16/0.1)² | yes |
| ΔK in C-02 (25° spacer) | ħvΔK ≈ 4.9 eV | 4.85 eV | 0.6582 × 2 × 17.03 × sin 12.5° | yes |
| E-04 (Fig. 4b peaks 0.94, 1.06, 1.13 T) | 0.198°, 0.210°, 0.217° | 0.1977°, 0.2100°, 0.2168° | θ ∝ √B with θ(0.80 T) = 0.1824° via the A-03 formula; ratio check √(1.13/0.94) = 1.096 = 0.217/0.198 | yes |
| E-05 | HWHM 0.11 T (B) and 0.14 T (C) give 0.012° and 0.013° | 0.0115° and 0.0134° (0.0105° and 0.0144° with the HWHM re-read on a 400-dpi crop) | δθ = ½ θ δB/B = 0.5 × 0.197 × 0.11/0.94; 0.5 × 0.217 × 0.14/1.13 | yes within reading uncertainty (±0.003°); bound below 0.02° stands |
| D-02 / D-03 (Fig. 3b inset, D = 0 → 0.65 V/nm) | 0.225 → 0.168, a fall of 25 ± 2 % | 0.225 → 0.165, a fall of 26.7 % | pixel calibration on the tick marks (0.23 at y = 140.5, 0.17 at y = 388.5, 4133 px per unit): curve start y = 161 gives 0.2250; end y = 408.5-410 gives 0.1652-0.1648; (0.225−0.165)/0.225 | no: end value 0.165, fall 27 %; corrected in group D, registry, extraction, synthesis. The finding is unchanged |
| E-06 (as first written) | relative: σ/θ 2-3 % for [10], [45]; paper 10 % (range), ≤ 6 % (bound) | σ/θ 2.2 % and 2.1 % for [10]; spans 0.13/1.115 = 11.7 % and 0.10/1.03 = 9.7 %; paper's range 0.02/0.2 = 10 %, bound 0.013/0.21 = 6.2 % | direct division | numbers agree, but the first version put a σ against a range; like for like, spans are equal (10 % against 10-12 %). Block rewritten; see 5 and 6 |
| E-06 | 5-6 times smaller in degrees (added in Phase 7) | 0.10/0.02 = 5, 0.13/0.02 = 6.5 | | added |
| G-07 | 0.02/0.04 = 50 %, 0.013/0.04 = 33 % | 50 %, 32.5 % | | yes |
| D-04 / Fig. 2a vs 2c ridge at D = 0 (C-04, C-06) | ridge n ≈ −0.3 (2a) and −0.57 (2c) ×10^11, offset 0.3 | −0.26 and −0.55 ×10^11 (58.3 and 58.5 px per 10^11 cm^-2, ridge at x = 395 and 1745, zero at 410 and 1777); offset 0.29 ×10^11 | pixel positions on the 2a and 2c axes | yes |

Values read off plots that a Major finding rests on were checked again on the page crops: Fig. 4b peak positions (solid 0.94 T, dotted 1.13 T; the dashed peak, hidden under the dotted flank, at about 1.07 T), the two half-widths, the Fig. 3b inset end points and the Fig. 2a/2c ridge. Fig. 4b: the legend labels A and C are swapped relative to the peak order (dashed, labelled A 0.217°, peaks at 1.07 T = 0.21°; dotted, labelled C 0.21°, peaks at 1.13 T = 0.217°), which agrees with the review's note that Fig. 4a is right.

## 3. Quotations

All 40 claim texts were compared with `paper_raw.txt` by `build_claims.py` (31 exact, 5 words only, 4 not found) and again by a stricter match that ignores hyphenation at line breaks, accents, symbols and spacing: all 40 are found, and the 4 not-found cases (A-03, B-02, C-04, D-02) were line-break hyphenations ("densityindependent"). Locations: the page numbers given for the passages of the Major findings (p. 5, 7, 8) were checked against the page markers of the text and agree. The 5 "words only" cases (B-01, C-01, C-05, E-03, E-06) differ in superscript reference numbers and the degree sign only.

Quotations inside the blocks (scrutiny, synthesis) were swept by script against the paper and the nine sources. Not verbatim, and corrected: F-03 ("moiré hybridization tuned with a modest displacement field" for "moiré hybridization can be tuned with a modest displacement field"); in the synthesis the heading "Grown directly by scalable CVD" (now the paper's words, "grown directly by scalable chemical vapour deposition") and the quoted "Dirac cones essentially unchanged" and "comparable electronic quality" (paraphrases inside quotation marks); the Minor bullets now quote the paper's words ("remain essentially unchanged", "electronic quality comparable to"). The remaining hits of the sweep were artefacts of quotation marks pairing across sentences. Not matched by hand: none that belong to a Major finding.

## 4. Consistency

`build_claims.py` reported 0 problems; the 40 blocks, the registry and `claims.json` agree. Appendix A of the synthesis was compared row by row with `claims.json` (tier, verdict, severity, confidence): 0 differences after the corrections below. Headline rule: D-03, E-01, F-03 and F-04 are Partially Supported and Major; B-04, E-04 and G-04 are Supported; no headline claim is Unsupported or Contradicted. Counts after correction: 14 Supported, 22 Partially Supported, 3 Unsupported, 1 Cannot Evaluate; severities 5 Major, 21 Minor, 14 none, 0 Critical.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 (Major) | "Nearly ideal" describes a model with θ and a few electrostatic inputs that reproduces the rhombus, the Hall-sign reversals and the stripes ("reproduce the main experimentally observed features well", p. 5; "many of these reproduce the details of the experimentally observed maps", p. 6), and the paper itself says the suppression of reconstruction is "inferred indirectly" (p. 8). | partly: the review rated the wording Major because it carries E-01, but the relaxation consequence is already rated in E-01 | severity lowered to Minor | p. 5 and p. 6 (the model reproduces main features and many details, the same evidence as C-04, Minor) and p. 8 ("both the twist-angle disorder and the suppression of atomic reconstruction in our devices are inferred indirectly from electronic-transport measurements"). The conclusions of Figs. 2-3 stand once "nearly ideal" is read as qualitative; the offsets (0.29×10^11 cm^-2, re-read) and the unexplained ED1 peak remain as the caveat. |
| D-03 (Major, headline) | The abstract's "tuned ... without changing moiré periodicity" is shown in Fig. 3, where the BZ lines stay at fixed B while D changes the transport; "disentangle" is the calculation of ED4d-f, and the Conclusions say it is done "by combining transport measurements with theoretical calculations" (p. 8). | yes, in I-2 and D-03 (the calculation is named as the place where the disentangling happens); the p. 8 wording was added in Phase 7 | none (headline rule: Partially Supported means Major) | — |
| E-01 (Major, headline) | The mechanism is stated on p. 7 (20°-30° interfaces, no appreciable reconstruction transmitted through the spacer), the rigid-lattice model agrees with the data, and p. 8 states the inference is indirect and that imaging would be valuable. | yes, in I-1 and E-01; the abstract and the Conclusions carry no qualification, which is why it stays Major | none | — |
| E-06 (Major) | The sentence is an absolute comparison over comparable distances: [10] reports 0.10-0.13° spans and gradients of ~0.05°/µm at 1.1°, the paper reports ≲ 0.02° over ~10 µm (p. 8; Fig. 4b). | no: the review read [10]'s span as "not a variation over comparable distances" and put a σ against a range | severity lowered to Minor; verdict stays Partially Supported ([45] reports no 0.1° variation and is a 100 nm statistic; in relative terms spans are comparable) | p. 8, "Overall, our measurements indicate that twist-angle disorder in twist-with-a-spacer devices is smaller than the variations of approximately 0.1° or more typically observed over comparable distances in directly contacting TBG devices"; with [10], which reports spans of 0.10-0.13° over micrometre-size regions, the statement holds in degrees. What remains is a caveat (relative terms, a standard deviation, the length scale of [45]); the conclusion "twist-angle spread ≲ 0.02° over ~10 µm" stands as written. |
| F-03 (Major, headline) | Figs. 1e,f, 2d,e and 4 show the same signatures in CVD devices (BZ lines, the rhombus, Hall reversals, uniform angle); the tuning with D needs wide D range, which gate leakage in CVD D1 limited (Fig. 1e caption). | yes, in I-3 and F-03 (tuning shown for the manual device only) | none (headline rule) | — |
| F-04 (Major, headline) | The paper grew CVD trilayers with a 30° middle layer, made three devices that show moiré BZ oscillations, says the scheme is a route to scalable growth and states the open points (p. 8: the origin of 0.17-0.22° "requires further investigation"). | yes, in I-3 and F-04, which quote the p. 8 limitation; the abstract does not carry it | none (headline rule) | — |
| F-05 (Major) | In the devices the outer layers are not Bernal stacked at 0.17-0.22°; small-angle grown bilayers are known to relax to Bernal ([38], [46]-[48]); so the spacer prevents the collapse. | yes, in F-05: no measurement of what happens without the spacer, and p. 8 allows that the angle arises at transfer or assembly, when no collapse at growth temperature was needed | none: the Conclusions' "Moiré coupling through a spacer provides a solution to this problem" and "prevents two outer layers from collapsing into Bernal stacking" (p. 8) are conclusions that must be given evidence they lack or narrowed; the paper's own limitation sentence is followed by the claim, so the conclusions go on to ignore it | — |

Severity re-rated on the rubric's tests alone for the other Major blocks (D-03, E-01, F-03, F-04): each one narrows a headline claim that survives in narrower form (Major) and none removes it (not Critical).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-06 rated Major although its only consequence (relaxation inferred from a qualitative fit) is rated in E-01, and the paper states the limitation on p. 8 | severity Major → Minor, defence note added to the block | group_C.md, 06_synthesis.md (heading I-1, Appendix A, Minor bullets), claims.json | C-06 | no; severity changed |
| 2 | E-06: read [10]'s 0.1° span as "not over comparable distances", compared a σ with a range, and said the paper's variation was "larger in relative terms"; [10] reports spans over micrometre-size regions and gradients of ~0.05°/µm, and the like-for-like relative spans are equal | block rewritten with both absolute and relative numbers, [45] marked a 100 nm statistic, severity Major → Minor, synthesis issue I-3 moved to Minor bullets, remaining issues renumbered, reference notes ref_10 and ref_45, 05_methods | group_E.md, 06_synthesis.md, 04_references/ref_10.md, ref_45.md, 05_methods.md, claims.json | E-06 | no; severity changed |
| 3 | Fig. 3b inset end value 0.168 (25 %) | 0.165 (27 %) after pixel calibration | group_D.md (D-02, D-03, D-05), 02_claims_registry.md, 00_extraction.md, 06_synthesis.md | D-02, D-03, D-05 | no |
| 4 | γ2 = −0.020 eV listed for both parameter sets in C-02 although the Yin row of Table I has −0.017 eV (the numbers already used it) | inputs listed per set | group_C.md | C-02 | no |
| 5 | Magic angle 0.044° | 0.043° | group_C.md (C-03 text and summary), 05_methods.md | C-03 | no |
| 6 | Author overlap stated as "two in common" with C-008 and garbled for C-007 | three names shared with C-008, two with C-007 | group_G.md, 06_synthesis.md | G-06 | no |
| 7 | Quotation marks around paraphrases (F-03; synthesis heading and two Minor bullets) | the paper's words restored or marked as paraphrase | group_F.md, 06_synthesis.md | F-03 | no |
| 8 | Correction notice on ref [1] named in Phase 1 had no entry in the citations table | C-022 added (metadata, unverified) | citations.json, 06_synthesis.md (Appendix B, header paragraph) | none | no |
| 9 | D-03 did not note that the Conclusions already say the roles are disentangled by combining transport and calculation | sentence added to block and to I-2 | group_D.md, 06_synthesis.md | D-03 | no |
| 10 | Notes of C-001 to C-009 | Phase 7 re-opening and quotation checks recorded; C-009 year explained | citations.json | none | no |

`build_claims.py --write` was re-run after the block changes (final: 0 problems).

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked), no remaining "0.168", "0.044", "I-4" or "two authors in common", and no Major rating for C-06 or E-06.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 to C-021 (paper refs [25], [32]-[35], [38], [40], [41], [44], [46]-[48]) and C-022: the records match, the sources were not opened. A-02 (decoupling by a large twist angle, [32]-[35], Supported, Medium) and F-07 (growth restricted to angles above 3-5°, [38], [46]-[48], Supported, Low) take the paper's own use of them; the others (B-01 [35], C-05 [25], D-02 [40], F-01 [41]) mention them as context. Of the Major findings, E-01 ([44], the MATTG contrast) and F-05 ([38], [46]-[48]) name unverified sources as context only; their arguments rest on the paper's own text. No Contradicted verdict and no Critical severity rests on an unverified source.
Not checkable here: the Supplementary Information (Notes 1-6, Tables 1-2, Videos 1-2) was never available, so D-06 stays Cannot Evaluate and the model inputs (Supplementary Notes 2, 3, 5) could not be read.
