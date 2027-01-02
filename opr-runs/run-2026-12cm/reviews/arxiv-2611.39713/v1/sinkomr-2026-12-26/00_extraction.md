# Extraction

## 1. Bibliographic header

- **Title:** In situ replaceable matching circuits for quantitative microwave readout of the scanning tunneling junction
- **Authors (as printed):** Amber Mozes, Sanghun Lee, Suzanne van Noordt, Shaojie Yang, Tjerk Benschop, Koen M. Bastiaans, Tim Kokkeler, Tero T. Heikkilä, Steven M. Anlage, Milan P. Allan
- **Server, identifier, version:** arXiv:2611.39713v1 [cond-mat.mtrl-sci], submitted 29 Nov 2026; 13 pages. Publicly available.
- **Notices:** the abstract page (https://arxiv.org/abs/2611.39713v1) shows one version and no correction or withdrawal notice. No ancillary files.

## 2. Abstract (verbatim, from the PDF)

"Scanning tunneling microscopy (STM) reaches atomic resolution because the tunneling current (the resistive, dissipative channel of the tip–sample junction) is exponential in tip–sample distance. Performing STM at microwave frequencies would give access to the local complex impedance, but it brings a challenge: a microwave signal couples most strongly to the reactive, capacitive part of the tip–sample load, whose length scale is set by the much larger tip radius, while the dissipative part, a high impedance poorly matched to a 50 Ω line, is hard to reach. Here we combine STM with microwave reflectometry using a bias tee and matching circuit mounted directly behind the tip on an in situ replaceable “tip-chip”. The chip keeps the stray capacitance at 0.5 pF and lets us compare several matching circuits on the same microscope. A single equivalent-circuit model, with only two parameters that vary between chips, describes all circuits. The reactive and dissipative parts of the load appear largely in different features of the matched resonance: the capacitance predominantly shows up in the phase and yields an effective tip radius of 100 nm, whereas the junction resistance changes its depth in the magnitude of the S parameters as predicted from the DC setpoint. With the DC bias line disconnected, the microwave response alone images the Au(111) herringbone reconstruction, resolving height changes of about 20 pm. Across a monatomic step, the contrast is more than three orders of magnitude larger than the capacitive channel can produce and depends on the junction setpoint as the model predicts. The in situ replaceable tip-chip thus enables flexible, impedance-matched microwave STM, and we propose it as a route to measuring the local impedance of inhomogeneous conductors and superconductors."

The listing abstract matches apart from typography.

## 3. Figures, tables, equations

- **Fig. 1 (p. 2):** setup: VNA port 1, -30 dB, directional coupler, +40 dB; tip-chip with bias tee and matching circuit; 4.2 K, UHV.
- **Fig. 2 (p. 3):** (a) circuit; (b, c) |S11| and phase of three circuits far from the sample with model (dashed); Cstr = 515.59, 530.49, 530.3 fF; (d) ΔCtip vs z, 0 to about 61 aF over 0-200 nm, model with rtip = 100 nm; (e) phase change vs ΔCtip with model slopes.
  - Read from the vector graphics of panel b: main-dip minima data/model: 220 nH -2.92/-2.86 dB; 180 nH -2.16/-2.37 dB; a spur in the 180 nH data reaches -11.7 dB at 509.7 MHz. Data minus model rms about 0.26-0.29 dB (spur window excluded for 180 nH), maximum about 1.0-1.3 dB.
- **Fig. 3 (p. 4):** (a) |S11(f0)| vs RJ, 7e4 to 1e8 ohm, data and model. Read from the plot (±0.03 dB): 220 nH at highest RJ data -2.97, model -2.82; at lowest RJ data -5.72, model -5.43. 180 nH highest RJ data -2.11, model -2.38; lowest data -4.69, model -4.45. (b) |S11(f0)| vs Pin, -55 to 0 dBm, RJ = 0.5 MOhm, VDC = 10 mV, 20 repeats; error bars about ±0.5 dB at -55 dBm, a few 0.01 dB above -25 dBm.
- **Fig. 4 (p. 5):** (a) constant-height map of |ΔS11(f0)|, DC line disconnected, Pin = -30 dBm without attenuators, pixel 0.24 nm, RJ ≈ 1 MOhm; colour range 0.03-0.085 dB; horizontal row-to-row jumps visible. (b) spectra at x1, x2 with Lorentzian fits, noise about ±0.03 dB, f0 = 433.3 MHz. (c) DC topography, VDC = -3 mV, 50 pA. (d) line traces from a and c. (e) step topography. (f) CH and CC line traces; steps read from the vector traces: CH 0.230 dB (0.9 MOhm), 0.065 dB (3.1 MOhm); CC 0.006 and 0.002 dB; f0 = 432.8 MHz.
- **Fig. 5 (p. 11):** circuits above and below Tc. **Tables I, II (p. 8):** appendix impedances and sensitivities. **Eqs. A1-A52 (pp. 8-13).**

## 4. Methods

- RO4003 tip-chips; Coilcraft 0402HP inductors (bias tee 120 nH; LM = 180 or 220 nH); Agilent capacitors (100 pF; CM = 0.5 pF) (pp. 2-3).
- Uncalibrated VNA; trace divided by a reference taken with a plain tip and no circuit; a 490-525 MHz stray resonance spline-removed from the reference; slow drift handled by subtracting the off-resonance signal (p. 2).
- Model: 18 parameters, 2 vary per chip (stray capacitance, epoxy thickness); cryogenic resistivity factor 5.5 (p. 3).
- RJ = VDC/Itun measured without microwave power; feedback frozen during VNA sweeps (p. 4).
- Samples: abstract, methods, results, conclusions all name Au(111) only. Three tip-chips: 220 nH; 180 nH; 220 nH + 0.5 pF. Figs 2b,c show all three; Figs 2d,e data, 3 show the 220 and 180 nH chips; Fig. 4 shows the 220 nH chip.
- **Unstated:** values of the 18 model parameters; microwave loss between VNA and chip; how L = 3.40 mm, A = 201 mm2 and the zero of z were obtained; tip preparation and independent tip radius; acquisition time of the map and drift; how ΔCtip on the x axis of Fig. 2e was obtained; number of tips, mountings and cool-downs.

## 5. Supplementary material

None referred to and none supplied. The appendices are part of the PDF.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Chip keeps stray capacitance at 0.5 pF (abstract) - tier 2.
2. One circuit model with two chip-specific parameters describes all circuits (abstract) - tier 2.
3. Capacitance yields an effective tip radius of 100 nm (abstract, Sec. III) - tier 2.
4. Junction resistance changes the dip depth as predicted from the DC setpoint (abstract, Sec. IV) - tier 2.
5. Microwave response alone images the herringbone (abstract, Sec. V) - tier 2.
6. ... resolving height changes of about 20 pm (abstract, conclusions) - tier 2.
7. Step contrast exceeds what the capacitive channel can produce and follows the model with setpoint (abstract) - tier 2.
8. Platform enables flexible impedance-matched microwave STM (abstract) - tier 2.
9. Proposed route to local impedance of inhomogeneous conductors and superconductors (abstract) - tier 3.

## 8. Open questions

- Q-1 How large is the RF voltage across the junction at the powers used? (pp. 3-5)
- Q-2 Do the Fig. 4d traces agree point by point, at what offset? (p. 5)
- Q-3 Is the 0.015 dB per 20 pm consistent with the circuit sensitivity and the step data? (p. 4)
- Q-4 Does the 100 nm radius depend on the stray-capacitance term? (p. 3)
- Q-5 Is the x axis of Fig. 2e independent of the data plotted against it? (p. 3)
- Q-6 Do the quoted f0 values (432.3, 432.8, 433.3 MHz) agree with a drift of tens of aF? (pp. 3-5)
- Q-7 Are the sample terms of the appendix detectable against the junction and tip capacitance? (p. 5)
- Q-8 The abstract says "atomic resolution" nowhere, the Fig. 4a caption does: is atomic structure shown? (p. 5)
- Q-9 Are the appendix prefactors consistent (A27, A41, Table I; A51, A52, Table II)? (pp. 8-13)
- Q-10 Over what power range is the power independence established? (p. 4)
