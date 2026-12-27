# Verification log

Done in a fresh context: no (the method was run by a single agent in one context; no sub-agent or separate checker was available or used, so the checks below were made by the same reviewer that wrote the review, though with a scripted comparison where possible).
Web access: yes

## 1. Sources

Sources whose result is error or could not open. `citations.json` holds all eleven.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Zhu et al., Large anomalous Hall effect and negative magnetoresistance in half-topological semimetals (paper's ref. [32]) | abstract | error (in the paper's citation, not in this review) | misattributed (venue given as J. Phys. Commun.; record is Communications Physics 6, 346 (2023)) | recorded as corrected; no claim depends on it |
| C-006 | Joshi et al., Heliyon 5, e01155 (paper's ref. [53]) | abstract (full text host refused by the proxy) | could not open the full text | not an error | D-13 recorded as Cannot Evaluate; the abstract statement is used only as stated |
| C-007 | Mansur et al., RSC Adv. 15, 38562 (paper's ref. [54]) | abstract | could not open the full text | not an error | D-13 recorded as Cannot Evaluate |
| C-009 | Al-Sawai et al., Phys. Rev. B 82, 125208 (paper's ref. [16]) | abstract (APS page gave a bot check) | LuPtSb result not in the abstract | not an error | E-09 recorded as Cannot Evaluate; the abstract is used only for the lattice-parameter dependence |

Valid: C-001, C-002, C-003, C-004, C-005, C-008, C-010 (7 sources, as limited by the access level in `citations.json`). C-006, C-007 and C-009 are valid for the statements the review attaches to them, which are limited to their abstracts, as the rows above say. C-011 carries the one recorded error (in the paper's citation) and is corrected.

The record of every cited reference with a DOI was also checked with `scripts/verify_citations.py` (55 references, all matched on first author, year and title except ref. [32] on venue; see Corrections log, item 1).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03, Topic 2 | Curie constant for mu_eff = 10.41 muB | C = 13.55 emu K/mol Oe | C = mu_eff^2 / 8 = 108.4 / 8 | yes |
| A-03 | chi^-1 at 300 K from the stated fit | 23.2 mol/emu | (300 + 14) / 13.55 (theta_P = -14 K read from the paper) | yes |
| A-03 | plotted line gives about 9.7 muB | 9.66 muB | line digitized from page image: intercept about 1.0, slope 0.0858 mol/(emu K); C = 1/0.0858 = 11.7; mu = sqrt(8C) = 9.66 | yes (reading error a few percent) |
| A-05 | Hund's-rule moment of Dy3+ 10.65 muB; saturation 10 muB | 10.65; 10.00 | g sqrt(J(J+1)) with g = 4/3, J = 15/2; g J | yes |
| D-03 | 29 and 34.5 meV equal 234 and 278 cm^-1 | 233.9 and 278.3 | meV x 8.0655 | yes |
| B-12 | zero-field resistivity of the S3 model 0.65 mOhm cm | 0.651 mOhm cm | sigma0 = e sum(n_i mu_i) = 1.536e5 S/m; 1/sigma0 | yes |
| B-12 | measured rho(2 K, 0 T) about 4.3 mOhm cm; factor 6.6 | 6.6 | 4.3 / 0.651 (4.3 read from Fig. 2(a)) | yes (an earlier draft said 6.7; corrected) |
| B-12 | model magnetoresistance at 9 T about +520% | +519% | rho_xx(9 T) = 4.03 mOhm cm from the three-band conductivity tensor; 4.03/0.651 - 1 | yes |
| B-12 | model rho_xy(9 T) about 2.1 against 4.2 measured; model sigma_xy(9 T) 10.1 kS/m matches Fig. S3 | 2.08 mOhm cm; 10.10 kS/m | inversion of the three-band tensor (script in the work folder) | yes |
| B-14 | n about 1.3e18 cm^-3, mu_H about 1100 cm^2/Vs | 1.34e18; 1085 | n = B/(e rho_xy) from the high-field slope; mu_H = R_H / rho_xx | yes (reading error) |
| B-09, C-07 | mu B near 1 at 9 T | 0.99 | 1100e-4 m^2/Vs x 9 T | yes |
| D-08 | Eq. 3 gives 135 S/cm at 5 K and about 163 S/cm at 295 K | 135.2; about 163 | sigma_dc = omega_p^2 eps_0 / gamma with 180 meV and 260 cm^-1 (5 K); 150 meV and 150 cm^-1 (295 K) | yes (plotted values 133 and 162) |
| D-08 | optics falls 21%, transport 46% from 295 to 35 K | 21.0%; 45.5% | 1 - 128/162; 1 - 0.12/0.22 (values read from Fig. 5(a)) | yes (reading error) |
| D-06 | EF about 20 meV (about 240 K) | 20.4 meV; 236 K | kF = (3 pi^2 n)^(1/3) = 3.1e8 m^-1 for n = 1e24 m^-3; EF = hbar vF kF with vF = 1e5 m/s | yes; this is an illustrative estimate for linear bands, not a measured value |
| D-10 | n/m* about 2.35e19 cm^-3 and epsilon_inf about 27 | 2.35e19; 27.2 | omega_p^2 eps_0 / e^2 ... and (omega_p / omega_p,screened)^2 = (180/34.5)^2 | yes |
| A-01 | Dy low by 2.0 at.% (6%) | -2.03 at.%; -6.1% | 31.3 - 33.33; /33.33 | yes |
| Topic 6 | 1% strain gives 0.25 eV (reported in the paper, not derived) | not recomputed | taken from the paper (Fig. 6) | not applicable |

## 3. Quotations

All 57 claim texts in `claims.json` were compared with the text of the PDF by a script that normalizes page-number lines, hyphenation and superscripts. 54 matched as a contiguous string. B-01, D-01 and D-13 are verbatim but interrupted by a page break or a figure caption in the PDF, and the registry header says so. All locations were checked against the page images for the headline claims and a sample of the others. One location needed correction earlier (the C-07 basis, see Corrections log). Quotations from sources in `citations.json` and `04_references/` were copied from the text or abstract that was read and are within 40 words.

## 4. Consistency

A script compared the verdict, severity and confidence of every claim in its scrutiny block (`03_scrutiny/group_A.md` to `group_F.md`), the Appendix A table of `06_synthesis.md` and `claims.json`: 57 of 57 agree. The counts in the synthesis (26 Supported, 15 Partially Supported, 10 Unsupported, 4 Contradicted, 2 Cannot Evaluate) agree with `claims.json`. The citation-verification line (all) agrees with `citations.json`, where every source is confirmed or corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-07 (Critical) | The abstract says "suggesting", the heat capacity shows the order suppressed by about 3 T, magnetization is not saturated but the field-polarized state is partly reached, and similar field-induced Fermi-surface changes are reported in [43, 44, 33]. | yes: the hedge does not change that no probe of the electronic structure is shown; the 4 T scale is acknowledged (C-08); [43, 44, 33] were not read and no verdict rests on them; the alternatives (orbital MR, reorientation) are named and the paper's own mobility gives mu B near 1 at 9 T | answered with evidence; verdict kept |
| B-09 | The upturn only at 2-2.5 K shows it is magnetic, not orbital. | yes: orbital MR returns when spin-scattering saturates, which is also a low-temperature effect; no field-dependent carrier density is shown | answered with evidence |
| B-11 | Semiclassical multiband analysis is standard; the Hall sign change is the textbook signature. | yes: a magnetization-driven term would also give a low-field dip at the 0.8 T crossover, and none was tried | answered with evidence |
| B-12 | The fit was made to sigma_xy only, where it matches; sigma_xx is affected by field-dependent scattering. | yes: field-dependent scattering means constant mobilities are not valid, which undermines the fit; the zero-field conductivity is off by 6.6x regardless | answered with evidence |
| B-13 | The change from three to two bands reflects the smearing of a pocket at higher T. | yes: no fit-quality comparison is given and parameters change non-monotonically | none (the finding states what is missing) |
| C-04 | The phase phi2 could hide a sign change of C2. | yes: the plotted amplitude has no sign change and phases are not reported; a pi shift is equivalent to a sign flip | answered with evidence; severity stays Major because C-03 carries the headline |
| D-05, D-06 | The paper hedges ("suggests"); linear sigma1 is a property of Dirac and Weyl semimetals generally. | yes: [C-001] gives the chemical-potential-at-the-node and small-Drude conditions; the estimate of EF is marked as illustrative | answered with evidence |
| D-08 | "Consistent" means the same order of magnitude and trend. | yes: the review states that this reading holds, and quantifies the 21% against 46% difference | none (the finding already stops short of calling it inconsistent) |
| D-11 | The conclusion is stated cautiously ("better described"). | yes, the narrow gap is a calculation result and the Drude weight shows a degenerate conductor | none |
| E-02 | The abstract says "calculations revealed", not "measured". | yes: the review separates what was computed from what is selected by experiment | none |
| E-06 | "can account for" is a possibility, not a claim. | yes: no transport or Fermi-surface calculation links the band shifts to rho(theta) | none |
| F-01, F-02 | The conclusions are worded as "suggest" and the paper says "close to". | yes: F-01 is blocked by C-07; F-02 rests on a functional- and lattice-dependent calculation | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | In the first record check, ref. [18] failed because the DOI I had guessed was wrong, and ref. [54] was omitted from the batch; [46] hit a rate limit | DOI found by title search (10.1073/pnas.1810842115) matches; [54] and [46] re-run and matched; Phase 1 sentence updated to 55 references | 01_checklist_and_references.md | none | no |
| 2 | ref_16.md said "Al-Sawai and 8 more" | now "7 more", as in the record | 04_references/ref_16.md | none | no |
| 3 | ref_59.md first stated a formula for the Drude weight from recall | replaced with a description of what the opened text says, and the quotation | 04_references/ref_59.md | D-10 | no |
| 4 | Basis of C-07 first contained "C-001 not applicable" | replaced by paper locations | claims, scrutiny group C | C-07 | no |
| 5 | Wording slips in B-08 and B-11 | corrected | scrutiny group B, registry | B-08, B-11 | no |
| 6 | blocked_by lists double-counted on D-06, D-11 | removed; B-13 (blocked by B-12) and F-01 (blocked by C-07) kept | scrutiny groups B, D, F | D-06, D-11 | no |
| 7 | An extraction headline item H10 (resistivity semiconductor-like) was listed as a headline, but is judged in B-02 as non-headline | removed from the headline list; H7 reworded to match E-06's separation | 00_extraction.md | B-02, E-06 | no |
| 8 | The resistivity ratio was written as 6.7 | recomputed as 6.6 (4.3 / 0.651) | 05_methods.md, scrutiny group B | B-12 | no |
| 9 | The citation_verification field in `run.json` first read "partial" | set to "all" after `citations.json` was completed (all eleven sources are confirmed or corrected) | run.json | none | no |

No verdict, severity or confidence was changed to satisfy the validator; none was changed in this phase.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. The only source with a recorded error is C-011, where the error is in the paper's own citation (venue), and the review uses the corrected record.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in `citations.json`. Limits not recorded as citations: references [43], [44] and [33] were not read in full and no verdict rests on them (Appendix C of the synthesis); the abstract-only sources (C-006 to C-011) are used only for what their abstracts say, which is why D-13 and E-09 are Cannot Evaluate.
