# Methods deep-dive

## Topic 1: Polarity-reversal transport and drift

**What the paper does.** Four current sweeps, ΔV from two sweep pairs, a min–max drift band from same-polarity differences, and subtraction of a bath term from a diode reading and R(T) (p. 4).

**What standard practice requires.** Removal of drift by a measured or modelled term, shown beside the raw data; repeated or interleaved polarities.

**Assessment.** Sound in design: the bath term is independently measured, and Fig. 3b shows raw and corrected data. Gap: raw data are shown for one device only; the 75 nm STV trend in Fig. 4 cannot be checked for a residual linear term; the band is a range, not an uncertainty.

**Claims affected.** B-03, B-04, C-02, F-01.

**What would close it.** Raw and corrected traces and the diode record for every device; alternating polarity point by point.

## Topic 2: Controls, matched conditions and replication

**What the paper does.** A bridge control for the 75 nm, 50 nm devices (Fig. 4). No bridge data for the 220 nm devices or the 10 nm films. One device of each kind is shown.

**What standard practice requires.** A control covering the conditions at which the effect is claimed, and replicate devices when a difference between devices is assigned to design.

**Assessment.** Gap. The control ends at 7.3 MA/cm², about where the STV leaves its drift band (about 7.2), while the STV data run to 9.3; the geometry comparison in Fig. 6 is one pair.

**Claims affected.** C-02, D-07, F-02, F-03.

**What would close it.** Several devices per geometry, a 10 nm bridge, and matched current ranges.

## Topic 3: Definition of current density

**What the paper does.** Quotes J without defining it.

**What standard practice requires.** A stated cross-section.

**Assessment.** Gap. Figs. 2 and 5 agree with J = I/(3wt).

**Claims affected.** A-02, A-05, E-05.

**What would close it.** Definition of J and the local peak value.

## Topic 4: Electrothermal simulation

**What the paper does.** COMSOL model; uniform and nonuniform doping; I–V and ΔV compared with data (Fig. 5).

**What standard practice requires.** Inputs tied to the sample, validation on a temperature-sensitive observable, and sensitivity to assumed parameters.

**Assessment.** The uniform case is a sound null. Gaps: assumed doping step with baseline 6.81 on films called slightly overdoped [C-001, C-002]; I–V is weakly sensitive to temperature; details are in a supplement that was not available.

**Claims affected.** D-02, D-03, D-04, D-05, F-02.

**What would close it.** R_AC(J) comparison, measured Tc and doping, a parameter sweep.

## Topic 5: Test of the thermal origin

**What the paper does.** Simulation and one change of geometry; proposes a frequency test (p. 7).

**What standard practice requires.** Varying something a thermovoltage depends on, as in [C-005, C-006, C-007].

**Assessment.** Partly met.

**Claims affected.** F-01, F-02, F-03.

**What would close it.** Second harmonic against frequency across the thermal cutoff, or replicate geometry pairs.

## Topic 6: Hydrodynamic estimates

**What the paper does.** Re, Γ/Re, a momentum-relaxing simulation and a Bernoulli bound (Sec. IV B).

**What standard practice requires.** Stated inputs and recomputable numbers.

**Assessment.** Sound: Re, Γ/Re, the temperature bound and the Bernoulli range recompute. l_MR from the cited velocity is shorter than printed. Simulation values could not be checked.

**Claims affected.** E-01 to E-06, F-05, F-06.

**What would close it.** Supplemental Material VI.

## Topic 7: Availability

**What the paper does.** Data on request; supplement referred to but not posted with v1.

**What standard practice requires.** Supplement and data available to readers.

**Assessment.** Gap.

**Claims affected.** A-04, D-05, E-04.

**What would close it.** Posting the supplement; depositing the data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 7; A-01 |
| P-3 | Raw beside corrected | departs | Topic 1 |
| P-4 | Robust to correction | not enough detail to tell | C-02 |
| P-5 | Uncertainties and propagation | departs | D-06; B-04 |
| P-6 | Calibration described | not enough detail to tell | Supplement II missing |
| P-7 | Matched control | departs | Topic 2 |
| P-8 | Alternatives measured | departs | Topic 5 |
| P-9 | Device count | departs | Topic 2 |
| P-10 | Scatter fits error bars | not enough detail to tell | error bars are half-differences of two values |
| P-11 | Effect sizes against uncertainty | departs | C-02; D-06 |
| P-12 | Consistent values, definitions | departs | Topic 3; A-03 |
| P-13 | Numbers recompute | complies | E-02, E-03, E-05; exception E-01 |
| P-14 | Figures match text | complies | minor points in D-04, synthesis §4 |
| P-15 | Separate data for separate measurements | complies | Figs. 5d and 6 are stated to be the same device data |
| P-16 | Conclusions matched to results | departs | F-01, F-03 |
| P-17 | Thermoelectric origin tested | departs | Topic 5 |
| P-18 | Temperature field validated | departs | D-02 |
| P-19 | Model inputs tied to film | departs | D-03 |

## Effect on verdicts

No verdict changed.
