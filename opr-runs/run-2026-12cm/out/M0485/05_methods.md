# Phase 5: Methods deep-dive

## Topic 1: Spin-resolved photoemission and asymmetry handling
**What the paper does.** VLEED spin detector on a DA30, σz spectra at 62 eV and 15 K (pp. 5-6, Figs. 3, 4).
**What standard practice requires.** A stated Sherman function and removal of instrumental asymmetry, usually by reversing the target magnetization [C-009].
**Assessment.** Gap. No Sherman function, reversal procedure, counts or errors. Sound: the tails of the spin channels coincide in Figs. 3d and 4c, which argues against a gross offset (or shows the curves were normalized there; this is not stated). The quoted 12 meV and 0.018 Å⁻¹ are not identified as spin-channel values.
**Claims affected.** C-01 to C-07, D-02.
**What would close it.** State S, the reversal scheme, counts, resolutions in spin mode and error bars.

## Topic 2: Magnetic state of the sample
**What the paper does.** XMCD in ±0.5 T (Fig. 1c); SARPES at 15 K with no stated magnetizing step; 95 K data are spin-integrated.
**What standard practice requires.** Remanently magnetized samples or an equivalent control for spin-resolved photoemission from ferromagnets [C-005]; ref. [14] shows hysteresis [C-001].
**Assessment.** Gap, the most consequential one. Without the magnetization direction and a reversal or above-TC comparison, magnetic polarization cannot be separated from photoemission and surface effects [C-006, C-008].
**Claims affected.** C-03, C-04, C-05, C-07, E-02.
**What would close it.** SARPES after magnetizing up and down, and above 58 K.

## Topic 3: Circular dichroism and the spin Berry curvature inference
**What the paper does.** Spin maps and Γ̄ spectra with C+ and C− (Fig. 4b,c, S4); charge Berry curvature from a Wannier model.
**What standard practice requires.** The dichroic spin signal is tied to a calculated spin Berry curvature of an identified band [C-002]; photoemission-induced spin polarization is considered [C-005, C-006, C-007].
**Assessment.** Gap. No spin Berry curvature, no photoemission calculation, one photon energy. Sound: helicity reversal removes helicity-independent instrumental asymmetry, and the mirror-plane geometry is a sensible choice.
**Claims affected.** D-05, D-06, E-02, E-03.
**What would close it.** Calculated spin Berry curvature and spin-resolved matrix elements; photon-energy dependence; temperature dependence.

## Topic 4: Consistency of scales between displays
**What the paper does.** Fig. 4b maps (±70 %), Fig. 4c spectra, Fig. S4b grey maps.
**What standard practice requires.** One processing chain with one stated scale.
**Assessment.** Gap. Γ̄ near -1.2 eV: 4b gives +53 %/-65 %, 4c gives +7 %/-6.5 % (digitized). S4b has no grey scale. Fig. 4b colour sign (blue positive) is opposite to Fig. 3c (red positive). The momentum zone drawn in Fig. 2 is 10-14 % larger than that of the cell of ref. [14] [C-001].
**Claims affected.** D-02, D-03, C-04.
**What would close it.** Rebuild Fig. 4b and 4c from the same counts; state momentum calibration.

## Topic 5: DFT and Berry curvature calculations
**What the paper does.** VASP, SCAN, SOC, 500 eV, 10×10×6; Wannier tight binding; Kubo formula in an in-house code (p. 6, S1, S5).
**What standard practice requires.** Stated structure, moments and, for comparison with ARPES of a supercell, unfolding or weighting.
**Assessment.** Sound choice of method and basis stated; gap in moments, Wannier fit quality, Berry curvature units, unfolding and code availability.
**Claims affected.** B-03, D-04, D-05.
**What would close it.** Publish inputs, Wannier-versus-DFT bands, units, and the spin Berry curvature.

## Topic 6: Data and code availability
**What the paper does.** No availability statement.
**What standard practice requires.** Data for the headline results in a repository or a stated reason.
**Assessment.** Gap; it matters here because Figs. 4b, 4c and S4b cannot be reconciled from the paper.
**Claims affected.** D-02, D-03.
**What would close it.** Deposit raw spin-channel counts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties and calibration | departs | Topics 1, 4; C-04 |
| P-3 | control where effect vanishes | departs | Topic 2; C-05 |
| P-4 | alternatives tested by measurement | departs | D-05, C-05 |
| P-5 | counts-to-polarization processing | departs | Topic 1; D-03 |
| P-6 | evidence proportionate to tier | departs | D-05, D-06, E-03 |
| P-7 | text, figures, SI agree | departs | Topic 4; D-02, A-06 |
| P-8 | samples, repeats, counts | not enough detail to tell | Topic 1 |
| P-9 | magnetization state | not enough detail to tell | Topic 2 |
| P-10 | polarimeter asymmetry and Sherman | not enough detail to tell | Topic 1 |
| P-11 | photoemission-induced polarization | departs | Topic 3 |
| P-12 | calculated spin Berry curvature | departs | Topic 3 |
| P-13 | symmetry argument in magnetic state | departs | D-01 |

## Effect on verdicts

No verdict changed.
