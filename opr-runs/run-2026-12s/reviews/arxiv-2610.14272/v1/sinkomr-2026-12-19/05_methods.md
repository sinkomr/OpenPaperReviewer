# Phase 5: Methods deep-dive

## Topic 1: Thickness determination and structural characterization

**What the paper does.** Thickness is measured by AFM (Fig. 1c; p. 3) and enters every field (E = V/t) and every ε_eff (Eq. 1). Raman (Horiba LabRAM HR, calibrated to the 520.7 cm-1 Si line; 457 nm, 1.6 mW; Methods, p. 7–8) is used for identity and uniformity (Fig. 1d–f).

**What standard practice requires.** The thickness uncertainty is a leading term in ε_eff for flakes of 11–30 nm, and the identity of the material in each device should be confirmed [C-001 used XRD, XPS and Raman on the crystals].

**Assessment.** Gap. The Raman calibration is stated and the B1g mode is clean (B-03, B-05), but only that mode clears the noise (B-02), the Raman flakes are not stated to be the device flakes, and the AFM instrument, scan settings and thickness uncertainty are not given. No structural check on the device flakes (B-04).

**Claims affected.** B-02, B-04, D-01, D-02.

**What would close it.** AFM line profiles with uncertainties for each device, and Raman (all modes) or diffraction on the device flakes.

## Topic 2: Dual-gate capacitance extraction

**What the paper does.** The Dirac line of the V_TG–V_BG map gives C_SiO2/C_LaOBr (Eq. 1, Fig. 3a–b; p. 4–5), with t_SiO2 = 285 nm and ε_SiO2 = 3.9.

**What standard practice requires.** The method is standard and was used for LaOBr before [C-001]. At n = 0 the graphene quantum capacitance does not enter; the result depends on t_LaOBr, t_SiO2 and on locating the Dirac point on a map with doping and disorder.

**Assessment.** Sound in principle (D-01). Gap in reporting: one device's map is shown and not identified; the slope uncertainty, the criterion for the Dirac point, the origin of the error bars in Fig. 3c, and whether the SiO2 thickness was measured are not given. Only 11 of 18 devices give ε_eff and the reason is not stated.

**Claims affected.** D-01, D-02, D-04.

**What would close it.** Slope fits with uncertainties for every device, the thickness error budget, and the reason 7 devices have no ε.

## Topic 3: Dead-layer fit and extrapolation

**What the paper does.** Eq. (3), linear in t, gives ε_bulk = 12.2 (p. 5–6); Eq. (4) is fitted with k = 0.35 and l = 4.5 nm (Fig. 3d).

**What standard practice requires.** An extrapolated parameter needs its fit uncertainty and a check against the fit range [C-015, JCGM 100:2008; not opened; unverified judgement]. A dead-layer attribution needs a test that separates an intrinsic layer from an extrinsic series layer [C-003 treats the intrinsic case for nanometre films].

**Assessment.** Gap. My reconstruction from the plotted points (calculation): ε_bulk = 12.1, 1σ 11.4–12.9, bootstrap 95 % 9.8–13.9; 8.7 from the points below 50 nm; D ≈ 1.6–1.9 nm, which would need ≈ 1.7–2.1 nm of vacuum-equivalent thickness (D-03, D-04). The fit rests on three devices at 63–83 nm. The two fits in Fig. 3d (one parameter and two parameters) coincide (D-06).

**Claims affected.** D-03, D-04, D-06.

**What would close it.** Fit uncertainties, a fit-range test, devices between 45 and 62 nm and above 100 nm, and a change of interface (spacer, other transfer method, TEM) to test the origin of D.

## Topic 4: Leakage and breakdown measurement

**What the paper does.** I–V sweeps at 1.5 K with Keysight B2911 SMUs and an HP 3245A source on the top gate; E_LC and E_BD defined verbally; a Poole–Frenkel plot used to colour three regimes (Fig. 2c–d, p. 3–4, 8).

**What standard practice requires.** A breakdown field needs a stated criterion (threshold current or the abrupt jump), sweep rate, compliance, area and the number of devices per thickness, ideally with a Weibull analysis; comparison with room-temperature literature needs a statement about temperature [C-004 defines E_LC and E_BD in the same way and gives sample counts and distributions].

**Assessment.** Gap. The trend with thickness is clear in the 18 devices (C-03), but the extraction criteria, areas, sweep conditions and the separation between regimes are not stated (C-05), and no Weibull or area scaling is shown (C-04).

**Claims affected.** C-03, C-04, C-05, C-06, E-03, E-05.

**What would close it.** The numerical criteria and conditions, device areas, and E_BD distributions.

## Topic 5: hBN comparison

**What the paper does.** hBN points in Fig. 4a are taken from [32, 33]; the hBN devices in Fig. 4b are described by one sentence (p. 7).

**What standard practice requires.** A control or comparison measured by the same method needs its own description (stack, number of devices, thickness method, temperature, definitions) and a like-for-like quantity (measured ε_eff, not an assumed band). Literature E_BD values should be thickness- and temperature-matched, or the mismatch stated [C-004: thickness dependence and room-temperature SEM conditions].

**Assessment.** Gap. The comparison is the basis of the paper's main claim and is the least documented part (E-03, E-04, E-06). The three hBN E_BD values in Fig. 4a (1.58, 1.15, 1.03 V/nm) coincide with those of [C-004] at 4.6, 11.5 and 41.3 nm, so the thickness-matched comparator for the 18–83 nm LaOBr devices is the 41 nm value (Phase 7); the paper does not give the hBN thicknesses.

**Claims affected.** E-03, E-04, E-06, F-01, F-04.

**What would close it.** A Methods entry for the hBN devices, the hBN E_LC, E_BD and ε_eff values, and thickness-matched literature data.

## Topic 6: Sample selection and consistency across figures

**What the paper does.** 18 devices are stated; Fig. 2d shows 18, Fig. 3c shows 11, Fig. 4a 10–11 and Fig. 4b 10 (p. 4–7).

**What standard practice requires.** The devices in each figure should be identified, with the reason for any omission.

**Assessment.** Gap. Cross-figure checks agree where the thickness allows a match (ε×E_LC at 62 nm: 8.8 × 0.62 ≈ 5.45; at 82 nm: 10.6 × 0.46 ≈ 4.9 and 9.4 × 0.50 ≈ 4.7, all within my reading error of Fig. 4b), but devices cannot be matched uniquely at 18–35 nm because markers are unlabelled.

**Claims affected.** C-01, D-02, E-03.

**What would close it.** A table of devices (thickness, area, ε_eff, E_LC, E_BD).

## Topic 7: Availability and relation to earlier work

**What the paper does.** No data, code or supplementary availability statement. The earlier measurement of ε ≈ 9 and E_BD ≈ 8 MV/cm in [C-001] is not compared with the present values.

**What standard practice requires.** A data statement and a comparison with prior measurements of the same quantity.

**Assessment.** Gap. The comparison would add support (the earlier ε at 46–56 nm lies on the new curve; the earlier MIM E_BD of 0.8 V/nm is within the 0.72–1.52 V/nm range).

**Claims affected.** A-01, D-02, D-04.

**What would close it.** A data availability statement and a short comparison with [15].

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability statement | departs | Topic 7 |
| P-2 | Analysis repeatable from description | departs | C-03, D-04; Topics 3, 4 |
| P-3 | Uncertainty on headline quantities | departs | D-02, D-04, D-06; Topic 2 |
| P-4 | Uncertainty propagation into ε_eff | departs | D-01; Topic 2 |
| P-5 | Calibration of instruments | not enough detail to tell | Topic 1 (Raman calibrated; AFM and SMU not stated) |
| P-6 | Control comparison | departs | E-04; Topic 5 |
| P-7 | Alternatives tested by measurement | departs | B-04, C-04, D-03 |
| P-8 | Processing steps described | departs | C-03, C-05; Topic 4 |
| P-9 | Raw data shown | departs | C-02, D-01; Topic 2 |
| P-10 | Robustness to fit choices | departs | D-04; Topic 3 |
| P-11 | Evidence in proportion to the claim | departs | D-04, E-03 |
| P-12 | Independent lines of evidence | departs | D-02 (one method; earlier work agrees but is not discussed) |
| P-13 | Conclusions matched to results | departs | E-03, E-06, F-02, F-03, F-05 |
| P-14 | Values beyond established limits | complies | all ε_eff below the DFT value; E_BD in the range of the literature |
| P-15 | Same samples and values throughout | departs | C-01, E-02; Topic 6 |
| P-16 | Derived numbers recomputable | complies | D-04 (12.1 against 12.2), D-05, E-05 |
| P-17 | Figures show what the text says | departs | E-02; Fig. 3b device not identified |
| P-18 | Separate panels, separate data | complies | Figs. 3c/3d share points by design; Figs. 4a/4b show different quantities |
| P-19 | Independent samples per result | departs | C-01; Topic 6 |
| P-20 | Effect sizes with uncertainties | departs | C-03, D-02 |
| P-21 | Exclusions and selection disclosed | departs | C-01; Topic 6 |
| P-22 | Scatter against quoted error bars | departs | D-02 (83 nm devices differ by 1.2 against bars of 0.1) |
| P-23 | Dirac-slope extraction described | departs | D-01; Topic 2 |
| P-24 | Intrinsic against extrinsic dead layer | departs | D-03 |
| P-25 | ε_bulk uncertainty and extrapolation | departs | D-04; Topic 3 |
| P-26 | E_LC and E_BD defined, area and temperature stated | departs | C-03, C-05, E-03; Topic 4 |
| P-27 | Like-for-like hBN comparison | departs | E-03, E-04, E-06; Topic 5 |
| P-28 | Raman peaks, assignment, flakes | departs | B-02, B-04; Topic 1 |

## Effect on verdicts

No verdict changed.
