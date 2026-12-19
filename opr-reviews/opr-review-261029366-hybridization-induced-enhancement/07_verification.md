# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, Phase 7 included, was run by one agent, as SKILL.md allows. The checks below were done against the files and the fetched sources, not from memory. They are still not independent of the reasoning that produced the review.
Web access: yes

Run history: the orchestrating session sent a message during Phase 1 (while references were being looked up). It said the usage limit had reset and asked that the review continue from where it stopped and that the interruption be noted here. This agent had not in fact stopped. No phase files existed apart from the started `run.json` and `prompt.md`, nothing was redone, and the run went on from the reference lookup. The output folder did not exist at the start, so this was not a resumed run in the SKILL.md sense.

## 1. Sources

All ten sources were run through `scripts/verify_citations.py` (`citations.json`): 10 records match. The supporting quotations of C-001 to C-007 were matched string-for-string against the texts fetched in this run.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Yang et al., PRB 113, 155128 (2026) [27] | metadata | could not open | none | kept as unverified; D-11 confidence Low |
| C-009 | Yin et al., CPL 38, 127401 (2021) [42] | metadata | could not open | none | kept as unverified; mobility half of B-07 left unverified |
| C-010 | Brüning et al., PRB 82, 125115 (2010) [54] | metadata | could not open | none | kept as unverified; C-11 Partially Supported partly on this basis |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). C-003, C-004, C-005 and C-007 were read as arXiv preprints of the published works. For C-007 the preprint's title differs from the published title; the record and authors match.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04 | γ0 = 1.51 mJ/mol K², m* = 59.8 m0 | 1.506, 59.76 | kF = (3π²·1.3e26)^(1/3) = 1.567e9 m⁻¹; N = m0kF/(π²ħ²) = 1.30e46 J⁻¹m⁻³; γ0 = (π²/3)kB²N·306.6e-30·NA | yes |
| D-05 | EF = 18.1 K, 35.0 K | 18.10, 35.03 | ħ²kF²/(2m0kB) = 1086 K; /60; ×(3.5/1.3)^(2/3) | yes |
| C-04 | SN0 = −4.0 (20 K), −4.5 (30 K) µV/K | −4.05, −4.49 | Eqs. (2,3), r = 0, numerical Fermi integrals, n = 3.5e20, 5.5e20 cm⁻³ | yes |
| C-05 | SN* = −180 µV/K, η = 1.16 | −180.0, 1.158 | same, mb = 60 m0 | yes |
| C-06 | ΘD ≈ 186 K from slope; β = 3.99e-3; vs = 1782 m/s | 186.5; 3.991e-3; 1782 | β = 12π⁴·13·8.314/(5·185³); slope (0.48−0.09)/100 from inset; vs = ΘD(kB/ħ)(6π²·13/V)^(−1/3) | yes |
| C-07 | q/2kF = 0.34, 0.44, 0.20, 0.047 | 0.337, 0.435, 0.197, 0.047 | q = kBT/(ħvs); kF from n(T) read from Fig. 1(e) | yes |
| C-07 | window 18.5–37 K | 18.5, 37 | 185/10, 185/5 | yes |
| C-09 | ℓph ≈ 0.024 µm (80 K), 0.16 µm (20 K), vs ~0.06, ~0.35 in Fig. 2(d) | 0.024, 0.161 | 3κph/((Cp−γT)/Vm · vs), Vm = 1.846e-4 m³/mol; κph 14.5, 12; Cp 195, 25 (read from Fig. 2) | yes (ratio ~2.3 to plotted; reading uncertainty ~10%) |
| C-11 | gµBB = 1.04 meV | 1.042 | 2 × 9.274e-24 J/T × 9 T / e | yes |
| D-08 | ν/T = 0.024; 283µ/EF = 0.039 | 0.0244; 0.0393 | (4.4/9)/20; 283 × 0.005/36 | yes |
| D-09 | normalized ν vs Eq. (5): 0.93/0.98, 0.68/0.60, 0.35/0.34, 0.24/0.16, 0.07/0.05 | 0.933/0.979, 0.675/0.599, 0.352/0.338, 0.235/0.161, 0.067/0.050 | (Syx/9 − ν*)/ν0 with Syx read from Fig. 3(b); (1−x)^1.5(1+ln(1/x)), x = T/80 | yes |
| B-03 | ρ = 2.00, 1.54, 0.98, 0.52, 0.51, 0.58 mΩ cm at 2, 10, 20, 70, 100, 200 K | 1.999, 1.544, 0.979, 0.515, 0.506, 0.578 | Eq. (1) with quoted parameters, Teff = √(T²+2.3²) | yes |
| B-03 | 100–200 K slope ~6e-4 vs A = 1.2e-3 | ~6e-4 | (0.565−0.505)/100 read from inset; Eq. (1) gives 0.578−0.506 = 0.072/100 = 7.2e-4 | yes (order) |
| B-07 | density ratio ~16 | 16.2 | 2.1e21/1.3e20 | yes |
| D-04, M2 | bare-mass EF ~60× larger | 60 | EF ∝ 1/m | yes |
| D-06 | factor ~2 below 20 K, ~20 at 70 K | 7/4.4 = 1.6; 4.6/3.0 = 1.5; 1.5/0.8 = 1.9; 4.8/0.25 = 19 | values read from Fig. 3(b) | yes |

Scripts: `/tmp/claude-0/s/800968566322/scratchpad/work/2610.29366v1/scripts/calc.py` (outside the repository).

## 3. Quotations

All 41 claim texts in the registry were compared with the paper's text by a normalized string search, with each ellipsis-separated part checked. 31 matched directly. The other 10 (A-05, B-01, B-02, B-03, C-04, C-05, D-02, D-06, D-07, and part of C-08) were checked by hand. They fail the automatic search only because of PDF-extraction artefacts: page breaks inside a sentence, line-end hyphens dropped ("hightemperature", "lowtemperature"), the Ohm sign (U+2126) against Ω, and sub/superscripts split across lines (SN∗, Syx sc). All are verbatim and correctly located. All claim texts are within the 60-word limit (longest: B-03, 53 words). The source quotations in `citations.json` were each found verbatim in the fetched text and are at most 32 words.

## 4. Consistency

`claims.json` was generated from the verdict blocks in `03_scrutiny/`. Verdict, severity and confidence for all 41 claims were compared with Appendix A of the synthesis: no differences. Totals: 25 Supported, 13 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-03, F-01 (M1): hybridization not separated from magnetic onset | "We say the physics is intertwined (p1); 'hybridization-induced' refers to the whole correlated state that ARPES shows to become coherent at TF, which includes the magnetic correlations." | yes, in F-01 and C-03 | none. That reading is the "strongest reading" the review accepts, and it is why these claims are Major and not Critical. The title and abstract still assign the cause to hybridization specifically ("reveal"), which the data do not separate. |
| D-03: Nernst at 30–80 K not phonon drag | "Above ΘD/5 phonon drag is suppressed; the 30–80 K signal is therefore electronic." | yes, in D-03 | none. The review accepts a likely electronic origin (strongest reading) and finds only the specific hybridization link and the multiband/magnetic alternatives untested. |
| D-04, D-07 (M2): one-band m* | "m* = 60 m0 agrees with [26] and with the large γ, and we flag the large uncertainties ourselves (p4, p6)." | yes, in D-04 | none. The review notes that [26] reaches 60 from different γ and n, and that the qualitative conclusion follows from the m* choice. The authors' own caveats are credited in Section 2 and D-06. |
| D-10: T* tied to coherence | "T* = 80 K agrees with ARPES within the crossover width, as Yang found for CeCu2Si2 and CeRu2Si2." | yes, in D-10 | none. The review notes T* equals the µSR magnetic onset (80 K) at least as well. |
| F-02: platform claim | "The paper shows that thermoelectric probes are sensitive to the coherence crossover; that is what 'platform' means." | yes, in F-02 | none. Kept Partially Supported, because "Kondo physics" specificity depends on F-01. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The synthesis skipped section 5 | Added "5. Concerns raised at intake: not applicable" | 06_synthesis.md | none | no |
| 2 | prompt.md first gave Phase 2 as the phase in which the orchestrator's message arrived | Corrected to Phase 1 | prompt.md | none | no |

Final sweep: no source has an error result, so there is no source marked as an error to remove. The three unverified sources (C-008, C-009, C-010) are marked as unverified wherever they are used. No Contradicted verdict and no Critical severity rests on any of them.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-008 ([27]): the STS Fano lineshape in D-11.
- C-009 ([42]): the CsV6Sb6 mobility comparison in B-07.
- C-010 ([54]): the CeRu4Sn6 9 T Seebeck comparison in C-11.
