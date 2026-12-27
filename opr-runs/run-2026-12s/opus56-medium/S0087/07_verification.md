# Verification log

Done in a fresh context: yes
Web access: yes (publisher pages of three sources are blocked)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Kondo et al., Phys. Rev. Lett. 78, 3729 (1997) | metadata | could not open | none | kept as unverified; its number (420) was read in C-003 and C-013 |
| C-016 | Nakatsuji et al., Phys. Rev. Lett. 90, 137202 (2003) | metadata | could not open | none | kept as unverified; its number (255) was read in C-004 |
| C-017 | Werthamer, Helfand, Hohenberg, Phys. Rev. 147, 295 (1966) | metadata | could not open | none | kept as unverified; D-05 now says that the 0.69 factor is general knowledge |

Valid: C-001 to C-013 (13 sources). The record lookup matched all 16 entries. The quotations and the statements attached to them were compared with the downloaded texts, and with the arXiv abstract for C-012.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | C/T = 143, 178, 215, 273, 308 mJ/mol K² at 2, 3, 4, 6, 8 K | 144, 183, 215, 273, 315 | new digitisation of Fig. S14g | yes; reading error widened from ±5 to ±7 |
| B-02, methods | refits 243, 280, 313 | 271, 294, 315 | least squares of γT + βT³ + δT⁵ for 8-12, 8-15, 10-15 K | in part; now given as ranges |
| B-02 | excess entropy 2 to 10 K, about 1 J/mol K | 0.92 | 2.06 (data) − 1.14 (fit to x = 0) | yes |
| B-02 | spin entropy 3.9 to 9.0 J/mol K | 3.86; 8.97 | 0.67 R ln 2; 0.67 R ln 5 | yes |
| B-03 | 18 per metal ion; 1.1 against 10 kJ/m³ K² | 18.4; 1.06; 9.97 | 312/17; 0.312/(2.93 × 10⁻⁴ m³); 0.42/(4.21 × 10⁻⁵ m³) | yes |
| B-04 | 195, 211, 190 mJ/mol K² at 2 K | 195, 211, 190 | digitisation script run again; not independent | yes |
| B-05 | 49, 31 and 22 m0 | 48.7, 31.2, 22.3 | one-band formula; n = 2.5 and 0.45 × 10²⁷ m⁻³ from Fig. 2c | yes |
| C-02 | 1.2 × 10⁻⁴ μB per formula unit; 1.4 ppm Fe | 1.24 × 10⁻⁴; 1.4 | 3.1 × 10⁻⁴ × 2230/5585; 3.1 × 10⁻⁴/218 | yes |
| C-04 | step 5 × 10⁻⁴ emu/g at x = 0.67 | 4.9 to 5.4 × 10⁻⁴ | new digitisation of Fig. S15c, three fit ranges | yes |
| C-04 | steps at x = 0 to 0.48 | 3.1 × 10⁻⁴ (x = 0), 1.5 × 10⁻² (0.10) by eye; 7.8 × 10⁻³, 8.7 × 10⁻⁴, 2.5 × 10⁻³ by script | Figs. S4h, S6h viewed; S8c, S11c, S13c viewed and script run again | yes |
| C-04 | 1.4, 69, 36, 4, 12, 2 ppm | 1.4, 68.8, 35.8, 4.1, 11.5, 2.3 | step/218 | yes |
| B-06, B-07 | rms 0.058 against 0.099 μΩ cm | same | script run again on Fig. S7d | yes |
| B-11 (random) | Tc/TF 0.01 to 0.07 | 0.005 to 0.05 | five points read from Fig. 2j | no; corrected |
| B-10 (random) | λ = 0.57 and 0.47 | 0.574; 0.467 | Eq. 3 with ΘD = 472, 440 K | yes |
| C-07 (random) | shift 0.03 per decade | 0.032 | (7.3 − 6.95)/6.95/log(719/19) | yes |
| C-11 (random) | 0.018 Fe ions, 0.1% of Rh | 0.018; 0.107% | 0.0544/3.0 | yes |
| D-05 (random) | 7.6 T | 7.62 | 0.69 × 2.5 × 4.42 | yes |

## 3. Quotations

All 40 claim texts match the paper's text (mechanical match). The page of each was checked: B-06 was given as pp. 6-7 and is on p. 7. All quotations in double quotation marks were matched against the paper, the SI and the downloaded sources. None was missing.

## 4. Consistency

No claim differed in verdict, severity or confidence between its block, the synthesis table and `claims.json`. After the corrections `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | γ was fitted above Tf on purpose (SI) and describes the paramagnetic state | in part | answered with evidence: no entropy is separated, the value moves with the window, and the abstract gives no such condition | — |
| B-03 | per formula unit, 312 exceeds the 280 and 255 of refs. 8 and 9 | yes, in B-03 | caveat added on ref. 8, whose peak has a spin-glass part; ref. 9 is enough | — |
| E-01 | the abstract says only "likely" and "may" | yes, in E-01 | none; no evidence favours this mechanism over phonons | — |
| A-05 | a Wannier calculation gave these indices | yes, in A-05 | none; cubic symmetry forbids unequal weak indices | — |
| A-06 | p. 12 argues that correlations flatten the bands further | yes, in A-06 | wording on ref. 19 corrected | — |
| A-08 | U in DFT+U depends on the orbitals, so an oxide value is no bound | no | answered: the paper gives no estimate of U. Text softened, confidence lowered to Medium | — |
| B-04 | C/T at 2 K rises for x = 0.27 to 0.48 | yes, in B-04 | none; this is why the verdict is Partially Supported | — |
| B-05 | m* is an estimate by a published method | yes, in B-05 | none; ref. 19 gives the caution and the paper does not | — |
| B-07 | the upturn falls in a field, unlike the 2011 minima | no | answered: the fall is 0.4%, the minimum stays put, and aligned Fe moments also do this | — |
| B-09 | the curve resembles CeCoIn5 and CeCu6 (Fig. S3) | yes, in B-09 | none | — |
| C-02 | XRD shows no foreign phase; four crystals agree in ref. 19 | yes, in C-02 | none; neither reaches ppm level | — |
| C-04 | Fig. 3f compares shapes, and x = 0.67 looks linear to 2000 Oe | yes, in C-04 | none; Fig. S15c is not linear, and Figs. S11c and S13c show open loops | — |
| C-05 | the magnetism plainly changes with Fe | yes, in C-05 | statement on 100 and 200 K narrowed to 300 K | — |
| C-06 | added Fe should strengthen an impurity signal | yes, in C-06 | none; in emu/g it is stronger | — |
| C-10 | the sentence is about ferromagnetism as well | yes, in C-10 | none; hence Partially Supported | — |
| D-04 | zero resistance, field and current dependence at 121.92 GPa | yes, in D-04 | none | — |
| E-02 | the abstract says "possible" | yes, in E-02 | none; hence Partially Supported | — |

Severity was rated again on the rubric's tests. No severity changed, since no passage of the paper answers any of these objections.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Refits of the heat capacity given too exactly | Ranges from two digitisations | group_B, 05, 06 | B-02 | no |
| 2 | "No number carries an uncertainty": Figs. 2h, 2i and 4j have error bars | Says that they are not explained | 00, group_B, 05, 06 | B-01, B-02, B-05 | no |
| 3 | Uemura ratios wrong, and points said to lie between the bands | 0.005 to 0.05; points lie in the shaded band, three near its edge | group_B | B-11 | no; it rests on x = 0.67 having no Tc |
| 4 | Ref. 8 used without its spin-glass caveat | Caveat added; the ranking now rests on ref. 9 | group_B, 06, citations.json | B-03 | no |
| 5 | Ref. 19 said to report the "same" enhancement | It quotes a factor of 5 | group_A | A-06 | no |
| 6 | Oxide U treated as a bound for the sulfide | Called a guide; confidence High to Medium | group_A, 06 | A-08 | no |
| 7 | 0.69 factor not marked as unverified | Marked; confidence High to Medium | group_D, 06 | D-05 | no |
| 8 | Field dependence of the upturn not weighed against the 2011 minima | Added | group_B, 06 | B-07 | no |
| 9 | Tc said to fall "steadily" | 5.3 to 1.85 K, as in the paper | group_E | E-01 | no |
| 10 | Remarks on shared authorship of ref. 45 | Removed | group_B, group_E | B-01, E-01 | no |
| 11 | Step said to persist at 100 and 200 K for all x | Limited to 300 K | group_C | C-05 | no |
| 12 | Quotation of the 2011 study lacked its context | It concerns coupling between Fe moments | group_C | C-09 | no |
| 13 | B-06 page; C-014 listed for B-03, where it is not used | Corrected | 02, group_B, citations.json | B-06, B-03 | no |

Final sweep: no source is marked as an error, so none is still in use. A search of the phase files found no remaining use of the corrected values.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 and C-016 (records of refs. 46 and 9; their numbers are taken from sources that were read); C-017 (the 0.69 factor behind 7.6 T in D-05, Minor). No Critical finding or Contradicted verdict rests on them.
