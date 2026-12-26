# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Development and Applications of a Cryogenic Noise Tunneling Microscope
- **Authors (as printed):** B.A. Polyak, V.S. Khrapai
- **Server / identifier:** arXiv:2612.36413v1 [cond-mat.mes-hall], submitted 22 Dec 2026; publicly available.
- **Journal reference (arXiv listing):** Journal of Surface Investigation: X-ray, Synchrotron and Neutron Techniques 20, 1172 (2026), doi:10.1134/S1027451026701879. Listing comment: "final text; the authors' versions of figures; a couple of typos corrected". Publisher page returned HTTP 503 on the one attempt; the published version was not compared.
- **Notices:** none on the arXiv abstract page (https://arxiv.org/abs/2612.36413v1); the Crossref record lookup reported no correction or retraction.
- **Ancillary files:** none.

## 2. Abstract (verbatim; line breaks joined)

"A cryogenic noise tunneling microscope intended for local measurement of the shot noise of tunneling current with nanometer spatial resolution is presented. The instrument integrates scanning tunneling microscopy and spectroscopy, capacitance-based non-contact positioning, and radio-frequency noise measurement. We describe the architecture of the setup, the positioning and scanning protocols, and the calibration algorithm for the noise chain based on a calibration transistor, which makes it possible to account for the dependence of the noise gain on the equivalent load resistance, the intrinsic current noise of the cryogenic amplifier, and the background contribution of the room-temperature stage. Examples of measurement results on gold calibration structures and a high-Tc single crystal are presented. The developed instrument paves the way for local noise spectroscopy of mesoscopic devices on partially insulating substrates at liquid 4 He temperatures."

## 3. Figures, tables, equations

- **Fig. 1 (p. 2):** block diagram and photographs. Converter 0.1 V/nA on the sample side; bias (AC+DC) and noise circuit on the tip side; one sample lead drawn.
- **Fig. 2 (p. 3):** (a) capacitive circuit, ~5 kHz; (b.1) optical image, 50 um scale bar, three boxes; (b.2-b.4) capacitance maps, axes in "steps", colour in fF. Blue box side about 44 +/- 4 um; finger period about 5 um (read from b.1).
- **Fig. 3 (p. 4):** (a) Au pillars 300 K, step about 18-20 nm; (b) 77 K, about 20 nm; (c) Au grains 4.2 K, field 140 units labelled "um", height in A / Z in nm (-1 to 2 nm), grain diameter about 30 units; (d) touch-scan scheme.
- **Fig. 4 (p. 5):** (a) converter: OPA627 with 1 MOhm parallel 18 pF, then x100 AD8421; (b) square-wave response through 1 MOhm; output 10-90 % time 18-19 +/- 3 us (read from 900 dpi crop).
- **Fig. 5 (p. 7):** (a) tank circuit: L = 3.0 uH, three load resistors R_L, 90 pF, 150 pF; (b) 6 ms traces, sine bias +/- 0.08 V, period 2.01 +/- 0.03 ms; current -2.8 to 3.5 nA; (c) resonance spectra, axis "10^-7 W/Hz", peak about 3.3 at R about 32 kOhm, FWHM about 70 kHz; (d) detector power 0.78 to 1.47 uW against R from about 40 Ohm to 33 kOhm; inset R(Vgate).
- **Fig. 6 (p. 8), Au:** (a) linear I-V, -14 nA at -18.5 mV (R about 1.32 MOhm); (b) detector 1.4293-1.4340 V; (c) S_I up to 2.76e-27 A^2/Hz, fit F = 0.61, T = 4.2 K; points within |V| < 1 mV lie between about 0.02 and 0.23e-27.
- **Fig. 7 (p. 9), Bi2212:** (a) I-V, -2.8 to 3.5 nA over about +/- 80 mV; (b) dI/dV 12 nS at zero bias, peaks 55 nS and 64 nS near -43 and +43 mV; (c) S_I against I, 8.8e-28 A^2/Hz at 3.5 nA, fit F = 0.78, T = 4.2.
- **Equations:** (1) lock-in demodulation; (2) S_I = 2eFI; (3) channel shifts; (4) mean-square rejection metric; (5) tank admittance; (6) S_V; (7) detector power; (8) integrated gain G(R); (9) P_diode(R).

## 4. Methods (as stated)

- **Samples:** abstract: "gold calibration structures and a high-Tc single crystal". Sec. VII: "Au calibration structures and on a highTc substrate"; "Au film at 4.2 K"; "Bi2Sr2CaCu2O8+delta (Tc = 91 K)", cleaved before cooldown. Conclusion: "gold structures and high-Tc single crystals". Figures also show: Au pillar structure (Fig. 3a,b), Au thin film on glass (3c), a NbSe2 flake device (Fig. 2). Noise data: one Au junction, one Bi2212 junction.
- **Instrument:** bath 4He cryostat, Attocube positioners, W tips etched in 2 M NaOH (apex about 10 nm, no evidence shown), current converter (20 kHz, 0.1 V/nA), LC tank 9.88 MHz, about 33 kOhm, ATF-35143 HEMT (2-3 mA, about 1 dB), 75 dB room-temperature gain, 8-12 MHz filter, diode detector.
- **Acquisition:** LCard L-502, 2 MHz over three channels; sine sweep f about m x 111.111 Hz, m = 1-6; 2 s subseries; averaging about 1000 s per curve.
- **Processing:** half-period splitting, integer channel shifts, block averaging, two-stage rejection with thresholds D_crit1 > D_crit2.
- **Calibration:** ATF-55143 transistor as variable resistor (40 Ohm to open); P_bg from extrapolation to R = 0; S_I^Amp from high-R slope; single temperature near 4.2 K.
- **Not stated:** values of D_crit, fraction of data rejected, channel shifts, number of points per curve; how R_parallel is determined at each gate voltage; detector volt-to-watt conversion; uncertainty of G, P_bg, S_I^Amp, T and F; whether V is corrected for the drop on the 100 kOhm bias resistor; thermometry readings; substrate of the Au film in Fig. 6; number of junctions or tips tried.

## 5. Supplementary material

None supplied; the text refers to none.

## 6. Data and code availability

No statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | Instrument integrates STM/STS, capacitive positioning and RF noise measurement | Abstract | 1 |
| 2 | Nanometer spatial resolution | Abstract; Sec. III | 2 |
| 3 | Capacitive search with micrometer resolution | Conclusion | 1 |
| 4 | Calibration accounts for load dependence, amplifier current noise, background | Abstract; Sec. VI | 2 |
| 5 | Full calibration of the noise chain | Conclusion | 2 |
| 6 | Au: linear S_I(V) shows shot noise | Sec. VII | 1 |
| 7 | Instrument paves the way for / is suitable for local noise spectroscopy | Abstract; Conclusion | 2 |

## 8. Open questions

- Q-1 (p. 8): Au junctions are expected to give F = 1; what fixes the absolute calibration that gives 0.61?
- Q-2 (p. 9): What are the uncertainties of F = 0.61 and 0.78?
- Q-3 (p. 8): Why do Au points near V = 0 lie below the 4kT/R floor of the fit?
- Q-4 (p. 2, 9): The goal is three-terminal (Gramespacher-Buttiker) measurement; where is the source/drain bias of the device?
- Q-5 (p. 4): Are the Fig. 3(c) axes um or nm?
- Q-6 (p. 5): Does 1 MOhm with 18 pF (8.8 kHz) agree with the 20 kHz bandwidth?
- Q-7 (p. 7): Are the Fig. 5(c) units (1e-7 W/Hz) consistent with about 1 uW total power?
- Q-8 (p. 7): Is the 2 ms period of Fig. 5(b) one of the m x 111.111 Hz sweep frequencies?
- Q-9 (p. 9): Does linearity in bias exclude inelastic processes?
- Q-10 (p. 9): Text cites "Fig. 7(b)" for noise data and "up to voltages on the order of 100 mV"; the noise panel is 7(c) and the sweep ends near 80 mV.
- Q-11 (p. 3, 5): NbSe2 flake is said to be shown in Fig. 2(b.3) (text) and "most clearly visible in panel (b.2)" (caption).

No text addressed to a reviewer or an AI system was found.
