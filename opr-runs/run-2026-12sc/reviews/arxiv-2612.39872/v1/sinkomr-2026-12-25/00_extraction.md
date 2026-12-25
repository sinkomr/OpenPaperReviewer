# Extraction

## 1. Bibliographic header

Wideband Kinetic Inductance Squeezer. L. Howe, C. Shiu, A. Giachero, P. Campana, M. Vissers, J. Austermann, J. Hubmayr, J. Ullom. arXiv:2612.39872v1 [quant-ph], 23 Dec 2026 (title page dated 25 Dec 2026). Preprint, public. Reviewed from the supplied PDF (26 pages). Landing page not separately checked for notices beyond the PDF; none is known from the material read.

## 2. Abstract (verbatim)

"Traveling-wave parametric amplifiers provide broadband amplification with added noise near the quantum limit and kinetic-inductance TWPAs (KTWPAs) extend the available dynamic range and magnetic-field tolerance beyond typical Josephson devices. Here we perform a systematic study of phase-sensitive operation in NbTiN-based, three-wave-mixing KTWPAs. By sweeping a weak coherent probe over a wide detuning from the half-pump frequency we realize a novel phase-sensitive amplification optimization procedure yielding independent control over the pump and local oscillator demodulation relative phase, and the mode separation. With this procedure we observe deamplification exceeding 25 dB locally and greater than 10 dB over continuous signal-idler mode-separation bands up to the 1 GHz limit of our acquisition system. Leveraging the coherent tone procedures we tune a KTWPA into an operating point which, when the coherent field is replaced with vacuum, generates a two-mode squeezed vacuum with a mean strength of -4.8 dB over a bandwidth again limited by the digitizer Nyquist frequency. Both the phase-sensitive coherent tone and squeezing spectra depend strongly on pump–LO phase, pump frequency, gain ripple, and pump power. We demonstrate each modality undergoes a sharp breakdown above a critical pump setting which occurs jointly due to asymmetric loss and intermodulation. Nonetheless, these results place KTWPAs as promising broadband squeezers capable of enabling beyond-quantum-limit detection and quantum illumination with higher dynamic range and magnetic field tolerance than junction-based technologies."

## 3. Figures, tables, equations

- Fig. 1 (p. 2): cartoon and schematic of the two-stage KTWPA chain.
- Fig. 2 (p. 4): ideal coherent response (schematic).
- Fig. 3 (p. 6): distributed-loss model of source squeezing, loss slopes 1.1 and 0.3 dB/GHz. Panel a: the -4 dB contour lies near 10-12 dB on/off gain inside the acquisition band (±0.5 dB read).
- Fig. 4 (p. 7): reconstruction and statistics versus measurement efficiency.
- Fig. 5 (p. 8): pump power and phase sweep at 2Δ = 60 MHz; maximum deamplification about -11 dB (slices), Q data to about -17 dB in panel d.
- Fig. 6 (p. 9): coherent gains versus phase and mode separation, first-stage KTWPA.
- Fig. 7 (p. 10): second-stage KTWPA as squeezer, two pump frequencies (13.59, 13.94 GHz). From the vector traces: tuning 2 is below -10 dB from about 12 to 982 MHz at the per-frequency optimal phase; minimum about -27.6 dB.
- Fig. 8 (p. 12): vacuum squeezing. (a) detected ratio and floor; (b) reconstructed source level; (c) insertion loss at 3 K; (d, e) VNA on/off gain (low gain about 3-6.5 dB, high about 4-7.4 dB in band); (f) median VNA gain versus power with detected amplified levels about 2.9 dB (-46.2 dBm) and 3.5 dB (-45.7 dBm), ±0.1 dB.
  - From the vector traces of panel a (resampled uniformly; reading error below 0.003 dB): low-gain detected level mean -0.061 dB, range -0.136 to +0.053 dB; 6.5 % of the band below the floor (-0.099 to -0.116 dB); 6 % above 0 dB.
- Fig. S.1 (p. 15): noise calibration; N_sys = 20.8 ± 0.6 quanta at 6.4 GHz.
- Fig. S.2 (p. 16): wiring. Figs. S.3, S.4 (pp. 25-26): coherent tone versus pump power; maximum post-processed deamplification -26 dB at 9.5 dBm.
- Eqs. 11-15 (pp. 5-6): distributed loss. Eqs. 16-20 (pp. 6-7): receiver model and statistics. Eqs. 21-22 (p. 11): reconstruction, R_src = 1 + (1 + 2 N_sys)(R_det - 1). Eqs. S.1-S.8 (pp. 15-18).

## 4. Methods

- Samples: NbTiN KTWPAs with stub-loaded artificial line; "initial" devices with 100 nm a-Si (1.1 dB/GHz) used as first and second stage (Figs. 5-7, S.3-S.4); "new devices" with 150 nm a-Si (0.3 dB/GHz) used for vacuum squeezing (Fig. 8). The abstract speaks of "a KTWPA"; the conclusion of "a low-insertion-loss KTWPA". Device identifiers and number of devices are not given.
- Readout: two-stage KTWPA, HEMT at 4.5 K, IQ mixer, 1 GSa/s digitizer. Vacuum data: second-stage KTWPA removed (p. 11).
- Probe -120 dBm; integration ±20 kHz.
- Vacuum: 2500 averaged periodograms pump-on and pump-off, 953 Hz bins, cubic Savitzky-Golay smoothing over 800 kHz (p. 17).
- Noise calibration: mesoscopic-resistor source in a second cooldown with the squeezer removed; mean N_sys = 20.4 quanta, efficiency 4.8 % (p. 11).
- Unstated: ordering or interleaving of pump-on and pump-off records; total acquisition time; receiver gain stability; uncertainty on the -4.8 dB value; how the -4.8 dB mean is formed (linear or decibel average, treatment of omitted points); frequency dependence of N_sys used in Eq. 22; θ used for vacuum data and any phase sweep of the noise; uncertainty of η_cal = -1.3 dB; temperature of the squeezer during squeezing runs.

## 5. Supplementary material

Appendices A-E and Figs. S.1-S.4 are in the PDF. Nothing referred to is missing.

## 6. Data and code availability

No data or code availability statement. The solver package [54] is cited.

## 7. Headline claims

1. Coherent deamplification > 25 dB locally and > 10 dB over continuous bands (abstract), tier 2 — C-01.
2. Breakdown of each modality above a critical pump (abstract), tier 2 — C-03.
3. Coherent tuneup as the route to broadband squeezing (abstract, conclusion), tier 2 — C-04.
4. Two-mode squeezed vacuum generated (abstract), tier 2 — E-01.
5. Mean -4.8 dB (abstract, conclusion), tier 3 — E-02.
6. Dependence of both spectra on phase, frequency, ripple, power (abstract), tier 2 — E-03.
7. Bandwidth limited by the digitizer (abstract), tier 2 — E-04.
8. Breakdown due jointly to asymmetric loss and intermodulation (abstract), tier 2 — F-01.
9. KTWPAs as promising broadband squeezers with dynamic range and field tolerance (abstract), tier 2 — F-02.
10. First wideband study (conclusion), tier 2 — F-03.

## 8. Open questions

- Q-1 How was -4.8 dB averaged, and what is its uncertainty? (pp. 1, 11)
- Q-2 Why do reconstructed data include points below the stated physical floor? (p. 12)
- Q-3 Are the amplified-quadrature levels of Fig. 8f compatible with the VNA gain and the calibrated efficiency? (p. 12)
- Q-4 Were pump-on and pump-off records interleaved, and is the receiver gain unchanged by the pump? (pp. 6, 11)
- Q-5 Is there a phase sweep of the vacuum noise? (p. 11)
- Q-6 Does the model agree with the data? (p. 12)
- Q-7 Does [37] report four orders of magnitude of dynamic range? (p. 2)
- Q-8 Have KTWPAs or other superconducting TWPAs given squeezing results not mentioned? (p. 2)
