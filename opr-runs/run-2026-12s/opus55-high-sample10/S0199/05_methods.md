# Phase 5: Methods deep-dive

Nine topics. Topics 1–4 are the structural and chemical chain on which the headline claims about site preference (C-06), Mn2 vacancies (C-07) and Sb2 mixing (C-08) rest. Their gaps compound: Cr is not in the refinement model (Topic 1); the line profiles that place Cr are qualitative (Topic 2); the composition is not measured (Topic 3); and the valence model is not charge balanced (Topic 4). Topics 5–7 concern the magnetic and thermal measurements. Topics 8–9 cover uncertainty handling and availability across the paper.

Labels: each topic states what the paper reports (with page), then the standard, then the review's assessment. Numerical results computed by the review are marked as calculations; the scripts are described in the Phase 3 blocks named.

## Topic 1: Single-crystal occupancy refinement

**What the paper does.** Six doped compositions refined in P63/mmc with Mo Kα at ~302 K, 34 parameters each, R1 0.025–0.055 and GoF 1.05–1.21 (Table S1, pp. 25–26). "All Mn and Sb sites were initially relaxed" (p. 6). In the final models the Mn2 and Mn3 occupancies are free, Sb2 is shared with a "Mn4" species with the two occupancies summing to 1, and Mn1, Sb1, K1 and all O are fixed at 1 (Table S2). No Cr appears in any refinement model. Instead the Mn3 deficit is read as Cr, because ZCr/ZMn = 0.96 (p. 6).

**What standard practice requires.** Occupancy refinement can tell apart only species whose scattering powers differ appreciably. Where two models give the same electron count, such as a vacancy versus a lighter substituent, or Sb with vacancies versus Sb/Mn mixing, both should be refined and compared, or a contrast-rich probe should be added: neutron diffraction, resonant (anomalous) X-ray diffraction at the Cr or Mn K edge, or a measured-composition constraint. This is standard crystallographic practice. It is an unverified judgement here, because no benchmark source was opened (P-23).

**Assessment.** Sound in part, with a gap.
- *Sound.* The refinements are of good quality by their reported residuals. The e.s.d.s are given in the SI. HAADF images agree with the cell (C-01).
- *Gap 1: the data cannot locate Cr.* ΔZ = 1 between Cr and Mn means that full Cr occupation of Mn3 removes at most 1/25 of that site's electrons. The review's calculation (block B-02): Cr lowers the apparent occupancy of a Mn site by 0.04–0.05 per unit Cr fraction, so with all nominal Cr on Mn3 (Cr fraction 1.5x) the apparent Mn3 deficit is at most 0.002–0.019 across the series. The observed deficits (0.005–0.032, Table S4) are about twice that maximum, at 1.5–3σ, at five of six compositions. So the deficit is not "validated" by Cr. It requires vacancies or another species as well, and the Cr site cannot be read from it (B-02 Contradicted).
- *Gap 2: same-electron-count models were not compared.* Two cases arise. Mn2 "vacancies" are indistinguishable from a lighter substituent on Mn2, Cr included, at 1 electron per Cr (C-07). The Sb2/Mn4 split is indistinguishable from Sb2 with vacancies: the review's calculation gives an Sb-only occupancy of f ≈ 0.86 as electron-equivalent to 26.7 % Mn on Sb2 (C-08).
- *Gap 3: an inconsistency between tables.* At x = 6.67 % the Mn2 occupancy is 0.904(6) in Table S4, but Table 2 lists a vacancy of 12.0 % (B-03).
- *Gap 4: misprint and missing parent refinement.* The wR2 of 0.512 for x = 13.3 % is presumably a misprint. The x = 0 structural values come from an unstated source (Fig. 1b, Tables 1–2).

**Claims affected.** B-01, B-02, B-03, B-04, B-05, C-06, C-07, C-08, C-09, D-09, F-02.

**What would close it.**
- Refine Cr-containing models with the Cr content fixed at the measured value: Cr on Mn3 only, Cr distributed over sites, and Cr on Mn2. Report R1, wR2 and Hamilton tests for each.
- Refine Sb2 with vacancies against Sb2/Mn mixing.
- Add neutron powder diffraction or anomalous diffraction near the Cr K edge (5.989 keV). The coherent neutron scattering lengths of Cr (≈3.6 fm) and Mn (≈−3.7 fm) have opposite signs; these values are recalled, not checked in this run.
- Deposit the CIFs and give the source of the x = 0 values.

## Topic 2: Atomic-resolution STEM-EDS line profiles

**What the paper does.**
- Data: one composition (nominal x = 10 %), two areas, probe-corrected Titan Themis at 200 kV with SuperX detectors (p. 4). Atomic-fraction line profiles along c (Fig. 2a), HAADF (Fig. 2d) and maps for area 2 (Fig. S1).
- Reading: Cr "double peaks" coinciding with Mn3 (C-02); no Cr peak at the Mn2 positions (C-03); Mn peaks at Sb2 in some groups (C-04); "asymmetric" Mn2 peak heights, taken as evidence of vacancies (C-05).
- Not stated: dwell time, dose, frame count, drift correction, k-factors or ζ-factors, background model, integration width, and any noise level or uncertainty on the profiles.

**What standard practice requires.**
- Quantitative atomic-column EDS has to account for probe channelling and cross-talk between neighbouring columns, report signal-to-noise, and show raw counts as well as derived fractions [C-008] (record only; this standard is an unverified judgement).
- A null for site-selective signals is also needed, for example the Cr profile across a column that should hold no Cr, with its scatter.
- The geometry matters in this structure. The review's calculation from the Table S2 coordinates (block C-03) puts Mn2 ±0.49 Å from Sb2, so the two Mn2 atoms are 0.97 Å apart and form one feature with Sb2 in a projection along c. The kagome layers sit ±2.6 Å away. A peak "at Mn2" and a peak "at Sb2" are therefore not separable at the broadening the paper itself describes.

**Assessment.** A gap.
- *Sound.* The HAADF contrast agrees with the cell. The Mn3 rows are well separated from the other cation rows. A Cr signal that rises at Mn3 positions is qualitatively consistent with Mn3 preference.
- *Not shown 1.* Neither the magnitude of the Cr modulation nor its comparison with noise is given. With no uncertainties and no raw counts, C-02 to C-05 cannot be checked quantitatively.
- *Not shown 2.* The Mn1 (2b) site is not marked, so Cr on Mn1 is not tested (Q-6).
- *Not shown 3.* Only one composition was examined, so no trend with x is shown.
- *Not shown 4.* The group selection for the "asymmetric" peaks is not explained (P-21).

The site preference therefore rests on qualitative peak coincidences in two areas of one sample.

**Claims affected.** C-02, C-03, C-04, C-05, C-06, C-08, D-11, F-01, F-02.

**What would close it.**
- Show raw Cr-K and Mn-K count profiles, with Poisson error bars and integration widths.
- Compare against simulated EDS line profiles that include channelling, for Cr-on-Mn3 and for random-Cr models (for example multislice with inelastic potentials).
- Report the Cr fraction per column type, with its uncertainty, averaged over many unit cells.
- Repeat on a second composition, preferably x = 25 %.

## Topic 3: Sample preparation and actual composition

**What the paper does.**
- Synthesis (pp. 3–4): Sb2O3, MnO and Cr2O3 with 60 % excess K2CO3 in alumina at 1200 °C for 12 h, re-annealed "several times" until phase pure, then washed with water. The atmosphere is not stated, nor how the single crystals were obtained.
- All compositions are nominal. Cr2O3's high melting point is offered as the reason the loading is retained (p. 5, A-05).
- SEM-EDS was performed: "Multiple points and areas were examined from each sample to get the K:Sb:Mn:Cr ratio" (p. 5). No result is reported.

**What standard practice requires.**
- The composition of a substituted series should be measured (EDS/WDS, ICP) on the samples, and on the crystals used for structure work, and reported with its uncertainty (P-30).
- This matters most here because Cr can be lost, rather than retained, under these conditions. In excess alkali carbonate at 1200 °C in air, Cr3+ can oxidise to soluble alkali chromate, which a water wash would remove. That route is speculation on general Cr chemistry; it was not checked against a source in this run.

**Assessment.** A gap.
- *Sound.* PXRD shows single-phase patterns at every x (A-01). The a parameter decreases with x (A-02), which shows that some Cr enters the lattice.
- *Missing.* The Cr content of every sample is assumed. The melting-point argument does not address the plausible loss route (oxidation and dissolution). The measurement that would settle it was made but not reported.

Every quantity normalised per Cr or plotted against x inherits this uncertainty: occupancy trends, Δθ against vacancy, μeff, ΔSmag per magnetic ion, and the "highest Cr concentration" spin glass.

**Claims affected.** A-04, A-05, A-06, B-03, B-04, C-09, E-02, E-12, E-17, F-02.

**What would close it.**
- Report the SEM-EDS ratios already measured (mean ± s.d. over points, for each x).
- Add ICP-OES on bulk powders.
- Measure the composition of the actual SCXRD crystal and the STEM lamella.
- State the synthesis atmosphere and how the crystals were grown.

## Topic 4: Valence assignment and charge balance

**What the paper does.**
- Mn3+ and Sb3+ are assigned throughout and said to be "proved" by XPS (p. 11, Fig. S2; A-08).
- XPS: single-component fits to Mn 2p and to Sb 3d, where Sb 3d5/2 overlaps O 1s. Charge referencing is not stated.
- No bond-valence sums or charge balance are reported.

**What standard practice requires.**
- Every structural formula should be charge balanced.
- Bond-valence sums should agree with the valences assigned to each site [C-005] (record only).
- Mn valence from XPS needs charge referencing and diagnostics beyond the 2p doublet, such as the 3s multiplet splitting, satellites and multiplet fits. Sb valence should come from Sb 3d3/2, which is free of O 1s [C-009] (record only; the standard is an unverified judgement).

**Assessment.** A gap, which the review treats as a contradiction.
- *Calculation (block A-08): charge balance.*
  - Nominal formula: K+ + 3 Sb3+ + 9 Mn3+ gives +37 against 19 O2− at −38.
  - A single Sb valence would have to be 10/3 to balance.
  - The refined site-specific compositions are further from balance: +36.4 to +35.6 against −38.
- *Calculation (block A-08): bond-valence sums.* Using R0 values recalled from Brese & O'Keeffe (not verified in this run) and the Table S2 coordinates:
  - Sb1 ≈ 5.3 and Sb2 ≈ 5.5 (with Sb5+ parameters)
  - Mn1 ≈ 1.9–2.0 and Mn2 ≈ 1.8–1.85 (with Mn2+ parameters)
  - Mn3 ≈ 2.7
  
  This points to Sb5+, Mn2+ on Mn1 and Mn2, and Mn3+ on Mn3. That arrangement is charge balanced, and it changes the CFSE argument (Topic 8; D-02, D-03).
- *Magnetic cross-check.* The measured μeff ≈ 5.2–5.4 μB per (Mn+Cr) exceeds the spin-only value for Mn3+ (4.90 μB). An all-Mn3+ lattice at x = 25 % would give 4.66 μB. Matching the measurement would need g ≈ 2.18, implausible for d4 or d3 ions (block E-02; [C-002]). A mixture with Mn2+ (5.92 μB) does fit.

The XPS as described cannot carry the "proved" claim.

**Claims affected.** A-08, B-05, C-07, C-08, C-09, D-01, D-02, D-03, D-06, D-11, E-02, F-01.

**What would close it.**
- Report the BVS for every site.
- Show charge balance for every refined formula.
- Analyse the Mn 3s splitting and the Sb 3d3/2 line with a stated charge reference.
- Measure Mn L-edge XAS or EELS, which distinguishes Mn2+ from Mn3+ directly.
- Reconcile μeff with whatever valence model is adopted.

## Topic 5: Curie–Weiss fitting

**What the paper does.**
- Data: ZFC χ(T) at 0.3 T, 2–300 K, with the sample-holder background subtracted (p. 10).
- Fit range: "fitted from 100 K to 300 K" in the text (p. 10), but "after fitting the 200 to 300 K region" in the Fig. 4b caption.
- Results: θCW from −162 to −181 K and μeff from 5.20 to 5.42 μB, given without uncertainties (Fig. 4b).
- Interpretation: the spike in θCW at x = 6.67 % is attributed to the minimum of Mn on Sb2 (E-05). The drop in d(Mn3–Mn3) is linked to θCW (E-04).

**What standard practice requires.** Mean-field CW analysis applies only for T ≫ |θCW|: "As the temperature grows close to ∣θCW∣, the mean field treatment breaks down and deviations from the Curie–Weiss law are expected" [C-002]. In practice, report the fit range and show that θCW and C are stable as the lower bound moves. Uncertainties on θCW and μeff should include that variation, plus the uncertainty in sample mass and molar mass (P-26).

**Assessment.** A gap.
- *Sound.* The same procedure was applied to the whole series. The sign and magnitude of θCW (strong AFM) are robust and agree with the parent (E-03 Supported).
- *Fit range.* The two stated ranges disagree. A fit from 100 K, with |θCW| ≈ 170 K, lies within the region where deviations are expected. Even 200–300 K is only 1.2–1.8 |θCW|.
- *Uncertainties.* None are given, so the ≈15 K spike at one composition and the ≈0.2 μB trend cannot be judged against error. Mass and molar-mass uncertainty matter here: μeff scales as √(C/n), so a 2 % error in the moles of magnetic ions moves μeff by 1 %, about 0.05 μB.
- *Absolute μeff.* Its conflict with Mn3+ (Topic 4) is not discussed.

**Claims affected.** E-01, E-02, E-04, E-05.

**What would close it.**
- State the actual fit range.
- Plot θCW and μeff against the lower fit bound (100, 150, 200 and 250 K).
- Give uncertainties.
- Include measured, not nominal, compositions in the molar normalisation.

## Topic 6: AC susceptibility and the spin-glass claim

**What the paper does.**
- Measurement: χ′AC at 100–9984 Hz, 5–50 K, with 10 Oe AC and 10 Oe DC fields (p. 12), for x = 10, 16.7 and 25 %.
- x = 25 % (Fig. 4e): a waterfall plot in a.u., with the peak moving from ≈12.2 to ≈12.6 K (±0.2 K, read off the plot; data spacing ≈0.3 K). From this the paper claims a "doping-induced spin-glass state" (E-09).
- x = 10 % and 16.7 %: described as frequency independent (E-08). Yet Fig. S4 shows χ′ falling by ≈20–30 % with frequency at all temperatures (more at x = 25 %; values re-read in Phase 7).
- Not reported: χ″, ZFC/FC bifurcation, memory or aging tests, and any Mydosh parameter or dynamic scaling fit.

**What standard practice requires.** A spin-glass assignment normally rests on several elements (P-27):
- the frequency shift quantified as δTf = ΔTf/(Tf Δlog10 f), and placed against canonical spin glasses (≈0.005) and superparamagnets (≈0.27) [C-003, quoting Mydosh];
- critical-slowing-down or Vogel–Fulcher fits;
- χ″, ZFC/FC bifurcation, and memory or aging tests.

**Assessment.** A gap.
- *Calculation: Mydosh parameter (block E-09).* With ΔTf ≈ 0.4 K, Tf ≈ 12.3 K and Δlog10 f ≈ 2.0, δTf ≈ 0.016, with a range of 0.008–0.024 from the reading uncertainty. That lies between the canonical and cluster-glass values, so it is compatible with glassy dynamics. But the shift of 0.4 K is comparable to the 0.3 K point spacing and to the reading error.
- *Further problems.*
  - The amplitude dependence on frequency at x = 10 % and 16.7 % (Fig. S4) is inconsistent with the text's "no frequency-dependent behavior". It suggests either an instrumental phase or calibration effect, which needs to be excluded, or glassy behaviour at lower x as well.
  - No measurement other than the 0.4 K shift supports the spin glass. The heat capacity offered as support (E-17) cannot discriminate (Topic 7).

**Claims affected.** E-07, E-08, E-09, E-15, E-16, E-17.

**What would close it.**
- Fit the peak positions with uncertainties and give δTf.
- Show χ″.
- Measure ZFC/FC at low field.
- Carry out memory and aging or field-dependence tests.
- State the AC phase calibration, and explain the amplitude drop in Fig. S4.

## Topic 7: Heat-capacity lattice subtraction and magnetic entropy

**What the paper does.**
- Measurement: Cp of pellets from 1.9 to 100 K, by relaxation (p. 4).
- Lattice subtraction: a single Debye function with n = 32 atoms per f.u., fitted over 70–100 K and subtracted (p. 12, Fig. 5a).
- Entropy: ΔSmag = ∫Cmag/T dT up to ≈100 K, compared with R ln(2S+1) (Fig. 5b–c; pp. 12–13).
- Conclusions drawn: the absence of a λ-anomaly rules out long-range order (E-10), and the canted AFM or ferrimagnetic order is excluded (E-07); entropy below R ln(2S+1) "confirms" no long-range order (E-14); the low ΔSmag at x = 25 % is attributed to the spin glass (E-15).

**What standard practice requires.** The lattice term should come from a non-magnetic isostructural analogue, or from a multi-mode Debye–Einstein fit validated over a wide range (P-28). Fitting a single Debye function over a 30 K window, below |θCW| where magnetic correlations persist, removes part of the magnetic contribution. The entropy should be integrated to temperatures well above |θCW| before it is compared with R ln(2S+1). This is an unverified judgement: no benchmark source was opened.

**Assessment.** A gap.
- *Sound.* The absence of a sharp λ-anomaly is a valid observation (E-10, Partially Supported).
- *Integration range.* With θCW ≈ −170 K, short-range correlations persist well above 100 K. An entropy integrated to 100 K below R ln(2S+1) is therefore expected whether or not order is present, so it confirms nothing (E-14).
- *The ΔSmag pattern.* The 3.4–6.9 J/mol/K pattern across x (E-12, E-13) has no uncertainty and depends on a fit window that sits inside the correlated regime. The x = 25 % drop (E-15) cannot be tied to the spin glass without a robust lattice reference.
- *Canted order.* Cp alone does not exclude canted AFM order with small or broadened anomalies (E-07).

**Claims affected.** E-07, E-10, E-11, E-12, E-13, E-14, E-15, E-17.

**What would close it.**
- Measure a non-magnetic analogue, or the Cp of the parent to higher temperature (≥ 300 K), with a multi-mode lattice fit.
- Show how ΔSmag varies with the fit window.
- Integrate to T ≫ |θCW|, or state that the comparison is not meaningful below that.

## Topic 8: Derived quantities and their uncertainties

**What the paper does.** Several derived quantities are given with no uncertainty:
- bond lengths and angles (Tables 1–2)
- Δθ and the Δθ-versus-vacancy line with R² = 0.9767 (Fig. 3c)
- d(Mn3–Mn3) and d(Mn2–Mn3) (Fig. 4c)
- θCW and μeff (Fig. 4b)
- ΔSmag (Fig. 5c)
- CFSE values (Fig. 3a)

Trends between single compositions are interpreted physically: the Mn-on-Sb2 minimum at 6.67 % (B-04, E-05), the "sudden drop" in d(Mn3–Mn3) (E-04), and the ΔSmag extremes (E-13).

**What standard practice requires.** Uncertainties should be carried from the refinement e.s.d.s into every derived quantity, and trends judged against them (P-3, P-4, P-20, P-22).

**Assessment.** A gap. The review's calculations (scripts described in blocks D-09 and E-04):
- *Δθ.* σ(z O1) = 0.0003 gives σ(Δθ) ≈ ±0.37° at x = 25 %, comparable to the spread of the points.
- *R² in Fig. 3c.*
  - It is 0.977 when recomputed with the Table 2 vacancies, which reproduces the paper.
  - It falls to 0.925 when the Table S4 value at x = 6.67 % is used.
  - It falls to 0.68–0.90 when the x = 0 point is dropped (its source is unstated).
  - "Surprisingly linear" therefore depends on one inconsistent value and one unsourced point (D-09).
- *d(Mn3–Mn3).* (1 − 3x′)a gives 3.0267 Å at 13.3 % and 3.0234 Å at 16.7 %. The σ propagated from x(Mn3) is ≈0.004, 0.002 and 0.015 Å at 13.3, 16.7 and 10 %. The 3.3 mÅ "sudden drop" is at about the 1σ level (E-04).
- *CFSE.* The values are recomputed correctly (D-02). But the comparison that matters is the exchange energy, Cr3+ (d3) minus the displaced ion. Against Mn3+ (d4) it is Oh −0.6, Td −0.18 and TBP +0.08 Δo. Δo differs between sites, and the valence on Mn1 and Mn2 is in doubt (Topic 4), so the CFSE ranking is a qualitative argument only.
- *Sound.* The refinement e.s.d.s themselves are reported, and bond lengths recomputed from the Table S2 coordinates agree with Table 1 (D-04, D-08).

**Claims affected.** B-03, B-04, D-02, D-03, D-09, D-10, D-11, E-04, E-05, E-12, E-13.

**What would close it.**
- Give e.s.d.s on every tabulated distance and angle.
- Put error bars on Figs. 2b, 3c, 4b, 4c and 5c.
- Report the Fig. 3c regression with its uncertainty, with and without the x = 0 point.
- Phrase single-composition features as tentative unless they exceed about 3σ.

## Topic 9: Data, code and supplementary availability

**What the paper does.** The SI (Tables S1–S4, Figs. S1–S4) is included in the PDF and every SI item the text cites is present. There is no data or code availability statement. No CIFs or CCDC/ICSD deposition numbers are given. The SI link reads "xxxxxxx" (p. 14). arXiv lists no ancillary files.

**What standard practice requires.** Structures should be deposited, with CIFs and deposition numbers. Raw diffraction, EDS, magnetometry and Cp data should be available, and so should analysis scripts where they are non-trivial: EDS line-profile extraction, Debye fit and entropy integration (P-1, P-2).

**Assessment.** A gap.
- *Sound.* The tabulated coordinates in Table S2 are complete enough to recompute distances, angles and BVS, which is what this review did.
- *Gap.* Without CIFs and hkl files, the alternative occupancy models of Topic 1 cannot be tested by a reader.

**Claims affected.** None directly; the gap limits the checks in Topics 1, 2 and 7.

**What would close it.** Deposit the CIFs and hkl files with CCDC/ICSD. Publish the raw EDS spectrum images, the χ(T), χAC and Cp data, and the analysis scripts, all in a repository with a DOI.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available with identifier | departs | Topic 9 |
| P-2 | Analysis repeatable from description | departs | Topics 2, 7, 9; claims C-02, E-12 |
| P-3 | Uncertainty on reported quantities | departs | Topic 8; claims D-09, E-04, E-12 |
| P-4 | Uncertainties propagated to derived values | departs | Topic 8; claims D-09, E-02 |
| P-5 | Calibration of quantitative measurements | departs | Topics 2, 4, 6; claims C-02, A-08, E-08 |
| P-6 | Null comparison where effect absent | departs | Topics 2, 7; claims E-14, E-15 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 2; claim C-05 |
| P-8 | Ordinary alternatives tested | departs | Topics 1, 3, 6; claims B-02, C-07, C-08, A-05, E-08 |
| P-9 | Processing steps described | departs | Topics 2, 5, 7 |
| P-10 | Unprocessed data shown | departs | Topics 2, 7; claims C-02, E-11 |
| P-11 | Robustness to processing choices | departs | Topics 5, 7; claims E-01, E-12 |
| P-12 | Independent methods per headline | departs | Topics 1, 2, 6; claims C-06, C-07, C-08, E-09 |
| P-13 | Conclusions match specific results | departs | claims C-06, D-11, F-01, F-02, F-03, E-17 |
| P-14 | Values beyond established limits | departs | Topic 4; claims A-08, E-02 |
| P-15 | Samples and values consistent | departs | Topics 1, 5; claims A-07, B-03, C-09, E-01 |
| P-16 | Derived numbers recomputable | complies | Topic 8; claims D-02, D-04, D-08, D-09 |
| P-17 | Figures show what text says | departs | Topic 6; claims A-03, C-02, E-08 |
| P-18 | Separate panels show different data | complies | claims C-02, E-08 |
| P-19 | Number of independent samples stated | departs | Topics 2, 3; claim C-06 |
| P-20 | Trends judged against uncertainty | departs | Topic 8; claims B-04, E-04, E-05, E-13 |
| P-21 | Selection of what is shown disclosed | departs | Topic 2; claim C-05 |
| P-22 | Scatter consistent with measurement | not enough detail to tell | Topic 8; claims D-09, E-12 |
| P-23 | X-ray contrast and model comparison | departs | Topic 1; claims B-02, C-07, C-08 |
| P-24 | Charge balance and BVS | departs | Topic 4; claim A-08 |
| P-25 | STEM-EDS resolution and quantification | departs | Topic 2; claims C-02 to C-05 |
| P-26 | CW range, robustness, spin-only check | departs | Topic 5; claims E-01, E-02 |
| P-27 | Spin-glass quantification and corroboration | departs | Topic 6; claims E-08, E-09 |
| P-28 | Lattice Cp reference and entropy range | departs | Topic 7; claims E-11, E-14, E-15 |
| P-29 | XPS referencing and valence diagnostics | departs | Topic 4; claim A-08 |
| P-30 | Measured composition of samples | departs | Topic 3; claims A-05, F-02 |

## Effect on verdicts

No verdict changed in Phase 5. (In Phase 7 the severity of A-05 was lowered from Major to Minor; see `07_verification.md`.) The Phase 3 blocks already incorporate the calculations summarised in Topics 1, 4 and 8. Because the gaps compound (Topics 1–4), the headline structural claims C-06, C-07 and C-08 stay at Partially Supported and Major. None is moved to Unsupported, because each has some direct evidence: STEM-EDS coincidence at Mn3 (C-06); a Mn2 electron deficit beyond refinement error (C-07); and an Sb2 electron deficit (C-08).
