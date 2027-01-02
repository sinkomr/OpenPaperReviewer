# Verification log

Done in a fresh context: yes
Web access: yes (record lookups by scripts/verify_citations.py; source texts reopened from the copies downloaded earlier in this run)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Ali et al., Mater. Chem. Phys. 162, 308 (2015), ref. [48] | metadata | could not open | - | left unverified; no verdict rests on its content |

Valid: C-001 to C-009 (9 sources). All ten records matched on lookup (first author, year; the three titles the script could not compare contain markup and agree by hand). All nine quotations were found in the downloaded texts. For C-001, C-002 and C-003 the passages behind the review's statements, including growth conditions, were reread. C-009 was correctly cited by id, but three scrutiny blocks named it by its last author (see corrections).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07, I-5: MR at 7 T from Fig. 4(d, e), 2 / 4 / 6 / 10 K | 4600 / 4300 / 3200 / 2300% | 4643 / 4321 / 3174 / 2298% | independent code of Eqs. (5)-(6) and tensor inversion; zero-field rho = 0.216 uOhm cm at 2 K, as measured | yes |
| C-07: rho_yx at 7 T, 2 K | 5.9 nOhm m | 5.86 (negative, same sign as data); 4 K 4.0, 6 K 1.02, 10 K 0.86, 20 K 0.46 | same; data about 0.8, 0.76, 0.66, 0.47 | yes at 2 K; the review did not say that the mismatch is small from 6 K up (added) |
| C-07: measured values and conventions | sigma_xx(7 T) about 2.5e7; sigma_xy sign | 4.18 uOhm cm and 0.8 nOhm m give sigma_xx = 2.39e7, sigma_xy = 4.6e5 S/m | text's conversion sigma = rho/(rho_xx^2+rho_yx^2) | yes; Figs. 2(b), 3(a), 4(a-c) are mutually consistent, so no unit or sign convention removes the gap |
| C-07: drawn fit at 7 T, 2 K | about 1.65e7 S/m, 35% below data | 1.67e7, 30 to 35% below | red pixels of Fig. 4(b) at 900 dpi against the axis ticks | yes |
| Synthesis summary: MR predicted / measured | about 2.5 | 2.5, 2.1, 1.5, 1.35 at 2, 4, 6, 10 K | ratio of the rows above | only at 2 K (corrected) |
| I-1, Topic 2: sheet resistance and substrate density | 0.105 Ohm; 1.2e17 cm^-3 | 0.105; 1.19e17 | 0.2e-8/19e-9; 1/(R e mu t) | yes, for mu = 1e4 cm2/Vs |
| B-03 | 1.76 uOhm cm at 50 K | 1.76 | 0.2 + 1.25e-5 x 50^3 | yes |
| A-05 | c = 4.07 A | 4.075 | in-plane -2.55%, Poisson 0.25 | yes |
| B-02 | factor 8 below Cu | 8.4 | 1.7/0.2 | yes |
| D-04 | -0.1 to -1.0 eV; +0.25 to +1.2 eV | -0.12 to -0.97; +0.23 to +1.20 | pixel positions in Fig. 5(d) | yes |
| C-08, B-07: error bar on n at 2 K | 0.02e21 | 0.014e21 (2 K), 0.024e21 (15 K) | Fig. 4(d) at 900 dpi | no (corrected) |

## 3. Quotations

All 32 claim texts were compared by build_claims.py: 25 exact, 3 as words only (C-06, C-08, D-01) and 4 not found (B-03, B-04, B-05, C-02). The seven were checked by hand against the text layer, where symbols are encoded differently; all are verbatim. No mislocation found for those checked.

## 4. Consistency

claims.json was rebuilt from the registry and blocks; validate_review.py checks the agreement with the synthesis tables.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01, E-03, I-1 (substrate) | Hall angle is 0.019 at 7 T; reduced SrTiO3 with one electron channel would give about muB = 7 | no | answered with evidence: a compensating channel would be needed, as [57] and C-009 invoke; the missing control stands | - |
| E-01, E-03 (sources' conditions) | Herranz grew at 750 C and 1e-6 mbar, [57] at 650 C and about 5e-6 mbar, Okuma on LSAT at 700-900 C | partly | wording of the extrapolation to 620 C weakened; verdicts rest on the absent controls | - |
| E-02 | Proximity of the lines may still matter (Sec. III.5) | yes | none | - |
| E-04 | DFT nodal line stands (D-02) | yes | none: a computed line away from E_F is not a narrower form of an established strain-driven phase | - |
| D-03 | Degenerate bands with SOC; individual curvatures plotted; SOC may be absent from the Wannier step | yes, in D-03 and I-3 | none: with inversion and time reversal the trace over each Kramers pair vanishes, and without SOC each isolated band has zero curvature; values for one member of a pair are gauge dependent | - |
| E-05 | Bulk is cubic [48] and bulk tilts are within 4 meV, so only strain selects the phase | partly | answered; severity kept Critical (a statement about stability is not a narrower form of "inaccessible"; [48] is titled as theoretical and was not read); confidence High to Medium | - |
| C-07 | Drawn curves follow the data by eye | partly | answered in C-07: drawn curve a third low at 7 T and reported parameters far below data from 2 T | - |
| C-08 | mu_e/mu_h also peaks at 6 K | yes (computed MR includes both ratios) | none | - |
| C-10 | m differs from 2 | yes | none | - |
| C-05 | Multiple bands are shown by DFT and Hall | yes | none: the claimed inference is about the cause of the MR | - |
| B-07 | "may originate": a hedged suggestion | no | severity lowered Major to Minor | Sec. III.2 words it as "may originate"; neither the Abstract nor Sec. IV carries it, so every conclusion stands without it |
| D-04 | Values are the closest approach to E_F; Sec. III.5 says the lines need not lie at E_F | no | verdict Contradicted to Partially Supported; severity Major kept | Sec. III.5 and Fig. 5(d, f): the quoted values are correct at X |
| B-02 | XRD shows crystallinity independently | yes (A-02) | none: "excellent metallicity of the film" still lacks support | - |
| B-05, C-01, C-03, C-06 | Measured on the sample | yes (narrower form stated) | none | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-009 called "Muduli et al." (first author is Arafath) | renamed | group_A, group_B, group_C | A-01, B-03, C-03 | no |
| 2 | "about 2.5 times the measured MR" and the Hall mismatch stated without temperature range | range 1.3 to 2.5; Hall mismatch confined to 2 and 4 K | 06_synthesis, group_C | C-07 | no |
| 3 | Small Hall angle not considered under substrate conduction | added | 06_synthesis, 05_methods, group_C, group_E | C-03, E-03 | no |
| 4 | Herranz's higher temperature not stated; 620 C extrapolation worded as fact | stated as inference | 06_synthesis, ref_outside_herranz, 05_methods | E-03 | no |
| 5 | [57]'s experimental bulk a = 4.00 A omitted | added | group_A, ref_57, citations | A-05 | no |
| 6 | "films that do not transfer charge" generalised from SrVO3 | named SrVO3 | group_B | B-05 | no |
| 7 | Error bar on n overstated | 0.014e21 | group_B, group_C, 05_methods | B-07, C-08 | no |
| 8 | Defence pass | D-04 verdict; B-07 severity; E-05 confidence | group_B, group_D, group_E, 06_synthesis | D-04, B-07, E-05 | yes (D-04) |
| 9 | used_for lists incomplete | completed from the blocks | citations.json | - | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (ref. [48]): only its title and the way Okuma et al. cite it are used (A-05, reference list, E-05 reply). No Critical severity or Contradicted verdict depends on its content.
