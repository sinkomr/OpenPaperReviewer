# Phase 0: Extraction

## 1. Bibliographic header

Title: Coulomb blockade in microscopic material defects as a source of decoherence and noise in solid-state quantum circuits.
Authors: R. Banerjee, L. P. Lindoy, M. Hegedüs, A. Hutcheson, T. Hawkins, E. Daghigh-Ahmadi, S. Samaddar, T. Barker, J. P. Goff, A. Ya. Tzalenchuk, I. Rungger, S. E. de Graaf.
Venue: arXiv (quant-ph), arXiv:2607.15252v2, 17 Jul 2026. Publicly available, CC BY 4.0. Listing (https://arxiv.org/abs/2607.15252v2) shows no correction, withdrawal or comment of concern. 24 pages (main text and supplementary information in one PDF).

## 2. Abstract (verbatim)

A critical limitation of solid-state quantum devices arises from the materials from which they are fabricated: uncontrolled surfaces, interfaces, and structural imperfections introduce numerous sources of loss and decoherence. Despite extensive efforts, linking these decoherence mechanisms to their microscopic material origins—essential for developing effective mitigation strategies—remains an outstanding challenge that has slowed coherence improvements. Here, using scanning gate microscopy on live superconducting circuits we identify a previously unrecognised decoherence mechanism originating from Coulomb blockade and microwave-driven charge tunnelling in metallic grains. Such grains are ubiquitous in thin-film devices fabricated by standard lithography processes. By characterising multiple defects across different devices, we find such defects to be as common and as debilitating to device performance as two-level system (TLS) defects, while originating from a fundamentally different physical mechanism. Importantly, conventional characterisation techniques would misattribute this loss to other, microwave power-independent processes. Our observations thus reveal a widespread source of decoherence in superconducting circuits, challenging the prevailing paradigm that coherence lifetimes are primarily limited by TLS defects. Eliminating metallic grains during fabrication provides a clear and practical route to suppress this mechanism, offering a pathway towards improved coherence and reduced noise in microwave-based solid-state quantum devices.

The listing abstract differs from the PDF only in typography.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): setup, circuit, energy diagram, S21 maps at Vtip = -8.01, -1.44, 0 V (experiment, theory), Ztip = 10 um, resonator A (NbN/sapphire).
- Fig. 2 (p. 3): (a) repeated sweeps over 1.1 h; (b) frequency vs Vtip and <N> = 1 to about 1.5e4, 350 mK; (c) frequency traces at <N> = 10^0, 10^1, 10^2, 10^5, Ztip = 100 um, 440 mK, TLS at +5 V; (d) kappa and df, defect A: kappa baseline about 44.9 kHz, peaks about 46.7 kHz, period about 4.9 V, FWHM of red curve about 0.63 +/- 0.05 V; fit fres 5.3 GHz, Rt 600 kOhm, Cj 0.1 fF, Cr 5e-6 fF, Ctip 3.25e-5 fF; (e) map, resonator C; (f) kappa about 70 to 73.7 kHz (model), df swing about 1.3 kHz, period about 2.8 V; fit fres 6.7 GHz, Rt 15 kOhm, Cj 0.35 fF, Cr 5e-6 fF, Ctip 5.75e-5 fF.
- Fig. 3 (p. 4): computed peak dkappa and df over (Rt, Cj) at 6.7 GHz; cross at (15 kOhm, 0.35 fF) lies at dkappa about 7 +/- 1 kHz, df about 1.8 +/- 0.3 kHz by the colour scale. Temperature not stated.
- Fig. 4 (p. 5): Fourier spectrogram along the dashed line of Fig. 2e; ridges marked 1 to 4; ridge 3 peaks at 3.3 V^-1.
- Eq. (1) (p. 4): island charging energy. Linear-response formulas in text (p. 4) and Eqs. S36, S37 (p. 15).
- Fig. S1 wiring; S2, S3 resonator A (fres 5.32 GHz, single-photon Qi 2e5); S4 sample B/C; S5 spectrum; S6 height dependence; S7 power dependence (dkappa periodicity visible mainly at large <N>; TLS loss falls from about 85 to 69 kHz); S8 temperature 250 to 1150 mK (defect A); S9 tip SEM; S10 Ctip vs distance, COMSOL; S11 XRR/XRD; S12 AFM; S13 SEM/EDS; S14 PSD at one tip position, peaks at 0.92, 1.85, 2.74, 3.53 V^-1 (+/- 0.03, read at 600 dpi); S15 Fourier-filtered maps; S16 exponent beta; S17 resonator B.
- Stated numbers: dVtip = 0.7 V at Ztip = 10 um above defect A, Ctip = 2.3e-19 F (p. 17); rg = 12 nm (p. 18); Cj estimate 0.1 fF for r = 11 nm, d = 2 nm, eps_r = 30 (p. 18); XRR Nb 204(3) nm, oxide 7(3) nm; crystallite 21 nm (p. 19); Tc = 8.95 K (p. 5); single-photon voltage 2.7 uV (p. 11).

## 4. Methods

Samples: Sample 1, 40 nm NbN 3lambda/4 resonator on sapphire (resonator A), data in Figs. 1d, 2a, 2d, S5, S6, S8, S10; Sample 2, 200 nm Nb on Si, three lambda/4 resonators, two studied (B: Fig. S17; C: Figs. 2c, 2e, 2f, 4, S14-S16, and by the SI text 2b, S7). Abstract: "multiple defects across different devices". Introduction: "several different superconducting hanger resonators". Abundance section: "three different resonators".
Instruments: mK SGM in a Bluefors LD400, etched W tip, heterodyne S21 at fixed frequency (grids) or full lineshape fits (kappa, fres); TWPA and HEMT; stage about 45 mK idle, under 350 mK or under 1 K during scans.
Analysis: Orthodox theory, Ehrenfest and linear response; quadratic detrending, Hamming-window DFT, whitening by interquartile mean.
Left unstated: fit procedure, fitted versus fixed parameters, parameter uncertainties, temperature and resonator impedance used in the fits and Fig. 3, photon number for Figs. 2d and 2f, tip position for those figures, number of regions scanned, data showing thermal cycling, Tc measurement.

## 5. Supplementary material

Supplied within the PDF (sections I to VIII, Figs. S1 to S17). Two broken cross-references "??" (pp. 11, 22). "Complementary vertical slices (not shown)" (Fig. S17 caption). No ancillary files on arXiv.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

1. Coulomb blockade in an electron box (p. 3), tier 2.
2. Mechanism distinct from TLS (p. 3), tier 2.
3. Decoherence mechanism from charge tunnelling in metallic grains (abstract), tier 2.
4. Defects as common and as debilitating as TLS (abstract), tier 3.
5. Very common (p. 5), tier 2.
6. Misattributed by conventional characterisation (abstract), tier 2.
7. Challenges the TLS-limited paradigm (abstract), tier 3.
8. Eliminating grains is a practical route (abstract), tier 2.

## 8. Open questions

- Q-1: Do the Fig. 2 caption parameters reproduce the plotted loss rates? (p. 3)
- Q-2: What temperature, impedance and fitting procedure produced the red curves and Fig. 3? (pp. 3-4)
- Q-3: Why do Ctip values for defect A differ (2.3e-19 F, p. 17; 3.25e-20 F, p. 3)?
- Q-4: Does the thermal width formula give 0.25 and 0.04? (p. 16)
- Q-5: Can lifetime broadening apply to a defect fitted with Rt = 600 kOhm? (pp. 3, 4, 16)
- Q-6: Are the S14 peaks in the ratio 1:2:3 independent defects? (p. 22)
- Q-7: Are all defects consistent with 10-30 nm grains when one was simulated? (pp. 5, 18)
- Q-8: Where are the thermal-cycling data? (p. 3)
- Q-9: Why are the sharp features in Fig. 2c at <N> = 10^5 upward in frequency, when Eq. S36 gives only downward shifts? (p. 3)
- Q-10: Was the COMSOL substrate (silicon) applied to the sapphire device? (p. 18)

No text addressed to a reviewer or an AI system was found.
