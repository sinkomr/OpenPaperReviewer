# Methods deep-dive

Calculations below were made in this review on the authors' deposit (C-011) with new code; they are not the authors' analysis.

## Topic 1: Heat-capacity background and normal state

**What the paper does.** Fits C/T = γn+αT²+βT⁴ and subtracts the lattice terms (Results; Fig. 1b).

**What standard practice requires.** A normal-state measurement in field where Hc2 is small, and entropy conservation between superconducting and normal states.

**Assessment.** Gap. The paper’s plotted data and curve do not conserve entropy with its γn. The deposit holds a 2000 Oe run that suggests γn ≈ 5.0–6.2, depending on the fit window; its lowest points may retain some superconductivity. Deposited values sit about 5–13% below the plotted ones over most of the range, with a non-constant ratio; no scaling is described.

**Claims affected.** B-02, B-03, B-04, C-04.

**What would close it.** Reanalysis with the in-field data; statement of mass and scaling.

![Deposit heat capacity against the paper's formula](figures/heat_capacity_balance.png)

*Redrawn from the authors' deposit (doi:10.5281/zenodo.17837859, CC BY 4.0), values as deposited, not rescaled. Dashed: the paper's stated normal-state formula.*

## Topic 2: α-model fitting

**What the paper does.** Two BCS-shaped gaps, weights 90–95%.

**What standard practice requires.** The curve computed from the stated parameters, compared with one gap, with uncertainties [C-006].

**Assessment.** Gap. The red curve is about 15% below the model with the stated parameters and integrates to 0.83 γTc.

**Claims affected.** B-03, B-04.

**What would close it.** Publish the fit code and curve.

## Topic 3: BTK fitting of spectra

**What the paper does.** s-wave BTK, one or two gaps with weight ωL (Figs. 2–5).

**What standard practice requires.** Normalization, Γ, Z per gap, fit criterion, uncertainties and correlation checks [C-007].

**Assessment.** Gap. No Γ or Z. The refits used Dynes Γ, thermal smearing and a free scale within ±10% (the code gives conductance 2 for Z=0 at zero bias and 1 far above the gap). Two gaps are clearly preferred for #2, #3, #9; ΔS is weakly constrained elsewhere. Differences in normalization or broadening convention could shift individual values by a few hundredths of a meV.

**Claims affected.** C-02 to C-05, D-02, D-03, D-06.

**What would close it.** Fit tables and χ² profiles.

## Topic 4: Contact identity and selection

**What the paper does.** Shows nine numbered contacts of "dozens" and a histogram.

**What standard practice requires.** A unique label per contact, a count and an inclusion rule.

**Assessment.** Gap. The files for Fig. 2 #1, Fig. 4 #1 and Fig. 5 #7 are byte-identical. The Fig. 2 #2 spectrum is the 0.4 K file, and #4 the 0.5 K file, though 0.3 K is stated.

**Claims affected.** D-05, D-06, C-01.

**What would close it.** A contact table.

## Topic 5: Band-structure calculation

**What the paper does.** DFT with spin-orbit coupling (files only in the deposit).

**What standard practice requires.** Method stated in the paper, Fermi surface shown.

**Assessment.** DOS shares reproduce (sound); the quasi-2D statement does not follow from the deposited eigenvalues; no calculation details are in the paper.

**Claims affected.** E-06 to E-09.

**What would close it.** Fermi-surface and velocity-anisotropy figure.

## Topic 6: Data availability

**What the paper does.** Deposits raw data (Zenodo, CC BY 4.0).

**What standard practice requires.** Data and analysis behind every main result.

**Assessment.** Largely sound: the deposit made the checks here possible. Gaps: fit parameters, histogram values, several temperature series.

**Claims affected.** E-11.

**What would close it.** Add those files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | spectrum counts and selection | departs | D-05 |
| P-2 | raw data match figures | departs | Topic 1 |
| P-3 | replication and inclusion rule | departs | D-05 |
| P-4 | numbers recompute | departs | C-04, C-06 |
| P-5 | entropy and normal state | departs | Topic 1, Topic 2 |
| P-6 | fit parameters and uncertainty | departs | Topic 3 |
| P-7 | alternative gap forms | departs | E-02, C-02 |
| P-8 | contact regime | departs | C-07 |
| P-9 | citations report the content | departs | A-01, A-05, A-06 |
| P-10 | independent support | departs | B-04, E-01 |
| P-11 | coupling model | departs | E-03 |
| P-12 | separate labels, separate data | departs | Topic 4 |
| P-13 | data and analysis available | departs | Topic 6 |
| P-14 | trace temperatures and calibration | departs | Topic 4 |
| P-15 | values against limits noted | departs | C-04 |
| P-16 | control without features | complies | D-01, D-04 (flat above Tc and in high field) |

## Effect on verdicts

No verdict changed.
