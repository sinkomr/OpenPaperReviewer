# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

26 entries. Records were looked up with `verify_citations.py` (Crossref). Source texts held in this run were used for the quotations; OpenAlex records for abstracts; [38] and the [33] abstract were fetched again.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Ouardi et al., [26] | full text (arXiv) | error: the recorded quotation is from the published abstract, not from the arXiv text that was read | other | patched: quotation replaced with one from the text read; A-04 unchanged |
| C-013 | Kubota et al., [32] | full text (arXiv) | error: cited in D-17 for an arrangement lacking inversion, which it does not discuss | unsupported | statement kept without the citation; D-17 removed from used_for |
| C-026 | Erratum to [26] | metadata | could not open (publisher HTTP 403) | — | entry added as unverified; no finding rests on it |

Added, not in the table before: C-024 ([19], used in F-10, abstract), C-025 (correction to [24], abstract), C-026.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009, C-010, C-011, C-012, C-014, C-015, C-016, C-017, C-019, C-020, C-021, C-022, C-023, C-024, C-025 (22 sources). Records matched for every entry; C-018 is an unused number. Titles that the script could not compare because of markup were compared by eye. In a repeat run one lookup (C-003) was refused with HTTP 429 after matching in the first run.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-02, refit of Eq. (4) with quoted lengths | c0 0.65 Å, c∞ 5.73 Å, rms 0.009 Å | 0.646, 5.727, 0.0088 | linear least squares on the five c values | yes |
| F-03, F-04 | z* = 5.3 nm | 5.29 nm | 1.61 ln(1 + 41.4/1.61) | yes |
| F-03, I-1 | z* 1.5-6.7 nm, t_s 0.2-2.8 nm, t_r 28 to over 400 nm | the short-t_s end needs c∞ of about 3 Å; with c∞ ≥ 5.5 Å: 4.3-6.7, 1.0-2.8, 28-88 nm | grid over t_s, t_r, rms < 0.008 Å | no, corrected |
| F-05, I-1 | upper/lower half averages 0.70/0.34, 0.83/0.52, 0.82/0.64, 0.70/0.73 | same | numerical integral of (1 − e^(−z/ts)) e^(−z/tr) | yes |
| F-04 | top-face slope positive at 3 nm, negative above | +0.071, −0.007, −0.018, −0.015 c0/nm | Eq. (5) with z = t | yes |
| F-06, I-1 | 0.07-0.13; 0.6-1.1 mΩ cm needed | 0.066-0.132; 0.55-1.1 | 300 × 220×10⁻⁶ (×1 or ×2); 0.33/(2 or 1 × 300) | yes, but the bound assumes equal absorption at the faces; assumption added, one-face bound 505 × 220×10⁻⁶ (×1, ×2) = 0.11-0.22 |
| D-05, I-5 | 10 nm slope 10.3 and 15.6×10⁻⁷, intercept −3.9 Oe | same | least squares on the four 10 nm points | yes; 6 and 20 nm give 10.4 and 16.6 with free intercept, so the rise remains |
| D-16 | "do not track" | r(c, χ_DL) = 0.94 over 3-20 nm, 0.06 over 6-20 nm; ξ_DL: 0.65, 0.10 | Pearson on Fig. 1(f), 3(d) values | only above 3 nm; verdict changed |
| D-07 | 0.33 and −0.040 | 0.331, −0.0402 | Eq. (2) with M_s 299, 194 emu/cm³ | yes |
| D-02 | correction about 25 % at ξ = 0.2 | 29 % | (1 + 2×0.2×0.2)/(1 − 4×0.04) | no, now "about 30 %" |
| B-09 | H_K ≈ 8.9 kOe; 1.3 and 1.9×10⁶ erg/cm³ | same | H/√(2ΔV/V0); M_s H_K/2, + 2πM_s² | yes |
| C-05 | 62-64 % at 3 nm; 17 % at 6 nm | 64 %, 17 % | 7.7/12.0; 2.4/14.3 | yes |

## 3. Quotations

All 60 claim texts were compared with `paper.txt`: 57 exact. D-01 (mathematical symbols), E-06 and F-09 (words hyphenated across lines) were checked by hand and are verbatim. Source quotations of the sources held as text were searched mechanically.

## 4. Consistency

After the changes, verdict, severity, confidence and tier agree between the scrutiny blocks, Appendix A and `claims.json` (built from the blocks). The 17 Critical and Major claims each appear in exactly one issue heading.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | Epitaxy on GaAs and c of 6.05-6.21 Å against 5.77 Å make a cubic cell implausible | in part | severity lowered to Minor | Fig. 1(d), p. 4: the films are very likely tetragonal; only the size of c/a is missing, and strain claims are judged elsewhere |
| B-05 | c rises with thickness up to 10 nm, as build-up predicts | yes | none | — |
| D-05 | The rise from 6 to 20 nm is in the slopes, however fitted | no | answered with evidence: rise survives free intercepts; thermal terms remain open | — |
| D-09 | ξ_DL rises fivefold from 6 to 20 nm, unlike an interface torque | no | credited in the block; thermal terms and 3 nm interface term remain | — |
| D-12 | S5 holds the test | yes | none | — |
| D-13 | S5 and the thickness trend together | yes | none | — |
| D-15 | c falls and switching stops at 40 nm | yes (coercivity, current limit) | none | — |
| D-16 | c and the torque are both lowest at 3 nm and higher above | in part | verdict raised from Contradicted to Partially Supported; severity Major kept; confidence Medium | p. 8 with Figs. 1(f), 3(d): the sign change coincides with the smallest c |
| D-17 | "Distortion" means the depth gradient of p. 11 | no | reading added; verdict kept because no gradient is measured; confidence Medium | — |
| E-07 | Co2MnGa topology is established and Fig. 4 shows band shifts | yes | none | — |
| F-01 | The calculated conductivity has one sign at all c | yes | none | — |
| F-02 | The paper calls the profile phenomenological | in part | kept Major: p. 11 goes on to treat it as the real depth profile | — |
| F-04 | The gradient is meant at z = t, where the signs are as stated | in part | added; verdict kept because the film-wide asymmetry does not reverse | — |
| F-05 | The maximum of c lies below the surface in thicker films; unequal absorption could set the sign | in part | answered with evidence in F-05 and I-1; verdict kept | — |
| F-06 | With SHC of one sign, the reversal must lie in the conversion | yes (other origins not excluded) | magnitude assumption stated | — |
| F-07 | Strain is what thickness changes | yes | none | — |
| F-08 | 6.05 Å is strained in absolute terms; in-plane strain may be large | no | severity lowered to Minor; confidence Medium | Conclusion, p. 12, states the reversal by thickness without the adjective; removing it changes no conclusion |
| F-09 | Distortion gives the perpendicular anisotropy that switching needs | yes | none | — |
| F-10 | The series shows thickness and structure changing the torque | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Contradicted" overstated: c and χ_DL co-vary across four films | Partially Supported, Medium | group_D, synthesis, claims.json | D-16 | yes |
| 2 | Severity above the rubric's test | B-03, F-08 to Minor; I-2 rewritten; points moved to section 4 | group_B, group_F, synthesis, claims.json | B-03, F-08 | no |
| 3 | Refit range included fits with impossible c∞ | range restated | group_F, synthesis | F-03, F-04 | no |
| 4 | Efficiency bound and two-face argument did not state the absorption assumption | assumption and one-face bound added | group_F, synthesis | F-05, F-06 | no |
| 5 | [32] described as not on Mn-rich Mn-Co-Ga; its films are Mn1.7CoGa1.3 | restated | group_A, synthesis, ref_32 | A-06 | no |
| 6 | 10 nm free-intercept result read as threatening the whole rise | restated | group_D, synthesis | D-05 | no |
| 7 | Planar Hall correction size | 25 % to 30 % | group_D | D-02 | no |
| 8 | D-17 did not address the gradient reading | added, Medium | group_D, synthesis | D-17 | no |
| 9 | Source errors C-008, C-013; missing entries | see section 1 | citations.json, group_A, group_D, group_F, ref_26, synthesis | A-04, D-17, F-10 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-026, the erratum to [26]. Only the statements that it exists and was not read rest on it (A-04 block, reference triage, synthesis section 6).
