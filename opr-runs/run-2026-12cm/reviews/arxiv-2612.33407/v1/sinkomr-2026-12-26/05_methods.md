# Methods deep-dive

## Topic 1: Magnifier imaging

**What the paper does.** Dephasing at 8 Er, quarter-period evolution in a 967 Hz trap, 9 ms TOF, absorption imaging (p. 3; SM 1, 2, 4).
**What standard practice requires.** Focusing condition and distortion characterised [C-007].
**Assessment.** Sound: trap frequencies on four axes, astigmatism, anharmonicity and the focusing condition are shown (SM 4; recomputed focusing time 261.5 us and quarter period 258.5 us agree).
**Claims affected.** A-01, A-02.
**What would close it.** Nothing needed beyond stating the PSF width convention.

## Topic 2: Reconstruction and occupation fitting

**What the paper does.** Cross-entropy fit of four phases and four affine parameters; Wannier fit per site with one PSF width (SM 6).
**What standard practice requires.** A recovery test on data of known answer and a noise floor (reviewer judgement; no benchmark verified).
**Assessment.** Gap: no occupation uncertainty, noise floor or recovery test; the basis of the 0.033 rad phase uncertainty is not given. The ring widths, especially of the weak outer ring, depend on this.
**Claims affected.** A-05, A-06, D-06, D-12.
**What would close it.** Process simulated ground-state images with measured noise and aberration through the same code.

## Topic 3: Separating localization from other causes of a plateau

**What the paper does.** Compares one 45 ms loading per depth with a mean-field ground state (Figs. 3B, 4B).
**What standard practice requires.** Loading-duration or reversal tests, as used in the earlier experiment on this system [C-001].
**Assessment.** Gap: no ramp or hold variation, no reversal, no atom number against depth. The earlier experiment found condensate fraction independent of loading above 30 ms [C-001], which speaks against simple ramp-rate heating but was not a measurement of these observables.
**Claims affected.** C-01, C-05, C-09, D-11, D-12, D-13.
**What would close it.** Ramp and hold series, ramp-back, and N(depth).

## Topic 4: Mean-field reference

**What the paper does.** One 2D layer of 6000 atoms, chosen to match weak-lattice size, stands for the stack; homogeneous runs for Fig. S8 (SM 8).
**What standard practice requires.** Declared fitted inputs; reviewer judgement.
**Assessment.** Sound and declared for the trend; gap in that layer averaging is not simulated, ring densities and the units of n are not given, and finite temperature is not modelled.
**Claims affected.** B-02, C-08, D-09, D-10.
**What would close it.** A layer-averaged simulation and densities in stated units.

## Topic 5: Condensate fraction

**What the paper does.** "Fraction of atoms in the sharp momentum peaks" from TOF (p. 2); no fitting procedure, cites [6] on p. 4.
**What standard practice requires.** The peak-fitting procedure and thresholds, as [C-001] gives in its methods.
**Assessment.** Gap: the procedure is not described here, and two statements about the fraction disagree with Fig. 3B (C-02, C-03).
**Claims affected.** C-02, C-03.
**What would close it.** Describe the extraction and its floor.

## Topic 6: Statistics, availability and stated formulas

**What the paper does.** Three repeats per depth with SD error bars. No data or code statement.
**What standard practice requires.** Stated availability; correct formulas.
**Assessment.** Repeats and error bars are stated and scatter is comparable to them. Gap: no data or code availability. Printed formulas: the prefactor of M_AB in Eq. S14 gives rows of norm sqrt(2) (1/2 would give an orthogonal matrix); Eq. S19 omits the octagon area (B-05); 29 and 41 in SM 8.1 are not the fifth and sixth Pell numbers (41 is the companion denominator). None affects a result.
**Claims affected.** B-05.
**What would close it.** Deposit data and code; correct Eqs. S14 and S19 and the wording.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainty on headline quantities | departs | A-05, C-10 |
| P-3 | Calibrations described | complies | Topic 1 |
| P-4 | Control where freezing absent | departs | C-09, D-12 |
| P-5 | Alternatives tested by measurement | departs | Topic 3 |
| P-6 | Processing described and robust | departs | Topic 2 |
| P-7 | Conclusions matched to results | departs | D-05, D-11, C-02 |
| P-8 | Independent measurements | complies | C-01: TOF and imaging |
| P-9 | Text and figures agree | departs | C-02, C-03, D-10 |
| P-10 | Numbers recomputable | complies | A-02, D-01; Topic 6 |
| P-11 | Repeats and error bars | complies | Topic 6 |
| P-12 | Magnifier focusing and resolution | complies | Topic 1 |
| P-13 | Loading or reversal tests | departs | Topic 3 |
| P-14 | Pipeline validated | departs | Topic 2 |
| P-15 | Simulation inputs declared | complies | Topic 4 |

## Effect on verdicts

No verdict changed.
