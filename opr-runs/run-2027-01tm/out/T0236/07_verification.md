# Verification log

Done in a fresh context: yes
Web access: yes

Sources were checked against the copies downloaded in this run (PDF and text), reopened here; records were looked up with `verify_citations.py`.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Sharma et al. 2026 | full text | error in the review's description | unsupported | The synthesis said this study finds the two in-plane resistivities to differ about fourfold. It measured only the b axis; the ratio is across studies. Patched; E-01 argument redone with its limits. |
| C-002 | Cheng et al. 2024 | full text | error in the review's description | unsupported | E-01 said it reports low rho_xx along a. Its Fig. 1d shows about 11.5 uOhm cm at 2 K, 2.6 times this paper's. Patched. |

Valid: C-003 to C-012 (10 sources). All 12 records match (the script could not compare some titles because Crossref stores them with MathML; compared by eye). The paper's own record (doi:10.1103/h8sf-m1zv) matches: PRB 113, 134437, no update or correction listed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-1 | sigma about 2.0x10^3 | 1.98x10^3 | 0.172/(4.46x19.5)x10^6 | yes |
| E-01 | rho_bb 19.5 at 2 K | about 19.7 | C-001 Fig. 1e, log axis, re-read | yes |
| E-01 (added) | 300 K ratio 2.6 to 3.3 | 150/58, 150/46 | C-001 Fig. 1e, C-002 Fig. 1d, paper Fig. 1c | new |
| E-01 | factor 21 against 19 | 21.0; 19.1 | 8600/410; (19.5/4.46)^2 | yes |
| E-01 | in-field rho gives 7.2x10^3 | 7.15x10^3 | 0.172x10^6/4.9^2 | yes |
| E-03 | Fig. 3g markers 7700, 6300, 5700, 5300, 3900, 1300 | 7700, 6290, 5710, 5330, 3850, 1230 | pixel positions at 900 dpi against the red axis | yes (1200 at 10 K) |
| E-03 | AHA 3.45% contradicts 3.86% | 3.5% with in-field rho | 0.172/4.9 | no: verdict changed |
| E-04 | slopes -2.3, -3.7, -2.1x10^3 | -2.31, -3.66, -2.09x10^3 | least-squares refit | yes |
| E-05 | 8.3x10^3 differs from 8.6x10^3 beyond errors | within errors | 0.3 against sqrt(0.4^2+0.3^2) = 0.5 | no: statement removed |
| E-06 | slopes -0.025, -0.96(7), 0.08 | as plotted in Fig. S15 | figure re-read; the "intercept 1.2x10^5" is the x crossing | wording fixed |
| D-02, I-3 | 8x10^22 cm^-3; 15 and 35 holes per f.u. | 14.9; 33 to 35 | 8 f.u./(5.854x10.260x24.760 A^3) = 5.38x10^21 cm^-3; Fig. S13a re-read | yes |
| D-05, I-3 | maximum 0.12; negative -0.09 | 0.123; -0.087 | Fig. 3f re-read | yes |
| D-04 | Fig. 3f residual 0.05 to 5.3 T | within 0.02 from 4.3 to about 6 T; about 0.05 only in Fig. S14 | Figs. 3f, S14 re-read | no: text fixed |
| C-03 | 0.117 K/decade, 3.956 K | 0.1166; 3.956 | fit of the four Fig. S10d points | yes |
| C-04 | tau0 1.2x10^-7 to 2x10^-11 s | same | refit | yes |
| G-01 | Fig. 4c values 4x10^4, 1.5x10^4, 10^4 | consistent | Fig. 4c re-read at 600 dpi | yes; but "many layered materials with larger additional Hall resistivity" was wrong (one, Cr2.76Te4) |
| F-02 | 420; 230 to 285 | same | Fig. S17 | yes |
| F-01 | flat bands about 0.5 eV above E_F | 0.25 to 0.6 eV with SOC | Fig. S7 | widened |

## 3. Quotations

`build_claims.py` matched 34 of 43 claim texts exactly and F-04 as words. D-03, D-04, D-05, D-07, E-01, E-05, E-07, F-03 and F-04 were compared by hand with the rendered pages: all are the paper's sentences. The text extraction had dropped units in D-05, D-07, E-01 and E-05 (micro-ohm, ohm^-1); these were restored in the registry. Paper quotations in the Critical and Major blocks were checked and found.

## 4. Consistency

Verdicts, severities and confidences in the blocks and in the synthesis tables agreed before this phase. `claims.json` was built from the blocks after the changes below, and Appendix A and section 9 were updated to match. Group summary counts for E and G were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | Our crystal may be nearly isotropic in plane; the other values come from other crystals; a large AHE survives. | partly | answered with evidence (sample spread, 300 K ratio, Fig. 3g); severity kept: the paper's data fix no value of the conductivity | — |
| E-09 (Critical) | An intrinsic term of 2.3x10^3 is a large Berry-curvature contribution. | yes: it is negative, so it does not produce the positive total | confidence lowered to Medium (fit not identified, sign convention of DFT unstated) | — |
| D-06 (Critical) | MFM and ac data point to textures, and the text says they remain to be resolved. | yes: the title, abstract and conclusions state the attribution anyway | none; blocked-by removed, since it fails for its own reasons | — |
| F-02 (Critical) | p. 10 says only a possible role of f electrons. | no | added to the block; severity kept: the abstract states it flatly and no narrower form is shown | — |
| G-01 (Critical) | The benchmark is the combination, which no layered material in Fig. 4c matches. | no | verdict changed from Contradicted to Unsupported, blocked by E-01 and D-06 | — |
| C-03 (Major) | The linear fit was only an initial estimate. | yes: that value of Tg is used in the final fit | none | — |
| C-04 (Major) | tau0 is in the cluster-glass range. | yes: it depends on Tg | none | — |
| C-06 (Major) | The relative shift (0.028) is glass-like and the control fields show no dispersion. | in the block, not in the synthesis | added to I-6 | — |
| D-02 (Major) | The fit in Fig. 3d is reasonably good. | yes | none | — |
| D-03 (Major) | The procedure is described in S12 and the 15 K data show two-band behaviour. | yes: windows and robustness are still not shown | none | — |
| D-05 (Major) | The maximum is read directly from Fig. 3f. | yes | none; blocked-by removed | — |
| E-04 (Major) | The TYJ form fits six points. | yes | none | — |
| E-05 (Major) | Fit errors are quoted. | yes | wrong arithmetic remark removed | — |
| F-01 (Major) | p. 10 itself says the flat bands are about 0.5 eV above E_F and move with U. | partly | severity kept under the headline rule: the abstract's "near the Fermi level" holds only in this narrower form | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Another study finds the resistivities to differ about fourfold" | cross-study ratio, stated as such; estimate 2 to 3x10^3 with its spread | group_E, 05, 06, ref_80 | E-01, E-02 | no |
| 2 | "[C-002] also reports low rho_xx along a" | 11.5 uOhm cm | group_E | E-01 | no |
| 3 | E-03 ignored the in-field resistivity | Partially Supported, Medium | group_E, 06 | E-03 | yes |
| 4 | "not within those errors" | removed | group_E | E-05 | no |
| 5 | G-01 judged against single quantities; wrong remark on layered materials | Unsupported, Medium, blocked by E-01, D-06 | group_G, 06 | G-01 | yes |
| 6 | D-04 misread Fig. 3f | rewritten; disagreement between Figs. 3f and S14 recorded | group_D, 06 | D-04, D-06 | no |
| 7 | E-09 confidence and sign convention | Medium; caveat added | group_E, 06 | E-09 | no |
| 8 | Glass-like relative shift missing from the synthesis | added | 06 | C-06 | no |
| 9 | "Carrier densities not physical"; flat bands "about 0.5 eV"; "often"; requirement attributed to C-011; "first three" experiments; residual "not odd" | softened or corrected | 06, group_D, group_F, 05 | D-06, F-01 | no |
| 10 | Units lost in four registry texts; garbled sentence in I-3 | restored | 02, 06 | D-05, D-07, E-01, E-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the two misdescriptions. No source was removed.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Not read: supplement of [16], the correction to [51], the published versions of the works read as preprints. Open: the in-plane anisotropy of the crystal measured; the sign convention linking Fig. 4b to the fit; why Figs. 3f and S14 differ.
