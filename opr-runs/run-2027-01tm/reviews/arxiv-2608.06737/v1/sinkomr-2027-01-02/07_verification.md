# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records: `verify_citations.py` on `citations.json` gave 10 matches (C-005, C-008 and C-009 titles hold markup or differ only in form; compared by hand). Every recorded quotation was found in the downloaded copy of the version named, and the passages behind Major findings were read there. The copies are the ones Phase 4 used; published versions were not opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Burkov, PRL 113, 187202 | full_text | error | unsupported | E-07 attributed near-constant skew scattering to it; E-07 now cites it only for the node-determined intrinsic AHE |
| C-008 | Santos-Cottin et al., PRL 131, 186704 | full_text | error | unsupported | removed "metals alike show large shifts" (F-05) and "band symmetry" (C-06); verdicts stand |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-009, C-010 (8 sources). The paper's refs [63]-[65] (D-05) were not opened; no finding rests on their content, and D-05 now says so.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03 kF | 6.14e8 m^-1 | 6.13e8 | sqrt(1.18e18/pi) | rounding; corrected |
| E-03 density, polarized | 3.9e18 cm^-3 | 3.89e18 | kF^3/(6 pi^2) | yes |
| E-03 ratios | 5.4 and 2.7 | 5.40 and 2.70 | 2.1e19/3.89e18, /7.8e18 | yes |
| E-03 F needed | about 380 T | 381 T | hbar pi (6 pi^2 n)^(2/3)/(2 pi e) | yes |
| E-03 Hall density | 2.1e19 | about 2.2e19 | rho_yx near -335 uOhm cm at 12 T (Fig. 4a inset) | yes |
| E-03 pocket shape | elongated along c | flattened along c | with fixed orbits containing c, V = (4/3) q S, k_c = S/(pi q); 5.4 V needs q = 5.4 kF, k_c = kF/5.4 | no; corrected |
| E-07 sigma_AHE, 0 deg | 40, 28, 48 | about 40, 28-30, 48 | Fig. 4g read again at 1.2, 5, 12 T | yes |
| E-07 rho_AHE | grows | about 5 to 14 uOhm cm | sigma (rho_xx^2 + rho_yx^2), 5 and 12 T | yes; added |
| A-05 M(H), H//a | 4.2 at 0.32 T, 5.7 at 0.53 T | 4.21, 5.69 | Fig. 1d blue curve traced by pixel | yes |
| A-05 slope | smallest near 0.75 Msat | local minimum only, 5.5 uB/T at 0.47 T, M/Msat 0.76 | local linear fits; slope is lower again at saturation | wording corrected |
| C-05 single-branch shifts | 230, 110 meV | 227, 113 | (340 ± 115)/2 | yes |
| C-06 splitting | 460-495 meV | 460 (Faraday), 495 (Voigt) | T_beta - T_alpha at 12 T, Figs. 2e, f | yes |
| C-03 Zeeman, g = 2 | 0.35 meV | 0.35 | 2 x 0.0579 x 3 | yes |
| C-07 intercept gap | 534 meV | 534 | 1178 - 644 | yes |
| C-11 conversion | 74-99 meV | 74.4-99.2 | x 0.12398 | yes |
| E-10 resistivity | 293 uOhm cm | 293 | 1/(n e mu); Fig. 3a shows 288 | yes |
| F-06 slope | 100 meV/T | 100 | 300/3 | yes |

Figure readings also rechecked: Fig. 2g draws T_beta from LB up to MB down (confirmed); Fig. 1h (FMa) shows two conduction branches at +0.155 eV (confirmed); Fig. 1g places Hs1 near 0.32 T and Hc2 near 0.55 T (confirmed).

## 3. Quotations

All 45 claim texts were matched against the paper text: 42 exact, 2 as words only (C-11, E-05) and 1 not found (C-09). The three were compared by hand and are verbatim; the differences are symbols, a page number and a line-end hyphen. Short quotations in the synthesis ("band shifts of up to 300 meV", "distinctly non-monotonic", "H // E") are in the paper.

## 4. Consistency

Before this phase no claim differed between block, synthesis table and `claims.json`. `claims.json` was rebuilt from the blocks after the changes; the synthesis table was updated to match. `run.json` said citation_verification "partial" while the citations table made it "all"; set to "all".

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | Only "proposed"; neutron diffraction is said to be needed | yes, I-6: Introduction and Conclusions drop the qualifier, and M(H) has no plateau | none | — |
| B-02 | Cited DFT supports it; Sec. 4 says assignments rest on calculation | yes; abstract states the ground state as fact | none (noted that C-002 and C-003 share authors) | — |
| C-05 | Sec. 2.2 says the measured shift combines two bands; Sec. 4 says "optical-transition energy shifts" | partly | none. The abstract still says band shifts, and the paper's own scheme gives about 230 meV at most. Weakest of the Majors: it is Major through the headline rule, and the exchange-coupling conclusion is unaffected | — |
| C-06 | The scheme is called simplified, with SOC neglected (p. 6) | yes: the spin-flip arrow needs the neglected SOC, of untested strength | none | — |
| C-09 | The sentence refers to the calculated phase | yes: it claims a direct experimental basis | none | — |
| D-05 | Magnetic scattering is named as a co-cause (p. 8) | yes: the correlation is still offered as evidence, and reused in Sec. 4 | none | — |
| E-03 | A second pocket or anisotropy | partly | error about pocket shape corrected; finding stands | — |
| E-04 | Any pocket this size is far above the crossing | yes, in the block | severity lowered, Major to Minor: the density problem is already counted in E-03 | Sec. 2.4, p. 8 (above the Lifshitz transition) and Fig. 1h (crossing about 10 meV above the DFT level): the placement survives; only the value 0.155 eV needs a caveat |
| E-05 | A pi phase is what the model would give; topology rests on DFT | no: the block argued that an orbit around both nodes should give no pi, which is wrong for H along the node axis, where the extremal orbit passes between the nodes | reasoning corrected; severity lowered, Major to Minor; verdict unchanged | Sec. 4, Conclusions: topological assignments "based primarily on first-principles calculations"; Weyl-cone observation left to future work. No conclusion uses the Berry phase |
| E-06 | The data are in Fig. S26 and Note S9 | no | severity lowered, Major to Minor: the gap is in the material available here | Sec. 2.4, p. 10, reports F(T) against Msat(T) with Fig. S26c, e; nothing in the main text contradicts it |
| E-07 | 7 T was chosen to avoid SdH; curves are M-like | yes: the SdH ripple is far smaller than the 28 to 48 rise | none | — |
| E-09 | Only a "contribution" is claimed and the discrepancy is stated | partly | severity lowered, Major to Minor | Sec. 2.4, p. 9 (hedged claim, remainder assigned to extrinsic terms) and Sec. 4 (topology rests on calculation): the conclusions stand with the caveat that sign and size do not identify the origin |
| F-01 | Optics above TN is acknowledged (p. 5) | yes: the abstract ignores it | none | — |
| F-02 | Abstract says "newly predicted"; refs [45, 46] cited | yes: measurements in [94] are never mentioned | none | — |
| F-03 | Sec. 4 names direct tests as future work | yes: abstract and title state the tuning as achieved | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Pocket elongated along c offered as a way out; that shape lowers the volume | flattened pocket, with the size needed | group_E, synthesis I-1 | E-03 | no |
| 2 | "Orbit around both nodes, so no pi expected" | removed; replaced by why pi does not discriminate (own reasoning, not looked up) | group_E, synthesis appendix C | E-05 | no |
| 3 | Severity of E-04, E-05, E-06, E-09 | Major to Minor | group_E, synthesis I-1 to I-3, sections 4 and 8, appendix A, claims.json, ref_uncited-2 | E-04, E-05, E-06, E-09 | no (severity only) |
| 4 | I-6 (Berry phase) no longer a main problem | removed from 3.2; I-7, I-8 renumbered I-6, I-7 | synthesis | E-05 | no |
| 5 | Skew scattering attributed to C-006 | attribution removed | group_E, citations.json, ref_7, appendix B | E-07 | no |
| 6 | Statements beyond C-008 | removed or narrowed | group_C, group_F, citations.json, ref_53, appendix B | C-06, F-05 | no |
| 7 | "Two groups agree" for two studies with shared authors | "two studies with shared authors" | group_B, synthesis I-5 | B-02 | no |
| 8 | "Slope smallest near 0.75 Msat" | local minimum near 0.76 Msat | group_A, synthesis I-6 | A-05 | no |
| 9 | Content of unopened [63]-[65] stated as fact | attributed to the paper's description | group_D | D-05 | no |
| 10 | kF rounding; citation-verification field | 6.13e8; "all" | group_E, synthesis, run.json | E-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was wrong.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Textbook statements not looked up (InSb cut-off, dipole selection rule, massive-Dirac phase) are marked as such; no Major finding rests on the first or third. C-06 uses the dipole spin selection rule.
