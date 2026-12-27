# Methods deep-dive

## Topic 1: Samples and composition
**What the paper does.** Surfactant emulsion polymerization; elemental analysis with NMR (Table I).
**Standard practice.** Feed and measured composition with uncertainty, per batch.
**Assessment.** Sound in outline: the C/N ratios of Table I agree with the stated fractions (A-01). Gap: no uncertainties, 1% sample measures 1.57% MBA, footnote 47 misprints 6.0 as 0.6.
**Claims affected.** A-01, A-02.
**What would close it.** Table S2 with uncertainties.

## Topic 2: Dynamic light scattering
**What the paper does.** Multi-angle DLS, Γ against q², temperature equilibration 10-15 min, c ≤ 0.004 wt%.
**Standard practice.** Cumulant analysis with polydispersity reported [C-009].
**Assessment.** Sound and the strongest part: smooth transitions, a pH control on the same particles. Gaps: PDI tables not supplied; Stokes-Einstein formula printed without D (p. 4); one transition temperature disagrees with the plotted fit curve (B-05).
**Claims affected.** B-01 to B-09.
**What would close it.** Table S5 and the fit function.

## Topic 3: Static light scattering
**What the paper does.** Zimm analysis, 20-150°, 0.0025-0.15 g/L.
**Standard practice.** Show Zimm plots, dn/dc, and polydispersity [C-002].
**Assessment.** Sound design with pNIPAm controls. Gap: for Rg near 21-28 nm, qR at 150° is about 0.5-0.7, so the angular variation is small (about 10-17% in Kc/R) and dust or aggregates matter; the Zimm plots are in the missing supplement. Reviewer's calculation: q = 4π(1.33)sin(θ/2)/632.8 nm = 0.0255 nm⁻¹ at 150°.
**Claims affected.** C-01 to C-09.
**What would close it.** Figs. S14-S16 and PDI.

## Topic 4: Viscometry and extraction of k
**What the paper does.** Fixed-intercept Einstein-Batchelor fit, eta_w from a correlation; concentration ranges from 0.03 wt% to 0.8 wt%.
**Standard practice.** Dilute-limit extrapolation with residuals; solvent viscosity fitted or measured [C-008]; coefficient cited correctly [C-007].
**Assessment.** Gap. Fixed intercept misses pH 8 data (D-03); at 40 °C the fitted k depends on window, 0.087 (c ≤ 0.31) to 0.157 (c ≥ 0.39) per wt% (D-05); no uncertainty or window stated for k. The coefficient 5.9 is attributed to Ref. 57, whose abstract gives 6.2; effect negligible.
**Claims affected.** D-02 to D-06, E-01, E-04, E-06.
**What would close it.** Residual plots, fit-window test, blank viscosity at matched pH.

## Topic 5: Comparison of the two volume measures
**What the paper does.** Normalises Rh³ and k at 25 °C (Fig. 6).
**Standard practice.** One stated metric, errors on the difference or quotient.
**Assessment.** The decoupling at pH 4 is large and robust (E-04). Gap: no stated metric; the pNIPAm control differs in quotient (E-01); the crosslinking ranking depends on the metric (E-06).
**Claims affected.** E-01 to E-07.
**What would close it.** Tabulated values with errors.

## Topic 6: Salt-free charged suspensions: controls for the mechanism
**What the paper does.** No added salt or buffer; pH adjusted with NaOH or HCl.
**Standard practice.** Unverified reviewer judgement: vary salt to separate electroviscous from structural effects; check aggregation at the viscometry concentrations and temperatures.
**Assessment.** Gap, and the main one for the interpretation. Reviewer's hypothesis: with [H+] = 1e-4 M the Debye length can reach about 30 nm (0.304/√0.0001 nm), comparable to the 26-29 nm collapsed radius; counterions from the gel lower it at higher c. It is sensitive to the true ionic strength, which is not given.
**Claims affected.** F-01, F-05, F-06.
**What would close it.** Viscometry and DLS at 1-10 mM salt.

## Topic 7: Statistics and replication
**What the paper does.** Error bars as "standard deviation from independent measurements" (Figs. 3, 5); two or three efflux times.
**Standard practice.** Number of independent preparations stated.
**Assessment.** Gap: n and unit of replication unstated; one batch per composition appears to be used.
**Claims affected.** C-05, E-06.
**What would close it.** State n and batches.

## Topic 8: Availability and presentation
**What the paper does.** No data or code statement; supplement not posted.
**Assessment.** Gap: Figs. S1-S18 and Tables S1-S13 are unavailable. Cosmetic: Fig. 6 caption says "k and Rg" where Rh appears meant; "Figure 4(b)" does not exist; Sec. III.C cites Fig. S17 for two different data sets; Table S5 is called double-sigmoidal in Sec. V and sigmoidal in Sec. III.A.
**Claims affected.** D-01, B-05, B-10.
**What would close it.** Post the supplement and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 8 |
| P-2 | calibration described | not enough detail to tell | D-06; Topic 4 |
| P-3 | uncertainties carried through | departs | Topics 4, 5 |
| P-4 | controls present | complies | B-15, E-02 |
| P-5 | alternatives measured | departs | F-01; Topic 6 |
| P-6 | controls isolate variables | complies | B-15, E-01 |
| P-7 | independent structural probe | departs | B-12, F-01 |
| P-8 | conclusions within scope | departs | F-06 |
| P-9 | numbers recompute | departs | A-02, B-11 |
| P-10 | figures match text | departs | B-05 |
| P-11 | processing described, robust | departs | D-03, D-05; Topic 4 |
| P-12 | Rg/Rh data quality shown | not enough detail to tell | C-04; Topic 3 |
| P-13 | dilute-limit fit and solvent | departs | D-03, D-06 |
| P-14 | stated comparison metric | departs | E-01, E-06 |
| P-15 | electroviscous and clustering excluded | departs | F-01; Topic 6 |
| P-16 | cited results match | departs | B-14, C-08, F-02 |
| P-17 | DLS analysis, estimate assumptions | departs | B-10; Topic 2 |
| P-18 | replication stated | departs | Topic 7 |

## Effect on verdicts

No verdict changed.
