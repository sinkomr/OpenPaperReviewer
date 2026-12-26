# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, including this phase, ran in one agent, as SKILL.md allows. The checks below were done by re-opening the sources, re-reading the paper's figures and recomputing, but by the same agent that wrote the review.
Web access: yes

Run continuity: during Phase 2/3 the orchestrator sent a message that a usage limit had reset and asked the run to continue from saved files. On checking the output folder, `run.json`, `prompt.md`, `00_extraction.md`, `01_checklist_and_references.md` and `02_claims_registry.md` were complete (the registry ended with its reading list), and `03_scrutiny/` and `04_references/` were empty. The run continued from Phase 4/3 without redoing earlier phases. No phase output was lost or truncated.

## 1. Sources

No source had the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). All were opened in full text in this run; `scripts/verify_citations.py citations.json` reported 8 matches. C-007 is valid as cited by the review: the review states that it does not contain the ΔT value the paper attributes to it, and the full text confirms that.

The paper's own 22 identified references were also record-checked in Phase 1 (22 matches, no notices). Those not opened ([18], [33], [55]–[57], [63], [64], SM [2], [3]) are not cited as evidence anywhere in the review.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | τt ≈ 25.4 ps | 25.4 ps | 68.8 × 0.065 × 9.109e-31 / 1.602e-19 = 2.54e-11 s | yes |
| A-03 | ℏ/(2τq) = 0.62 meV | 0.621 meV | 6.582e-16 eV s / 1.06e-12 s | yes |
| A-03 | Dingle ratio 48.1 | 48.1 | 25.5 / 0.53 | yes |
| A-04 | kF = 9.84e7 m⁻¹ | 9.84e7 | √(2π × 1.54e15) | yes |
| A-04 | d = 35.2 nm | 35.2 nm | (1/(2 × 9.84e7)) × √48.1 = 5.08 nm × 6.94 | yes |
| A-04 | 2kF d ≈ 7 | 7.1 | 2 × 9.84e7 × 36e-9 | yes |
| B-06 | P = 9.1e-11 W | 9.14e-11 W | (1e-7)² × 9136 | yes |
| B-06 | Rxx = 9143 Ω | 9142.9 Ω | 1600 × 200/35 | yes |
| B-07 | 2ωτt = 5.69e-9 | 5.69e-9 | 2 × 2π × 17.77 × 25.5e-12 | yes |
| B-08 | B(ν = 8/3) = 2.39 T | 2.388 T | 1.54e15 × 4.1357e-15 / 2.6667 | yes |
| B-04 | R2ω(B = 0) ≈ 2.5e6 Ω/A | 2.47e6 | 2e-6 V / (9e-7 A)² | yes |
| C-05 | 0.35/5.71 = 0.061 | 0.0613 | 200/35 = 5.714 | yes |
| D-03 | µB ≈ 76–189 | 76.4–189.2 | 68.8 × 1.11; 68.8 × 2.75 | yes |
| D-03 | ℏωc ≈ 4.0 meV at 2.25 T | 4.01 meV | 1.0546e-34 × 1.602e-19 × 2.25 / (0.065 × 9.109e-31) = 6.42e-22 J | yes |
| D-03 | X(T) 0.92 → 0.36 | 0.918 → 0.361 | x = 2π²kBT/ℏωc = 0.721 (1.7 K), 2.715 (6.4 K); x/sinh x | yes |
| D-04 | slope 14.5e4 µm V⁻¹ mS⁻² = 14.5e10 µm V⁻¹ S⁻² | same | (3.1 − 0.2)/(0.32 − 0.12) = 14.5; 1 mS⁻² = 1e6 S⁻² | yes (read from figure) |
| D-04 | intercept at 1.11 T ≈ −1.9e4 µm/V | −1.95e4 | slope (1.95 − 0)/(1.6 − 0.8) = 2.44; 0 − 2.44 × 0.8 | yes |
| D-06 | zero crossing ≈ 0.8 T | 0.79 T | slope (17.7 − 2.9)/(2.75 − 1.11) = 9.02; 1.11 − 2.9/9.02 | yes |
| E-01 | ν at 1.6 and 2.1 T: 3.98, 3.03 | 3.98, 3.03 | 6.369/1.6; 6.369/2.1 | yes |
| Topic 2 | C ≈ 1.1e-3 F/m² | 1.12e-3 | [50e-9/(9 × 8.854e-12) + 36e-9/(15.5 × 8.854e-12)]⁻¹ = (627.5 + 262.3)⁻¹ | yes (assumed εr) |
| Topic 2 | δp ≈ 7e11 cm⁻² per V | 7.0e11 | 1.12e-3 / 1.602e-19 = 7.0e15 m⁻² | yes |
| Topic 2 | ∂ρ/∂p ≈ 1.9e-8 Ω cm² | 1.85e-8 | 400 / (0.14 × 1.54e11) | yes |
| Topic 2 | δρ ≈ 6.5 Ω; V2ω ≈ 4 µV | 6.5 Ω; 3.7 µV | 7e11 × 5e-4 × 1.85e-8; 1e-7 × 6.5 × 5.71 | yes (order of magnitude) |

## 3. Quotations

All 38 claim texts in `claims.json` were compared with the pdftotext output of the paper by normalized substring matching of every text segment of 12 or more letters. All matched except the sub/superscript notation (R2ω_xxx etc.), which the registry declares as its inline convention. Locations were checked against the PDF pages. The source quotations in `citations.json` were compared with the downloaded full texts.

## 4. Consistency

Verdict, severity and confidence for each claim were generated into `claims.json` directly from the Phase 3 blocks by script, and compared with Appendix A of the synthesis. No differences. Counts: 20 Supported, 7 Partially Supported, 10 Unsupported, 1 Contradicted.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-03 / D-05 (Critical) | The scaling law is used phenomenologically; σxx is only a variable to separate powers, and the kinetic theory of S6 covers finite B. | yes, in D-03: at finite B the powers of σxx no longer map to powers of τ (σxx ∝ 1/τ classically) and the T dependence is dominated by LL smearing; S6 gives no numbers to compare with Fig. 3. | none |
| D-04 | b and c might be small in absolute units even if the lines have offsets. | yes: the read intercepts equal or exceed each series' range (Fig. 3e), so they are not small relative to the signal. | none |
| E-02 | Within the model, the energy derivative is non-zero only because of the out-of-plane spin texture, so the π/2 phase does imply it. | yes: the phase follows from the derivative structure regardless of what makes it non-zero; other derivative mechanisms [C-001] give the same phase. | none |
| Gate-capacitive alternative | The control sequence (frequency, probe pairs, reversal) would catch an extrinsic effect. | yes, in B-05 and Topic 2: none of those controls changes the gate coupling, and the sign change under combined drive-and-probe reversal is ambiguous. The estimate rests on assumed εr and drive grounding; it is used only as an untested alternative, not as a basis for Contradicted or Critical. | none |
| C-04 / C-06 | Identical geometry and the same heterostructure make a crystal-orientation effect the natural reading. | yes: the paper's own λ is device-specific, and one device per orientation cannot separate the two. | none |
| B-08 | The arrows are at the expected ν = 8/3 field on both field signs. | yes: acknowledged (2.39 T computed); position alone does not establish a fractional state in a derivative signal. | none |
| F-01 | Fig. 4 reproduces the strongest features and the correct magnitudes. | yes: credited in the strongest reading; the verdict is Partially Supported, not Unsupported. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | X(T) at 1.7 K first written as ≈ 0.85 | recomputed 0.918 → written ≈ 0.92; x = 0.72 | 03_scrutiny/group_D.md | D-03 | no |
| 2 | C-04 listed C-03 under blocked-by, though C-04 fails on its own evidence | blocked-by removed | 03_scrutiny/group_C.md | C-04 | no |
| 3 | Group A cited two of the paper's references as context without opening them | sentences removed | 03_scrutiny/group_A.md | A-02, A-03 | no |
| 4 | Methods close-out cells mixed answers with comments | answers set to the template's values, comments moved to the last column | 05_methods.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was so marked), and no outside source is cited as evidence without a C-id.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The reviewer-assumed dielectric constants in Methods Topic 2 (Al2O3 εr ≈ 9, SiGe εr ≈ 15.5) are not from a verified source; the order-of-magnitude estimate that uses them is labelled as such, and no verdict rests on it.

No tier, verdict or severity was changed to satisfy the validator.
