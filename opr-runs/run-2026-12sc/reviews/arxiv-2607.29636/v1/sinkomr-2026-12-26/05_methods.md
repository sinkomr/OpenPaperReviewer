# Methods deep-dive

## Topic 1: Voltage broadening and where the crossover sits

**What the paper does.** Lists "a noise broadening of 4.4 uV" among the qIZ parameters (p. 16) and convolves it into the model. Page 2 notes that lower temperature and better resolution move the crossover to lower conductance. It does not show by how much, give the width convention, or say how 4.4 uV was obtained.

**What standard practice requires.** An added Gaussian term determined or justified separately, as in [C-003], [C-006], and its effect on the headline quantity shown.

**Assessment.** Gap. Review calculation (not part of the paper): Eq. S43 evaluated by continued fraction, convolved with a Gaussian, with Delta = 0.70/0.75 meV, C_J = 1 fF, R = 67.32 Ohm, T = 10 mK, E_J from the AB value, and 4.4 uV read as full width at half maximum (an assumption). It gives 4.7 pA at 0.007 G0, 5.1e-8 A at 1 G0 and 2.3e-6 A at 28.5 G0, matching the purple line of Fig. 2. The conductance where the log slope of I_S is 1.5:

| Change | Crossover (G0) |
|---|---|
| width 1.1 uV | 0.19 |
| width 4.4 uV | 0.72 |
| width 17.6 uV | 2.9 |
| C_J 0.1 fF (E_J/E_C = 1 at 18 G0) | 0.74 |
| C_J 10 fF (E_J/E_C = 1 at 0.18 G0) | 0.70 |
| T 100 mK | 0.78 |
| S = 0 (classical, no E_C) | 0.66 |

Reading 4.4 uV as a standard deviation instead moves the crossover to 1.7 G0 and lowers the low-G current to 2.0 pA, against about 4.7 pA measured. The reason: the smeared peak is about 0.8 pi rho E_J^2/(hbar sigma), with sigma the broadening in volts, so it grows as G_N^2 until R I_C reaches about 2-3 sigma, after which the peak approaches I_C. The calculation tests the paper's model, not the junction; it assumes a Gaussian and a fixed R.

**Claims affected.** B-05, D-03, E-02, E-08.

**What would close it.** An independent measurement of the broadening, and the sweep at a second noise level.

## Topic 2: Model validity and parameters

**What the paper does.** Uses the Grabert-Ingold-Paul result with E_J renormalized (SM VI), with assumptions of small rho, overdamping and a sinusoidal relation.

**What standard practice requires.** Conditions traced to their source [C-001], [C-002].

**Assessment.** Sound in the formula (Eq. S43 matches Eq. 22 of [C-001]); gap in the stated conditions (D-05, D-06, D-04) and in the broadening value, which differs from [C-003] (D-02; the resistance agrees after a convention factor). The sinusoidal assumption at high G_N is stated by the paper.

**Claims affected.** D-02, D-04, D-05, D-06.

**What would close it.** A parameter table with origins, and corrected validity statements.

## Topic 3: Zero-bias conductance and line resistance

**What the paper does.** Corrects V_J = V_B - R_L I with R_L = 484.1 Ohm and fits G_ZB over +-1.3 uV (p. 9).

**What standard practice requires.** Uncertainty on R_L and a stated bound when a resistance is below resolution (P-2, P-3).

**Assessment.** Gap. The fit window (+-1.3 uV) is narrower than the broadening, so G_ZB at low G_N reads the broadened peak; the sensitivity line of Fig. 4(c) has no stated origin.

**Claims affected.** B-04, E-02, E-03.

**What would close it.** R_L determination, uncertainty, and upper limits on the rotation.

## Topic 4: Channel fits

**What the paper does.** Adds channels one at a time until residuals stop improving significantly (SM IV).

**What standard practice requires.** The method's demonstrated range [C-013].

**Assessment.** Sound for dominant channels and total conductance; gap for the channel count at large G_N, with no uncertainties or residuals; Fig. 3(b) disagrees with the text at low G_N.

**Claims affected.** C-01, C-02.

**What would close it.** Residuals, solution spread, numerical transmissions.

## Topic 5: Replication, uncertainty and availability

**What the paper does.** Two junctions (Figs. 1-4 and S1). No uncertainties on plotted values. States all needed data are in the paper; code on request.

**What standard practice requires.** Uncertainties and accessible data.

**Assessment.** The second junction is a real strength. Gap: the I(V) curves are only plotted, so zero-bias slopes, I_S and fits cannot be redone from the paper.

**Claims affected.** B-02, E-04.

**What would close it.** Deposit of I(V) curves, fit outputs and model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 5 |
| P-2 | uncertainties | departs | Topics 3, 5; E-04 |
| P-3 | calibrations described | departs | Topics 1, 3 |
| P-4 | a comparison without the effect | departs | E-07; Topic 1 |
| P-5 | ordinary alternatives tested | departs | D-03, E-06 |
| P-6 | processing described and robust | not enough detail to tell | Topics 3, 4 |
| P-7 | text and figures agree | departs | C-02, D-04, E-05 |
| P-8 | derived numbers recompute | departs | D-06; E-01 and C-03 recompute |
| P-9 | conclusions match results | departs | E-07, E-09 |
| P-10 | independent lines of evidence | complies | B-01 (two junctions, P(E) and AB limits) |
| P-11 | values beyond limits | complies | no such value found |
| P-12 | number of junctions and spectra | complies | two junctions, spectra visible as points |
| P-13 | broadening determined and its effect shown | departs | Topic 1 |
| P-14 | validity conditions of theory | departs | Topic 2 |
| P-15 | channel number within method range | departs | Topic 4 |
| P-16 | quantum distinguished from classical | departs | E-06, E-08 |

## Effect on verdicts

No verdict changed.
