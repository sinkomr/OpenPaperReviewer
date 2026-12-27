# Verification log

Done in a fresh context: no. No tool for spawning sub-agents was available to this run, so the whole method, Phase 7 included, was run in one agent (SKILL.md allows this). The checks below were made by re-opening the sources and re-running the calculations, but by the same context that wrote the review; this is recorded as a limit in the synthesis (Appendix C).
Web access: yes (arXiv, Crossref, OpenAlex and Semantic Scholar reachable; APS and Elsevier publisher sites and the Uppsala thesis repository not reachable from this session).

## 1. Sources

All 16 sources in `citations.json` were re-checked: identifiers re-run through `scripts/verify_citations.py` (15 matches, 1 without identifier), abstracts re-opened through OpenAlex or Semantic Scholar, and the arXiv full text of C-001 re-read at the passages quoted.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Backlund, Master's thesis (2025) | none | could not open | | kept as unverified; A-07 Cannot Evaluate; no verdict rests on it negatively |
| C-010 | Feigel'man et al., Physica C 167, 177 (1990) | metadata | could not open | | kept as unverified; D-06 rests on recomputation, confidence Medium |
| C-011 | Finkel'stein, Physica B 197, 636 (1994) | metadata | could not open | | kept as unverified; F-02 conclusion robust to factor-of-several error |
| C-012 | Kes et al., SST 1, 242 (1989) | metadata | could not open | | kept as unverified benchmark for P-55 (marked unverified judgement) |
| C-013 | de Gennes, RMP 36, 225 (1964) | abstract (generic) | could not open the relevant content | | kept as unverified; Cooper-limit averaging confirmed via C-001 |
| C-016 | Aslamazov and Larkin (1968) | metadata | could not open | | kept as unverified; E-01 rests on recomputing the standard formula |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-014, C-015 (10 sources). For each, the quotation in `citations.json` was compared with the opened text and found verbatim (C-003 and C-004 with LaTeX markup removed; C-005 with the degree sign rendered as °K as in the source).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | −1.62% | −1.619% | (2.978 − 3.027)/3.027 | yes |
| A-02 | 3.078 Å; 3.0774 Å with 4.2 K constants | 3.0780; 3.0774 | 3.027 + (2C12/C11)(0.049) | yes |
| A-03 | 2θ shift ≈ 0.45° | 0.448° | θ(V002, Cu Kα) = 29.8°; 2 tanθ × 0.021/3.078 rad | yes |
| B-06 | 22.4, 22.3 nm | 22.38, 22.24 nm | [Φ0/(2πSTc)]^1/2 | yes |
| B-08 | 5.33, 3.51 cm²/s | 5.33, 3.51 | 4kB/(πeS) | yes |
| B-05 | 7.5% below at t = 0.6; 0.693 | 7.47%; 0.6927 | numerical solution of Eq. (S2) | yes |
| E-01 | 15, 32 mK | 15.0, 32.2 mK | ε = 1.52 × 10⁻⁵ R□/0.01; × Tc | yes |
| D-05 | λ ≈ 215, 114 nm; Λ ≈ 10, 2.1 µm | 215.5, 114.0 nm; 10.3, 2.13 µm | λ² = ħρ/(πµ0 × 1.764kBTc); Λ = 2λ²/d | yes |
| D-06 | ε0d/kB ≈ 3.8 × 10³ K; 200 K; 71 K | 3.80 × 10³; 200; 72 | Φ0²/(2πµ0Λ); × 2.65/16π; ÷ 2.8 | yes |
| D-08 | 23 K, 7.7 K | 23.1, 7.7 K | KΦ0a0/kB, K = 0.24 A/m | yes |
| D-04 | U ≈ 8–16 K (10 mT), 12–16 K (40 mT); work 16 K, 8 K | 8.2–16.0; 11.6–15.8; 16.3, 8.2 K | U0(1 − T/2.125) at T read from Fig. 4(a); KΦ0a0/kB | yes |
| D-09 | 4.8 | 4.83 | (3.189/3.10)/(2.125/9.98) | yes |
| F-01 | 41%, 61% | 40.9%, 60.6% | 1 − Tc/5.4 | yes |
| F-02 | r = 1.2 × 10⁻⁴; 0.1–1.1% | 1.23 × 10⁻⁴; 0.10–1.13% | e²R□/(2π²ħ); (r/6)ln³[ħ/(kBTcτ)], τ = 10⁻¹⁵–10⁻¹³ s | yes |
| F-03 | 1.03, 0.60 K; η = 0.319, 0.425 | 1.034, 0.602; 0.3187, 0.4251 | Eq. (7) | yes |
| F-03 | η ≈ 0.34 with γ = 9.82 | 0.339 | NPd/NV = (9.42/8.85)/(9.82/8.32) = 0.90 | yes |
| F-06 | 2.68, 2.16 K | 2.676, 2.165 K | Eq. (7), η = 0.32 | yes |
| F-07 | d0 = 49.9, 54.6 Å; 2.40 K | 49.9, 54.6; 2.40 | Tc = Tc0(1 − d0/dV) | yes |
| F-08 | 4.4 K | 4.43 K | bisection of Eq. (7) with η = 0.32 | yes |
| F-09 | −1.5%, −0.9%; 0.94 GPa; 0.09 K | −1.52%, −0.91%; 0.94; 0.094 | as²c/aV³; × 157 GPa; × 0.1 K/GPa | yes |
| F-11 | 2.4 | 2.37 | (9.98 × 90)/(3.10 × 122) | yes |
| D-02 | U0/kB ≈ 270 K from the 10 mT line | ln(110)/0.0175 = 269 K | read from log axis | yes (order only, as stated) |

## 3. Quotations

All 57 claim texts in `02_claims_registry.md` and `claims.json`, and all 22 "Claim (verbatim)" quotations in the scrutiny files, were compared programmatically with the pdftotext output of the paper after normalizing whitespace, punctuation and line-break hyphens. All match except A-01, where the printed sentence is interrupted by the page-1 footnote ("∗ Contact author: …") between "smaller" and "than"; the words are verbatim and the location (Sec. I, p. 1) is correct. Shorter quotations inside blocks ("cannot be excluded in the 90 Å film", "A coupling that increases with decreasing dV is expected", "cannot be established from the zero-field data", "with about one third of the Cooper-limit coupling", "its estimated vortex-lattice energy is at least 4 times smaller") were checked against the paper by search and are verbatim.

## 4. Consistency

`claims.json` was generated from the registry and the scrutiny blocks by script, and the synthesis Appendix A from `claims.json`, so verdict, severity and confidence agree in all three. The headline table in synthesis section 9 was checked by hand against the verdicts (Supported → established; Partially Supported → established in part). No discrepancies.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-03 (Major) | "Shift of Tc" in that sentence means the uniform shift of Eq. (5), which is exactly what the four-reference-field comparison tests; the next paragraph says the comparison holds at 1 mA. | yes, in D-03: the claim says the field "adds dissipation", which a slope–Tc correlation (left open by the paper, S4) would mimic without added dissipation; and the paper says persistence at low current is not established. The verdict already credits the narrower statement (beyond a uniform shift, at 1 mA). | none |
| D-04 (Major) | The claim is only "consistent with"; U0 is called apparent; the nonlinearity and the 1 mA limitation are disclosed in Sec. III C and S5. | yes, in D-04: the abstract states the consistency without the 1 mA qualifier and without the open slope–Tc alternative, and the drive per vortex spacing is comparable to the effective barrier, a point the paper does not make. Approximate Arrhenius behaviour (D-01) is credited as Supported. | none |
| F-05 (Major) | The sentence is conditional ("if"), the coupling reduction has two physical reasons, and the conclusions give the one-third coupling. | yes, in F-05: the reasons are qualitative and η is fitted to the film it accounts for; the abstract omits the one-third qualifier. The narrower statement is credited. | none |

No Critical findings.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-02 block first stated δTc/Tc ≈ 0.2–2% and ln³ "of order 10²–10³" | Recomputed: ln³ from 46 to 550, δTc/Tc ≈ 0.1–1.1% | 03_scrutiny/group_F.md | F-02 | no |
| 2 | D-04 block first listed D-03 under blocked-by, although D-04 has its own grounds | Removed blocked-by | 03_scrutiny/group_D.md | D-04 | no |
| 3 | Synthesis first said 8 sources confirmed and 8 unverified | Corrected to 10 confirmed (1 full text, 9 abstract) and 6 unverified, matching `citations.json` | 06_synthesis.md | none | no |

Final sweep: no source was marked as an error, so no source marked as an error remains in use. The six unverified sources are used only as the review describes in section 1.

No claim's tier, verdict or severity was changed to satisfy the validator.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-009 (thesis [1]): A-07 (Cannot Evaluate), A-04 context, A-03 context (sample scatter).
- C-010 ([41]): the ε0d/16π prefactor in D-06; D-04 literature context.
- C-011 ([18]): the disorder formula in F-02 (conclusion robust).
- C-012 ([22]): benchmark of ad hoc checklist item P-55 (unverified judgement).
- C-013 ([15]): Cooper-limit formula (averaging confirmed via C-001).
- C-016 ([43]): 2D AL formula in E-01 (recomputed, standard).
