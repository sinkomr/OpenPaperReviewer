# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, including this phase, ran in one agent. To compensate, the checks below were scripted where possible (quotations against the paper's text, verdict consistency across files, citation records) rather than done from memory.
Web access: yes

## 1. Sources

`scripts/verify_citations.py citations.json`: 14 of 14 records match; no correction or retraction notice reported.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Zeldov et al., Nature 375, 373 (1995) | metadata | could not open | — | Kept as unverified; F-05 Cannot Evaluate; D-06 not judged on it; α = 1.55 flagged unverified |
| C-004 | Zhang et al., RSC Adv. 13, 25797 (2023) | abstract | could not open (full text host unreachable; abstract lacks the ratio) | — | Unverified; E-07 judged on C-002, C-003 |
| C-007 | Palstra et al., PRB 41, 6621 (1990) | abstract | could not open (abstract lacks values) | — | Unverified; F-06 judged on C-010, C-011 |
| C-008 | Zeljkovic et al., Science 337, 320 (2012) | abstract | could not open (abstract lacks spacing) | — | Unverified; F-03 Cannot Evaluate |
| C-014 | Anderson and Kim, RMP 36, 39 (1964) | abstract | could not open (abstract lacks Γ0) | — | Unverified; F-04 not judged negative on it |

Valid: C-002, C-003, C-005, C-006, C-009, C-010, C-011, C-012, C-013 (9 sources). Each was re-read against the statement the review attaches to it: C-002 (TKT ≈ 89.5 K, Tc ≈ 91.21 K), C-003 (Tc − TKT ≈ 2 K), C-005 (linear field dependence of the Γ1 peak; T1 unchanged across vortices at low T), C-006 (noise ∝ nv ∝ H for dilute diffusing vortices), C-009 (abrupt loss of vortex contrast at melting), C-010 (A = 1740 K and 890 K), C-011 (≈0.2 eV in BSCCO), C-012 (thermally generated vortices set τ above Tc), C-013 (Lorentzian noise with a sharp onset below Tp).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | Φ0 = 20.678 G·µm² | 20.678 | h/2e = 6.62607015e-34 / (2 × 1.602176634e-19) = 2.067834e-15 Wb; × 1e16 G·µm²/Wb | yes |
| B-02, synthesis §2 | a0 = 4.887/√B µm | 4.887 | √(2 × 20.678/√3) = √23.877 = 4.886 | yes |
| B-02 | a0(0.30) = 1.47 µm; a0(0.17) = 0.83 µm | 1.466; 0.831 | 4.886 × 0.30; 4.886 × 0.17 | yes |
| D-01 | a0 at 15 G = 1.26 µm | 1.262 | 4.886/√15 = 4.886/3.873 | yes |
| D-05, synthesis 3.2(b) | C2/C1 = 10^3.02 | 10^3.02 | 11.93 − 8.91 = 3.02 | yes |
| D-06 | T*(13 G) = 88.5 K; T*(129 G) = 69.6 K | 88.51; 69.65 | (13/1044)^(1/1.55) = e^(−4.386/1.55) = 0.0590 → 94.06 × 0.941; (129/1044)^0.645 = e^(−2.091 × 0.645) = 0.2595 → 94.06 × 0.7405 | yes (Table I gives 69.5 K for 129.1 G) |
| D-07, §4 | T*(17.6 G) ≈ 87 K for Figs. 3-4 sample | 87.3 | (17.6/1044) = 0.01686; ln = −4.083; /1.55 = −2.634; e^ = 0.0718; 94.06 × 0.928 | yes |
| E-07 | TBKT/Tc = 0.958; 0.945 | 0.958; 0.945 | 91.4/95.39; 91.4/96.75 | yes |
| E-07 | [C-002] ratio 0.981; [C-003] 0.977 | 0.981; 0.977 | 89.5/91.21; 84/86 | yes |
| E-07 | Tc − TBKT ≈ 4.0 K | 3.99 | 95.39 − 91.4 | yes |
| F-01 | ν = 331; χ² ≈ 391; J/ν = 0.70 | 331; 390.6; 0.700 | 353 − 22; 1.18 × 331; 231.7/331 | yes |
| F-06 | transport barrier at 0.01 T: 8,900-17,400 K; 14-28 × U0 | 8,900-17,400; 14.3-27.9 | A/√0.01 = 10A with A = 890, 1740 K; /624 | yes |
| F-06 | 0.2 eV ≈ 2,300 K; ≈3.7 × U0 | 2,321; 3.72 | 0.2/8.617e-5; 2321/624 | yes |
| Topic 1 | ≈7.5 kW cm⁻² | 7,500 W cm⁻² | 0.030 W / (20e-4 cm)² = 0.030/4e-6 | yes |
| 00_extraction Q-11 | ~160 unit cells, ~330 bilayers in 500 nm | 163; 326 | 500/3.07; × 2 | yes |
| E-03 | shift ≈ 7-9 K | 7 (data, 94 → 87 K); 9 (model, Ext. Data Fig. 12b 93.5 → 84.5 K) | read from plots | yes, within plot-reading error |

## 3. Quotations

All 44 claim texts in `claims.json` were compared by script with the paper's extracted text (letters and digits only, ellipsis segments matched separately). 40 matched directly. Four did not match the extraction because of layout and were checked against the rendered PDF: B-03 (h/2e is set as a fraction), D-02 and F-05 (sentences cross a page break with a page number), F-04 (10⁹ extracted as "109"). All four are verbatim. Quotations of sources in `citations.json` were compared with the downloaded texts or abstracts; the C-002 quote in `04_references/ref_51.md` was first written as a condensation of two passages and was replaced by the verbatim sentence (correction 1).

## 4. Consistency

A script compared verdict, severity and confidence for every claim between the scrutiny blocks, the synthesis Appendix A and `claims.json`: no differences. The F-05 headline flag was changed in Phase 3 and the registry, `claims.json` and the synthesis table agree.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-01 (χ² and weighting) | The reduced χ² may have been computed with Γ2 residuals normalized by a fitted noise scale, or over Γ1 only; J in Table IV may be a differently normalized objective. | yes, in F-01: the paper states neither; the verdict rests also on missing residuals, correlations and sensitivity | none |
| D-04 (two bands, one process) | Γ1 at GHz sees only the fastest hops, so a single effective barrier suffices there; amplitude conversions to Γ1 and Γ2 differ by NV physics. | yes, in D-04 and D-05: a single distribution would give that automatically, and conversion factors are computable, not free | none |
| D-09 (jitter) | The cutoff is physically the melting line, so imposing it is justified; extra drag from dense pinning is expected. | yes, in D-09: accepted as plausible; verdict rests on untested alternatives | none |
| E-02 (delocalized channel) | The quantitative argument is Table IV (field-induced vortices cannot produce the peak), not the inset. | yes, in E-02 strongest reading, which includes E-05 | none |
| E-04 (alternatives) | A zero-field peak exists, so any mechanism tied to field-induced vortices is excluded. | yes, in E-04: excludes vortex diffusion as the sole source, not a combination with a zero-field mechanism as in [29] | none |
| E-07 (TBKT/Tc) | Tc definitions differ between methods; within that spread 0.96 is consistent. | yes, in E-07 Alternatives; the verdict also rests on model dependence the paper itself acknowledges | none |
| F-07 (phase diagram) | Fig. 5b is a summary; the key boundary is the solid-liquid line. | yes, in F-07: the claim names the upper boundary explicitly | none |
| G-01 | Follows from the above replies. | yes | none |

No verdict was lowered.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Weyeneth quote in ref_51.md condensed two passages | Replaced by the verbatim sentence | 04_references/ref_51.md | E-07 | no |
| 2 | A-03 called the [C-002] crystal's Tc "optimal"; the source does not say it is optimally doped | Reworded to "bulk crystals ... Tc ≈ 91.2 K" | 03_scrutiny/group_A.md | A-03 | no |
| 3 | E-03, E-07, E-08 listed blocked-by although each also fails on its own evidence | Blocked-by removed | 03_scrutiny/group_E.md | E-03, E-07, E-08 | no |
| 4 | F-05 marked headline though not in the abstract or stated conclusions | Headline set to no | 02_claims_registry.md, claims.json | F-05 | no |

Final sweep: no source is marked as an error; the five unverified sources (C-001, C-004, C-007, C-008, C-014) carry no Contradicted verdict or Critical severity.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-001 ([8]): F-05 (Cannot Evaluate); the attribution of α = 1.55 and the melting-line form in D-06.
- C-004 ([49]): none (E-07 rests on C-002, C-003).
- C-007 ([13]): none (F-06 rests on C-010, C-011 and the absence of quoted values).
- C-008 ([53]): F-03 (Cannot Evaluate).
- C-014 ([7]): F-04, only for the theoretical comparison, which is reported as not checkable.
