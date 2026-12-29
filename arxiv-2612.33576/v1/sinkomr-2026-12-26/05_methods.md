# Methods deep-dive

## Topic 1: Operando AP-XPS as run

**What the paper does.** Time-resolved and HV spectra during and after several pulses per half-cycle at 200 °C (pp. 8-9). This is well suited to seeing what happens at the first precursor, and it shows the two runs differ.

**What standard practice requires.** Reported partial pressures and background, a way of limiting or testing beam-induced reactions (the sample was moved under the beam in [C-003]), and repeats.

**Assessment.** Gap: no dose, cell pressure, residual gas, beam handling, run order or repeat.

**Claims affected.** B-10, B-12, F-01, F-02.

**What would close it.** Replicate runs with logged pressures; compare a beam-exposed with an unexposed spot; a TDMAZr blank on an oxygen-free surface.

## Topic 2: Attenuation thickness

**What the paper does.** Eq. 1 with IMFPs for dense ZrO2/HfO2 (Supp. Note 2).

**What standard practice requires.** Input intensities, the result from each photon energy, and a model uncertainty including layer morphology.

**Assessment.** Gap: inputs absent; 15-20% covers IMFP only.

**Claims affected.** B-06, B-07, B-10.

**What would close it.** Tabulated areas and an independent thickness.

## Topic 3: Peak fitting and assignments

**What the paper does.** Two doublets for Zr 3d and Hf 4f with fixed offsets and widths, referenced to TiN 455.1 eV; example fits shown for all half-cycles (Supp. Figs. 5, 6), which lets a reader inspect them. No N 1s or Ti 2p fits.

**What standard practice requires.** Fit statistics or uncertainties, fits for every core level used, one consistent peak table.

**Assessment.** Gap: N 1s labels and energies conflict (text/Fig. 3, Methods, Supp. Table 2); Hf-X sits 0.55 eV from HfO2 with 1.04 eV width; C 1s recorded but not shown.

**Claims affected.** C-01, C-04, D-01.

**What would close it.** N 1s and C 1s fits with areas.

## Topic 4: Capacitor comparison

**What the paper does.** Five devices per film at 25 °C, one over 10-70 °C (Fig. 5). Showing all five traces is a strength.

**What standard practice requires.** Measured thickness and composition, matched stacks, sweep protocol, repeat depositions.

**Assessment.** Gap: no film characterisation; different reactor from the operando runs; reversing the order also changes which metal is last (for alternating 50 cycles).

**Claims affected.** E-08, E-09, F-03.

**What would close it.** Swap only the first cycle, keep the last cycle the same, measure the films.

## Topic 5: Consistency across figures

**What the paper does.** Plots the same half-cycle in Fig. 1, Supp. Fig. 1 and Supp. Fig. 3.

**What standard practice requires.** One time base and one value per quantity.

**Assessment.** Gap. Pulse times in Supp. Fig. 1 (TZ 190, 460, 675, 1070, 1405, 1775 s; TH 110, 490, 840, 1205 s) do not match Fig. 1 (TZ about 145, 370, 565, 825, 1040, 1300 s; TH about 220, 530, 835, 1115 s), by neither a constant offset nor a constant factor. Supp. Fig. 3 agrees with Fig. 1. Other slips: Supp. Note 4.1 cites a "Fig. 6 of the main manuscript" and puts fit constraints in "Table 1" (they are in Table 2); the Arrhenius analysis is cited as Supp. Fig. 7 (it is 8); "Zr rd"; "Fig. 3c" for Fig. 5c; "hafnia zirconate" in the supplement title.

**Claims affected.** B-02, B-03 (timing of the steps).

**What would close it.** State the time base of each figure.

## Topic 6: Availability

**What the paper does.** Data in the article or on request; code "at GitHub" without a link.

**What standard practice requires.** A repository with identifier.

**Assessment.** Gap.

**Claims affected.** F-06.

**What would close it.** Deposit spectra, J-V files and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | replication units stated | departs: devices stated, runs not repeated | Topics 1, 4 |
| P-2 | uncertainties on quantities | departs | B-06, E-04 |
| P-3 | propagation | departs | Topic 2 |
| P-4 | processing described | departs | B-11, C-04 |
| P-5 | fits and robustness | departs | Topic 3 |
| P-6 | null control | departs | B-12 |
| P-7 | alternatives tested | departs | B-10 |
| P-8 | numbers recompute | not enough detail to tell | B-06 |
| P-9 | internal agreement | departs | Topic 5, C-01 |
| P-10 | saturation shown | departs | B-02, F-02 |
| P-11 | expected monolayer value | departs | B-07 |
| P-12 | repeats | departs | Topics 1, 4 |
| P-13 | beam effects | departs | Topic 1 |
| P-14 | N speciation cross-check | departs | C-01 |
| P-15 | depth sensitivity | departs | C-06 |
| P-16 | sweep and thickness reported | departs | E-03, E-08 |
| P-17 | matched films | departs | E-09 |
| P-18 | data and code | departs | F-06 |

## Effect on verdicts

No verdict changed.
