# Methods deep-dive

## Topic 1: Magnetic field axis and history

**What the paper does.** Plots Ic and eta against B from -50 to +50 mT (the maps are labelled to about +/-100 mT, a scale that does not match Fig. 2(b,c) by a factor of ten), after unstated histories; trains device #3 at +/-6 T (Figs. 2, 3).

**What standard practice requires.** After high-field excursions a superconducting magnet retains a remanent field opposite to the last strong field [C-001]. Features at the mT level need a measured or nulled field.

**Assessment.** Gap. No calibration, magnet type or sweep protocol is given. The key observable, crossings at -3.6 and +1.8 mT in Fig. 2(c), is within the size remanence can reach; on the tenfold larger axis of Fig. 2(a) it would not be.

**Claims affected.** B-03, B-05, B-07, C-01, C-03, C-04, D-02, E-05, E-06.

**What would close it.** A Hall sensor or paramagnetic standard at the sample position, or demagnetizing the magnet between training and measurement.

## Topic 2: Critical-current determination

**What the paper does.** Takes Ic as the dV/dI peak; current swept from zero to +/-300 uA in Fig. 1 (p.2).

**What standard practice requires.** A stated criterion and zero-to-finite sweeps to avoid retrapping and heating hysteresis [C-002].

**Assessment.** Sound for Fig. 1. Gaps: the peaks are of very different height on the two branches (0.78 and 1.9 ohm); the criterion changes eta from -15 to -21 %; the sweep direction of the Fig. 2(a) maps (-500 to +500 uA) is not stated; no uncertainty or repeat. For smeared transitions at 2 K and above the positive branch has no clear peak (Fig. 1e).

**Claims affected.** B-02, B-03, G-01.

**What would close it.** eta under several criteria, with the sweep direction and repeat scatter.

## Topic 3: Controls

**What the paper does.** Shows NbSe2/CrBr3 devices only.

**What standard practice requires.** A bare NbSe2 device under the same protocol, since few-layer NbSe2 alone shows a field-driven diode [C-002], and a test of edge and Meissner effects [C-003].

**Assessment.** Gap in the main text. The paper says self-field, Meissner and geometric effects are excluded in supplementary material that was not supplied.

**Claims affected.** D-01, D-02, D-03, E-06, F-04, G-03.

**What would close it.** The control device, with stated thickness and channel width.

## Topic 4: Theory and simulation against data

**What the paper does.** A symmetry GL expansion (Eqs. 1-3) and a trilayer micromagnetic loop (Fig. 4).

**What standard practice requires.** At least a scale and field-dependence comparison with the measurement.

**Assessment.** The symmetry argument and Eq. (3) are sound (f_min is off by a factor of 4). No coefficient is estimated; eta proportional to Beff does not reproduce the decay by 50 mT; simulated field scales match the Fig. 2(a) axis but differ from that of Fig. 2(c) by about ten.

**Claims affected.** E-05, E-06, F-02, F-04.

**What would close it.** Quantitative alpha3, angle dependence, and a simulation tied to measured magnetometry.

## Topic 5: Replication, consistency and availability

**What the paper does.** Shows device #1 for field dependence, device #3 for rectification; device #2 only in the SM. No data statement.

**What standard practice requires.** Stated device count, data for each, and data availability.

**Assessment.** Gap. Device #3 is run at about 705 uA, three times device #1's Ic; its Ic(B) is not shown. Fig. 3(a) plots positive voltage during negative current without saying it is a magnitude. Legend colours for |Ic+| and |Ic-| are swapped between Figs. 1 and 2.

**Claims affected.** B-06, C-05.

**What would close it.** The supplement, raw curves and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 5 |
| P-2 | Ic extraction described | complies | Topic 2 |
| P-3 | uncertainties | departs | Topic 2; B-03 |
| P-4 | field calibration | departs | Topic 1 |
| P-5 | control where effect absent | departs | Topic 3 |
| P-6 | alternatives measured | not enough detail to tell | D-01, D-03 |
| P-7 | processing described | not enough detail to tell | Topic 2 (map smoothing) |
| P-8 | robustness to criterion | departs | Topic 2; B-02 |
| P-9 | evidence for tier-3 claims | departs | E-06, F-04 |
| P-10 | independent mechanism evidence | not enough detail to tell | E-02 to E-04 |
| P-11 | conclusions match results | departs | F-05, G-03, G-04 |
| P-12 | same samples everywhere | departs | Topic 5 |
| P-13 | derived numbers recompute | departs | F-02 (eta values recompute) |
| P-14 | figures match text | departs | B-04, E-05 |
| P-15 | number of devices | departs | Topic 5 |
| P-16 | remanence handled | departs | Topic 1 |
| P-17 | bare-superconductor control | departs | Topic 3 |
| P-18 | Meissner and edge effects | not enough detail to tell | D-01, D-03 |
| P-19 | zero-to-finite sweeps | complies | B-01 (Fig. 1); Fig. 2a not stated |
| P-20 | time-reversal relations | departs | C-02 |

## Effect on verdicts

No verdict changed.
