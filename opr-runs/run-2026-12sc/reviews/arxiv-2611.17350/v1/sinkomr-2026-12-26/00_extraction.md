# Phase 0: Extraction

## 1. Bibliographic header

- Title: Energy resolving optical transition-edge sensor approaching fundamental limits
- Authors as printed: Leaf Swordy, Benedikt Hampel, Paul Szypryt, Negar Otrooshi, Douglas A. Bennett, Jordan Wheeler, Galen O'Neil, Michael R. Vissers, Daniel S. Swetz, Joel N. Ullom, Martin J. Stevens, Adriana E. Lita
- Server: arXiv (physics.ins-det), arXiv:2611.17350v1, submitted 5 Oct 2026. 11 pages. Publicly available.
- Notices: the abstract page (https://arxiv.org/abs/2611.17350v1) shows no withdrawal, correction or journal reference; comments: "9 pages, 7 figures, and additional supplemental materials in appendix". No ancillary files.
- Scope check (batch rule): the paper reports new measurements (TES devices, noise spectra, pulse histograms). In scope.

## 2. Abstract (verbatim)

"Transition-edge sensors (TES) have long held promise for exhibiting single-photon spectral resolution with near-unity detection efficiency, no read noise, and negligible dark counts. A TES detector capable of simultaneously achieving these traits could be revolutionary in fields including quantum computing, quantum sensing, biological imaging, and the detection of life on alien worlds by spectroscopy of exoplanet atmospheres. The applicability of optical TES detectors in these fields has been limited by energy resolution results that differ significantly from the theoretical expectations. We report significant enhancement of the single-photon energy resolution of tungsten (W) TESs by mitigation of athermal phonon loss during the photon-absorption energy down-conversion cascade. Implementing barriers to phonon loss dramatically increased the TES energy resolution (∆E). We achieve ∆E of 34 meV - 61 meV, with resolving power (R = E/∆E) of 24 - 43, in a band spanning 1550 nm - 471 nm. All relevant electrical/thermal device parameters are explored in order to model theoretical limits to ∆E imposed by noise, and provide an estimate of the athermal phonon trapping factor. Based on a simple model of electrical, thermal, and phonon escape noise sources, we estimate a phonon trapping factor approaching 90% for our best performing TES architecture. These results bring optical TES technology closer to theoretical predictions and to achieving the ambitious goals of photon-starved optical spectroscopy and fault-tolerant photonic quantum computing."

## 3. Figures, tables, equations

- **Fig. 1** (p. 2): three designs: (a) TES MC, 75 nm SiNx membrane with micro-cutouts; (b) TES M, membrane without cutouts; (c) TES S, SiNx/SiO2 on Si, not released. Active W area 20 µm × 18 µm.
- **Table I** (p. 3), columns MC / M / S: Tc 114 / 109 / 105 mK; Rn 5.37 / 5.46 / 5.75 Ω; n 4.16 / 4.04 / 4.8; G 1.58 / 2.2 / 1.93 pW/K; C 0.183 / 0.204 / 0.219 fJ/K; α 237 / 200 / 205; β 1.43 / 1.73 / 1.18; loop gain 54.2 / 47.3 / 41.4; τ_meas 5.32 / 6.47 / 7.58 µs; τ_calc 5.56 / 6.76 / 8.55 µs; ∆E_meas 34 / 40 / 54 meV (1550 nm); ∆E_noise 21 / 28 / 30 meV; ∆E_full trapping 19 / 21 / 20 meV. Bias: 13%, 11%, 20% Rn. No uncertainties.
- **Fig. 2** (p. 3): TES MC current noise at 13% Rn. Read off the 300 dpi panel (±0.2 pA/√Hz): thermal-fluctuation ≈ 4.0 at 1.3 kHz, 3.7 at 10 kHz, 2.75 at 30 kHz, 1.1 at 100 kHz, 0.6 at 200 kHz; total ≈ 4.25, 4.0, 3.4, 2.65, 2.55 at the same frequencies; readout ≈ 1.1-1.5.
- **Fig. 3** (p. 4): 1550 nm, TES MC, 10,000 traces. Legend ∆E for 0-5 photons: 32.5, 41.1, 39.7, 41.4, 56.0, 51.0 meV (no uncertainties). Bias point not stated. A few isolated bins of 2-3 counts lie between peaks.
- **Fig. 4** (p. 5): 1550 nm, lower flux, ~13% Rn. Legend: 0-photon 38.4 ± 0.2, 1-photon 34.3 ± 0.4, 2-photon 48.3 ± 2.2 meV.
- **Fig. 5** (p. 5): single-photon peaks, TES MC: 0.80 eV 34.0 ± 0.4; 1.17 eV 33.8 ± 0.3; 1.55 eV 36.1 ± 0.4; 2.63 eV 61.2 ± 1.0 meV; ~1500 events each.
- **Fig. 6** (p. 5): R = 24, 34, 43, 43 at 1550, 1064, 800, 471 nm.
- **Eq. (1)** (p. 6): ∆E ≈ 2.355 sqrt( (4 kB Tc E_max/(1+β)) sqrt(nF/(1-(Tb/Tc)^n)) sqrt(ξ)/κ² + J(E) E ). Bare-Si values κ = 0.36, J(E) = 1.22 × 10³ "(unitless)".
- **Fig. 7** (p. 6): E/∆E at 800 meV against Tc for 0, 50, 75, 90, 98, 100% "trapping", with the three devices. Read at 300 dpi (±0.5): MC 23.5 (90% band ≈ 24.5-26.5 at 114 mK); M 20 (75% ≈ 18.5); S 14.5 (50% ≈ 13.5).
- **Fig. 8** (p. 10): complex impedance of TES MC; α and β against %Rn. α peaks ≈ 250 near 20% Rn.
- **Eqs. A1-A12** (pp. 10-11): power law, α, β, loop gain, responsivity, impedance, τ_eff = (C/G)(1+β)/(1+β+L) (A6), ∆E_noise integral (A7), noise terms (A8-A12).

## 4. Methods

- Samples: W trilayer (22 nm W between ~4 nm a-Si), 80 nm Nb leads, e-beam lithography; substrate 75 nm SiNx / 120 nm SiO2 on Si; SiO2 not removed. Sample lists: methods (p. 2) "three designs": TES MC, TES M, TES S; "other TES devices" on solid wafer. One device per design appears in Table I, text and conclusions. Data shown: Figs. 2-6, 8 are TES MC; M and S appear only as numbers (Table I, text) and points in Fig. 7.
- Instruments: ADR, 50 mK stage; 4.5 mΩ shunt; two-stage SQUID; superconducting shield; self-aligned fibre (1064 nm single-mode).
- Procedures: IV curves at various bath temperatures; heat capacity from decay time near Tc; complex impedance with 22 nV excitation; noise = average of 200 traces; pulsed lasers 1550, 1064, 800, 471 nm; optimal filtering; Gaussian fits; energy calibration from multi-photon peak positions.
- Sample sizes: 10,000 traces (Fig. 3); ~1500 photons per peak (Fig. 5).
- Left unstated: bath temperature during pulse runs; bias point for Fig. 3 and for the 1064/800/471 nm data ("26% Rn" appears once, in the saturation estimate); form of the energy-calibration function; record length, sampling rate, filter bandwidth; how zero-photon events are defined and filtered; which noise data enter the optimal filter; selection cuts; input inductance; number of devices fabricated or measured; uncertainties on Table I; value of ξ and F in Eq. (1).

## 5. Supplementary material

Appendix "Supplemental Material A" is inside the PDF and was read. Nothing else is referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Significant enhancement of W TES resolution by mitigating athermal phonon loss (abstract; conclusion). Tier 2.
2. ∆E = 34-61 meV, R = 24-43 over 1550-471 nm (abstract; conclusion). Tier 2.
3. 34 meV at 0.8 eV is a record for VIS-NIR TESs (p. 2, p. 7, conclusion). Tier 2.
4. Phonon trapping factor approaching 90% for TES MC (abstract; conclusion). Tier 2.
5. Isolation on thin membranes with micro-cutouts brings resolution closer to theory (conclusion). Tier 2.

## 8. Open questions

- Q-1 (pp. 4-5): Why are the zero-photon widths (32.5 and 38.4 meV) comparable to or larger than the one-photon width (34.3 meV)?
- Q-2 (pp. 3-5): How does a zero-photon width of 32-38 meV fit with ∆E_noise = 21 meV?
- Q-3 (p. 3, p. 11): Do the τ_calc values follow from Eq. A6 and the Table I parameters?
- Q-4 (p. 7): Do ∆E_meas and ∆E_noise show that cutouts, as distinct from the membrane, add phonon trapping?
- Q-5 (p. 6): What are the units of J(E), and what are ξ and F?
- Q-6 (p. 4 vs p. 5): Were the four wavelengths taken in "three separate measurements" (text) or four (Fig. 5 caption)?
- Q-7 (p. 4): At which bias were Fig. 3 and Fig. 5 taken?
- Q-8 (p. 4): Is the < 1/1000 miscount fraction consistent with the events between peaks?
- Q-9 (p. 6, p. 7): Is "full trapping" prediction free of readout noise, and does that matter for the conclusion that phonons dominate?
- Q-10 (p. 11, Eq. A10): Is the shunt Johnson-noise expression as printed correct?
- Q-11 (all): How many devices per design were measured?
