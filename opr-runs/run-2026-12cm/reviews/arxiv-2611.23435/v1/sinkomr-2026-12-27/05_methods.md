# Phase 5: Methods deep-dive

## Topic 1: Samples and interfaces

**What the paper does.** Scotch-tape exfoliation and PDMS dry transfer (p. 4); one stack per configuration.

**What standard practice requires.** Stated flake thicknesses and some check of the interface and of the molecular layer (checklist judgement).

**Assessment.** Sound: adjacent regions with and without spacer on one TMD flake are a good design (Figs 1d, 5b). Gap: FTBQS thickness and most hBN thicknesses are not given; no characterization of the molecular flake in the stack; Fig. 5b shows many spots.

**Claims affected.** A-02, C-03, D-02, E-03, F-02, F-04.

**What would close it.** A table of devices with AFM thicknesses, and Raman of FTBQS in the stack.

## Topic 2: PL intensity ratios as a measure of energy transfer

**What the paper does.** Integrated PL ratios against a reference region; excitation "linear" but wavelength and power not stated (p. 5).

**What standard practice requires.** Lifetimes or excitation spectra to turn a ratio into a rate, and attention to pump absorption and interference (checklist judgement).

**Assessment.** Sound: the MoS2/hBN reference at matching spacer height cancels much of the hBN optics. Gap: no time-resolved data; rates are inferred from ratios, a linewidth and an A/B analysis that is not supplied. Implied γF/γ differs by about 1000 between the Fig. 3b law at 3 nm and Fig. 2b.

**Claims affected.** B-03, B-06, B-07, C-05, D-02.

**What would close it.** Time-resolved PL on the stepped device and the Fig. 2 device.

## Topic 3: Distance fit

**What the paper does.** Fits I = [1 + γF(z)/γR]^-1 with γF ∝ z^-4 to seven spacer heights (Fig. 3b).

**What standard practice requires.** Fit parameters, uncertainties and alternatives; theory suited to the donor and acceptor [C-006].

**Assessment.** Refit from plotted values: n = 3.7, half distance 25 nm; SSE 0.0055 (n=4), 0.012 (n=3), 0.017 (n=5). Gap: no constant, uncertainty or alternative form reported; the denominator should be the total rate.

**Claims affected.** C-01, C-02, C-03.

**What would close it.** Report the fitted constant and interval; compare a thermally averaged model [C-006] with a finite-thickness acceptor.

## Topic 4: Linewidths, fits and quenching efficiency against temperature

**What the paper does.** Voigt decomposition; QE from integrated intensities (p. 6, Fig. 4).

**What standard practice requires.** Stated background, fit components and areas.

**Assessment.** Gap: the 4 K QE cannot be reproduced from Fig. 4a (about 0 to 35 percent against 50±11; method in E-02). The same procedure reproduces the 300 K point. Spin state of the flake is not monitored, and thin FTBQS is strongly history dependent [C-002].

**Claims affected.** C-07, E-01, E-02, E-08, E-03.

**What would close it.** Table of fit areas; in-situ FTBQS reflectance with stated cooling or warming.

## Topic 5: Gate-dependent doping

**What the paper does.** Neutrality marked by dashed lines (Figs 5, 6); densities from a capacitor model.

**What standard practice requires.** Stated capacitance, a defined neutrality criterion, more than one spot or device.

**Assessment.** Sound for WSe2: both spacer regions agree with bare WSe2. Gap for MoS2: bare MoS2 and MoS2/hBN differ by 1.3 V; capacitance not stated; the two quoted densities imply capacitances about a factor of 3 apart if both use the plotted shifts.

**Claims affected.** F-02, F-03, F-04, F-10.

**What would close it.** Spatial maps of neutrality voltage and the dielectric thicknesses.

## Topic 6: Availability

**What the paper does.** No data or code statement; Figs S1-S6 referred to and not supplied.

**What standard practice requires.** Deposited data for the main figures.

**Assessment.** Gap.

**Claims affected.** C-05, E-05, F-07, F-13.

**What would close it.** Supplementary file and a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | internal consistency of references | departs | A-03, E-05; Fig. 1 editing note; "Fig. 3b" for 3c on p. 8 |
| P-3 | numbers recomputable | departs | E-02, F-02, F-04 |
| P-4 | figures match text | departs | E-02 |
| P-5 | controls | complies | B-02, F-05, F-06; departs for MoS2 references (F-04) |
| P-6 | alternatives tested | departs | B-03, F-09, F-10 |
| P-7 | conclusions match results | departs | F-09 |
| P-8 | independent method | departs | B-03 |
| P-9 | processing described | not enough detail to tell | Topic 4 |
| P-10 | replication | departs | B-07, D-02, F-04 |
| P-11 | uncertainties | departs | Topics 3, 5 |
| P-12 | optical effects | not enough detail to tell | Topic 2 |
| P-13 | rate measurement | departs | Topic 2 |
| P-14 | distance theory | complies | cited theory and experiment (C-03); no calculation for this thickness (Topic 3) |
| P-15 | thicknesses stated | departs | Topic 1 |
| P-16 | capacitance and references | departs | Topic 5 |
| P-17 | level alignment consistent | departs | F-09 |

## Effect on verdicts

No verdict changed.
