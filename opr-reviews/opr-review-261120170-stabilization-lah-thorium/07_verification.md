# Verification log

Done in a fresh context: no. No sub-agent tool was available in this run (the tool list offered no agent-spawning tool), so the whole method, including this phase, ran in one agent, as SKILL.md allows. This log is therefore a self-check by the agent that wrote the review; the quotation and citation checks below were done by script against the source texts to reduce that bias.
Web access: yes

Run history: this run was interrupted once by a usage limit after Phase 4's reference files were written and before any Phase 3 group file existed. On resumption (2026-12-13) the folder was checked: `00_extraction.md`, `01_checklist_and_references.md`, `02_claims_registry.md` and the six `04_references/ref_*.md` files were complete (the registry ends with its reading list; each reference file ends with its citation id), so Phase 3 was started from group A, and Phases 5–7 followed. No finished phase was redone. The Phase 4 files were written before Phase 3 because Phase 3 says to read a reading-list reference before a verdict that turns on it.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Timofeev et al., Rev. Sci. Instrum. 73, 371 (2002) | abstract | could not open (full text closed; abstract does not address the practice it is cited for) | none | kept as unverified; checklist items P-56, P-57 marked "unverified judgement"; no verdict rests on it alone |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-014, C-015 (14 sources). All 15 records were re-checked with `scripts/verify_citations.py` on `citations.json` (15 matches, no notices). The quotations of C-001–C-004, C-006 and C-007 were matched by script against the fetched full texts; those of C-005 (published abstract), C-008–C-012, C-014, C-015 were taken from the OpenAlex abstract records read in this run.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06 | 1.69 K/T | 1.69 | (206 − 179) K / 16 T | yes |
| C-07 | ξ = 1.65 nm ↔ 121 T | 121 T | Φ0/(2π ξ²) = 2.068e-15/(2π × 2.72e-18) | yes |
| C-07 | ξ = 2.73 nm ↔ 44 T | 44.2 T | 2.068e-15/(2π × 7.45e-18) | yes |
| C-07 | linear Bc2(0) ≈ 125 T | 124.8 T | 206/1.65 | yes |
| C-07 | WHH ≈ 86 T, ξ ≈ 1.96 nm | 86.1 T; 1.96 nm | 0.69 × 206 / 1.65; √(Φ0/(2π × 86)) | yes |
| C-08 | Allen–Dynes Tc ≈ 175 K for λ = 2.45 | 175 K | (1075/1.2) exp[−1.04 × 3.45/(2.45 − 0.1 × 2.519)] = 895.8 × e^−1.632 | yes |
| B-02 | Scherrer ≈ 4.7 nm | 4.7 nm | 0.9 × 0.4134 Å / (0.45° = 0.00785 rad × cos 4°) | yes |
| E-03 | Tc in fit = 175 K | 175.3 K | 2 × 37 / (4.9 × 0.08617) | yes |
| E-03 | Jc with 2×7 µm² at Ic 0.36 A | 2.57e10 A/m² | 0.36 / 14e-12 | yes; differs from plotted 1.95e10 |
| E-03 | implied area ≈ 18 µm² | 18.5 µm² | 0.36 / 1.95e10 | yes |
| E-05 | VF = 4.8e5 m/s | 4.82e5 | π × (37 × 1.602e-22 J) × 2.73e-9 / 1.0546e-34 | yes |
| E-06 | Δ = 36.5 meV (ωlog 1075 K) | 36.5 | 3.53[1 + 12.5 (0.1628)² ln(3.071)] = 4.84; × 0.08617 × 175 / 2 | yes |
| E-06 | Δ = 40.9 meV (ωlog 707 K) | 40.9 | 3.53[1 + 12.5 (0.2475)² ln(2.02)] = 5.43; × 0.08617 × 175 / 2 | yes |
| E-09 | Bc1 = 166 G | 166 G | Φ0/(4π λ²) = 34.0 G; × (0.497 + ln 80 = 4.879) | yes |
| D-06 | Bp 0.18 / 0.25 T | 0.181 / 0.252 T | 200 G × 254/28; 400 G × 214/34 | yes |
| A-02 | ThH10 a(126 GPa) ≈ 5.20 Å | 5.20 Å | linear between 5.22 (120) and 5.18 (132) | yes |
| A-05 | ThH10 V/Th 34.8 Å³ (132 GPa), 33.4 (171 GPa) | 34.81, 33.38 | 139.24/4; 133.52/4 | yes |
| A-05 | LaH10 V/La 33.2 Å³ (150 GPa) | 33.20 | 132.80/4 | yes |
| F-03 | +14–24 K at ~100 GPa; +26 K at 123 GPa | as stated | 190–200 − 176; 216 − 190 | yes |
| F-07 | 2P at 138 GPa = 276 K; at 100 GPa = 200 K | as stated | 2 × P | yes |

## 3. Quotations

All 47 claim texts in `claims.json` were compared by script with `paper.txt` after normalizing whitespace, punctuation and citation brackets, each ellipsis-separated piece separately: all found. Locations were checked by hand against the page images for the headline claims (A-01–A-04, B-02, B-04, B-05, C-02, C-03, D-04, D-07, E-03, F-01, F-02). Quotations from the paper inside scrutiny blocks were drawn from the same text. No quotation was found non-verbatim or mislocated.

## 4. Consistency

Verdict, severity and confidence in `claims.json` were generated from the Phase 3 verdict blocks by script, and the synthesis Appendix A table was compared with `claims.json` by script: no difference. The registry's 47 ids match the 47 scrutiny blocks and the 47 claims.json entries. Headline flags match the registry.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| A-02 mixed sublattice | Tc of 190–216 K at 100–123 GPa cannot come from any known La–H or Th–H phase, so Th and La must share a lattice; precursor EDX shows La:Th ≈ 2:1 | yes, in A-02 (the Tc argument is accepted as showing a ternary phase; the ratio in the product is what remains unshown) | none |
| A-04 stabilization | fcc pattern persists to 93–95 GPa, 40 GPa below LaH10's limit | yes, in A-04 (accepted as direction; ThH10 alone survives to 85 GPa per C-006) | none |
| F-01 minimal suppression | 232 K vs 241–243 K for LaH10 at 136–138 GPa is ~4% | yes, in F-01 (accepted for the best cell; other cells and composition caveat) | none |
| C-03 232 K is cubic XH10 | Zero resistance in S1 and field shifts in other cells; XH9 has lower Tc (190 K step) | yes, in C-03 | none |
| D-04 two methods | Transport and RF both show transitions near 200 K at ~123 GPa and both shift in field | yes, in D-04 (accepted as consistent; not the same transition or sample) | none |
| D-05 XH16 at 253 K | The claim is explicitly preliminary ("possibly"); the RF feature appears in both the 50 MHz and the 2nd-harmonic channel; the paper cites weak R(T) signals | yes, in D-05: no field dependence of the 253 K feature is shown, the R(T) signals are at 238–240 K and 132–173 GPa, and the XH16 indexing is itself unsupported (B-05) | none; verdict kept Unsupported. Severity kept Major because the claim appears among the Conclusions; Minor would be defensible given the hedge, and this is noted here |
| D-07 83 K | Anomaly at the same temperature at four frequencies argues against noise | yes, in D-07 (accepted; still no field shift or phase identification) | none |
| E-03 gap | The paper says "within s-wave model" and treats λL as an upper bound; the gap agrees with Carbotte and with H3S | yes, in E-03 (consistency acknowledged; model conditions of C-004 not met) | none |
| B-04 phase mixture | Prototypes known from single-crystal Y–H work; volumes match DFT EOS | yes, in B-04 | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 05_methods close-out row P-19 first overstated what the captions of Fig. 3c and Fig. S24c say about the two figures; they describe the same DAC S3 measurement | Reworded | 05_methods.md | none | no |

No tier, verdict or severity was changed to satisfy the validator.

Final sweep: no source was marked as an error; C-013 (unverified) is used only as the benchmark of two checklist items and is labelled unverified wherever it appears (01, 03 group D, 05, 06).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (Timofeev et al. 2002), the benchmark for ad hoc checklist items P-56 (RF field shift at fixed frequency and a reference run) and P-57 (RF vs resistive Tc on the same sample); these are recorded as unverified judgement and are supporting, not sole, considerations in D-02, D-04 and Topic 5.

Validator: `validate_review.py` reports the folder valid (0 warnings). With `--posting` it flags one error: `00_extraction.md` reproduces the paper's abstract, so that file must not be posted publicly as is; the other files pass.
