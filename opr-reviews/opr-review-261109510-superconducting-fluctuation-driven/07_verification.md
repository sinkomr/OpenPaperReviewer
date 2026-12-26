# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so every phase, including this one, was run by the single agent that wrote the review, as SKILL.md allows. The checks below were done against the files and sources themselves, not from memory, but a checker that wrote the review is less independent than the method intends.
Web access: yes

Run notes: this was not a resumed run (the output folder did not exist at start). No sub-agents were used, so no other model or effort entry is added to `run.json`.

## 1. Sources

Each source was re-opened (or its record re-checked) in this phase against the statements attached to it.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Larkin & Varlamov (2005), book | metadata | could not open | — | kept as unverified ad hoc benchmark; the finding it informs (C-13 (ii)) rests on numbers in the paper |
| C-010 | Wang et al., Natl. Sci. Rev. (ref [19]) | metadata | could not open (not attempted beyond record) | — | kept unverified; used only for background in B-09 and F-10, neither Contradicted nor Critical |
| C-011 | Kötzler & Kaufmann, PRB 56 (ref [20]) | metadata | as above | — | as above |
| C-012 | Wang et al., Nano Lett. 22 (refs [6]/[7]) | metadata | as above | — | kept unverified; F-08's Sn1−xInxTe part marked unverified |
| C-013 | Halperin & Nelson, JLTP 36 | metadata | as above | — | checklist benchmark only |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009 (8 sources). For C-004, the full text read is the arXiv preprint, whose title and author list differ from the published record (the Crossref record matches the paper's citation). The quoted abstract sentence is identical in both versions. For C-003, a publisher correction recorded by Crossref could not be read. For C-005 and C-007, only abstracts were read, and only abstract-level statements rest on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| group_C header | e²/(πh) = 12.3 μS; e²/h = 38.7 μS | 12.33 μS; 38.74 μS | e = 1.602 × 10⁻¹⁹ C, h = 6.626 × 10⁻³⁴ J s | yes |
| group_C header | Bφ = 0.34, 0.22, 0.14 T | 0.343, 0.218, 0.136 T | ħ/(4eℓφ²), ℓφ = 21.9, 27.5, 34.8 nm | yes |
| group_C header | HLN ΔG(0.8 T, 82 K) | −2.84 μS | −0.85 × 12.33 μS × [ψ(0.5 + 0.272) − ln 0.272] | corrected (was −2.4 μS) |
| C-10, synthesis M1 | D = 1.0 × 10⁻⁴ to 3.4 × 10⁻⁵ m²/s; 10⁻⁶ m²/s ↔ ≈5000 T | 1.01 × 10⁻⁴; 3.37 × 10⁻⁵; 5057 T | πkB(66.5 K)/(2 × 1.78 × e) = 5.06 × 10⁻³ m²T/s, ÷ Bc2 | yes |
| C-09, M1 | D(68 K) ≈ 1.9 × 10⁻⁴, D(78 K) ≈ 2 × 10⁻⁵ m²/s | 1.93 × 10⁻⁴; 1.96 × 10⁻⁵ | (277.81 nm)²/4 × 10⁻¹⁰ s; (28.0 nm)²/4 × 10⁻¹¹ s | yes (τφ endpoints assigned to 68 K and 78 K from the text "as the temperature approaches Tc") |
| C-09 | p ≈ 17 | 16.8 | ln 10 / ln(78/68) | yes |
| C-13 | max single-layer AL ≈ 0.68 mS at 68 K | 0.682 mS | e²/(16ħε), ε = ln(68/66.5) = 0.0223 | yes |
| C-13 | ≈12 mS exceeds G_normal ≈ 4.5 mS | 4.55 mS; ratio 2.6 | 1/220 Ω | yes |
| C-13 | MC growth 90 → 68 K | ≈10⁴ | 11 mS / 0.9 μS (at 0.8 T, read from Fig. 2b, g) | corrected (was "about 200 times") |
| C-07 | growth 78 → 72 K | ≈75× | 2.9 mS / 38 μS at 0.8 T | corrected (was "about 60 times") |
| A-01 | 2θ(008) = 23.2°, (0010) = 29.1°, (0 0 12) = 35.0°, (0 0 20) = 60.2°; (119) 35.3°, (319) 60.6°; c ≈ 30.7 Å | as stated | Bragg with λ = 1.5406 Å, a = 5.4 Å, c = 30.7 Å | yes |
| A-01 | (119) spacing ≈ 0.254 nm vs 0.264 nm, 4% | 0.2544 nm; 3.8% | as above | yes |
| B-05, F-03 | TBKT/Tc ≈ 0.88 and ≈ 0.60 (0.50 Table S3) | 0.877; 0.600; 0.496 | 66.85/76.19; 39.9/66.5; 33/66.5 | yes |
| B-01, ref_34 | τφ ≈ 10³ × Bi-2212; τ ≈ 10× smaller | 690–1870×; 9.8× | 2.06 × 10⁻⁹ / (1.1–3.0 × 10⁻¹²); 2.77 × 10⁻¹⁴ / 2.83 × 10⁻¹⁵ | yes |
| C-14 | 105 K panel ≈150× the 100 K value, ≈8000× the 110 K value | 155×; 8000× | 48 mS / 0.31 mS; 48 mS / 6 μS | yes |

## 3. Quotations

All 47 claim texts in `02_claims_registry.md` were compared with the paper by script (whitespace-normalised substring search on the pdftotext output, segment by segment around ellipses). 41 matched directly. The six that did not (B-04, B-05, B-07, B-08, C-02, F-09) were checked by hand against the text and page images. The mismatches come from extraction artefacts: page footers inside a sentence (B-04, C-02), line-break hyphens dropped by pdftotext ("highcurrent", "phasecoherence"; the PDF shows "high-current", "phase-coherence"), interleaved two-column text on p. 6 (B-08), and the super/subscript of TBKT^α (B-05). All six are verbatim to the PDF. All claim texts are within the 60-word limit (longest 50). Source quotations in `citations.json` were compared with the downloaded source texts; all are within the 40-word limit.

During Phase 2, one registry entry (F-11) was found to be a bracketed paraphrase rather than a quotation and was deleted before scrutiny.

## 4. Consistency

Verdict, severity, tier and confidence for every claim were compared by script between the Phase 3 blocks, the synthesis Appendix A and `claims.json` (which was generated from the registry and scrutiny files). No differences. Group summaries add up to 10 Supported, 21 Partially Supported, 12 Unsupported, 4 Contradicted, 0 Cannot Evaluate (47), after corrections 8–10 below. The comparison was re-run after those corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-13 (Major) | The SF fits are excellent at 68–78 K; the Gaussian concern is overstated because a 35-nm film contains ≈23 CuO2 bilayers and the device L/W is not unity, so device ΔG can exceed single-layer AL. | yes: C-13 and Topic 2 note that layer count and geometry are not given. That is why amplitudes cannot be checked, and why the verdict is Partially Supported rather than lower. | none |
| C-12 (Major) | The SF model fails at 80 K, so SF is negligible above 80 K. | yes: the 80 K failure uses D bounds inconsistent with Eq. 13 (C-10), no SF fit is shown at 82–90 K, and the second film is called SF-dominated at the same reduced temperature (Fig. S2). | none |
| C-05 (Major) | α′ < 1 at 82–90 K is typical of WAL in many materials. | yes: the verdict rests on the trends (α′ falling five-fold, ℓφ rising with T), not on the magnitude. | none |
| C-03 (Major) | ℓφ at 68 K is 277 nm, far above the thickness. | yes: the 2D HLN form is applied at 80–90 K, where the fitted ℓφ is 22–35 nm. | none |
| C-14 (Major) | Fig. S2(f) is mislabelled; it is a below-Tc curve. | partly: the block notes that possibility. The verdict is on the figure as published, at Medium confidence. If a correction confirms a mislabel, C-14 would become Partially Supported (non-monotonic magnitudes remain). | none |
| D-03 (Critical after correction 9) | A non-superconducting BSCCO film lacks WAL, so the WAL needs superconductivity. | yes: the control differs in temperature, resistance, thickness and likely phase, and WL is expected in a strongly disordered film at 2 K. | none |
| B-05, B-09, F-04 (Major) | Two analyses give TBKT within 0.8 K. | yes: credited as consistency. Confirmation is withheld for lack of heating and stiffness checks, as the cited NbN source [C-002] stresses. | none |
| E-02 (Major) | "Onset of superconductivity" means the resistive transition region, and 78 K is inside it. | yes: the strongest reading accepts this. The remaining gap is "coincident" and "concomitant", which are untested. | none |
| F-02 (Major) | The novelty meant magnetotransport, not transport in general. | yes: noted under Alternatives. The claim as written says "electronic transport", and [C-004] is an electronic transport study. | none |
| F-03 (Major) | Three films show the same sequence. | yes: one of the three has no MC analysis, and the boundaries differ in reduced temperature. | none |
| F-01 (Major) | QI is clearly subordinate in magnitude. | yes: credited in the strongest reading. Vortex physics and the "narrow precursor regime" remain unshown. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | HLN magnitude recomputed as −2.4 μS | −2.8 μS (agrees with the plot to 10%) | 03_scrutiny/group_C.md | C-04 | no |
| 2 | MC growth 90 → 68 K stated as "about 200 times" | "about 10⁴ times" (≈ −0.9 μS to ≈ −11 mS at 0.8 T) | 03_scrutiny/group_C.md | C-13 | no |
| 3 | Growth 78 → 72 K stated as "about 60 times" | "roughly 75 times" | 03_scrutiny/group_C.md | C-07 | no |
| 4 | Registry entry F-11 was a paraphrase, not a quotation | entry deleted; registry count set to 47 | 02_claims_registry.md | F-11 | n/a |
| 5 | ref_34 consequence line said F-09 Contradicted; τ comparison worded wrongly | F-09 Unsupported; τ "above, not inside" the range | 04_references/ref_34.md | F-09 | no (Phase 3 verdict was already Unsupported) |
| 6 | Scrutiny blocks carried "Depends on" lines not in the claim-block template | lines removed; dependencies stay in the registry | 03_scrutiny/group_B.md | B-02, B-05, B-09 | no |
| 7 | Paper's refs [19], [20], [7] mentioned without citation ids | C-010, C-011, C-012 added to blocks and citations.json | 03_scrutiny/group_B.md, group_F.md, citations.json | B-09, F-08, F-10 | no |
| 8 | Validator: C-12 (headline, Unsupported) had severity Major. Re-judged on the merits: the paper itself defines "WAL-like" as the feature HLN describes (p. 5), and that narrower statement is established (C-04). So the claim holds in a narrower form, which the rubric calls Partially Supported, with severity Major. | C-12 Unsupported → Partially Supported, severity Major unchanged | 03_scrutiny/group_C.md, 06_synthesis.md, claims.json | C-12 | yes |
| 9 | Validator: D-03 (headline, Unsupported) had severity Major. Re-judged: the narrower observation (one control shows WL, not WAL, at 2 K) is a separate claim (D-02). No narrower form of D-03's inference stands. By the rubric, a headline claim that does not stand is Critical. The basis is checkable (Fig. S5, Table S3). | D-03 severity Major → Critical; synthesis gains Critical finding K1 | 03_scrutiny/group_D.md, 06_synthesis.md, claims.json | D-03 | severity only |
| 10 | Validator: F-02 (headline, Contradicted) had severity Major. Re-judged the headline flag against the Phase 0 definition ("claims that the title, abstract and conclusions depend on"): the novelty statement appears only in the Introduction, and no abstract or conclusion sentence relies on it. Its failure changes the paper's stated novelty, not any result, which is Major. The verdict (Contradicted) and severity (Major) are unchanged; the headline flag was set in error in Phase 0. | F-02 headline yes → no | 02_claims_registry.md, 00_extraction.md, 03_scrutiny/group_F.md, 06_synthesis.md, claims.json | F-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-008 (Larkin & Varlamov): the ad hoc benchmark on Gaussian fluctuation validity, behind P-54, Topic 3 and C-13 (ii). The finding rests mainly on the paper's own numbers.
- C-010, C-011: background for B-09 and F-10 (BKT reported in BSCCO). F-10 is held at Low confidence.
- C-012: the Sn1−xInxTe part of F-08.
- C-013: benchmark for checklist item P-57 only.
No Contradicted verdict and no Critical severity rests on an unverified source. The one Critical severity (D-03) rests on Fig. S5, SI §5 and Table S3. The four Contradicted verdicts rest on paper locations (B-07 also on C-002; C-10 on Eq. 13; C-14 on Fig. S2; F-02 on C-004 and the paper's reference list).
