# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error and none failed to open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004 (4 sources). Each was re-downloaded from arXiv and the supporting passage found. The record lookup reported C-002 as a year mismatch only because the reference text gave no year; "(2022)" was added. C-003 was read in full in this phase (access raised from abstract).

Record statements about the paper's own reference list (not sources the review relies on, so not in `citations.json`) were rechecked on Crossref: ref 3 is article 813532; ref 13's cited number 021008 is a Pr4Ni3O10 paper and the La4Ni3O10 paper is Phys. Rev. X 15, 021005 (2025); published corrections exist for ref 18 (10.1038/s41586-026-10335-8) and ref 53 (10.1038/s41467-024-49984-6).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, I-1 slopes (%/K) | 0.0021–0.0037 | 0.0021, 0.0026, 0.0031, 0.0037, 0.0030 | re-digitised Fig. 3b at 600 dpi, linear fits | yes |
| C-01 extrapolation to 2 K | about 0.063 % | 0.062 % | 15–20 K fit evaluated at 2 K; measured 0.065 % | patched |
| C-03 change 2–15 K | 0.035 %; H//ab 0.02 % | 0.035 %; 0.018 % | 0.100 − 0.065; 0.066 − 0.048 | yes |
| E-06 spacings | 3.61, 3.61, 3.96 Å | 3.613, 3.613, 3.957 Å | 15.897/44; 11.202/31; 2.77/7 (nm) | yes |
| E-06, I-7 LaNiO3 spacing | 3.83 Å | 3.834 Å | (0.8660 × 5.45409² × 13.12546 / 6)^(1/3) | yes |
| E-06 mean R spacing of host | 3.26 Å | 3.26 Å | 13.05/4 | yes |
| C-05 heating estimate | about 14 K at 80 µW | about 14 K | 5 mA × 16 mV; V/I 3.2 Ω against 2.35 Ω at zero bias gives ρ ≈ 3.0 mΩ m on the 14 T curve | yes (order of magnitude; the 20–25 µW at the peak uses the 0 T voltage) |
| B-05 | 6.0 nm | 6.05 nm | sqrt(2.068e-15/(2π × 9)) | yes |
| B-06 | 10 nm | 10.1 nm | prefactor 14/sqrt(1 − 3.3/7.6) = 18.6 T; √12 Φ0/(2π × 6.05 nm × 18.6 T) | yes |
| B-03 | about 40 % | 43 % | 2.23/1.56 | yes |
| C-02 | 1.4 % | 1.42 % | 1.25 + 0.17 | yes |
| A-02 | V = a²c | 410.99, 410.30, 408.32, 406.08, 404.85 Å³ | SI table a, c | yes |

Figure values behind Major findings (Figs. 3b, 4, 6) were looked at again and agree.

## 3. Quotations

All 41 claim texts were matched by script against the plain-text extraction: 37 exact, 1 as words only (E-02, split by a page break), 3 not found (B-05, mathematical symbols; B-07 and D-03, line-break hyphens). The four were compared by eye and are the paper's words. F-04 has a marked elision. The quoted passages from p. 3 and p. 8 in F-01 and F-06 match, including the paper's spelling "Ruddelesden".

## 4. Consistency

`claims.json` was built from the registry and blocks. No mismatch with the synthesis table remains; E-01 was changed in both (section 5). Synthesis section 4 listed B-03 twice; merged.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01, F-04 | The H//c slope does change at 15 K and H//ab does not | partly | answered with evidence in C-01; Major kept | — |
| C-03 | The paper says the estimate is very uncertain (p. 9) | no | answered in C-03: the caveat concerns the value, not whether a diamagnetic part exists; Major kept | — |
| F-03 | Resistive step, field dependence and I–V together make "signatures" | yes, in F-03 | none | — |
| C-05 | Peaks evolve with field and temperature and vanish near TC; LPNO has susceptibility too | yes, in C-05 and F-02 | none; Major kept, because p. 6 concludes from the peaks that critical currents are observed in both systems, and LYNO has no diamagnetic support | — |
| D-01 | "Numerous crystals" were measured (p. 5) and Extended Data Fig. 1 shows several | yes, in D-01 | none | — |
| D-03 | The 60 % Pr point follows the earlier study's crystals, where this composition is the boundary | yes: the paper does not say so, its Fig. 6a gives 37 K, and at the same spacer volume the Y point is 0 K | none | — |
| E-01 | The crushed-crystal test was done and reported; nothing rests on excluding the surface | no | severity lowered Major → Minor; verdict unchanged | Conclusion, p. 16: the paper leaves the origin open ("does not allow us to unambiguously distinguish"), so every headline claim stands if the surface exclusion is withdrawn |
| E-03 | The re-oxidation cycle (SI Fig. S3) is a control | yes, in E-03 | none | — |
| E-06, F-07 | 3.61 Å is well below the perovskite spacing; the abstract says only "approximate" | yes, in E-06 and F-07 | none | — |
| F-06 | In-plane-field susceptibility supports two-dimensionality (p. 10) | yes, in F-06 and C-04 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-01 rated Major although no conclusion depends on it | Minor; I-6 now covers E-03 only | group_E.md, 06_synthesis.md, claims.json | E-01 | no (severity) |
| 2 | "Change at 15 K is no larger than the drift" slightly overstated | "comparable to"; authors' reading stated; 0.063 → 0.062 % | group_C.md, 06_synthesis.md | C-01 | no |
| 3 | "Upper bound of order 0.01 %" did not follow with an unknown background | replaced by "do not determine a fraction" | group_C.md | C-03 | no |
| 4 | Verification line "partial" although every cited source was opened | "all" | 06_synthesis.md, run.json | — | no |
| 5 | C-003 access and limitations note; C-002 year; C-001 note | updated | citations.json, ref_20.md, 06_synthesis.md | F-01 | no |
| 6 | Duplicate B-03 bullet; section 8 sentence on which items address Major findings | fixed | 06_synthesis.md | B-03 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The technique-specific checklist benchmarks remain unverified judgement, as stated in `01_checklist_and_references.md`.
