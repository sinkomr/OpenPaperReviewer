# Phase 0: Extraction

## 1. Bibliographic header

- Title: "Sub-nanosecond reset time and timing jitter in superconducting Fe(Te,Se) microbridge photodetectors above 10 K"
- Authors as printed: Aswini K. Pattanayak, Jagi Rout, Ethan G. Arnault, Sathwik Bharadwaj, Pankaj K. Jha
- Server: arXiv (cond-mat.supr-con; quant-ph). Identifier: arXiv:2612.07899v1, submitted 4 Dec 2026. 20 pages, 4 figures. Publicly available.
- Notices: arXiv abstract page (https://arxiv.org/abs/2612.07899v1), opened in this run, shows only v1; no withdrawal or correction notice; no ancillary files. No published version found.

## 2. Abstract (verbatim)

"Superconducting nanowire single-photon detectors (SNSPDs) offer near-unity system detection efficiency, nanosecond reset times, picosecond timing jitter, and ultralow dark-count rates, but their few-kelvin operation demands cryogenics that dominate system size, weight, and power. Higher-transition-temperature superconductors could relax this requirement. Here, we demonstrate fast photodetection above liquid-helium temperature in an exfoliated, hexagonal boron nitride (hBN)-encapsulated microbridge of the iron-based superconductor Fe(Te,Se). Under pulsed 531 nm illumination, the device self-resets without latching across the tested bias range, with average reset times of 206 ps at 3.7 K and 268 ps at 10.1 K. The minimum timing jitter, 115 ps at 3.7 K, rises to 370 ps at 10.1 K, qualitatively consistent with a photo-induced electrothermal-instability model. Power-dependent switching statistics show that, in its present geometry, the device is an energy-threshold switch rather than a single-photon detector. These results identify iron-based superconductors as candidates for fast photodetectors with simpler, lower-power cryocoolers."

The arXiv listing abstract is the same text.

## 3. Figures, tables, equations

- Fig. 1 (p. 17): (a) crystal structure; (b) micrograph; (c) readout schematic: 10 kΩ bias resistor, bias tee, amplifier, oscilloscope/counter; CPW 150 µm line, 200 µm gap, 8 µm electrode gap; (d) I-V, 3.7-10.1 K, two-probe; (e) R(T) with logistic fit, Tc = 13.1 ± 0.1 K; residual R ≈ 0.4 kΩ, R ≈ 3.9 kΩ at 20 K; R ≈ 1.0 kΩ at 12 K, ≈ 1.5 kΩ at 12.5 K (read, ± 50 Ω); (f) Ic(T): 24.8 µA (3.7 K), ≈ 11.7 µA (10.1 K), 4.2 µA (12.5 K), 0 at ≥ 13 K; fit Ic(0) = 27.2 µA, Tc = 13.3 K, p = 0.97.
- Fig. 2 (p. 18): (a) ±10 ns single traces, 150 nW, 0.9 Ic, peaks ≈ 3.5 mV (3.7 K), ≈ 3.15 mV (10.1 K); after the pulse the 10.1 K trace sits near 0.4-0.5 mV for several ns (read at 600 dpi, ± 0.2 mV). (b) zoom: pulse from 30% of peak before the maximum to the maximum takes about as long as the maximum to 30% after it (≈ 0.2-0.25 ns each, ± 0.03 ns); ringing at ≈ 2 GHz with amplitude ≈ ±0.4 mV before and after; the 10.1 K trace dips only to ≈ 0.84 mV (27% of peak) before rising to ≈ 1.2 mV (38%). Annotated τ30 = 194 ps, 245 ps. (c) average τ30: ≈ 205, 216, 219, 206, 211, 215, 245, 267 ps at 3.7, 4, 5, 6, 7, 8, 9, 10.1 K (± 3 ps reading); error bars ±12-13 ps (SEM).
- Fig. 3 (p. 19): (a) arrival-time histograms at 0.9 Ic, 10 ps bins. Read by pixel extraction from a 600 dpi crop (± 0.02 ns): peak 59.74 ns (3.7 K), 59.79 (7 K), 59.90 (9 K), 60.04 (10.1 K); centroid 59.77, 59.81, 59.95, 60.15 ns; FWHM 121, 132, 212, 366 ps. (b) model distributions, symmetric, peaks ≈ 59.85 ns (3.7 K) to ≈ 60.00 ns (10.1 K) (± 0.03 ns). (c) FWHM jitter vs Ib/Ic with model: 3.7 K ≈ 220 ps (0.61) to ≈ 115 ps (0.94); 8 K ≈ 300 to 150; 9 K ≈ 362 to 212; 10.1 K ≈ 472 (0.63), 450, 430, 403, 372 (0.945) (± 8 ps). Model 3.7 K ≈ 175 to 100 ps; 10.1 K ≈ 545 to 320 ps.
- Fig. 4 (p. 20), all 10.1 K: (a) 100 µs trace, 50 nW; (b) 170 nW; (c) mean pulse amplitude vs power 50-170 nW, ≈ 18 to ≈ 53 mV, saturating-exponential fit, noise floor 14.5 mV; (d) switching rate vs Ib at 50 nW, ≈ 0 at 6 µA, plateau ≈ 1.2 Mcps from ≈ 10.7 µA, last point ≈ 11.35 µA.
- Eq. (1) ts = (1/λ) ln(δTcrit/δT0). Eq. (2) J = 2√(2 ln 2) σ_lnδT0 / λ. Eq. (3) J = J0 √(1 + r²(1 − Ib/Ic)²) / (1 − T/Tc), J0 ≈ 72 ps, r ≈ 3.5 (p. 7).

## 4. Methods (as stated in the main text)

- Sample: Device 1, straight bridge w ≈ 0.9-1.0 µm, l = 8 µm, 36 nm thick (AFM), exfoliated from bulk FeTe0.6Se0.4, hBN cap, Au contacts, N2 glovebox (p. 3).
- Sample lists: abstract: one "microbridge"; results: "Device 1" and, p. 9, "A second, independently fabricated Fe(Te,Se) microbridge (Device 2; Tc ≈ 13.8 K)"; summary: one microbridge. All main-text figures show Device 1; Device 2 data are in the SI. A separate flake was used for four-probe transport (SI S3).
- Optics: 531 nm, 68 ps pulses, 2.5 MHz; 150 nW (Fig. 2), 50-170 nW (Fig. 4) (pp. 5, 7).
- Readout: 10 kΩ bias resistor, SMU, bias tee, amplifier(s); jitter through a two-stage chain limited to ≈ 1 GHz (p. 6); laser + instrument jitter ≈ 54 ps FWHM, not deconvolved.
- τ30: time to fall to 30% of peak; FWHM by linear interpolation; SEM error bars.

Not stated in the main text: optical power used for the jitter data (Fig. 3); spot size and absorption estimate; amplifier gain and bandwidth for Fig. 2; oscilloscope bandwidth; number of pulses averaged for τ30; number of counts per histogram; how the mean delay in Fig. 3b was computed; fit uncertainties on J0 and r.

## 5. Supplementary material

Not supplied and not available (no arXiv ancillary files; no published version). Referred to: S1 (methods), S2 (AFM), S3 (four-probe), S4 (dark counts), S5 (jitter model), S6, S7 and Table S1 (Device 2), S8 (kinetic inductance), Table S2 (detector comparison). The run could not ask for them.

## 6. Data and code availability

"available from the corresponding author upon request" (p. 11).

## 7. Headline claims

1. Fast photodetection above liquid-helium temperature, up to 10.1 K (abstract) — tier 2.
2. Self-reset without latching across the tested bias range (abstract) — tier 2.
3. Average reset times 206 ps (3.7 K), 268 ps (10.1 K) (abstract) — tier 2.
4. Minimum jitter 115 ps (3.7 K), 370 ps (10.1 K) (abstract) — tier 2.
5. Jitter qualitatively consistent with a photo-induced electrothermal-instability model (abstract) — tier 2.
6. Energy-threshold switch, not a single-photon detector (abstract) — tier 2.
7. Iron-based superconductors are candidates for fast photodetectors with simpler cryocoolers (abstract, conclusion) — tier 2.
8. Reset time shorter than the nanosecond-scale values of established low-Tc detectors (p. 8) — tier 2. Carried as claim E-03, not as a headline claim: it appears in neither the abstract nor the summary.

## 8. Open questions

- Q-1 (pp. 5, 18): Is the measured pulse width set by the device or by the readout bandwidth?
- Q-2 (p. 6): Fig. 3a shows a delay shift of ≥ 0.3 ns from 3.7 to 10.1 K; why does the text give ≈ 250 ps?
- Q-3 (p. 6): At what optical power were the jitter data taken?
- Q-4 (p. 6): How much of the jitter's bias and temperature dependence is electrical-noise and time-walk jitter from the pulse edge?
- Q-5 (p. 7): Was the switching rate measured against power?
- Q-6 (p. 3): How was "roughly 10^4 or more photons" established when no power below 50 nW was measured?
- Q-7 (pp. 8, 20): Fig. 4d's bias axis reaches ≈ 11.35 µA, ≈ 0.97 Ic(10.1 K); text calls 11 µA ≈ 0.9 Ic.
- Q-8 (p. 2): Do the cited works state the ≈ 1.5% and > 10% cuprate efficiencies?
- Q-9 (p. 9): Does ref. 61 report a 25-50 Ω shunt?
- Q-10 (p. 4): Ic is quoted at 12.5 K, where Fig. 1e shows ≈ 1.5 kΩ. How was Ic defined?
- No text addressed to a reviewer or AI system was found. The acknowledgements disclose use of AI tools (p. 11).
