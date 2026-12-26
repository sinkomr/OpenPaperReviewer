# Extraction map

## 1. Bibliographic header

- Title: Suppressing Cavity Frequency Noise Using a Kerr Nonlinearity
- Authors as printed: J.P. van Soest, S. Meilof, G.L. Bhai, M. Villiers, C.A. Potts, G.A. Steele
- Venue: arXiv preprint (quant-ph), arXiv:2608.03440v1, submitted 4 August 2026; publicly available. 19 pages with supplementary material in the same PDF.
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2608.03440v1), read in this run. No ancillary files listed.

## 2. Abstract (verbatim; the listing agrees)

"Resonance-frequency fluctuations can limit the sensitivity and stability of superconducting microwave cavities used for qubit readout, optomechanical displacement sensing, and magnetic flux detection. Here, we demonstrate the suppression of resonance-frequency fluctuations by locking a noisy nonlinear superconducting microwave cavity to a strong pump tone. The Kerr nonlinearity of this system, whereby the resonance frequency depends on the intracavity field amplitude, gives rise to an intrinsic feedback mechanism that enables passive stabilization without active external feedback. Using two-tone spectroscopy, we experimentally characterize the intrinsic nonlinear feedback mechanism and investigate its temporal stability through Allan deviation analysis. The frequency fluctuations of the locked cavity mode are reduced by nearly two orders of magnitude, reaching the 1/f noise floor, without continuous frequency tracking or active control. Kerr locking provides a general approach for self-stabilizing nonlinear microwave resonators by suppressing low-frequency cavity noise while preserving sensitivity to signals outside the locking bandwidth. This approach may benefit a broad range of systems, including SQUID-based resonators, optomechanical devices, and parametric amplifiers."

## 3. Figures, tables, equations

- Fig. 1 (p.2): circuit and operating principle. (d) simulated step response: dressed frequency near 6.669-6.670 GHz, n_c near 2920-2960.
- Eq. 1 (p.2): K_c = K_q (g_cq/Delta_cq)^4; g_cq/2pi = 1 MHz (simulated); K_c/2pi = -24.1 kHz (from fit).
- Eqs. 2-3 (p.2): steady-state photon number; signal/idler frequencies.
- Fig. 2 (p.3): (a) two-tone map vs pump power, pump 6.692 GHz, Delta_p/2pi = -68 MHz. Low-power bare resonance about 6.73-6.77 GHz. (b) broadened unlocked trace. (c) locked trace at about -13 dBm, kappa_s/2pi = 7.6 MHz, peak about 1.65 dB on a baseline about 1.1-1.2 dB.
- Fig. 3 (p.4): (a) 500 single-tone traces over 106 s with fitted frequencies; (b) 100 locked traces over 21 s with fitted frequencies; (c) overlapping Allan deviation. Stated std: 23.2 MHz unlocked, 297 kHz locked. The plotted points are vector objects; extracted from the PDF in this run they give std 23.17 MHz (mean 6.7252 GHz) and 0.297 MHz (mean 6.6415 GHz). Allan points: unlocked 26.2 MHz at 0.21 s, 4.6 at 1.07 s, 7.7 at 30 s; locked 0.240 at 0.21 s, 0.105 at 1.05 s, 0.146 at 5.9 s (+-0.002 reading).
- Fig. 4-7 (pp.10-13): fabrication, set-up, photographs.
- Fig. 8, 9 (p.14): background-corrected resonance; simulated frequency vs chip gap (d = 280 nm).
- Fig. 10 (p.15): flux sweep, probe-power sweep (-47 to -15 dBm), -35 dBm cut; reference, readout and flip-chip resonances.
- Fig. 11 (p.16): Fig. 2 data with fitted theory curves; K_c/2pi = -24 kHz, attenuation about 58.7 dB, Delta_p/2pi = -67.3 MHz; bare frequency 6.759 GHz (mean of first 15 low-power fits).
- Fig. 12 (p.17): simulation; (a) bare detuning -68 +- 1.1 MHz; (b) n(t) 2946-3033; (c) signal detuning 24.5 MHz; (d) residual amplitude about 0.0065 MHz, period about 41 us; (e) transfer function, about 8e-4 at omega_m/kappa = 1e-3, 0.04 at the red point (0.16), about 10 at 4, about 3.1 at 100.
- Eqs. 13-27 (pp.16-18): Allan estimators and noise model.
- Fig. 13 (p.18): data with noise components (phase, white, 1/f, Brownian) and total.
- Table I (p.19): C_eta unlocked/locked and "ratio": white 0.100/0.010/9.92; pink 7.65/0.042/179; Brown 0.848/0.074/25.8; phase 4.50/0.040/110; total ratio 52.1.

## 4. Methods

- Sample: one flip-chip device (NbTiN lumped-element cavity on Si, Al-metallized SiN membrane, floating double-island transmon, flux coil). Abstract, results and conclusion all refer to this one device.
- Temperature about 20 mK; mass-spring suspension; cavity at flux sweet spot.
- Set-up: VNA probe plus microwave-generator pump through combiner; 49 dB discrete attenuation plus cables; directional coupler, isolators, HEMT; common reference clock.
- Fast traces: IFBW 10 kHz, 501 points, 213 ms per trace (SM p.13); 500 unlocked traces (SM p.13), total linewidth about 15 MHz from fitting them.
- Fitting: Lorentzian with polynomial complex background and Fano rotation (Eq. 5); low-power fits for Fig. 11 to the magnitude trace.
- K_c: fit of locked-branch frequencies to Eq. 9 (p.15).
- Allan: overlapping estimator (Eq. 14); noise model fit (Eqs. 16-27).
- Unstated: probe power for the two-tone and fast traces; pump power and probe span/IFBW for Fig. 3b; whether Fig. 3a was taken with pump off and at the same time/flux as Fig. 3b; number of repeats of the experiment; fit weighting and uncertainties of the noise fit; the value of the corner frequency f0 and bandwidth f1; independent line-attenuation calibration; transmon frequency.

## 5. Supplementary material

Included in the PDF (Secs. VI-XIII; main text calls them A-H). Nothing referred to is missing.

## 6. Data and code availability

No statement found.

## 7. Headline claims

1. Suppression of frequency fluctuations by locking to a pump (Abstract; tier 2).
2. The Kerr nonlinearity provides passive feedback without active control (Abstract; tier 2).
3. Fluctuations reduced by nearly two orders of magnitude (Abstract, p.4, p.19; tier 2).
4. ... reaching the 1/f noise floor (Abstract, p.4; tier 2).
5. Sensitivity preserved outside the locking bandwidth (Abstract, p.4; tier 2).
6. Broad applicability (Abstract; tier 1, hedged).

## 8. Open questions

- Q-1: Do the fitted noise components add to the plotted total as variances? (p.18)
- Q-2: Does Table I's Brown ratio follow from its coefficients? (p.19)
- Q-3: What produces the alternating Allan points and tau^-1 slope at short tau in the unlocked data? (p.4)
- Q-4: Why is the locked Allan curve ended at 6 s when 100 traces allow about 10 s? (p.4)
- Q-5: Why is kappa_s = 7.6 MHz when the bare-cavity fast traces give about 15 MHz? (pp.3, 13)
- Q-6: Does the model predict the measured suppression at the measured operating point (signal near 6.634-6.642 GHz)? Simulation uses 24.5 MHz detuning, i.e. 6.668 GHz. (pp.4, 17)
- Q-7: Why do the Fig. 3b circles lie above the colour maximum in the same panel? (p.4)
- Q-8: Why is the unlocked mean in Fig. 3a (6.725 GHz) below the 6.759-6.76 GHz bare frequency? (p.4)
- Q-9: Is K_c separable from the line attenuation in the fit? (p.15)
- Q-10: Does Eq. 1 with g = 1 MHz give -24 kHz? (p.2)
- Q-11: Does the red point of Fig. 12e correspond to panels a-d? (p.17)
- Q-12: Is an adiabatic mode frequency meaningful for modulation faster than kappa? (p.17)
