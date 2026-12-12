# Verification log

Done in a fresh context: no. This run had no tool for spawning sub-agents (SKILL.md allows the whole method in one agent), so every phase, including this verification, was done by the same agent that wrote the review. To compensate, the checks below were mechanical where possible: quotations were compared with the PDF text by script, numbers were recomputed by script, and claims.json was generated from the registry and scrutiny files and compared with the synthesis table by script. The run was not resumed; it started from an empty output folder.
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | McGuire and Potter, IEEE Trans. Magn. 11, 1018 (1975) | abstract | could not open (full text); abstract does not contain the statement | none | Kept as unverified; the P-29 item is marked as unverified judgement, and the review's symmetry argument rests on crystal symmetry, stated as such, not on this source |
| C-008 | Published PRB version of the paper (doi:10.1103/lqnh-7d73) | metadata | could not open (full text not opened by design; only checked for notices) | none | Kept as unverified; used only to report that a published version exists and carries no notice |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-009 (7 sources). Records of all nine sources were confirmed with `scripts/verify_citations.py` (9 matches). The author list of C-004 was corrected to match the record (see Corrections).

The paper's own reference list was checked in Phase 1 with the same script (62 records, 61 matches, 1 encoding artefact), plus hand checks of venue and article numbers.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, A-06 | Dy³⁺ μ_eff = 10.65 μB; g_J J = 10 μB | 10.646; 10.0 | g_J = 4/3, J = 15/2: (4/3)·√(63.75); (4/3)·7.5 | yes |
| B-11 | three-band σ(B=0) ≈ 1530 Ω⁻¹ cm⁻¹, ρ ≈ 0.65 mΩ cm | 1536 Ω⁻¹ cm⁻¹; 0.651 mΩ cm | 1.602e-19·(1.3e18·691 + 1.16e18·3873 + 9.18e17·4571) | yes |
| B-09 | n ≈ 1.4×10¹⁸ cm⁻³ from ρ_xy ≈ 4 mΩ cm at 9 T | 1.40×10¹⁸ | R_H = 4e-5 Ω m / 9 T = 4.44e-6 m³/C; n = 1/(eR_H) | yes |
| B-11, Topic 7 | n = 10¹⁸, μ = 10³ gives ρ ≈ 6 mΩ cm | 6.24 mΩ cm | 1/(1.602e-19·1e18·1e3) | yes |
| D-04 | σ_dc(5 K) ≈ 135 Ω⁻¹ cm⁻¹ | 135.1 | ω_p = 180 meV = 1452 cm⁻¹; σ = ω_p²/(60γ), γ = 260 cm⁻¹ | yes |
| D-04 | σ_dc(295 K) optical ≈ 0.16 kΩ⁻¹ cm⁻¹ | 0.163 | ω_p = 150 meV = 1210 cm⁻¹, γ = 150 cm⁻¹ | yes |
| B-02 | n/m* about 44 % larger at 5 K than 295 K | 1.44 | (180/150)² | yes |
| D-02 | 29 and 34.5 meV = 234 and 278 cm⁻¹ | 233.9, 278.3 | E/0.12398 meV per cm⁻¹ | yes |
| B-05 | μB ≈ 0.23 at 0.5 T | 0.229 | 0.4571 m²/Vs × 0.5 T | yes |
| C-06, Topic 2 | μ0M ≈ 1 T at 6 μB/f.u. | 1.02 T | a = 6.5 Å (assumed, stated as such), V = a³/4; M = 6·9.274e-24/V | yes (order of magnitude) |
| B-09 | g_J J μ_B B/k_B T ≈ 2 at 30 K, 9 T | 2.01 | 10·9.274e-24·9/(1.381e-23·30) | yes |
| D-11 | 18000 cm⁻¹ = 2.23 eV; 19500 cm⁻¹ = 2.4 eV; 3000 cm⁻¹ ≈ 0.4 eV | 2.23, 2.42, 0.37 | × 1.2398e-4 eV/cm⁻¹ | yes |
| A-08 | abs(θ_P)/T_N ≈ 6 | 6.4 | 14/2.2 | yes |
| D-02 note | DyPtSb ω_p about five times GdPtBi's 300 cm⁻¹ | 4.8 | 1452/300 | yes |

Values read from figures (e.g. ρ(2 K) ≈ 4.3 mΩ cm in Fig. 2(a); C2 values in Fig. S4(c)) were re-read on zoomed renderings of pages 4 and 15 (220 dpi).

## 3. Quotations

All 53 claim texts in `02_claims_registry.md` were compared by script with the paper's text (pdftotext in reading order, with 6-word sliding windows). 51 matched directly (C-04 and C-09 share the same sentence, split in this phase). D-09 differs only in rendering of superscripts (T³, ω_p²), which is a text-extraction effect. D-10 had "multi-band" where the PDF line break leaves the hyphenation ambiguous; it was changed to "multiband", the form the paper uses elsewhere. Every source quotation (C-001 to C-005, C-007, C-009) was compared with the opened text or abstract and is verbatim (C-004 preserves the source's own typo "reveled").

## 4. Consistency

claims.json was generated from the registry and the Phase 3 blocks, so its values equal the blocks by construction. A script compared the tier, verdict, severity and confidence of every claim in Appendix A of `06_synthesis.md` with claims.json: no differences. The verdict counts in the synthesis appendix were wrong at first (15 Partially Supported, 11 Unsupported) and were corrected to 16 and 10 to match the blocks. After the C-04 split and the severity corrections below, claims.json was regenerated and the comparison repeated: no differences; final counts 24 Supported, 16 Partially Supported, 10 Unsupported, 3 Contradicted (53 claims, 21 headline).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-09 (Contradicted, Critical; formerly part of C-04) | "C2 does change sign; the right axis of Fig. S4(c) is mislabelled." | yes: the polar plots in Fig. 3(b)-(g) independently show the larger lobe at θ = 90° at every field at 2 K, so C2 keeps its sign; Sec. IV also mentions only the four-fold reversal | none |
| C-06 / E-06 (two-fold AMR forbidden by symmetry) | "The geometry is the one in the caption (B in the (001) plane), so B passes through I and a two-fold component is natural." | yes, in C-01: the text and schematic give B ⊥ I, and at 2 K, 9 T an LMR-like value (about 5.5 mΩ cm from +27 % LMR) never appears in Fig. S4(a) (maximum about 4.65 mΩ cm), so the data favour B ⊥ I | none |
| C-06 / E-06 | "In the AFM state, magnetic domains break cubic symmetry." | yes: the two-fold component dominates at 4 K, above T_N, and at 2 K above 3 T, where the AFM state is suppressed | none |
| C-07 (Unsupported, Critical), B-07 ("in the AFM state") | "Short-range AFM correlations persist above T_N and above 3 T." | partly: the review notes the feature at 4 K and the heat-capacity phase boundary; short-range correlations would still be a magnetic-scattering explanation, which is the untested alternative | none; confidence kept Medium |
| B-09 (Unsupported, Critical; anomalous Hall) | "The multiband fits reproduce σ_xy well, and electron and hole pockets are expected from the calculations." | yes: a good σ_xy fit does not exclude an anomalous term; the 2 K parameters fail against ρ_xx (B-11); the verdict says multiband remains possible | none; confidence Medium |
| B-11 (Contradicted, Minor) | "ρ_xx at 2 K is reduced by the high-mobility electrons at zero field; the fit is to σ_xy over 0-9 T." | yes: at B = 0 the model's σ_xx is exactly eΣn_iμ_i, which must equal the measured value for the same crystal | none |
| E-01 (Major) | "We stated that the comparison should not be overinterpreted and showed GGA too." | partly: credited in E-01 and the synthesis; the Major severity stands because the abstract states the calculated result as a fact about the compound | none |
| D-10 (Major) | "We wrote that Dirac-like contributions cannot be excluded." | yes: the review reads "argue against" as "no evidence for" and keeps Partially Supported; Major follows the rubric rule for a headline claim that stands only in a narrower form | none |
| F-02 (Unsupported, Critical) | "Combining several probes gives a coherent picture even if each is ambiguous." | yes: each input (B-09, C-06, C-08, E-06) leaves the same ordinary alternative open, so combining them does not exclude it | none |

| C-06 (Unsupported, Critical) | "The coincidence of the C4 sign change and the MR minimum at 2 K is striking and unlikely to be accidental." | yes: at 4 K the MR minimum sits at the same field without any AMR sign change, and the field grid (2, 3, 4, 5, 7, 9 T) only locates either feature to about ±1 T | none |
| C-08 (Unsupported, Critical) | "Two independent transport probes show the same field, so a Fermi-surface change is the natural explanation." | yes: MR and AMR are both ρ_xx of the same crystal (the TMR is the θ = 0° cut of the AMR), so they are not independent, and no Fermi-surface probe was used | none |

Each Critical finding has a basis in the paper that anyone can check (figure and section locations in its Phase 3 block); none rests on an unverified source.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Original D-10 bundled two assertions (against Dirac; better described as narrow-gap semimetal or semiconductor-like) | Split into D-10 and D-12 (in Phase 3) | 02_claims_registry.md, 03_scrutiny/group_D.md | D-10, D-12 | no (new split) |
| 2 | D-10 quotation hyphenation "multi-band" | Changed to "multiband" | 02_claims_registry.md, 03_scrutiny/group_D.md, claims.json | D-10 | no |
| 3 | Synthesis verdict counts (15/11) | Corrected to 16 Partially Supported, 10 Unsupported | 06_synthesis.md | none | no |
| 4 | C-004 author initials added beyond the paper's reference text | Replaced with the paper's form (D. Rai, R. Thapa), which the Crossref record matches | citations.json | none | no |
| 5 | Registry claim count written as 40 at first | Corrected to 51, then 52 after the split | 02_claims_registry.md | none | no |

| 6 | C-04 bundled two assertions with different outcomes (C4 changes sign: true; C2 changes sign: contradicted by Fig. S4(c)), against the Phase 3 rule that such claims are split; the single Contradicted verdict misdescribed the C4 part | Split into C-04 (four-fold part, Supported) and C-09 (two-fold part, Contradicted); C-09 inherits the headline flag, since the abstract states it | 02_claims_registry.md, 03_scrutiny/group_C.md, 05_methods.md (ids), 06_synthesis.md, claims.json | C-04, C-09, C-06, C-07 (blocked-by) | yes: C-04 Contradicted to Supported (its C2 part now C-09, Contradicted) |
| 7 | Severity of six headline claims judged Unsupported or Contradicted (B-09, C-06, C-07, C-08, F-02, and the C2 part now C-09) was Major. The validator flagged this, but the change is made on the merits: the rubric defines Major as "the headline could survive in a narrower form" and Partially Supported as the verdict for a claim that holds in a narrower form. In Phase 3 the "strongest reading" of each of these claims was a description of the data with the claimed interpretation removed (e.g. B-09: the Hall effect is nonlinear, cause unknown; C-08: a field scale exists, origin unknown), which is not a narrower form of the claim but its absence. Each of these claims, as a headline claim, therefore does not stand, which the rubric rates Critical. The verdicts themselves were re-examined and kept: no narrower version of the multiband, electronic-structure or Fermi-surface interpretation is established by the data | Severity set to Critical; synthesis Sec. 3 reorganized (Critical K1-K4; Major M1-M3), Sec. 8 and 9 and Appendix A updated | 03_scrutiny/group_B.md, group_C.md, group_F.md, 06_synthesis.md, claims.json | B-09, C-06, C-07, C-08, C-09, F-02 | no (severity only) |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was found in error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-006 (McGuire and Potter): proposed as the benchmark for checklist item P-29; no verdict rests on it. The symmetry argument used in C-06, E-06 and Topic 2 is derived from the cubic point group and Onsager's relation in the review itself.
- C-008 (published version): used only for the bibliographic statement that a published version exists with no notice.
