# Verification log

Done in a fresh context: no. This run had no tool for spawning sub-agents, so every phase, including this one, was run by the same agent (SKILL.md allows a single-agent run). To compensate, sources were re-opened and numbers recomputed from the paper rather than from earlier notes.
Web access: yes
Resumed run: no (the output folder did not exist at start). A message from the orchestrating session arrived after Phase 7 was finished. It said a usage-limit interruption had happened and asked the run to continue from Phase 4 using the saved files. When it arrived, every phase file (00 to 07, all five 04_references files, claims.json and citations.json) was already written and the validator had passed. So no phase was redone and nothing was changed except this note.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Ivády et al. 2020 | metadata | could not open (not attempted beyond record) | none | kept as unverified; B-04 does not rest on it |
| C-007 | Martin et al. 2023 | metadata | could not open (not attempted beyond record) | none | kept as unverified; E-02 rests on the paper's figures |
| C-008 | Nakamura et al. 2026 | metadata | could not open (not attempted beyond record) | none | kept as unverified; F-02 rests on the paper's reasoning |
| C-009 | Sadi et al. 2026 | metadata | could not open (not attempted beyond record) | none | kept as unverified; F-02 rests on the paper's reasoning |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources; all opened in full text this run; records re-checked with `scripts/verify_citations.py` on `citations.json`: 9 of 9 match, no notices). The quotations in `citations.json` were compared with the stored full texts (Nature HTML for C-001 and C-004; arXiv PDFs for C-002, C-003, C-005).

Paper's reference list: 74 records checked with `verify_citations.py` (all match; no notices).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| group_D, D-01 | H3 68.6 ppm | 68.6 | 1/210 − 1/850 = 3.585e-3 ns^-1; ρ̃ = 6500 × 3.585e-3 = 23.3; /0.34 = 68.6 | yes |
| group_D, D-01 | M3 26.5 ppm | 26.5 | 1/390 − 1/850 = 1.388e-3; ×6500 = 9.02; /0.34 = 26.5 | yes |
| group_D | spacing 5.2 nm at 68 ppm | 5.2 | hBN 2.1 g/cm³ / 24.8 g/mol × 6.02e23 × 2 = 1.02e23 atoms/cm³; ×68e-6 = 6.9e18; (6.9e18)^(-1/3) = 5.25e-7 cm | yes |
| group_D | spacing 7.1 nm at 27 ppm | 7.1 | 1.02e23 × 27e-6 = 2.75e18; ^(-1/3) = 7.1e-7 cm | yes |
| group_C, group_D | ~3 nm at 320 ppm | 3.05 | 1.02e23 × 3.2e-4 = 3.26e19; ^(-1/3) = 3.13e-7 cm (3.05 with 1.1e23) | yes (~3 nm) |
| group_C | H2 interaction share ~45% | 45% | T_int = 1/(1/470 − 1/850) = 1051 ns; 470/1051 = 0.45 | yes |
| group_C | H3 interaction share ~75% | 75% | T_int = 1/(1/210 − 1/850) = 279 ns; 210/279 = 0.75 | yes |
| group_C | M3 T_int ≈ 720 ns | 722 | 1/(1/390 − 1/850) | yes |
| group_C | 0.69 vs 0.83 is ~2.3 σ | 2.33 | (0.83 − 0.69)/0.06 | yes |
| group_D, D-05 | without nuclear term H3 91 ppm, M3 49 ppm; factors 1.3, 1.8 | 91.0, 49.0; 1.33, 1.85 | 6500/210/0.34 = 91.0; 6500/390/0.34 = 49.0; 91/68.6; 49/26.5 | yes |
| group_B, B-03 | mediated coupling ~70 kHz | 73 kHz | (15.9 MHz)² / 3480 MHz = 0.073 MHz | yes |
| group_A, A-02 | implied flux ~3.9e12 | 3.9e12 | 1.4e16 / 3600 s; 8.4e17 / 216000 s | yes |
| group_E, E-01 | Wτ ≈ 5.5 rad | 5.50 | 2π × 25e6 × 35e-9 | yes |
| group_A, A-01 | ~9 layers | 9.0 | 3 nm / 0.333 nm | yes |
| group_E, E-04 | C1·C2 late ≈ 0.06; C3 factor ~3-6 | 0.06; 2-6 | C1 ≈ 0.15/0.5 = 0.3 (L3 C^ZZ plateau / L3 envelope); × H3 envelope 0.2 = 0.06; H3 C^ZZ 0.01-0.02 → C3 ≈ 0.17-0.33 | yes (approximate, read from figures) |

Values read from figures (Fig. 3, SM Figs. 13, 16, 17) are approximate, from page renders at 100-250 dpi; this is stated in the review.

## 3. Quotations

All 36 claim texts in `claims.json` were compared with the paper's extracted text by a normalised word-run search; all matched (C-04 spans a page break in the text extraction, verified by eye). Paper quotations inside scrutiny blocks ("are both important in our two-dimensional interacting ensemble", "additional dynamic noise sources", "Additional differences may arise from the numerical methods", "approximately 10^12") were found verbatim. Locations were checked against the rendered pages.

## 4. Consistency

Verdict, severity and confidence for all 36 claims were generated into `claims.json` directly from the Phase 3 files and compared with the Appendix A table of `06_synthesis.md`; no differences. Verdict counts: 18 Supported, 16 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-05 | Two independent models give the right scale, and the DROID null excludes a dipolar limit. | yes, in B-05 strongest reading (diagnostic failure accepted; mechanism not tested) | none |
| C-02 | The SM DTWA checks the stretch power independently of Ref. [19]. | yes: the DTWA gives 0.53 (H2) and 0.67 (M2), not uniformly 2/3 | none |
| C-05 | 0.69 lies between the interaction-only (0.53) and total (0.83) predictions; total T2 0.41 µs matches 0.47 µs; "consistent with" is qualitative. | yes: the qualitative crossover is credited; the wording "consistent with 2/3" and "governed by" is what fails | none |
| C-07 | "Dominated" means relative to the dilute, nuclear-limited samples. | yes: rate decomposition (~45%) and the SM's own "both important" statement | none |
| D-01 | The E-splitting analysis with a low donor fraction, consistent with reported charge fractions, supports the densities. | yes: the ratio was chosen to match, so it is not independent | none |
| E-02 | H3's stronger dynamic noise is included in the model as C2. | partly; added in E-02 that the claim as written is about L3 and that H2 has no such measurement | none |
| E-04 | C1·C2 reproduces L3, C1·C2·C3 reproduces H3, with no fitted parameter: that is the distinction. | yes, credited in E-04 and E-11 strongest readings | none |
| E-07 | DTWA with modelled extrinsic decay reproduces H2 and H3 (Fig. 3d). | yes: which C2 was used for H2 is not reported, and there are no error bars | none |
| E-11 | No free parameters. | yes, credited | none |
| F-01 | Outlook language. | yes; blocked by C-07, E-07 | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-05 marked headline although the abstract and title do not mention diffusion | headline set to no | 02_claims_registry.md, 03_scrutiny/group_E.md, claims.json | E-05 | no |
| 2 | A-02 registry text joined two quotations | replaced by one continuous verbatim sentence | 02_claims_registry.md, claims.json | A-02 | no |
| 3 | Some scrutiny blocks mentioned paper references not opened without a citation id | given citation ids C-006 to C-009 as unverified, or the mention removed | group_B.md, group_E.md, group_F.md, citations.json | B-04, E-02, F-02, F-03 | no |
| 4 | B-04 alternatives listed a vaguely described limit | reworded to name static pulse errors | group_B.md | B-04 | no |
| 5 | Claim count in registry header (34) did not match the 36 entries | corrected | 02_claims_registry.md | none | no |

No tier, verdict or severity was changed to satisfy the validator.

Final sweep: no source has the result "error"; the unverified sources C-006 to C-009 carry no verdict.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (source of hyperfine tensors used by the paper, mentioned in B-04), C-007 (spin-locking method source, mentioned in E-02), C-008 and C-009 (pulse-engineering works, mentioned in F-02). No verdict rests on any of them.
