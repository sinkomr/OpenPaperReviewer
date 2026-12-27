# Verification log

Done in a fresh context: no. The method asks for a fresh context or a separate agent, but this run had no sub-agent tool, so all phases, including Phase 7, were done by one agent in one continuous context (which was compacted once during the run). The checker therefore remembers why sentences were written, and the checks below are weaker than an independent check.
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Al-Sawai et al. [16] | abstract | could not open full text (the publisher page was not reached) | none | the LuPtSb statement in E-03 is unverified; E-03 kept at Partially Supported (Cosmetic); no Critical or Contradicted verdict rests on it |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015 (14 sources). C-010 to C-013 are valid only for what their abstracts say; the paper's use of them could not be judged beyond that ("Could not access" in the reference files).

## 2. Numbers

All calculations were done in a script (work/2612.07675v1/scripts/calc.py) and rechecked by hand where marked.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-07 | free-ion mu_eff 10.65 muB | 10.646 | g = 4/3, J = 15/2: g sqrt(J(J+1)) = (4/3) sqrt(63.75) = 10.646 | yes |
| A-10 | gJ = 10 muB | 10 | (4/3)(7.5) | yes |
| A-06 | slope-implied mu_eff about 9.6 muB | 9.63 | C = 11.6 emu K/mol from the plotted slope; mu = sqrt(8 C) = 9.63 | yes, read from the figure (about 5 % reading uncertainty) |
| A-06 | chi^-1 at 300 K for 10.41 muB, theta -14 K: 23.2; plotted 26.7 | 23.2 | C = 10.41^2/8 = 13.55; (300 + 14)/13.55 = 23.2 | yes |
| B-13 | sigma_xx(0) from 2 K Hall parameters 1536 S/cm against 233 S/cm | 1536; 232.6 | sum of n_i e mu_i over three bands against 1/rho(2 K, 0 T) | yes; ratio 6.6 |
| B-13 | sigma_xy(9 T) about 10 kS/m | 10.1 kS/m | three-band expression at 9 T | yes |
| B-13 | classical MR +16 %, +125 %, +520 % at 1, 3, 9 T | same | rho(B)/rho(0) - 1 from the same parameters | yes |
| D-05 | optical sigma_dc 164 S/cm (150.5 meV, 150 cm^-1) and 133 S/cm (180 meV, 265 cm^-1) | 163.7; 132.6 | sigma_dc = wp^2/(60 gamma) with wp in cm^-1 and gamma in cm^-1 | yes |
| D-10 | eps_inf about 27 | 27.9; 27.2 | ratio of the unscreened to screened plasma frequency squared | yes |
| Topic 6/8 | m* about 0.14 m_e at 5 K | 0.144 | n = 3.4e18 cm^-3, wp = 180 meV | yes |
| Topic 6/8 | optical mobility 245 cm2/Vs at 5 K; 612 at 120 K; Hall 667 at 120 K | 245; 612; 667 | e/(m* 2 pi c gamma) style relations | yes |
| B-15 | n 1.6e18 cm^-3, mu 670 cm2/Vs at 120 K | 1.56e18; 667 | single-band Hall | yes |
| D-03, D-11 | unit conversions: 400 cm^-1 = 49.6 meV; 230 and 278 cm^-1 = 28.5 and 34.5 meV; 300 cm^-1 = 37 meV | same | 1 cm^-1 = 0.12398 meV | yes |

## 3. Quotations

Every claim text in the registry and `claims.json` (64) was compared by script with the paper's text layer after normalising ligatures, whitespace, hyphens and page numbers. Five did not match at first (A-07, B-01, B-07, D-09, F-05) because of line-break hyphens, intervening page numbers or a figure caption in the text layer; A-07 was shortened to the part that is verbatim, B-01 uses an ellipsis where a figure caption interrupts the sentence, and D-09, F-05 and B-07 matched once hyphens and page numbers were ignored in the comparison. After this all 64 matched. Locations were checked against the page renders for the headline claims (A-04, B-11, C-01, C-08, D-01, D-02, D-06, D-07, E-01, F-01) and C-04. Quotations of outside sources in `citations.json` were checked against the saved text of each source (full text where read) or the abstract record.

## 4. Consistency

The verdict, severity and confidence of each of the 64 claims were compared by script between the scrutiny files, the Appendix A table of the synthesis and `claims.json`. No differences were found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-13 (Contradicted, Major) | The measured MR in an antiferromagnet includes spin-disorder and metamagnetic terms that cancel the classical term, so the fit parameters need not reproduce the MR; the Hall fit is only used for sigma_xy. | yes, 3.2 and Topic 4: that reply concedes the parameters cannot be read as the carrier system, and the conductivity mismatch (6.6 times) holds irrespective of MR | none |
| C-04 (Contradicted, Major) | 'Both components' can be read as the combined field-dependent anisotropy; or the sign of C2 is set by the phase. | yes, 3.2: Fig. S4(c) amplitude is negative at every field; the phase is free (P-66), so a sign of an amplitude has no independent meaning, which weakens rather than rescues the claim | none |
| B-09 (Unsupported, Major) | The upturn is seen only below TN, where the metamagnetic crossover occurs, which fits a field-induced change. | yes: the same fields and carriers give an orbital MR, and the source papers [43, 44] only suggest it | none |
| C-03, C-05, C-07 (Major) | Fig. S4(c) is a guide; the four-fold component is visible in the raw polar plots. | yes: the raw plots show higher-order features, not specifically four-fold | none |
| B-11, B-14 (Major) | The nonlinear Hall effect is unambiguous. | yes: the review agrees that multiband character is credible (Supported B-10, B-11 in part) but not the 2 K three-band parameters | none |
| D-02, D-07 (Major) | The paper states that optical and transport values are of the same order and 'more pronounced' in transport. | yes: this is quoted in D-02; the review's point is the size of the difference and the broad Drude tail masking a linear sigma1 | none |
| E-01 (Major) | Both functionals are shown and the dependence is stated. | yes: the review credits this, and objects only to the abstract wording and to the absent AFM and measured lattice | none |
| E-07, F-02 (Major) | These are qualitative statements about the likely causes. | yes: stated as hypotheses, they are not tests | none |
| C-08, F-01 (Major, headline) | Several independent features occur near 4 T. | yes: the features come from one data set and one TN-state and partly occur above TN | none |

No Critical finding exists.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Five claim texts not verbatim (see section 3) | Trimmed or marked with an ellipsis | registry, scrutiny, claims.json | A-07, B-01 | no |
| 2 | In an earlier draft a claim text said "n_e 15 times larger than 2 K + 2 K" and two other wording slips ("(27 meV gap, A, E)", "wp does not follow T^1") | Corrected to the paper's values before the files were written | claim data, not in the output files | B-09, E-02, D-08 | no |
| 3 | Crossref returned an erratum for [59] and the wrong paper for [52] on the first query | A second query matched the right record; [52] is cited with its correct title | 04_references/ref_52.md | D-08 | no |
| 4 | An attempt to save an APS page outside the work folder was refused by the permission system and was not retried | none; [16] stays abstract-only | none | E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (Al-Sawai [16]); the statement that LuPtSb has a trivial band order (E-03, Cosmetic). The abstract-only sources C-010 to C-013 are valid for what their abstracts say, and the review's judgement on how the paper uses them is "Could not access".
