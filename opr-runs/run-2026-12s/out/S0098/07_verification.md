# Verification log

Done in a fresh context: yes
Web access: yes

Phase 7 was done by a separate agent that had the phase files but not the reasoning that produced them. Steps done in order: collection of sources, `verify_citations.py`, `build_claims.py --write`, source checks, recomputation of numbers, quotation checks, consistency check, defence pass, repair, finalization.

## 1. Sources

Result for each of the 26 outside sources. Only the sources whose result is error or could not open are listed in the table; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-017 | Lacorre, J. Solid State Chem. 97, 495 (1992) (paper's [23]) | metadata | could not open | none | stays unverified; F-05 is marked Low confidence and rests on C-001 |
| C-018 | Tallon, Storey, Loram, Phys. Rev. B 83, 092502 (paper's [39]) | metadata | could not open | none | stays unverified; E-09 judged from the paper's own figure |
| C-019 | Bean, Rev. Mod. Phys. 36, 31 (1964) | metadata | could not open | none | stays unverified; used only for a note on D-06 |
| C-020 | Werthamer, Helfand, Hohenberg, Phys. Rev. 147, 295 (1966) | metadata | could not open | none | stays unverified; the 0.69 coefficient is recalled and marked so (B-05, B-06) |
| C-021 | Carrasco-Alvarez et al., Phys. Rev. B 110, 235107 (paper's [29]) | metadata | could not open | none | stays unverified; F-06 rests on C-002 |
| C-022 | Ko et al., Author Correction, Nature 652, E8 (2026) | metadata | could not open | none | stays unverified; nothing rests on it |
| C-023 | Wang, B.-X. et al., Phys. Rev. Mater. 4, 084409 (2020) (paper's [18]) | metadata | could not open | none | entry added in Phase 7: it was mentioned in the synthesis and the registry but had no entry; Crossref record confirmed, text not opened |
| C-024 | Jung et al., Phys. Rev. B 105, 085150 (paper's [27]) | metadata | could not open | none | entry added in Phase 7 (named in F-06); record confirmed |
| C-025 | LaBollita and Botana, Phys. Rev. B 104, 035148 (paper's [28]) | metadata | could not open | none | entry added in Phase 7 (named in F-06); record confirmed |
| C-026 | Li, PhD thesis, Princeton (2008) (paper's [40]) | none | could not open | none | entry added in Phase 7 (named in D-08, methods); no identifier, not reached |

Valid (record confirmed by identifier lookup with `verify_citations.py`: 25 matches, 1 without identifier; quotation found in the source text opened in this run): C-001 to C-016 (16 sources). Access reached, with the sources behind the Major findings:

- C-008 (Ahn et al., arXiv:2609.19686; F-01, F-02, F-08): full text read. The quotation "leaving open the possibility that superconductivity resides here rather than in the trilayer matrix" is in the abstract; volume fraction about 2% and about 0.03%, shielding "a few percent" and below 1%, "non-percolative". Posted 17 Sep 2026 (arXiv API). Supports the statements attached to it.
- C-009 (Huo et al., arXiv:2501.15929; F-02, F-04, F-08, E-04): **opened in full in this phase** (it was abstract level before). Maximum volume fraction 0.2% (sample #3), no zero resistance, "filamentary". The access level was changed from abstract to full_text.
- C-010 (Zhang et al., arXiv:2611.12788v2; F-01, F-03, F-08 and others): full text read. Verified: it reproduces La6Ni5O16 synthesis, La5Ni4O10 with Tc onset about 18.7 K, shielding above 60%, a specific-heat jump, CaH2 reduction, and "Members with n ≥ 4 are not thermodynamically stable under conventional high temperature ambient-pressure synthesis". Posted 9 Nov 2026 (v2 20 Nov 2026); it cites the paper under review as its reference 15, so it is later work, not prior art, as the review says.
- C-007 (Ding et al., Nature 615, 50; F-01, A-03, C-01, B-12): the full text is behind a paywall; the abstract was read again (H in Nd0.8Sr0.2NiO2Hx at x about 0.2 to 0.5, zero resistivity within 0.22 to 0.28, "H is insensitive to most characterization techniques"). The abstract supports the hydrogen caveat as written. The access stays `abstract` and the review marks it so. The caveat is a "not examined" point, not a basis for the verdict.
- The paper's own data (Figs. 1g, 2a, 3a, 4) were checked against the crops, see section 2.

Notes on the paper's references (not errors of the review): reference [24] has the wrong first-author initial ("Zhang, Y.") and year (2016); the record is Junjie Zhang, Nature Physics 13, 864 (2017), confirmed from the arXiv e-print (1705.00563). [24] does not contain the n = 5 doping-regime prediction; the review records this (F-05, F-07).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, C-02, C-04 | Ni valence +1.48 (12.7), +1.64 (13.1), +1.28 (12.2) | +1.48, +1.64, +1.28 | v = (2x − 18)/5 for La6Ni5Ox with La3+ and O2−: (25.4 − 18)/5 = 1.48; (26.2 − 18)/5 = 1.64; (24.4 − 18)/5 = 1.28; x = 12 gives 1.20 | yes |
| I-1, C-02 | 17.5% O16 at 320 °C, 27.5% at 310 °C (two-phase mixture, formula-unit basis) | 17.5%, 27.5% | 12 + 4f = 12.7 gives f = 0.175; 12 + 4f = 13.1 gives f = 0.275. A phase richer in oxygen than 12 but below 16 would need more | yes |
| C-01 | ±0.1 O = ±0.12% of mass, ±0.06–0.1 mg on 50–80 mg | 0.12%; 0.06–0.10 mg | M(La6Ni5O12) = 6(138.905) + 5(58.693) + 12(15.999) = 1318.9; 16/1318.9 = 1.21% per O; 0.1 × 1.21% = 0.12%; × 50–80 mg = 0.061–0.097 mg | yes |
| B-05, B-06 | slope 2.0 T/K → 37 T (S2); WHH 25 T | slope 1.96 T/K, 36 T; WHH 24.7 T | slope of the empirical form at Tc is −Hc2(0)/Tc (derivative of (1 − t²)/(1 + t²) at t = 1 is −1); data 9 T over 18.3 − 13.7 = 4.6 K = 1.96 T/K; × 18.3 = 35.8 T; 0.69 × 18.3 × 1.96 = 24.7 T. Printed fit 34.2/18.3 = 1.87 T/K | corrected: "37 T" to "36 T" (B-05 block); WHH still ≈ 25 T |
| B-06 | slope 2.2 T/K, WHH about 28 T, extrapolation 4.6× the field range | 2.20 T/K; 27.7 T; 41.5/9 = 4.6 | 9/(18.3 − 14.2) = 2.195; 0.69 × 18.3 × 2.195 = 27.7 | yes |
| B-05 | Pauli limit about 33 T | 33.1 T | 1.84 × 18 K (recalled formula, marked as such in the review) | yes |
| D-02 | 22–30% shielding with demagnetization | 21.7–24.3% for N = 1 to 0.5 (22–24% for N = 0.9–0.5); 29.7% with the background | f = |4πχ|/(1 + N|4πχ|) = 0.277/(1 + 0.277N): N = 0.5 gives 0.243, N = 0.9 gives 0.222; background-corrected 0.277 + 0.020 = 0.297 | yes. The formula is the standard effective-medium correction; it assumes superconducting regions mixed on a scale below the crystal size |
| E-03 | 25% ± 6% | 24.9%; ±6 from the γ0 reading error (0.060–0.070 gives 19–31%) | 1 − 0.065/0.0866 = 0.249 | yes |
| E-03, synthesis | "range about 18–32%" | γn ± 10% alone: 16.6–31.8%; with the reading error in quadrature: ±9.6 points, 15–35% | γn = 0.0779 gives 1 − 0.065/0.0779 = 0.166; γn = 0.0953 gives 0.318; √(6² + 7.5²) = 9.6 | **corrected**: the range is about 15–35% when both errors apply; E-03 block and synthesis changed; verdict unchanged |
| E-05 | θD ≈ 329 K; lattice 70–85% of Cp at 14–20 K | 328.6 K; 74% (14 K), 85% (20 K) | θD = (12π⁴NR/5β)^(1/3) with N = 23, β = 1.260 mJ mol⁻¹ K⁻⁴; βT³ = 3.46 and 10.08 J mol⁻¹ K⁻¹, γT = 1.21 and 1.73 | yes |
| E-07, E-08 | Δ = 3.62 meV; 2Δ/kBTc = 4.77; jump per γ 2.4 (25%), 1.5 (40%) | 3.62 meV; 4.77; 2.4; 1.5 | 2.4 × 8.617×10⁻⁵ × 17.5 = 3.62 meV; 7.2/1.508 = 4.77; 0.6/0.25 = 2.4; 0.6/0.4 = 1.5 | yes |
| E-09 | entropy error 12% of γnTc | 11.8% | 0.1×10⁻³ × 17.5³/3 = 0.179 J mol⁻¹ K⁻¹; γnTc = 0.0866 × 17.5 = 1.516 | yes |
| D-06 | Jc ≈ 2.2×10³ (one sphere), 4×10³ (seven) A cm⁻²; derived Bean coefficient 17 against the printed 2.5 | 2.2×10³; 4.2×10³; 17 vs 2.5 | ΔM = 2.7 × 7 = 18.9 emu cm⁻³; R = (3V/4π)^(1/3) with V = 0.287 mg/7 g cm⁻³ = 4.1×10⁻⁵ cm³: 0.0214 cm; 2.5 × 18.9/0.0214 = 2.2×10³; seven spheres R = 0.0112 cm: 4.2×10³. Sphere fully penetrated: M = (3π/32)JcR, so Jc = 34 M/R = 17 ΔM/R in practical units (ΔM = 2M) | yes; the coefficient stays unverified against Bean (C-019) as the review says |
| F-09, I-2 | crystal about 17 µg | 16.8 µg; the measured pieces average 41 µg | 0.2 × 0.2 × 0.06 mm³ = 2.4×10⁻⁶ cm³ × 7 g cm⁻³ = 16.8 µg; 287 µg/7 = 41 µg | yes; the 41 µg figure was added to F-09 and I-2 (the SQUID pieces are larger than the typical size). Density 7 g cm⁻³ is an assumption, as the review says |
| B-08 | zero-resistance floor ≤ 2.4% of the normal-state value | 2.4% | 0.1/4.2 mΩ cm, read from Fig. 2e | yes |
| E-07 | 2Δ/kBTc against 3.53 | 4.77 | as above | yes |

Values read off plots that the Major findings rest on, checked on the crops:

- Fig. 3a (`f3a-12.png`): ZFC 4πχ at 2 K = −0.277 (still falling), +0.02 at 18 K, +0.06 at 40 K; FC positive. Agrees with D-02.
- Fig. 4 (`f4-13.png`): Ce/γnT plateau at 0.75 at the lowest temperature, Tc = 17.5 K, jump peak about 1.65; Cp/T at 2 K for 0 T about 0.07 J mol⁻¹ K⁻² and for 14 T about 0.29 with the stated 0.2 shift, i.e. about 0.09. Agrees with E-03, E-07, E-08.
- Fig. 2a (`f2a-11.png`) and Fig. 2e, 2d, 2g (`f2bg-11.png`): the 330 °C sample is insulating (about 7×10⁷ mΩ cm at 5 K); S3 floor about 0.1 mΩ cm against 4.2–4.4 above Tc; 9 T points at about 13.7 K (S2) and 14.2 K (S5); onset 18.3 K. Agrees with I-1, B-05, B-06, B-08.

## 3. Quotations

- Claim texts (59): `build_claims.py` matched 51 exactly, 3 as words only (B-04, E-04, F-07: a page number sits inside the passage in the plain text) and did not find 5 (B-12, C-03, D-05, F-03, G-01). All 8 were checked by hand against the plain text: the differences are line-end hyphens lost in the text layer ("over-reduction", "infinite-layer", "low-field", "quintuple-layer", "high-temperature"), nothing else. The Major findings' texts (F-01, C-02, F-08) are exact. Locations of the Major claims were checked against the page markers of the plain text (F-01 p. 7; C-02 p. 5; F-08 Abstract).
- F-08: the verbatim text is the abstract's sentence. The Conclusion (p. 8) words it differently ("This work establishes an unprecedented bulk sample platform for investigating superconductivity in square-planar nickelates ..."). The registry location now says so.
- Quotations from the paper and from outside sources inside the scrutiny blocks, registry, synthesis and extraction (a normalized text match against the paper and the saved sources; about 330 quotations): the ones not matched were page-break or two-column interleaving in the layout text, which I confirmed by hand against a non-layout extraction (C-003, C-010, C-009 quotations, the n ≥ 4 statement in F-03). Not verbatim and corrected: the synthesis's "apical oxygen completely removed" (Fig. 1e caption: "apical oxygen atoms between adjacent NiO2 planes completely removed"); F-08's summary phrase "establish a platform" (now "establish an unprecedented bulk sample platform"); three paraphrases in quotation marks in `00_extraction.md` ("dominated by the La6Ni5O16 phase", "sufficient volume for neutron scattering and NMR", a capitalised "Naturally cleavable surfaces"), now verbatim.
- Quotations from the outside sources stored in `citations.json`: all found in the saved or re-fetched texts (C-014 in the Crossref abstract; C-003, C-009, C-010 in a non-layout extraction).

## 4. Consistency

Verdict, severity, confidence and tier were compared for all 59 claims between the scrutiny blocks (through `claims.json`, built from the registry and blocks) and Appendix A of the synthesis: no difference. The three Major severities (C-02, F-01, F-08) and the nine headline claims agree in the registry, the blocks, the synthesis tables and `claims.json`. Counts: 27 Supported, 22 Partially Supported, 5 Cannot Evaluate, 5 Unsupported; 29 Minor, 3 Major, none Critical. One omission in the prose: the synthesis listed the Cannot Evaluate claims as A-06, A-09, C-02 and D-12 and left out D-07 (Cannot Evaluate because the Jc of [36] could not be read); the sentence now names it.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 | The title names the phase, and the paper says "nominal": the powder pattern is dominated by the T′ n = 5 phase with only a "small fraction" of residual O16 (p. 4, Fig. 1g); STEM of an annealed crystal shows five NiO2 planes with apical sites empty (Fig. 1d, e); the TGA average is "likely slightly higher" because of "minor impurity phases" and the 75% non-superconducting part is attributed to oxygen inhomogeneity (p. 5, 6, 15); as-grown TGA gives 15.9 for 16, so the TGA is sound; an independent later paper finds the same superconductivity in the n = 4 member | partly: alternative (4) in the F-01 block and the last bullet of I-1 allowed it, but the STEM, "small fraction" and "nominal" were not weighed explicitly | answered with evidence: reply and answer added to I-1; severity unchanged (Major); verdict unchanged (Partially Supported) | not a lowering. Why Major stands: the title and p. 7 ("La6Ni5O12 with a nominal Ni valence of +1.2"; "supports the theoretical prediction that the n = 5 system naturally resides in a doping regime favourable for superconductivity", p. 7–8) assign superconductivity to the composition and valence, while p. 5 gives a measured average of 12.7 (+1.48) and no measurement locates the 25%; the STEM (Fig. 1e) is one local image and the pattern (Fig. 1g) gives the main phase, not the superconducting part. The narrower claim (bulk-type superconductivity in about 25% of a material whose main phase is T′ n = 5) survives, so Major on the rubric ("a narrower form stands") |
| C-02 | "Slightly" is hedged ("likely"), the XRD residual is a "small fraction" and the Methods name "minor impurity phases" (p. 4, 15); the TGA is exact for the as-grown sample, so the excess is a real, small second-phase effect; precise stoichiometry is left to future work (p. 5, 15) | yes: the C-02 block does the arithmetic (17.5% O16 needed if only O12 and O16 coexist) and notes the fraction is in the unsupplied Extended Data Table 3 | none; verdict stays Cannot Evaluate, severity stays Major. Re-rated on the tests: the paper does state a limitation (p. 5, 15), which would cap the severity at Minor "unless the paper's conclusions go on to ignore it", and the conclusions do ignore it | p. 7 (the Discussion explains the discovery by the "nominal Ni valence of +1.2" and compares it with Nd1−xSrxNiO2 films) and p. 7–8 (the doping-regime argument); the stated limitation says "slightly", not 0.7 O per formula unit (+1.48 against +1.2). The conclusion survives only in narrower form (I-1), so Major, not Critical |
| F-08 | The samples were used for the bulk probes that matter for superconductivity: specific heat on a 13 mg pellet and torque and SQUID on crystals (Figs. 3, 4; Methods p. 16–18); "paves the way" is forward-looking; "unprecedented" rests on F-02, which the review accepts | partly: the review accepted F-02 and said the usefulness for the listed probes is not shown, but did not answer the point that bulk probes were done | answered with evidence: reply and answer added to the F-08 block and I-2; severity unchanged (Major); verdict unchanged | not a lowering. Why Major stands: the sentence is a headline claim (Abstract, Conclusion p. 8) that says "establish"; the paper offers no experiment on the mechanism and no demonstration for the Discussion's probes (p. 8); crystals are about 17 µg (typical size, p. 14) to 41 µg (average of the SQUID pieces, Fig. 3a), cracked (Fig. 1g inset, p. 4–5), with 75% non-superconducting volume (Fig. 4c). A narrower claim (first bulk-form ambient-pressure nickelate samples with a 25% fraction) stands, so Major on the rubric's rule for headline claims |

No severity or verdict was lowered or changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-009 was recorded at abstract level although the full text can be opened | opened in full; access set to full_text, note and URL corrected | citations.json, 06_synthesis.md (Appendix B) | F-02, F-04, F-08, E-04 | no |
| 2 | Sources mentioned in the review had no citation entry: the paper's [18], [27], [28], [40] | added C-023 to C-026 as unverified (records confirmed from Crossref for the first three; thesis not reached); counts changed from 6 of 22 to 10 of 26 unverified | citations.json, 06_synthesis.md (summary, section 6, Appendix B, Appendix C) | F-06, D-08 (none rests only on them) | no |
| 3 | E-03 gave "18–32%" for the combined reading and baseline error; the arithmetic gives 17–32% for the baseline alone and about 15–35% combined | text corrected | 03_scrutiny/group_E.md, 06_synthesis.md | E-03 | no (25% ± 6% and Supported stand) |
| 4 | B-05: "2.0 × 18.3 ≈ 37 T"; with the measured slope 1.96 T/K it is 36 T | corrected | 03_scrutiny/group_B.md | B-05 | no |
| 5 | I-1 and F-01 called the 330 °C "powder" an insulator; the oxygen content is from a powder and the insulating resistivity is from a crystal (S4) | wording corrected in I-1, F-01 and C-02 blocks | 06_synthesis.md, 03_scrutiny/group_F.md, group_C.md | F-01, C-02 | no |
| 6 | Non-verbatim quotation of the Fig. 1e caption in the synthesis; non-verbatim phrase in the F-08 summary; three paraphrases in quotation marks in the extraction | made verbatim | 06_synthesis.md, 03_scrutiny/group_F.md, 00_extraction.md | A-03, F-08 | no |
| 7 | F-08's registry location and block implied the Conclusion repeats the abstract's sentence | the Conclusion's different wording is quoted | 02_claims_registry.md, 03_scrutiny/group_F.md | F-08 | no |
| 8 | The defence for F-01, C-02 and F-08 was not fully answered (STEM, "small fraction" and "nominal"; bulk probes already used) | answer added to I-1, I-2 and the F-08 block | 06_synthesis.md, 03_scrutiny/group_F.md | F-01, F-08 | no |
| 9 | Crystal mass: only the typical 17 µg was given; the SQUID pieces average 41 µg | added to F-09 and I-2 | 03_scrutiny/group_F.md, 06_synthesis.md | F-09, F-08 | no |
| 10 | D-07 (Cannot Evaluate) missing from the synthesis sentence on Cannot Evaluate claims | added | 06_synthesis.md | D-07 | no |

`claims.json` was rebuilt with `build_claims.py --write` after the edits (59 claims, 0 problems, 8 warnings that are the hyphen and page-break cases of section 3).

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source of the review was marked as an error; the only wrong references are the paper's own ([24] initial and year), which the review reports.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-017 ([23], F-05), C-018 ([39], E-09), C-019 (Bean, D-06 note), C-020 (Werthamer–Helfand–Hohenberg, B-05 and B-06 notes), C-021 ([29], F-06), C-022 (correction notice, none), C-023 ([18], none), C-024 ([27], F-06), C-025 ([28], F-06), C-026 ([40], D-08). None of them carries a Critical or Major finding; F-05 stays Low confidence, and the recalled formulas (WHH coefficient 0.69, Pauli limit 1.84 Tc, θD/50 rule, the Bean sphere coefficient) stay marked as recalled.
- C-007 is confirmed at abstract level only (the full text is behind a paywall); the hydrogen caveat in F-01 rests on its abstract and is stated as an open question, not as a finding.
- Not checked: Extended Data Tables 1–3 and Figs. 1–7 (not supplied; C-02 and A-06 stay Cannot Evaluate); the CCDC deposits; whether an earlier ambient-pressure bulk report exists outside the review's searches (F-02, a "first" claim).
