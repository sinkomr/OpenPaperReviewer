# Extraction

## 1. Bibliographic header

- Title: Operando Charge Carrier Dynamics by Intensity-Modulated Photoluminescence: From Perovskite Thin Films to Solar Cells
- Authors: Constantin Bach, Dong Won Kim, Yitian Du, Yana Vaynzof, Carsten Deibel
- Server: arXiv:2609.39073v1 [cond-mat.mtrl-sci], submitted 30 Sep 2026. Publicly available.
- Notices: the abstract page (https://arxiv.org/abs/2609.39073v1) shows one version, no withdrawal or correction notice and no ancillary files.
- Size: 26 pages (main text and Supporting Information, S1-S19, in one PDF).

## 2. Abstract

"The charge-carrier lifetime in halide perovskites often varies by orders of magnitude with the injection level, complicating the analysis of conventional time-resolved photoluminescence and comparisons of reported lifetimes. We use intensity-modulated photoluminescence spectroscopy (IMPLS) as a frequency-domain alternative. Carried out under operating conditions, it yields the lifetime at a specific injection level, e.g., one-sun-equivalent illumination. On thin films, IMPLS and steady-state photoluminescence yield comparable lifetimes. For perovskite/transport-layer stacks, the IMPLS response becomes more complex. A dedicated transfer function disentangles charge transfer from interface recombination and predicts an upper limit on the charge-carrier lifetime in the solar cell. In devices, electrical methods such as intensity-modulated photovoltage spectroscopy (IMVS) often fail to measure the lifetime due to capacitive effects. IMPLS shows not only the same two characteristic frequencies as IMVS, but also a third one, thereby resolving the lifetime itself."

The listing abstract has the same wording.

## 3. Figures, tables, equations

Values read from plots were read from pages rendered at 300 dpi or 150 dpi; reading uncertainty about 10 % on logarithmic time axes unless stated.

- Eq. (1)-(2), p.2: single-pole transfer function; tau_rec = delta*tau_c, d ln w_c / d ln G = 1 - 1/delta.
- Fig. 1a,b, p.3: thin film (OAI) Bode plots; data reach about 5e7 on the axis "ω [Hz]".
- Fig. 1c, p.3: tau_c vs illumination. OAI 14.5 µs (6e-4 suns) to 0.7 µs (2.5 suns); control 1.2 µs (3.5e-3) to 0.42 µs (2.5).
- Fig. 1d, p.3: tau_rec vs QFLS, IMPLS and ss-PL. OAI IMPLS/ss-PL ratio about 2-2.5 above 1.1 eV.
- Eqs. (3)-(6), p.3-4: 0D bilayer rate equations; alpha = d_TL/d (600, 30, 300 nm).
- Fig. 2, p.4: scheme. Eq. (7): two poles, one zero.
- Table 1, p.4: kint 3e-10, 6e-10, 8e-11 cm3/s; tau_tr 310, 10, 8 ns; dE 0.19, 0.18, 0.24 eV (SnO2, spiro, OAI/spiro). No uncertainties.
- Fig. 3a-c, p.5: bilayer -Im spectra. Highest data points about 5.4e7 (a), 6.3e7 (b), 7.2e7 (c).
- Fig. 3d-f: tau_0, tau_c1, tau_c2 and model. Spiro tau_c2 about 9-13 ns, OAI/spiro 6-8 ns. SnO2 tau_0 and tau_c2 data end near 0.8 suns; tau_c1 runs to 2.5.
- Eqs. (8)-(11), p.5-6: IMVS two poles; tau_eff = w0/(wc1 wc2), tau_exc, tau_elec = 1/w0.
- Fig. 4a,b, p.7: OAI cell real parts; IMVS data end at 1e7.
- Fig. 4c: tau_c1 IMPLS and IMVS agree except lowest intensities (about 2.7 vs 5 µs at 0.08 suns); tau_c2 IMPLS 45-85 ns, IMVS 90-145 ns.
- Fig. 4d: tau_eff 760 to 370 ns; tau_exc about 60 to 220 ns; tau_elec about 370 to 170 ns.
- Fig. S3-S4: Nyquist; suns-PL nid 1.5 (control), 1.4/1.1 (OAI).
- Fig. S5: J-V of the two measured devices. Control: forward Voc 1.00 V, FF 70.2 %, PCE 16.8 %; backward 0.93 V, 60.3 %, 13.5 %. OAI: 21.4 / 20.5 %.
- Fig. S6: statistics, backward scan, n = 11 control, 24 OAI. Control PCE about 16.2-17.3 %, Voc about 0.97-1.00 V.
- Fig. S7: EQE. Fig. S8: bilayer real parts. Fig. S9: bilayer suns-PL; nid exp 1.5, 1.3, 1.4 against model 1.5.
- Fig. S10-S12: cost-increase profiles. S10 (SnO2): kint, tau_tr, dE, kbulk, n_phi all have minima. S11 (spiro): kint rises only to about 35-55 % over 2e-10 to 2e-9; dE flat above 0.2 eV. S12 (OAI): dE plateau about 35 %.
- Fig. S13: first-order interface recombination fits. Fig. S14: SnO2 fit without the electrostatic term; departs from data from about 0.1-0.2 suns.
- Eqs. (S50)-(S56): three-layer model, tau_rec = (n+p)/2G.
- Fig. S15-S17: device IMPLS/IMVS. S16a control: above about 0.7 suns both IMVS constants lie near 0.19-0.25 µs, vs IMPLS about 0.29-0.40 µs and 85 ns. S16b control tau_eff about 150-240 ns.
- Fig. S18: nid from Voc and PL: control 1.54, 1.97; OAI 1.74, 1.90.

## 4. Methods

- Samples: FAPbI3 thin films (control, OAI); bilayers SnO2/FAPbI3, FAPbI3/spiro, FAPbI3/OAI/spiro; solar cells FTO/SnO2 (KCl)/perovskite (with MACl, CsCl)/(OAI)/spiro/Au, 0.045 cm2.
- Sample lists: abstract: thin films, perovskite/transport-layer stacks, devices. Results: two films, three bilayers, two devices. Conclusion: the same. Device statistics: 11 control, 24 OAI; IMPLS shown for one of each.
- IMPLS: 515 nm laser, HF2LI lock-in, AC/DC 10 %, APD130, 1 Hz-50 MHz, N2 cryostat, spot 4 mm, reference-corrected; illumination set by Jsc of a corresponding cell.
- Devices: IMVS and IMPLS simultaneously; separate reference measurements; cables about 2.5 m.
- PLQY: integrating sphere, ambient, one point at one sun. EQE: relative, scaled to Jsc.
- Fitting: individual spectra for characteristic frequencies; kinetic model fitted to them and to relative PL above 0.1 sun, data above 10 kHz, T = 300 K, scipy.
- Unstated: thin-film and bilayer substrates and whether bilayers had the KCl layer, number of samples behind each IMPLS result, sample temperature, uncertainties on fitted frequencies, value of G at one sun.

## 5. Supplementary material

Supporting Information is part of the PDF. The fit code is at a GitHub repository, not opened in this review.

## 6. Data and code availability

"The fitting code for the kinetic model, together with sample data, is available" at https://github.com/deibellab/impls-bilayer-fit.

## 7. Headline claims

A-04 (third frequency), A-06 (lifetime varies with injection), A-07 (lifetime at a specific injection level), E-04 (IMVS often fails), B-05 (films agree with ss-PL), E-01 (disentangles transfer and recombination), C-03 (single peak can mislead), D-01 (upper limits), D-05 (IMPLS measures the device lifetime).

## 8. Open questions

- Q-1 (p.2, S19): The methods give f up to 50 MHz; plotted data reach about 7e7 in angular frequency. What range was used?
- Q-2 (p.5): Is tau = 10 ns determined when its pole lies above the measured range?
- Q-3 (S13): What does (n+p)/2G count, and is it what IMPLS measures?
- Q-4 (p.6): Can cable capacitance separate IMVS from IMPLS when both see the same circuit?
- Q-5 (S3): Why does the measured control device (13.5 % backward) lie outside the control statistics?
- Q-6 (p.4, S9): Are all Table 1 values constrained?
- Q-7 (p.5): Is the electrostatic term needed only above 1 sun?
- Q-8 (throughout): No uncertainty is quoted on any lifetime or fitted parameter.
- Q-9 (p.7): The acknowledgements state an AI tool was used for code, editing and checking derivations. No text addressed to a reviewer or AI system was found.
