# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole review, including this phase, was run in one agent, as SKILL.md allows. Checks were made against the paper and the source files, not from memory. Where possible, scripts recomputed the numbers and compared texts.
Web access: yes
Run resumed: no (fresh run; the output folder did not exist at start).

## 1. Sources

No source has the result error or could not open. Every C-id was reopened (or its saved text re-read) to confirm that the quotation is present and supports the statement attached to it. `scripts/verify_citations.py` was run on `citations.json`. Nine records match. C-005 shows a year "mismatch" only because arXiv:cond-mat/0412664 was posted in 2004, while the cited chapter is 1991; it is the same work. C-010 got an HTTP 429 on the second run and matched on the Phase 1 run.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (10 sources). Access: full text for C-003 and C-005; abstract for the other eight.

Paper references whose content was relied on by the paper but could not be read beyond the abstract (not review sources; listed in synthesis Appendix C): refs. 18, 5, 19, 28/29, 42.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | n2D = 6.0 × 10¹¹ cm⁻²; n3D = 3.0 × 10¹⁷ (t = 20 nm), 2.4 × 10¹⁷ (25 nm) | 6.00 × 10¹¹; 3.00 × 10¹⁷; 2.40 × 10¹⁷ | n2D = F e/h = 24.8 × 1.602e-19 / 6.626e-34 m⁻² | yes |
| B-03, C-04 | 3D sphere 7.0 × 10¹⁷ cm⁻³; kF ≈ 2.7 × 10⁸ m⁻¹; λF ≈ 23 nm | 6.99 × 10¹⁷; 2.745 × 10⁸; 22.9 nm | kF = (2eF/ħ)^½; n = kF³/3π² | yes |
| B-03 | as-grown F ≈ 16.5–18.5 T | 16.5 (50 nm), 18.5 (56 nm) | F = n3D t h/e with 8e16 cm⁻³ | yes |
| B-06 | μq(0.11 ps, 0.061 m0) = 3170; μq(11 ps) = 3.2 × 10⁵ cm²V⁻¹s⁻¹ | 3172; 3.17 × 10⁵ | μ = eτ/m | yes |
| B-05 | X/sinh X: 0.99 (2 K), 0.82 (10 K) at 8 T | 0.992, 0.818 | X = 2π²kBTm/(eħB) | yes |
| B-05 | (0.08 − 0.061)/0.01 ≈ 1.9 σ | 1.9 | — | yes |
| C-02 | resolution ≈ 4 T; phase shift ≈ 0.9 period at 0.167 T⁻¹; 0.7 at 0.127 T⁻¹; shifted maximum at 0.216 T⁻¹ | 4.2 T; 0.94; 0.71; 0.216 | 1/(0.35 − 0.11); ΔF × (1/B); 0.167 × 24.8 / 19.2 | yes |
| C-03 | 2D maximum would move 0.167 → 0.118 T⁻¹ | 0.118 | × cos 45° | yes |
| D-01 | F from two maxima ≈ 16.7 T; Landau maxima 10.8, 6.5 T | 16.7; 10.8, 6.48 | 1/(0.15 − 0.09); F/(n + ½) | yes |
| D-02 | 7.8 × 10¹⁶ (50 nm), 9.8 × 10¹⁶ (40 nm), sphere 3.7 × 10¹⁷ cm⁻³ | 7.83e16, 9.79e16, 3.69e17 | as B-03 with F = 16.2 T | yes |
| D-04 | μq(0.28 ps, 0.157 m0) = 3140; τq at 0.061 m0 ≈ 0.11 ps | 3137; 0.11 ps (from 3000 cm²/Vs) | μ = eτ/m | yes |
| E-02 | 12 at.% buffer sheet 1.3 × 10⁻³ S; wire layer 0.36–0.9 × 10⁻³ S; wire σ ≈ 120 Ω⁻¹cm⁻¹ | 1.26e-3; 3.6e-4 to 9.0e-4; 122.5 | σ × t; L/(R W t) | yes |
| E-03 | low-field structure ≈ 10 Ω ≈ 0.02 e²/h | 0.022 e²/h | δG = δR/R² with R = 3.4 kΩ, e²/h = 3.874e-5 S | yes |
| E-07 | rL(1 T) = 88 nm (8e16) / 146 nm (3.7e17); 13.5 nm at 6.5 T; 8–19 and 13–32 nm at 4.6–11 T | 87.7; 146.0; 13.5; 8.0–19.1; 13.3–31.7 | rL = ħ(3π²n)^⅓ / eB | yes |
| F-02 | 8.5 at.% buffer sheet 0.6 × 10⁻³ S; device sheet 0.9 × 10⁻³ S | 5.9e-4; 8.9e-4 | 20 Ω⁻¹cm⁻¹ × 294 nm; L/(R W) | yes |
| F-06 | kF·l ≈ 1.5–2.3 (1 valley), < 1 (4 valleys) | 1.46–2.32; 0.58–0.92 | kF = (3π²n/g)^⅓, τ = μm/e, l = ħkFτ/m, m = 0.08 m0, μ = 50 | yes |
| F-07 | lT = 79 nm (1.6 K), 28 nm (10 K) | 78.8; 27.6 | (ħD/kBT)^½, D = 13 and 10 cm²/s | yes |
| F-07 | lφ from Eq. 7 with δG = 0.04 × 2e²/h: 118 nm | 117.7 | N = (0.86/0.08)²/2; lφ = (LW/N)^½ | yes |
| F-07 | lT/√(LW) ≈ 0.088 | 0.0881 | 78.8 nm / √(0.8 μm²) | yes |
| F-09 | lφ(ACF) ≈ 96 nm at Bc = 0.45 T | 95.9 | (h/eBc)^½ | yes |
| F-10 | lT ∝ ≈T^-0.6 including D(T) | T^-0.57 | ½ ln(10/13) − ½ ln 6.25, over ln 6.25 | yes |
| F-12 | 0.01 e²/h implies lφ ≈ 15 nm | 14.7 | Eq. 7 | yes |
| Topic 6 | 0.34 mV, eV/kB ≈ 4 K (wire); 90 μV, ≈1 K (Hall bar) | 0.34 mV, 3.9 K; 90 μV, 1.04 K | I R; eV/kB | yes |

The script is at the scratchpad path /tmp/claude-0/s/800968566322/scratchpad/work/calc.py (not part of the review).

## 3. Quotations

All 50 claim texts in `02_claims_registry.md` were compared by script with the whitespace-normalized PDF text. 44 match exactly. Six differ only by line-break hyphenation in the extracted text ("three-/dimensional", "low-/density", "Hikami–/Larkin", "Fig./SI-2d", "38–/40", "Weak-/localization"); they were checked against the rendered pages and are verbatim. All claim quotations in the Phase 3 full-form blocks are identical to the registry texts (script check). Quotations from sources were checked against the fetched text: C-003 and C-005 against the downloaded PDFs, the rest against the OpenAlex abstracts or the nature.com preview.

## 4. Consistency

A script compared tier, verdict, severity and confidence for all 50 claims across the scrutiny blocks, the synthesis Appendix A and `claims.json`. It found no difference. `claims.json` was generated from the scrutiny files. Verdict counts agree: 10 Supported, 25 Partially Supported, 9 Unsupported, 4 Contradicted, 2 Cannot Evaluate.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-03 / E-04 (buffer mechanism) | In a four-terminal measurement, a buffer contacted only at the current leads redistributes current. The voltage probes on the n-layer then do not see Gtot = Gn + Gb, so the UCF could be diluted in a way WL is not. | Partly. The review notes current redistribution as possible but unmodelled. The same redistribution would also affect WL, which is visible. | none; kept Partially Supported / Unsupported at Medium confidence |
| E-04 | Lee and Stone (refs. 28–29) may discuss multichannel conductors in a way the abstract does not show. | yes: full text not read, confidence Medium | none |
| F-07 (UCF lφ) | The 2D thermal-averaging estimate is order-of-magnitude, and BvH warn their argument is exact only in 1D. The paper also mentions thermal averaging in Sec. 3.6. | yes: stated in F-07 and Appendix C. The paper mentions thermal averaging only for the T dependence, not in Eq. 7. | none; Unsupported at Medium confidence |
| F-02 (single channel) | The Hall density's T dependence could come from offsets or misalignment in Rxy rather than a second channel. | Partly. Symmetrization is not stated (Topic 6). But the monotonic trend in both n and μ, matching the buffer's T dependence, is the simpler reading. | Kept Contradicted at Medium confidence |
| C-02 (FFT shift) | The 45° trace has fewer usable periods, so its extrema are less reliable than its FFT peak. | yes: the two clearest extrema at 0.127 and 0.167 T⁻¹ sit at the same 1/B at every angle from 0° to 45° in Fig. 2e, and the shift implied by the FFT (≈0.7–0.9 period) would be visible even on a short trace | none |
| C-04 (3D) | Within 0–45° a constant frequency is what a 3D sphere gives; quasi-2D subbands would show more structure. | Partly. The review accepts consistency with a 3D pocket and keeps only "not excluded" for quasi-2D. | none; Partially Supported, Major |
| D-03 (Γ attribution) | The frequency matches the as-grown Γ frequency and is far below any L-valley frequency, so it must be the Γ pocket whatever the fitted mass. | yes: the strongest reading accepts the frequency argument and says the mass does not support it | none |
| D-01 | Reproduction in a second segment and a second wire rules out UCF, so two extrema suffice. | yes: credited in the strongest reading | none |
| G-02 / G-05 (confound) | Hall bars of 1 μm on high-Sn wafers would be wide compared with lφ and would not show UCF anyway, so wires were the right test there. | Partly. True for very wide bars, but the 1-μm low-Sn bars do show UCF, so a 1-μm high-Sn bar is the needed control. | none |
| F-06 | kF·l ≈ 2 is commonly treated as within HLN applicability in doped semiconductors. | yes: framed as "near its limit", not as invalid | none |
| B-05 | With the cyclotron mass of L electrons (larger than 0.08 m0) the separation is clearer. | yes, noted in B-05 | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 block first said the shift would be "more than one third of a period" | Recomputed: ≈0.9 of a period at 0.167 T⁻¹ (0.7 at 0.127 T⁻¹) | 03_scrutiny/group_C.md | C-02 | no |
| 2 | D-01 cyclotron-diameter range "16–60 nm" | Corrected to 16–45 nm from E-07 values | 03_scrutiny/group_D.md | D-01 | no |
| 3 | E-03 low-field structure "≈0.03 e²/h" | Corrected to ≈0.02 e²/h | 03_scrutiny/group_E.md, 06_synthesis.md | E-03 | no |
| 4 | Citation-verification line set to "partial" before Phase 7 | Set to "all": every cited source was opened and is confirmed (abstract or full text); abstract-only access noted in the synthesis | 06_synthesis.md, run.json | none | no |
| 5 | Placeholder "[C-not used]" in B-10 | Replaced with a statement that ref. 24 was not opened | 03_scrutiny/group_B.md | B-10 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked).

No tier, verdict or severity was changed in this phase.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none of the review's own sources. Eight of the ten (C-001, C-002, C-004, C-006 to C-010) were read only as abstracts. Statements about what those works contain beyond their abstracts are not made. The numbers the paper takes from its refs. 18 and 5 are unverified, as recorded in A-01, B-01, B-03, B-05 and Appendix C.
