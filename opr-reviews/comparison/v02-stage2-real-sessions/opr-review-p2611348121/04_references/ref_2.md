# Reference [2]: Connors et al., PRB 100, 165305 (2019)

**Why it is on the reading list.** main outside support for claims F-08 and F-09 (Intro, p. 1) and one of two sources for the sensor-flank measurement sentence (p. 3, context for A-03); it carries a correction notice (erratum PRB 102, 039902 (2020)). Medium priority in Phase 1.

## 1. Record

Record check: matches. As cited: E. J. Connors, J. Nelson, H. Qiao, L. F. Edge, J. M. Nichol, Phys. Rev. B 100, 165305 (2019). As found (Crossref, doi:10.1103/physrevb.100.165305): same five authors (given names Elliot J. Connors, JJ Nelson, Haifeng Qiao, Lisa F. Edge, John M. Nichol), "Low-frequency charge noise in Si/SiGe quantum dots", Physical Review B 100(16), article number 165305, published 23 October 2019. arXiv:1907.07549.
Notices on the source: correction. Erratum, Phys. Rev. B 102, 039902(E) (published 16 July 2020, doi:10.1103/physrevb.102.039902), https://journals.aps.org/prb/abstract/10.1103/PhysRevB.102.039902. I opened and read it (3 pages, PDF at https://journals.aps.org/prb/pdf/10.1103/PhysRevB.102.039902). It lists three errors:
(1) the gamma(1 Hz) values behind Fig. 3(b) (the spread of the frequency exponent) were obtained with the wrong fit function (power law only instead of power law plus Lorentzian, as the text states);
(2) typographical errors in the code for the Dutta-Horn simulations of S(1 Hz) in Fig. 4(a) to 4(c) and Supplemental Fig. 2;
(3) the gamma data in Fig. 4(f) and Supplemental Fig. 2 were averaged over 50 mK, not the 25 mK stated in the caption.
It states: "There are no changes to the text of the paper or the Supplemental Material" and that the corrections "do not affect the conclusions of the paper." It does not mention Fig. 3(a), Table I or the correlation measurement. The arXiv v3 comment ("Includes corrections to figures F3, F4, and S2 as reported in Erratum") agrees with this.
Effect on the statements the review checks: none. The base-temperature noise values per device (0.84 +/- 0.04, 0.94 +/- 0.18 and 1.77 +/- 0.09 microeV/sqrt(Hz)) and Table I are identical in arXiv v1 and v3 (compared in this run), and the erratum names no change to them. The erratum touches the frequency exponent and the Dutta-Horn comparison, which none of F-08, F-09 or the sensor-flank sentence uses.

## 2. Access

Level reached: full text. Read: arXiv:1907.07549v3 (24 Jul 2020, includes the erratum corrections, with the Supplemental Material appended) and arXiv v1 (17 Jul 2019) for comparison, both as PDF text (pdftotext). The published PRB version of record was not opened; the published erratum was. Read at: https://arxiv.org/abs/1907.07549v3, https://arxiv.org/pdf/1907.07549v1, https://journals.aps.org/prb/pdf/10.1103/PhysRevB.102.039902.

## 3. What the source reports

- System, material or population: three overlapping-gate Si/SiGe quantum-dot devices (undoped heterostructure, 8 nm Si quantum well about 50 nm below the surface, 4 nm Si cap with native SiO2), with an ALD Al2O3 gate oxide of 0 nm (etched away; the authors note a few nm of AlOx probably remain under the gates), 15 nm and 46 nm. Nine dots in all: three per device. Single dots only, with current measured through the dot.
- Method: low-frequency current noise (SR570 preamplifier, spectrum analyser, 0.1 to 49 Hz, fits over 0.5 to 9 Hz) with the plunger voltage on the flanks of a Coulomb-blockade transport peak. Current noise is converted to electrochemical-potential noise with dI/dV_P and the lever arm alpha (0.036 to 0.092 eV/V, from Coulomb diamonds). Temperature sweeps from 50 mK to 1 K. Analysis with the McWhorter and Dutta-Horn models of a distribution of TLSs. A cross-correlation of the noise on two neighbouring dots.
- Conditions or regime: base temperature of about 50 mK for the oxide-thickness comparison; 1 Hz; the transport-peak method is valid only when the potential fluctuation is smaller than the peak width (the authors estimate a possible underestimate of up to about 1.4 at low temperature).
- Main results:
  - Oxide thickness: S^(1/2)(1 Hz) at base temperature is 0.84 +/- 0.04 (0 nm), 0.94 +/- 0.18 (15 nm) and 1.77 +/- 0.09 (46 nm) microeV/sqrt(Hz), device averages of three dots each (individual dots 0.59 to 1.87). The abstract: "charge noise increases with aluminum oxide thickness". Fig. 3(a) shows the trend is clearest at high temperature. The 0 nm and 15 nm values agree within the stated spread; the 46 nm device is about twice as noisy in amplitude (about 4 times in power).
  - Many-TLS versus few-TLS: the average noise is about 1/f and about linear in T, but individual dots deviate strongly (dot-to-dot variation in temperature dependence and exponent). Some spectra are a power law plus a Lorentzian ("observed on all devices"), which the authors say "suggest[s] the presence of individual or small numbers of TLSs". They conclude each dot sees "a distinct ensemble" of TLSs. The Dutta-Horn model needed a maximum attempt frequency of 5 s^-1, which the authors call "puzzling".
  - Spatial correlation: the cross-correlation of the noise on two dots about 100 nm apart (same device, 20 repeats of 3200 s) is rho = -0.006 +/- 0.032, "which indicates that the noise at each dot is independent and local".
  - Location of the TLSs: the authors list possibilities (TLSs in the aluminium oxide; dipole TLSs parallel to the surface in the semiconductor near its surface; the SiO2/AlOx interface) and do not distinguish them. They suggest "as little aluminum oxide as possible in the active region" to reduce noise.
- Limitations its authors state: each thickness is one device (three devices); the transport-peak method can underestimate noise; the Dutta-Horn agreement is "qualitative"; possible explanations for the oxide dependence are listed, not decided. Fabrication differences between the three devices (Device 1 wet-etched with Transetch-N; Device 3 partly etched with buffered oxide etch and with e-beam rather than thermally evaporated Al; Device 2 given a forming-gas anneal) are described in the Supplemental Material but not discussed as possible confounds of the thickness trend (my observation).

Supporting quotations (within the limit): "We find that charge noise increases with aluminum oxide thickness." (abstract). "it seems plausible that charge noise is caused by a small number of TLSs in close proximity to each quantum dot." (p. 5). "the current fluctuations are most pronounced on the sides of the peak, where |dI/dVP | is largest" (p. 2).

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Intro, p. 1: "Measurements of charge noise spectra in Si/SiGe quantum dots have revealed that low-frequency charge noise can be dominated by a small number of nearby two-level fluctuators (TLFs), with each qubit experiencing a distinct ensemble of fluctuators despite some degree of spatial correlation [2-4]." | low-frequency charge noise dominated by a few nearby TLFs, a distinct ensemble per dot, some spatial correlation (with [3], [4]) | F-08 |
| Intro, p. 1: "Measurements across devices have linked reduced charge noise to thinner gate dielectrics [2], ..." | reduced charge noise goes with thinner gate dielectrics, measured across devices | F-09 |
| Simulation framework / experiment description, p. 3: "At this position, the conductance is highly sensitive to small potential shifts from the TLF[2, 8]." (dot tuned to the flank of a conductance peak) | high conductance sensitivity to potential shifts when the dot sits on the flank of a Coulomb peak | A-03 context (the gate-referred shift that A-03 and A-04 build on); not a registry claim in itself |

[2] is cited in these three places only (searched the full text).

## 5. Alignment

- Same system, material or population? Same family: Si/SiGe overlapping-gate dots with ALD Al2O3 gate oxide. Not the same device. The paper's simulated device has an ALD oxide spanning z = 0 to 15 nm in Fig. 1a (as recorded in the registry, D-02); Connors' devices are 0, 15 and 46 nm. The source's dots are measured by transport current through the dot; the paper's measurement uses RF reflectometry of a sensing dot, and tracks one resolved TLF as a switching signal.
- Same regime (temperature, scale, geometry, dose, population)? Partly. Both are millikelvin and sit on the flank of a Coulomb peak. The source is low-frequency noise (about 0.1 to 50 Hz) averaged over many dots and temperatures; the paper deals with one telegraph-noise fluctuator.
- Same quantity? F-09: yes (noise amplitude against oxide thickness). F-08: the source gives Lorentzian features and dot-specific temperature dependence as indirect hints of a few TLSs; it does not identify one TLS or show that a few TLSs dominate. Sensor flank: the same principle (|dI/dV_P| largest on the flank, so chemical-potential fluctuations dominate the current noise).
- Experiment or theory, and does the paper treat it as the right one? Experiment, with a qualitative model comparison. For F-09 and the flank statement the use is fair. For F-08 the paper words the finding more firmly than the source does ("have revealed", "dominated by"), and the source reports no spatial correlation.
- Does the source report the opposite, or a null result? On one clause of F-08, yes: "despite some degree of spatial correlation" is not what [2] found for the two dots it tested (rho = -0.006 +/- 0.032 at about 100 nm; the source concludes the noise is "independent and local"). The clause may rest on [3] or [4], which this file does not cover. On the oxide-thickness trend there is no null result, but 0 nm and 15 nm are not separated at base temperature.

## 6. Citation verdict

Supports in part. [2] supports F-09 and the sensor-flank statement; for F-08 it supports "a distinct ensemble per dot" and the plausibility of a small number of nearby TLSs, but only as a hedged suggestion, and its one correlation test shows no spatial correlation.

Per point:
- F-09: Supports. Noise rises with Al2O3 thickness across three devices (0.84, 0.94, 1.77 microeV/sqrt(Hz)), and the authors recommend thinner oxide. Caveats: three devices, one per thickness, fabrication differences, and the 0 nm and 15 nm values are not separable.
- F-08: Supports in part, as above.
- Sensor flank "[2, 8]": Supports. [2] shows current fluctuations are largest on the flank where |dI/dV_P| is largest, from chemical-potential fluctuations.

## 7. Consequence

- F-08 (citation, Tier 1): the clause "dominated by a small number of nearby TLFs" is supported by [2] only as "seems plausible", and "some degree of spatial correlation" is not supported by [2] (its measurement found none). The verdict for F-08 should take its support for those two clauses from [3] and [4] (not read in this file) and not from [2]. If [3] and [4] do not carry them, the supported form is: each dot sees a distinct ensemble of TLFs, and a few nearby TLFs are plausible. Impact on the main results: none; F-08 is background.
- F-09 (citation, Tier 1): no change from this source. The statement is supported by [2] as written, with the caveats above (a three-device comparison; the effect is between about 15 nm and 46 nm). Note for D-04: [2] cannot tell whether noise TLSs lie in the oxide bulk or at interfaces, so it does not add support for a bulk-oxide origin.
- A-03 / A-04 (the gate-referred shift measurement): the "[2, 8]" flank sentence stands on [2]. No change.
- The erratum changes none of the above (see section 1).
- No edit was made to the Phase 3 files.

Citation id in the citations table: C-007
