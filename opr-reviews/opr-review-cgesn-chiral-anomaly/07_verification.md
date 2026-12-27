# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, including this phase, was run by one agent that had written phases 0–6 (as SKILL.md allows). To reduce the risk of seeing what was expected, every claim text and source quotation was checked by script against the extracted texts, and the key figure readings were re-done on 220 dpi renders of Figs. 2a and 3.
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Crossref record of doi:10.1002/adma.75727 (journal version) | metadata | could not open beyond the record | — | kept as unverified; used only for "no notice found" in the header; the journal text was not compared |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). `scripts/verify_citations.py` on `citations.json`: 8 records match; C-009 first reported a first-author mismatch because the reference text omitted the author, fixed (see Section 6). No correction or retraction notice on any source. Each quotation was compared with the text extracted from the opened PDF (pdftotext, with and without layout mode): C-001, C-003 and C-007 quotes match the non-layout extraction; the others match the layout extraction. C-004's quote is from the abstract record. C-006 was read as the arXiv preprint because the publisher returned HTTP 403; the published version was not compared.

The 87 references of the paper were checked once in Phase 1 (84 match, 3 mismatch, no notices); results are in `01_checklist_and_references.md`.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01 | B0 ≈ 96 T (paper, n = 4×10¹⁸) and ≈ 83 T (Table 2 n) | 96.2 T; 82.9 T | (ħ/e)(2π⁴n²)^(1/3), ħ/e = 6.58×10⁻¹⁶ T m², n = 4×10²⁴ and 3.2×10²⁴ m⁻³ | yes |
| F-02 | Bcyc = 100–200 T; µB ≈ 0.45 at 9 T (C6) | 100, 200 T; 0.445 | A/µ with A = 5, 10, µ = 0.0495 m²/Vs | yes |
| F-05 | LT ≈ 23 nm vs paper's 16.5 nm | 23.2; 16.4 nm | √(2·30·9) and √(30·9) | yes |
| A-06, B-02 | (µB)² at 9 T: 0.20, 0.07, 0.012 | 0.198, 0.072, 0.012 | µ = 494.6, 298.8, 120.2 cm²/Vs | yes |
| D-01 | C12 ratio 2.7 (≈ 5 on Eq. 2 convention); C0 ≈ 1/23 | 2.67; 5.33; 22.7 | 8/3; 16/3; 3.4/0.15 | yes |
| D-05 | Δρxy/ρ ≈ 0.45 % (C12), 0.50 % (C6); Δρxx/ρ ≈ 0.17 % | 0.448 %; 0.503 %; 0.170 % | 8/1784; 18.6/3698; 3/1762 | yes |
| D-07 | C12: −1.4 % (ϕ = 0), −1.2 % (ϕ = 90°), reconstructed −1.7 %; share present at ϕ = 90°: 85–90 % | −1.40 %, −1.23 %, −1.68 %; 86 % | (1759, 1762, 1754 − 1784)/1784; 1.2/1.4 | yes |
| D-07 | C6: reconstructed −0.97 %, orthogonal −0.46 %, direct θ = 0 −0.35 % (≈ 3685 µΩ cm) | −0.97 %, −0.46 %; 3685 | (3662, 3681 − 3698)/3698; 3698 × 0.9965 | yes |
| D-10, Topic 6 | C0 separation ≈ 5 %; ρxx(ϕ = 0) +14.5 %, ρ(ϕ = 90°) +20.7 % vs ρ0 | 4.99 %; 14.5 %; 20.7 % | 3.4/68.2; (64.7, 68.2 − 56.5)/56.5 | yes |
| A-04 | n rises twelvefold C6 → C18; µ falls fourfold | 11.9×; 4.1× | 3.826/0.3226; 494.6/120.2 | yes |

Figure readings (µΩ cm values from Fig. 3, MR values from Fig. 2a) were re-read on 220 dpi renders; reading accuracy is about ±0.5 µΩ cm (C12) and ±1 µΩ cm (C6), which does not change any conclusion. The factor-two PHE convention (D-01) rests on reading the peak-to-peak ρxy in Fig. 3a (≈ ±8 µΩ cm), and is marked Medium confidence.

## 3. Quotations

All 49 claim texts in `claims.json` were compared by script with the whitespace-normalized `paper.txt`, splitting at ellipses. All match apart from extraction artefacts (hyphenation at line breaks, a page break inside E-01, the √ sign in D-04). One real difference was found and fixed: A-02 used a straight apostrophe where the paper has "carbon’s". F-07 exceeded the 60-word limit and was trimmed to its second sentence in the registry, the scrutiny file and `claims.json`. Locations were spot-checked against the page renders for all headline claims and all Contradicted claims.

## 4. Consistency

Verdict, severity and confidence for each claim were compared by script between the Phase 3 files, the Appendix A table of `06_synthesis.md`, and `claims.json`: no differences after the E-04 change below. Group summary counts were recounted by hand: A 4/2/1/0/0, B 4/3/1/0/0, C 2/1/1/0/0, D 1/4/2/3/0, E 1/1/3/1/0, F 1/4/1/1/0, G 1/6/0/0/0 (Supported/Partially/Unsupported/Contradicted/Cannot Evaluate); totals 14/21/9/5/0 = 49, matching `claims.json` and the synthesis.

Headline flags: Phase 0 listed nine candidate headline claims (H1–H9); the registry marks eight claims as headline (B-01, B-06, D-01, G-01–G-05). D-07, D-09, E-03, E-06 and F-07 were set to non-headline in Phase 3, before any verdict was written, because the abstract does not state them separately; they are covered by G-02 and judged on their own merits.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-07, C-04, G-02 (NLMR mostly ϕ-independent) | The ρxx angular amplitude is distorted by misalignment terms; the PHE is the cleaner measure of anisotropy. | yes, in D-07: ρϕ=90 (= A3) in Fig. 3f comes from the same ρxx data, and the raw points in Fig. 3a show 1759 vs 1762 µΩ cm; if ρxx were unreliable, the NLMR itself (a ρxx measurement) would be too | none |
| D-08, D-09 (orthogonal channel) | Ma et al. [8] predict a Berry-curvature enhancement of the orthogonal channel in tilted Weyl semimetals. | partly: [8] was not opened (closed access), so D-09 is Unsupported, not Contradicted, at Medium confidence; D-08 concerns the stated reason (vanishing Lorentz force), which fails for 3D films independently of [8] | none |
| D-02, E-04 (PHE ≠ AMR) | Eq. 2 is for an isotropic system; anisotropic or tilted cones can make the amplitudes differ, as the Methods note. | yes, in D-02: an anisotropy that breaks the equality is then not specific to the anomaly, and the sources cited for the method expect roughly equal amplitudes | E-04 confidence lowered from High to Medium because [8] was not read |
| D-10 (C0 channels) | The channels are defined from the PHE because C0's AMR is contaminated by orbital MR. | yes, in D-10 and Topic 3: the channels are directly measurable quantities, and orbital anisotropy enters both ρxx and ρxy of a rotated tensor | none |
| B-06, A-06, G-04 (doping confound) | Carbon is the only growth variable; the doping is part of what carbon alloying does. | yes, in G-01 (Supported for that reason) and B-06/G-04: the anomaly interpretation needs the band-structure effect separated from a Fermi-level shift, which the paper itself says controls the anomaly strength | none |
| E-03, E-06 (temperature) | The ratio crosses unity where the NLMR vanishes, marking the change from anomaly-dominated to orbital-dominated transport. | yes, in E-03: the ratio falls smoothly through unity without a break, the NLMR crossover is not resolved in Fig. 4a, and ratio > 1 is not an anomaly signature (E-04) | none |
| F-07 | The claim concerns the combined angular, field, temperature and composition evolution, not the angular form alone. | yes: the quoted sentence names "angular and magnetic field dependence"; the paper's SI-3 and C-003 show the angular form is generic, and D-03 shows the field form is generic at µB < 1 | none |
| D-05 | The comparison is of absolute resistivity amplitudes. | yes, in ref_54.md: absolute values are larger only because CGeSn's resistivity is 10²–10³ times higher; that says nothing about mechanism | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-001 quotation spanned an equation number in the source | quote replaced by the verbatim sentence following Eq. 15 | citations.json; 04_references/ref_6.md | none | no |
| 2 | C-009 reference text lacked the first author, so the record check reported a mismatch | author added | citations.json | none | no |
| 3 | A-02 apostrophe not verbatim | replaced with the paper's character | 02_claims_registry.md; 03_scrutiny/group_A.md; claims.json | A-02 | no |
| 4 | F-07 claim text over 60 words | trimmed to its second sentence | 02_claims_registry.md; 03_scrutiny/group_F.md; claims.json | F-07 | no |
| 5 | E-04 confidence High while a cited source ([8]) bearing on it was unread | confidence set to Medium, reason added | 03_scrutiny/group_E.md; 06_synthesis.md; claims.json | E-04 | no (verdict and severity unchanged) |
| 6 | ref_14 citation verdict "Does not support" rested on an abstract that does not settle the paper's use (spin coherence) | changed to "Could not access" for that use; the NLMR point the review relies on is settled by the abstract | 04_references/ref_14.md; 06_synthesis.md | none | no |
| 7 | G-03 and G-05 were judged Unsupported with severity Major although their own strongest readings already named narrower statements that stand; the validator flagged that an Unsupported headline claim must be Critical | re-judged on the merits: each claim has a part that stands (G-03: the signatures appear in a material of unexplored topology; G-05: the material is CMOS-compatible and its magnetotransport motivates theory), so Partially Supported with Major, as the rubric prescribes for a headline claim whose narrower form stands; blocked-by G-02 removed because G-02 itself stands in narrower form | 03_scrutiny/group_G.md; 06_synthesis.md; claims.json | G-03, G-05 | yes: Unsupported to Partially Supported; severity unchanged (Major) |

Correction 7 was prompted by the validator, but the change rests on the merits: the narrower statements were already written in the two blocks' strongest readings before the validator ran, and a Critical severity was not justified because the paper's central claim (G-02) stands in narrower form. No tier or severity was changed to satisfy the validator.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Crossref record of the journal version) supports only the header statement that no notice was found on the journal DOI; no verdict rests on it.
