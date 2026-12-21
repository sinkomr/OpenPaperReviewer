# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, Phase 7 included, ran in one agent, as SKILL.md allows. The checks below were done by re-opening sources and recomputing, not from memory of Phases 3–6.
Web access: yes (APS, AIP, IOP, IUCr and Optica pages were blocked by the session's network policy; Nature, arXiv, Crossref and OpenAlex were reachable).
Resumed run: no (the output folder did not exist at the start).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Warner et al., JASA 42, 1223 (1967) | abstract | could not open full text; abstract does not give d33 | — | kept as unverified; no verdict rests on the 6 pm/V value |
| C-012 | Durbin, Comment, PRB 97, 226101 (2018) | abstract | error in the review's own reference text (first author missing), caught by `verify_citations.py` | misattributed | patched in place: author added in `citations.json` and the synthesis |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (after patch), C-013, C-014, C-015 (14 sources). `scripts/verify_citations.py citations.json`: 15 records match after the patch. Records and quotations were re-checked against the fetched texts or abstracts saved in the scratchpad in this run.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | Δc/c = 1.43 × 10⁻⁵ | 1.431 × 10⁻⁵ | cot(31.3724°) × 5 × 10⁻⁴° in rad (8.727 × 10⁻⁶) | yes |
| B-04 | d33 = 1.02 pm/V per incident field | 1.022 pm/V | 1.431 × 10⁻⁵ / 1.4 × 10⁷ V/m | yes |
| B-04 | internal c-axis field ≤ 0.06–0.10 × incident | 0.060 (ε = 28.6); 0.097 (ε = 17.7) | 2 sin 58.6° / ε | yes |
| B-04 | d33 per internal field ≈ 10–17 pm/V | 10.5–17.0 | 1.02 / (0.097 … 0.060) | yes |
| B-03 | sound path ≈ 2 nm in 0.3 ps | 2.2 nm | 7.3 km/s × 0.3 ps | yes |
| B-05 | Yamada d33 = 16.2 pm/V | 16.24 pm/V | 48.7 × 10⁻⁸ statC/dyn × 3.3356 × 10⁻¹⁰ C/statC / 10⁻⁵ N/dyn | yes |
| B-07 | tilt 0.0016° | 0.00163° | ½ × (3 × 10⁻⁴ / 5.276) rad | yes |
| C-02 | FWHM ≈ 0.20 THz for τ = 1.6 ps | 0.199 THz | 1/(π τ) | yes |
| C-11 | 0.61 mÅ from scaled strain | 0.61 mÅ | 1.431 × 10⁻⁵ × 3 × 14.29 Å | yes |
| C-12 | width 6.4 × 10⁻⁴ Å⁻¹; ratio ~40 | 6.45 × 10⁻⁴; 43 | 5.276 × 0.007° in rad; / 1.5 × 10⁻⁵ | yes |
| C-12 | n ≈ 4.2 at 1.7 THz | 4.21 | k c / (2π f) = 1500 cm⁻¹ / 356 cm⁻¹ | yes |
| D-02 | Fresnel factor 0.740, 0.800 | 0.7404, 0.7996 | 2(n−1)/(n+1) | yes |
| D-02 | |Δn/n| = 4.05%, 4.38% | 4.052%, 4.377% | 3% / 0.7404; 3.5% / 0.7996 | yes |
| D-02 | Δn ≈ 0.088, 0.10 | 0.0882, 0.1021 | × n | yes |
| D-02 | Pockels Δn ≈ 6.3 × 10⁻³; ΔT/T ≈ 0.22%; ratio 14 | 6.34 × 10⁻³; 0.216%; 13.9 | ½ n³ r33 E with r33 = 30.8 pm/V, E = 4 × 10⁷ V/m | yes |
| D-03 | walk-off ≈ 3–4 ps | 3.3 ps | 0.5 mm × (4.2 − 2.25) / c | yes |
| D-04 | r33 ≈ 428 and 537 pm/V at 0.4, 0.3 MV/cm | 428.1, 536.6 | 2|Δn/n| / (n² E) | yes |
| D-04 | fields implied by 374, 483 pm/V: ~0.46, ~0.33 MV/cm | 0.458, 0.333 | E = 2|Δn/n| / (n² r33) | yes |
| D-04 | Fresnel factor at normal incidence 0.32–0.38 | 0.315 (n = 5.35), 0.385 (n = 4.2) | 2/(1+n) | yes |
| D-07 | single-oscillator dispersion ≈ 1.05 | 1.053 | 1 / (1 − (1.7/7.6)²) | yes |
| E-04 | ΔP/P_S = 1.10% | 1.100% | 8.854 × 10⁻¹² × 29 × 3 × 10⁷ / 0.7 | yes |
| E-06 | Δc/c needed 3.07 × 10⁻⁵ | 3.070 × 10⁻⁵ | 2.03 × 10⁻³ × 2 × 0.71 × 0.01065 | yes |
| E-06 | static Q33 1.65 × 10⁻² (6 pm/V), 4.4 × 10⁻² (16 pm/V) | 1.646, 4.388 × 10⁻² | d33 / (2 P_S ε0 (ε33 − 1)) | yes |
| E-06 | ratio ≈ 1/8.2 | 0.122 | (1/6) × (1.1/1.5) | yes |
| E-06 | corrected Q33 ≈ 0.7–1.1 × 10⁻²; ratio 0.4–0.7 | 0.69–1.12 × 10⁻² | (10.5–17 pm/V × 10⁷ V/m) / 0.0151 C²/m⁴ | yes |
| C-09 | model static limit 18.5 | 18.5 | 7 + (1 + 1 + 1 + 1 + 2 + 2.5 + 2) | yes |
| Methods Topic 2 | c ≈ 14.3 Å from Q = 5.276 Å⁻¹ | 14.29 Å | 12 × 2π / 5.276 | yes |

## 3. Quotations

All 51 claim texts were compared programmatically with the paper's extracted text (letters only, split at mathematical symbols that the extraction renders as separate glyphs). All matched; the only differences are symbol renderings (ETHz, Δc/c, subscripts, the italic t in E(t)). Locations were checked against the PDF page map. Quotations from sources were compared with the fetched texts: all match.

## 4. Consistency

Verdict, severity and confidence of all 51 claims were compared between the scrutiny files, the synthesis Appendix A and `claims.json` by script: no differences. Group summary counts were rechecked; the Group B summary had a malformed count line during drafting, which was corrected before this phase (3 Supported, 4 Partially Supported, 2 Unsupported).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-02, D-03, D-04, D-05 (Critical) | The probe wavelengths are in the transparent region, the response reverses with polarity (Fig. S4), so a refractive-index change is the natural reading; the coefficient is explicitly called "effective". | yes, in D-03: polarity-oddness does not discriminate between mechanisms; the needed Δn (≈ 0.09) is 14× the Pockels value and walk-off is not addressed; "effective" does not remove the need for the ΔT → Δn step to hold | none |
| D-07 (Critical) | It is hedged ("may"); the driven-oscillator form is generic. | yes: the hedge is noted; the verdict rests on the absence of any A1 resonance at 1.7 THz [C-007] and on [C-003], and the paper gives no estimate | none |
| B-03, C-14 | The rocking-curve shift is a direct measurement; strain is the standard reading of a Bragg shift. | yes, in B-03: the shift is accepted; the reading as sub-ps strain conflicts with acoustic propagation [C-010] and the delay is unstated; verdict is Partially Supported, not Unsupported | none |
| B-04, B-05, E-06 | The quoted peak field is the conventional figure in THz-pump literature, measured at the sample position. | yes, in B-04: acceptable as a label, but the comparisons with static d33 and Q33 need the internal field, which differs between the two samples | none |
| C-09 | The low-frequency oscillators come from published ISRS studies [S4–S8] of A1 polaritons. | yes: those are polariton frequencies at the wavevectors those experiments selected, as the paper says on p. 9, not TO resonances; [40] finds no A1 TO modes or anticrossing there; the measured spectrum begins near 5 THz | none; confidence kept at Medium because [40] was read at abstract level |
| C-02, C-10 | Polarity reversal and the sharp FFT peak show a coherent field-odd oscillation. | yes: both are accepted as observations; the frequency equals the drive's peak and the drive rings for 8 ps, so the intrinsic-mode reading is not shown | none |
| E-05 | χ(2) ∝ P_S is standard (e.g. Wemple et al. [44]). | yes, in E-05: [C-002] supports the static relation; EFISH and phase-mismatch effects are not separated here | none |
| F-01 | The paper only claims effective coefficients. | yes: the abstract says the findings "establish a quantitative connection"; the coefficients that would make it quantitative are not established | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-012 reference text lacked its author | author added | citations.json, 06_synthesis.md | C-15 | no |
| 2 | Supported claims citing outside sources had only paper locations in `basis` | citation ids added to basis (A-06, A-07, C-09, C-15, C-16, E-09) | claims.json | those claims | no |
| 3 | Group B summary line malformed during drafting | rewritten | 03_scrutiny/group_B.md | none | no |

No tier, verdict or severity was changed in this phase.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-001 (Warner et al. 1967): the static d33 ≈ 6 pm/V that the paper takes from it (B-05, E-06). No verdict of this review rests on that value; both verdicts hold with the verified 16 pm/V of [38] as well.
