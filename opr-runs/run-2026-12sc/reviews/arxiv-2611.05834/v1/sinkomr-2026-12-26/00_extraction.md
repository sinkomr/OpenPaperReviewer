# Extraction

## 1. Bibliographic header

- Title: Gate-reconfigurable Josephson microwave source limited by thermal noise
- Authors (as printed): Jayeon Kim, Seong Jang, Seunghan Lee, Dongsung T. Park, Kenji Watanabe, Takashi Taniguchi, Gil-Ho Lee
- Server: arXiv, cond-mat.mes-hall; identifier arXiv:2611.05834v1, submitted 4 Nov 2026; 12 pages, 4 figures; publicly available.
- Landing page https://arxiv.org/abs/2611.05834v1 opened on 2026-12-26: no withdrawal, correction or retraction notice; no ancillary files listed.

## 2. Abstract (verbatim)

Josephson junctions are compact on-chip sources of coherent microwave and terahertz radiation, but conventional radiators couple the emission frequency, output power and dissipation through a single bias voltage. Here we demonstrate a gate-reconfigurable Josephson microwave radiator based on a graphene weak link integrated with a separately gated graphene shunt resistor. The bias voltage sets the Josephson frequency, while the local gates tune the Josephson current and the total device resistance, enabling electrostatic control of emitted power at a chosen frequency. The device resolves Josephson harmonics up to fourth order, and its radiation power scales with source current and impedance as expected from a lumped-element circuit model. We further show that the emission linewidth is quantitatively described by Johnson-Nyquist noise at the electron temperature. The linewidth therefore provides an on-chip thermometer under bias, with the resistance-dependent heating captured by a minimal heat-balance model based on Wiedemann–Franz diffusion and electron–phonon coupling.

The listing abstract matches apart from hyphen/dash typography.

## 3. Figures and equations

- Fig. 1 (p. 3): (a) SEM and measurement chain; (b) schematic I-V (a cartoon, not data); (c) PSD map vs V_JJ and f at V_tg,JJ = 2 V, V_tg,sh = 5 V, harmonics n = 1-4; colour bar labelled -250 to -230 dBm/Hz. n = 1 line: V_JJ = 8.7 +/- 0.3 uV at 4 GHz and 17.2 +/- 0.3 uV at 8 GHz.
- Fig. 2 (p. 4): (a) I-V for V_tg,JJ = -0.3, 0.2, 2.0 V; inset I_c (about 0.25-2.7 uA). (b) PSD at 5.5 GHz for I_c = 0.8, 1.8, 2.6 uA; FWHM of the 2.6 uA peak 9.8 +/- 0.5 MHz (digitized from a 600 dpi crop), peak 3.5 fW/MHz; height at +/-10 MHz 0.16 of peak, at +/-20 MHz 0.035. (c) P vs I_c^2, 4.5-46 fW, line through origin about 7.1 fW/uA^2. (d) I-V for V_tg,sh = -1.8, -0.8, 4.5 V; inset R_total (about 0.9-4 Ohm). (e) PSD at 5.0 GHz for R_total = 2.7, 1.8, 0.9 Ohm; FWHM 72, 48, 23 MHz (+/-3 MHz, digitized from 1200 dpi). (f) P vs R_total: 72 fW at 0.9 Ohm to 116 fW at 3.0 Ohm; fit curve about 68 fW at R = 0 and 148 fW at 4 Ohm.
- Fig. 3 (p. 5): (a) FWHM vs I_c (V_tg,sh = 3 V, 20 mK, 4.8-5.2 GHz): 9.7 to 11.5 MHz. (b) T_el 0.25 to 0.29 K, error bars +/-0.05 to 0.10 K. (c) FWHM vs R_d^2/R_total (V_tg,JJ = 2 V, 20 mK): about (1.0, 10), (2.35, 19.5), (3.15, 23.5), (4.2, 29.5), (5.9, 41), (8.7, 60), (11.4, 72 MHz); read +/-0.2 Ohm, +/-1 MHz; the line joins the points. (d) T_el vs R_total 0.9-3.0 Ohm: 0.20-0.23 K near 0.9-1 Ohm, 0.14 K at 3.0 Ohm; error bars span about 0.03-0.43 K near 1 Ohm; model curve about 0.17 K at 1 Ohm, 0.14 K at 3 Ohm.
- Fig. 4 (p. 7): (a) FWHM vs T_bath (V_tg,JJ = 2 V, V_tg,sh = 3 V): about 12.7 MHz at 0.02 K, 12.1 at 0.1 K, 39 at 1 K, 70 at 1.8 K; shaded shot-noise region 0 to about 4 MHz. (b) T_el: 0.31 K at lowest T_bath, follows T_bath from about 0.4 K.
- Equation (unnumbered, p. 6): FWHM = 4 pi (2e/h)^2 (R_d^2/R_total) k_B T_el.

## 4. Methods

- Sample: one device is described; the number of devices measured is not stated. hBN/monolayer graphene/hBN (hBN about 50 nm each); MoRe 100 nm; Ti/Au 5/70 nm normal contacts to shunt, total contact area 860 um^2; 20 nm AlOx; MoRe top gates (p. 9).
- Transport: dilution refrigerator, 20 mK; current bias through series resistor; SP1004 amplifier; Keithley 2000 (p. 9).
- Spectra: Keysight N9010A, RBW 8 MHz, VBW 80 kHz, 50 traces; chain DC block, 4-8 GHz bandpass, lowpass, isolator, IR filter, HEMT at 4 K, two room-temperature amplifiers; background subtraction in watts; de-embedding in SI Fig. S1 (p. 9).
- Not stated: how FWHM is extracted (fit function, any treatment of the 8 MHz RBW); how many peaks enter each average; how R_d is obtained and at what bias; the frequency of Fig. 3c, 3d data (stated for 3a, 4a); the shunt gate voltage and T_bath of Fig. 2b; V_tg,JJ and T_bath of Fig. 2e, 2f; series resistance R_b; R_N of the junction; parameters of the heat-balance model (electrode volume, coupling constant, electrode resistance); uncertainty on P.

## 5. Supplementary material

Not supplied; not in arXiv ancillary files; no published version found (the paper prints "https://doi.org./"). Referred to: Fig. S1 (gain/de-embedding), S2 (power-division model), S3 (quantum-dot thermometry), S4 (linewidth expression).

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Gate-reconfigurable Josephson radiator demonstrated (abstract), tier 2.
2. Local gates enable electrostatic control of emitted power at chosen frequency (abstract), tier 2.
3. Harmonics up to fourth order (abstract), tier 1.
4. Power scales with source current as expected (abstract), tier 1.
5. Power scales with impedance as expected from lumped-element model (abstract), tier 2.
6. Linewidth quantitatively described by JN noise at T_el (abstract, conclusions), tier 2.
7. No evidence of excess noise (conclusions), tier 2.
8. Linewidth is an on-chip thermometer under bias (abstract), tier 2.
9. Heating captured by minimal heat-balance model (abstract, conclusions), tier 2.

## 8. Open questions

- Q-1: Is the 8 MHz RBW removed from the FWHM values near 10-20 MHz? (p. 9, Figs. 3, 4)
- Q-2: Why are the Fig. 2e widths (23, 48, 72 MHz at 0.9, 1.8, 2.7 Ohm) different from those implied by Fig. 3? (pp. 4-5)
- Q-3: Can R_d^2/R_total reach 11.4 Ohm when R_total <= 3 Ohm at 5 GHz? (Fig. 3c, Fig. 2d)
- Q-4: Why does the power fit stay near 68 fW as R_total goes to 0? (Fig. 2f)
- Q-5: Why is P at R = 0.9 Ohm (72 fW) larger than the largest P in Fig. 2c (46 fW)? (p. 4)
- Q-6: Does FWHM = 40.6 MHz/(Ohm K) x T_el x R_d^2/R need the factor (1 + I_c^2/2I_b^2)? (p. 6)
- Q-7: Is the Fig. 1c colour scale in dBm/Hz consistent with Fig. 2 PSDs in fW/MHz? (p. 3, 4)
- Q-8: V_JJ of the n = 1 line in Fig. 1c is 4-5% above hf/2e; is this amplifier calibration?
- Q-9: Do sinusoidal RSJ junctions also give harmonics to n = 4? (p. 4)
- Q-10: Where are data and supplementary material?
