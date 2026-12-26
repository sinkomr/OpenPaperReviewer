# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, Phase 7 included, was run by one agent, as SKILL.md allows. To reduce the effect of remembering the reasoning, every source was re-opened or re-queried by script, every quotation was compared mechanically with the source text, and every number was recomputed by code rather than from the earlier notes.
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Mai et al., PRL 136, 116704 (2026), the paper's [28] | metadata | could not open | n/a | kept as unverified; the review uses it only to say it was not read; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (12 sources). Records of all 13 checked with `scripts/verify_citations.py` on `citations.json`: 13 matches, no notices. Quotations of the 12 valid sources were compared with the downloaded full text (C-001, C-002, C-007, C-008), the Nature abstract page (C-010) or the OpenAlex abstract (others): all found; the C-001 quotation is split across a hyphenated line break and a two-column layout in the extracted text and was confirmed by eye. Notes: C-005 supports only the statement the review attaches to it (the abstract does not give the sign of the size effect); C-010 is abstract-level and the review marks the inversion-symmetry point as judgement.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-06, synthesis 3.1 | ρε/ρD (Fe85Mn15) ≈ 8.9×10⁻⁵ | 8.86×10⁻⁵ | 0.0567 / 640 | yes |
| E-06 | largest-ρε ratio, Fe85Mn15 ≈ 1.75×10⁻⁴ | 1.75×10⁻⁴ | 0.112 / 640 | yes |
| E-06 | Fe50Co50 ratio ≈ 1.2×10⁻⁴ (6 nm), 7.8×10⁻⁵ (10 nm) | 1.18×10⁻⁴; 7.75×10⁻⁵ | 0.047/400; 0.031/400 | yes |
| E-06 | stated ratio larger by 11× and ~25–40× | 11.3×; 25–39× | 1.0e-3/8.86e-5; 3.0e-3/(1.18e-4 to 7.75e-5) | yes |
| E-06 | ρD needed for 1.0×10⁻³: ≈ 57 μΩ·cm; for 3.0×10⁻³: ≈ 15 μΩ·cm | 56.7; 15.0 | 0.0567/1e-3; 0.045/3e-3 | yes |
| E-05 | σxx^dia = 40.3 and 64.5 e²/h for t = 10 nm | 40.33; 64.53 | (1e-6 cm / ρD) / 3.874046e-5 S | yes |
| E-07 | σoff from stated ratios ≈ 0.081, 0.39 e²/h | 0.0806; 0.387 | 2 × 1.0e-3 × 40.3; 2 × 3.0e-3 × 64.5 | yes |
| E-07, synthesis | σoff from own values ≈ 0.007, 0.015 e²/h | 0.0071; 0.0145 (0.015 with 0.047) | 2 × 8.86e-5 × 40.3; 2 × 1.12e-4 × 64.5 | yes |
| B-02 | cubic predictions 0, 0.047, −0.037, −0.084 μΩ·cm | 0; 0.0472; −0.0372; −0.0840 | Eqs. (2)–(3) with ρ1 = 0.0842, ρ2 = −0.0470, ρ3 = 0.0002, θ = 0°, 45° | yes |
| B-04 | residuals ≈ 0.057 in four panels | 0.057, 0.058, 0.057, 0.057 | data minus prediction read from Fig. 2 | yes (plot-reading precision) |
| C-02 table | ρε/ε 0.044–0.051 (Fe85Mn15) | 0.044–0.051 | ratios of plotted values | yes |
| C-02 | 1/t term at 40 nm ≈ 0.008 | 0.0084 | 0.112 × 3/40 | yes |

## 3. Quotations

All 35 claim texts in `claims.json` were compared in five-word chunks with the PDF text and the arXiv TeX source. Four chunks did not match mechanically only because the TeX uses \ref and \cite macros (A-02 "Fig. 4(c)", B-02 "Eq. (1)", B-07 "[26–28]", D-02 "ρ9 cos 2β"); each was checked by eye against the PDF and is verbatim. Subscripted names are written inline (Fe85Mn15, σxx^off), as stated at the head of the registry. Locations were checked against the page images.

## 4. Consistency

Verdict, severity and confidence of all 35 claims were compared between the Phase 3 blocks, Appendix A of the synthesis and `claims.json` (claims.json is generated from one table, and the scrutiny blocks and synthesis were checked against it line by line). No differences. Blocked-by: E-07 (E-06), F-02 (C-05), F-03 (E-01), identical in the scrutiny files and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-06 (Critical) | The ratios may have been computed with other ρε or ρD values (e.g. another thickness or a ρD in different units). | yes, in E-06: no stated ρε (max 0.112) or ρD gives 1.0×10⁻³ and 3.0×10⁻³ together; a factor-10 slip in ρD would fix only Fe85Mn15 and change σdia | none |
| E-07 (Critical) | Fig. S8 shows the model gives values of this order. | yes: S8 is not available, and agreement with values from inconsistent ratios cannot support the mechanism | none |
| E-01, F-03 (Critical) | The decoherence model reproduces the symmetry (only mz matters) and allows both signs; S7 contains the derivation. | yes, in E-01: symmetry and sign are accommodated by any uniaxial term; no distinctive prediction tested; the numerical link is inconsistent | none |
| C-05, F-02 (Major) | Near-proportionality of ρε to ε in Fe85Mn15 over a plateau, and vanishing ρε in relaxed Fe50Co50, are not what an interface term would give. | yes, in C-02 and C-05: credited (a pure 1/t term is disfavoured), which is why the verdict is Partially Supported, not Unsupported; a combination is not excluded and strain was not varied independently | none |
| D-03, B-09 (Major) | The extended theory is derived for strain, and [25] says Δρ1 ≈ 0 had not been observed. | yes, in B-06, B-09, D-03: the novelty of observing Δρ1 ≈ 0 is credited; the symmetry cannot identify which z-vector is responsible | none |
| F-01 (Major) | [C-001] concerns a semiconductor and mixes the term with cubic AMR; a pure term in metals is new. | yes, in B-06 and F-01: this narrower novelty is stated as the strongest reading | none |
| A-03 (Major) | Supplemental Note S4 gives the reference lattice constants. | yes: S4 was not supplied; the verdict says the absolute values are not established from what is available | none |
| B-07 (Major) | The size effect in Fe50Co50 may be small compared with the observed residual. | partly: no estimate is given in the paper; the verdict records that the exclusion argument does not apply there, not that the size effect explains the data | none |
| E-05 (Major) | ρD may be estimated from measured sheet resistance in S1. | yes: no resistivity or method is given in the available material | none |
| E-02 (Major) | Interfaces or strain gradients break inversion symmetry. | yes, in E-02: if so, the effect is interfacial, which bears on C-05; verdict is Cannot Evaluate | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Blocked-by listed for B-09 (B-08) and D-05 (D-04), although each fails on its own evidence | removed | 03_scrutiny/group_B.md, group_D.md | B-09, D-05 | no |
| 2 | Group E summary line miscounted | corrected to 2 S, 0 PS, 5 U, 1 C, 1 CE | 03_scrutiny/group_E.md | none | no |
| 3 | Absolute-value bars around ρε in the synthesis table broke the markdown table | reworded | 06_synthesis.md | C-03 | no |
| 4 | Reference deep-dive for [26] and [27] was in a file named ref_26_27.md | renamed ref_26.md (covers both) | 04_references/ | B-07 | no |

No tier, verdict or severity was changed in this phase.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (the paper's [28]), mentioned in B-07 and in `04_references/ref_26.md` only as not opened; no verdict rests on it.
