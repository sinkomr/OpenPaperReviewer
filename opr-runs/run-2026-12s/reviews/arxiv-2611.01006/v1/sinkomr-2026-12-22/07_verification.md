# Verification log

Done in a fresh context: yes
Web access: yes

Checker model: Claude Sonnet 5.6 (claude-sonnet-5-6), as recorded in run.json.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Vavilov, DiCarlo and Marcus 2005 | full_text | error | unsupported | D-08 had attached to it a d²I/dV² form and structure at excited-state lines; the paper treats an open dot. Statement cut to the existence of ac rectification; recorded quotation made verbatim; status corrected. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009, C-010, C-011, C-012, C-013, C-014 (13 sources).

How they were checked: full text of C-001, C-002, C-003, C-004, C-006, C-007, C-008 opened on arXiv (published versions not opened) and quotations matched; C-005, C-009, C-010, C-011, C-013, C-014 read as OpenAlex abstracts and C-012 as the arXiv abstract, quotations matched. Records (authors, title, venue, volume, pages or article number, year, DOI) checked by Crossref, or by OpenAlex where Crossref was rate limited (C-002, C-004, C-007, C-008). The record lookup flagged C-008 only for giving an arXiv identifier (2004) with a journal reference (2005); the identifier is now the journal DOI. No other record error found. Every outside source named in phases 1-6 has an entry.

## 2. Numbers

Recomputed with new code from Eqs. (1)-(4) and S3-S6; Fig. 5d points read again from a 900 dpi crop.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01 | model extrema 0.065, 0.16, 0.277 meV; data 0.11, 0.20, 0.32 | 0.065, 0.160, 0.277; 0.112, 0.196, 0.322 | S3-S6 at fitted values; re-read points | yes |
| E-02 | ratios 4.2, 1.75, 1.8 | 7.45/1.8, 2.1/1.15, 6.1/3.4 | Fig. 5e and data readings (code gives -7.24, 2.23, -6.30) | yes |
| E-02 | +22 pA at 0, +43 pA at -0.049 meV | 21.7, 42.6 | same code | yes |
| E-03 | residuals 101 and 44 pA²; largest difference 5.7 pA | 100 and 45; 5.8 | 15 points, 0.005 < ε_g < 0.62 meV | yes, rounded to 100 and 45 |
| E-04 | γ moves curve by at most 0.07 pA (0.5 pA at 50 MHz) | 0.070, 0.47 | difference from γ = 0 | yes |
| E-04 | refit goes to T_L = 0.6 K; relaxed: 0.37 K, 66 GHz, 38 against 82 pA² | 0.6; 0.369 K, 66 GHz, 38 against 81 | unweighted bounded least squares | 82 changed to 81 |
| E-07 | about ±400 pA with E_E = E_G + ΔE | -393, +397 | same code, sign flipped | yes |
| B-03 | 66, 33, 51 µeV; k_BT 0.86, 8.6, 30, 53 µeV | 65.8, 32.9, 51.3; 0.86, 8.6, 29.9, 53.4 | ħ·2Γ, ħΓ, k_BT | yes |
| C-05 | window Γ_E/Γ_G 5.2-28 at 0.5 K; lobes -0.52 and -2.8 pA | 5.1-28; -0.52, -2.8 | scan of Eqs. (1)-(4) | yes |
| C-06 | lobe 86, 59, 9 pA; one zero from 0.9 K | 86, 59, 9; one zero from 0.85 K | Fig. 4a parameters | corrected to 0.85 K |
| D-01 | δΓ_eff = ±0.054 GHz | 0.054 | S1-S2 with 400±37 and 257±3 pA | yes |
| D-06 | ±3.65 pA at ∓0.048 meV; (388, 332) more than doubles | 3.65; 8.2 | Eq. (5) | yes |
| E-06 | about 2.7 orders | 2.73 | log10(2.93 GHz / 5.4 MHz) | yes |
| F-02 | 233 pA lobe | 233 | Fig. 4a, 0.8 K | yes |

New in this phase: in S3-S6, additional zeros between 0.035 and 0.5 meV need Γ_E of at least about 28 GHz and γ below Γ_E at T_R = 347 mK (scan Γ_E to 2 THz, T_L 0.37-0.8 K; none from 0.75 K). With T_L, T_R = (0.62, 0.5), (0.8, 0.6), (1.0, 0.8), (1.17, 0.97) K and γ = 0 there are none for Γ_E from 3 GHz to 2 THz.

## 3. Quotations

All 36 claim texts were matched by build_claims.py: 34 exactly, 2 (A-02, C-06) as words only because of symbols and reference numbers; both read correctly against the text. E-03 carried a sentence about extremum positions (III.D) while the finding argued from amplitudes; its claim text is now the Introduction's sentence on amplitudes. The recorded quotation of C-008 was not verbatim and was fixed.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and claims.json after the rebuild.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-05 (Critical) | The sign change in Fig. 5d alone implies the regime, since the model gives additional zeros only for a fast excited level and slow relaxation (III.B-C) | no | answered with evidence; severity kept: holds only with a cool drain and the excited-state origin, neither shown | — |
| B-03 (Major) | The condition is stated as the regime studied; Γ is a rate | yes, both widths given | none | — |
| C-05 (Major) | Counter-examples are weak or extreme; above the window the current is still reversed | partly | wording narrowed; severity kept: the window is missing from the headline criterion | — |
| C-06 (Major) | The reversed lobe does grow in Fig. 4a | no | added: reversed current grows, additional zeros vanish; severity kept: IV distinguishes these zeros from a shifted degeneracy point, which fails above 0.8 K | — |
| D-07 (Major) | Two drive levels show an increase | yes | none | — |
| D-08 (Major) | [32] shows the source is heated, with a swap test | partly | [32]'s swap is for the zero-drive feature only; drain heating stands | — |
| D-09 (Major) | Spectroscopy places an excited level there | yes | none | — |
| E-01 (Major) | Offsets are one gate step or an axis offset | no | answered: data cross zero near -0.005 meV, model near +0.033 | — |
| E-02 (Major) | III.D says within an order of magnitude | yes | none | — |
| E-03 (Major) | The sentence concerns positions only | no | claim text moved to I, p. 3, which speaks of amplitudes | — |
| E-04 (Major) | The relaxed-bound refit is itself implausible | no | stated; the point is that T_L is not determined | — |
| E-08 (Major) | [32] makes heating of order 1 K plausible | yes | interpolated values added | — |
| F-01 (Major) | Simulations show sensitivity | yes | none | — |

E-05 severity: lowering it to Major was considered and rejected. The rubric allows Major for a headline claim only if a narrower form of it stands; the conditional form is a statement about the model, and its conditions are not established.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-008 credited with more than it says; quotation not verbatim | Statement reduced, quotation fixed, status corrected | group_D, citations.json | D-08 | no |
| 2 | E-03 claim text did not match its finding | Claim text now the Introduction sentence | registry, group_E | E-03 | no |
| 3 | E-05 had no answer to the sign-change argument | Defence and scan added | group_E, synthesis | E-05 | no |
| 4 | C-06 and C-05 omitted that the reversed current persists and grows; onset given as 0.9 K | Restated; 0.85 K | group_C, 05_methods, synthesis | C-05, C-06 | no |
| 5 | [32]'s explanation of the zero-drive temperature difference was left out; its swap test was not limited to the zero-drive feature | Added and limited | group_D, ref_32 | D-05, D-06, D-08 | no |
| 6 | E-04 residual 82 | 81, with a note on the 0.37 K solution | group_E | E-04 | no |
| 7 | Issue I-1 mixed the Critical claim with four Major ones | Split into I-1 (Critical) and I-2; later issues renumbered | synthesis | E-01 to E-05 | no |
| 8 | Reference lookup counts did not add up; [48] missing from abstract-only list | Fixed | 01_checklist, synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Seven sources were read only as abstracts, and arXiv versions stand in for published ones.
