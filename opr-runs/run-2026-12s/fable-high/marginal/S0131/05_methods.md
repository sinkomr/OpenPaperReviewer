# Phase 5: Methods deep-dive

The paper has no methods section; what follows is assembled from the main text, the captions and the supplementary material.

## Topic 1: Network theory and whether it can be reproduced

**What the paper does.** Derives the response of an infinite periodic network as a Brillouin-zone integral (Eq. 1, SM A), its finite-size form with the pseudoinverse at k = 0 (Eq. S7), closed forms for three ring configurations and one ladder (Eqs. S11–S15), and a convergence table (Table S1).

**What standard practice requires.** Derivations that an independent calculation reproduces, and agreement with established results for the same lattices [C-002], [C-003].

**Assessment.** Sound. Every closed form was reproduced in this review, by algebra and by solving explicit graphs (rings with L = 3–19, the ladder with L = 0–5), to machine precision; Eq. S6 gives 2/π as in [C-003]; Table S1 is reproduced in full. Two things are left unsaid: Eq. 1 is the central formula of reference 20 [C-002], and the L = 4 ladder's value is the rational number 362/209.

**Claims affected.** A-04, A-05, B-01 to B-06, B-08 to B-11 (all Supported); B-07 (Partially Supported: generality).

**What would close it.** A sentence attributing Eq. 1, and the exact value of the device's ideal resistance.

## Topic 2: From ideal resistors to quantum Hall segments and ohmic nodes

**What the paper does.** Treats each segment of electron gas between two ohmic contacts as a resistor h/νe² and each contact as an ideal node (p. 3, p. 6; Fig. 3a). Eleven contacts and fourteen segments form the L = 4 ladder (Fig. 4b inset).

**What standard practice requires.** A two-terminal quantum Hall element has resistance h/νe² only if its contacts are ideal. Arrays built for accuracy use multi-terminal elements joined by multiple-series or multiple-parallel links so that contact and wiring resistances drop out [C-001], and contacts are characterised by a three-terminal measurement, good ones being below about 1 Ω [C-004]. Quantisation of each element is checked by a vanishing longitudinal resistance on the plateau [C-004].

**Assessment.** Gap. The elements are two-terminal, so every element includes its contacts; no contact resistance, longitudinal resistance or equilibration test is reported; the contact dimensions and how three segments meet at a contact are not described. The paper acknowledges that contacts add to the result (p. 7) but does not measure by how much. The excess over the ideal value is 0.17 % at ν = 1 and grows to 4 % at ν = 4 (read from Fig. 4b), so the non-ideality of the mapping is the largest term in the experiment at every filling.

**Claims affected.** C-01, C-06, C-08, D-02, D-03, E-02.

**What would close it.** Three-terminal contact resistances and longitudinal resistances on the device at each plateau; or a redesigned network with multi-terminal elements and multiple connections.

## Topic 3: The resistance measurement, its calibration and its uncertainty

**What the paper does.** Quotes one value with an uncertainty, "1.735 ± 0.001 h/e²" (p. 7), and plots the others without numbers or error bars (Fig. 4b). Temperatures are given (300 mK, 600 mK, 1.2 K, about 60 mK).

**What standard practice requires.** The measurement configuration (two or four leads, which contacts), the excitation, the instrument and its calibration, and an uncertainty with its components, including the systematic terms invoked in the interpretation (checklist items P-3, P-4, P-5).

**Assessment.** Gap. None of these is stated. Whether the network resistance is a two-lead or a four-lead measurement is not said; in a two-lead measurement the lead and bonding resistances add directly. The ±0.001 has no stated origin, and the contact term used to explain the 0.0029 excess is not quantified, so the comparison with the prediction has no uncertainty of its own. The ν = 2 traces at three temperatures differ by up to 0.004 in 2R on the plateau (read from Fig. 4a), comparable to the reading uncertainty but larger than the quoted ±0.001.

**Claims affected.** C-05, C-08.

**What would close it.** A methods paragraph with the configuration, excitation and instrument, and an uncertainty budget.

## Topic 4: The control measurement

**What the paper does.** Measures a six-contact Hall bar "fabricated on the same sample" (p. 7), on "the same wafer and the identical procedure" (Fig. 4 caption), and plots its Hall resistance at ν = 1–4 and at 4/3 and 5/3 on the same axes as the network (Fig. 4b, Fig. S1).

**What standard practice requires.** A control in which the effect under test is absent, with its result stated (checklist item P-6).

**Assessment.** Sound in design, gap in reporting. A same-wafer Hall bar is the right control for the gain of the measurement chain, and plotting it beside the network data lets a reader see that the drift at ν = 3 and 4 is in the network and not in the plot. But only points are shown; no value, uncertainty or sweep is given for the integer plateaus said to be "shown in Fig. 4b", and the points can be read only to about 0.3 %. A Hall measurement is also insensitive to the contact and lead terms that the network measurement is exposed to.

**Claims affected.** C-04; indirectly C-05.

**What would close it.** The Hall-bar plateau values with uncertainties and the sweeps; a two-terminal measurement on the Hall bar as a direct estimate of contact terms.

## Topic 5: Data shown against data relied on, and processing

**What the paper does.** Shows field sweeps for the network at ν = 2 (Fig. 4a, plotted as 2R) and at the fractional fillings (Fig. S1). The abstract's number is for ν = 1, for which no sweep is shown; ν = 3 and 4 appear only as points.

**What standard practice requires.** The unprocessed data behind the headline result, and each step from raw data to the quoted number (checklist items P-8, P-9, P-10).

**Assessment.** Gap. The headline value rests on data that are not shown. How a plateau value is extracted (field window, averaging) is not stated, which matters at ν = 4/3, where the network trace varies by about 0.02 across the nominal plateau, and at ν = 5/3, where the Hall trace has no flat section. The normalisations are simple and consistent where they can be checked: the ν = 2 plateau of Fig. 4a (2R = 1.741 ± 0.003, read) agrees with the ν = 2 point of Fig. 4b (R = 0.8713 ± 0.003, read), and the ν = 1 point of Fig. 4b (1.7355 ± 0.003, read) agrees with the text's 1.735.

**Claims affected.** C-05, D-02, D-04.

**What would close it.** Sweeps for ν = 1, 3 and 4 for both devices, and the rule used to define each plateau value.

## Topic 6: Statistics, replication and the scaling test

**What the paper does.** Reports one network device and one Hall bar. Tests the prediction at four integer fillings by plotting R against 1/ν with the lines y = x and y = √3x (Fig. 4b), without a fit.

**What standard practice requires.** The number of devices and cool-downs (checklist item P-18); values with uncertainties and a stated measure of agreement for a claim of "quantitative verification" (P-3, P-20).

**Assessment.** Gap. The number of devices and cool-downs is not stated; the evidence is consistent with a single device. No fit or residual is given. Read from the figure, the network points lie 0.20 %, 0.61 %, 2.1 % and 4.0 % above the line for ν = 1, 2, 3, 4; a line through the origin fitted to them has slope 1.742 ± 0.003 (reading error only), and with a free intercept the slope is 1.716 ± 0.005 with intercept 0.018 ± 0.003 h/e². The deviation is systematic, not scatter.

**Claims affected.** D-02, D-03, E-02.

**What would close it.** A table of plateau values with uncertainties, a fit, and a second device.

## Topic 7: Whether the experiment can test the central interpretation

**What the paper does.** Builds one member (L = 4) of a sequence of networks whose ideal resistances are the rational convergents 7/4, 26/15, 97/56, 362/209, … of √3, and compares its measured resistance with √3.

**What standard practice requires.** For a tier-3 claim, a measurement whose outcome differs between the claimed reading and the ordinary one (checklist items P-7, P-11), and, in array design, the rational value of the network and the error of the approximation set against the accuracy of the measurement [C-001] (P-24).

**Assessment.** Gap. The ideal value of the device is rational (362/209) and lies 3.8×10⁻⁶ from √3; the measurement has a stated uncertainty of 6×10⁻⁴ and an unexplained excess of 1.7×10⁻³. Nothing measured separates the limit from the finite device, or L = 4 from L = 2 (26/15 lies 0.0017 below the measured value, √3 lies 0.0029 below it). The size L, the variable that controls the approach to the limit, was not varied. The fractional-filling data, where the same network misses the prediction by 5–10 %, show that the mapping of Topic 2 can fail substantially in this device.

**Claims affected.** E-01, E-02.

**What would close it.** Networks with L = 1, 2, 3, 4 measured with contact-insensitive connections, and a stated criterion for what would count as an irrationally quantised response.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** Includes its supplementary material in the PDF. Gives no data or code availability statement.

**What standard practice requires.** Data behind the main results in a repository, or a stated reason why not (checklist item P-1).

**Assessment.** Gap for data; sound for the supplementary material, which is complete, and for the theory, which needs no code beyond what the formulas define.

**Claims affected.** C-05, D-02 (values had to be read from figures).

**What would close it.** The plateau data for both devices, deposited or tabulated.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | complies for the theory; not enough detail to tell for plateau extraction | Topics 1, 5; C-02, C-03 |
| P-3 | Uncertainty stated and explained | departs | Topic 3; C-05, D-02, D-03 |
| P-4 | Systematic terms in the uncertainty | departs | Topic 3; C-05, C-06, C-08 |
| P-5 | Calibration described | departs | Topics 3, 4; C-04 |
| P-6 | Control measurement | complies in design; result not reported numerically | Topic 4; C-04 |
| P-7 | Alternatives tested by measurement | departs | Topics 2, 7; C-06, C-08 |
| P-8 | Processing steps described | not enough detail to tell | Topic 5; C-05 |
| P-9 | Raw data behind the headline shown | departs | Topic 5; C-04, C-05, D-02 |
| P-10 | Robust to plateau window | not enough detail to tell | Topic 5; C-05 |
| P-11 | Evidence matched to tier-3 claims | departs | Topic 7; E-01, E-02 |
| P-12 | Independent lines of evidence | departs | Topic 7; E-01, E-02 |
| P-13 | Conclusions matched to results | departs | A-02, A-03, C-08, D-03, E-01, E-02 |
| P-14 | Same states and values everywhere | complies, with data shown for only some of the states listed | Topic 5; Phase 0 section 4 |
| P-15 | Numbers can be recomputed | complies | Topic 1; group B |
| P-16 | Figures show what the text says | departs in one sentence ("smaller"); otherwise complies | D-01, D-02; B-03, B-05 |
| P-17 | Separate traces are separate data | complies | C-09 |
| P-18 | Number of devices stated | departs | Topic 6; C-02, C-05, E-02 |
| P-19 | Analysis choices disclosed | not enough detail to tell | Topic 5 |
| P-20 | Scatter against stated uncertainty | departs | Topics 3, 6; C-05, C-09, D-02 |
| P-21 | Reproduces established lattice results | complies | Topic 1; A-04, B-01 |
| P-22 | Contact resistances measured | departs | Topic 2; C-01, C-06 |
| P-23 | Contact-rejecting connections | departs (two-terminal elements) | Topic 2; C-01, C-06 |
| P-24 | Rational value stated and compared with resolution | departs | Topic 7; A-03, B-09, C-07, E-01, E-02 |
| P-25 | Element quantisation checked at each filling | not enough detail to tell (a sweep at ν = 2 only; no longitudinal resistance) | Topic 2; C-01, D-02, D-04 |

## Effect on verdicts

No verdict changed.
