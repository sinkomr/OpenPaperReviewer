# Phase 0: Extraction

## 1. Bibliographic header

- Title: Few-photon degenerate parametric resonance in a two-tone driven microwave resonator
- Authors: O. Ameye, J.D. Koenig, C.A. Potts, O. Zilberberg, G.A. Steele
- Server: arXiv (quant-ph), arXiv:2608.03871v1, 4 August 2026; 8 pages; publicly available; page licence CC BY 4.0.
- Landing page https://arxiv.org/abs/2608.03871: one version; no withdrawal or correction notice; no journal reference or DOI; no ancillary files.

## 2. Abstract (verbatim)

"Multi-tone external driving offers a route to parametric physics without directly modulating the device. However, the validity of the parametric response in the few-photon regime remains underexplored. Here, we apply two coherent microwave tones to a Josephson-junction Kerr oscillator and stimulate degenerate parametric downconversion via four-wave mixing. Using transmission spectroscopy, we observe that the response retains the qualitative semiclassical Kerr parametric oscillator structure, including its instability lobe and bistable phase-space topology. Interestingly, we demonstrate that a conventional single-mode reduction fails to capture the system quantitatively: the predicted AC Stark shift is severely underestimated, and the reported distributions might not be fully physical when the single-photon Kerr shift K exceeds the cavity linewidth κ. Instead, we show that a full three-tone quantum description accurately reproduces the experimental observables. There, quantum fluctuations of the drive tones become dynamically dominant over dissipation, and all three interacting tones operate in a deep few-photon limit where the expected semiclassical macroscopic lobes undergo fundamental renormalization due to profound mixing with quantum variance. Our results establish two-tone-driven Kerr oscillators as potential parametric amplifiers and open new horizons to explore the quantum-to-classical crossover in driven-dissipative circuits."

## 3. Figures, tables, equations

- Fig. 1 (p.1): device sketch, frequency layout, four-wave-mixing diagram.
- Fig. 2 (p.2): measured |S21|. (a) -20 dBm, Δ12 = 80 MHz; (b) -8 dBm, Δ12 = 80 MHz; (c) +12 dBm, Δ12 = 200 MHz, with region lines at Δ̄/2π ≈ -9.1, -8.6, -6.7 MHz. In (c) the unbroken resonance sits at Δp/2π ≈ -7.1 ± 0.2 MHz for Δ̄ = -6 MHz and ≈ -7.6 ± 0.2 MHz for Δ̄ = -10 MHz.
- Fig. 3 (p.3): (a) mean-field phase diagram in (Δ̄, F); (b) single-mode quantum photon number; (c) simulated |S21| at F/2π = 175 MHz, unbroken resonance at Δp ≈ -3.5 MHz, lines near -9, -7, -5, -3 MHz.
- Fig. 4 (p.4): (a) TWA phase-space distribution at Δ̄/2π = -7.26 MHz; (b) midpoint photon number for five models (single-mode quantum peaks ≈ 4.7 near -6.9 MHz; three-mode quantum peaks ≈ 2.2 near -6.3 MHz, spans ≈ -12.5 to -5 MHz); (c) three-mode Wigner function.
- Eqs. (1)-(2) single-mode Kerr oscillator and two drives; (3)-(4) three-tone model; (5) effective KPO, Δeff = Δ̄ - 4K(|α1|²+|α2|²), Geff = 4Kα1α2; (6) S21 as weighted sum over branches.
- Values in text: ω0/2π = 6.5477 GHz; K/2π ≈ -523 kHz; κe/2π ≈ 275 kHz; κi/2π ≈ 49 kHz; κ/2π ≈ 324 kHz; 10 mK (p.2); predicted shift 3 MHz, measured 6.8 MHz; K/κ ≈ 1.6 (p.4).

## 4. Methods

- One device: superconducting coplanar-waveguide resonator with an embedded Josephson junction, side-coupled to a feedline (p.2).
- Two equal-amplitude tones plus a weak probe; complex S21 (p.2). Generator powers -20, -8, +12 dBm (Fig. 2).
- Theory: harmonic balance to three tones; mean field; single-mode Lindblad; TWA; three-mode Lindblad; linear response by time evolution (pp.2-5).
- Unstated: line attenuation and how F is obtained from generator power; which F was used in Fig. 4; probe power; thermal occupation and any extra dissipators used in simulations; Fock cutoffs; TWA trajectory count; uncertainties on all parameters.

## 5. Supplementary material

Reference [40] ("See Supplemental Material") is cited for the calibration drive, midpoint interference, derivations, mean-field solution, linear response, TWA and power spectral density. It is not in the PDF, not among arXiv ancillary files (none) and there is no published version. The Zenodo record 10.5281/zenodo.21792957 (ref. [82], CC BY 4.0) holds data, notebooks, scripts and working notes, but no document identified as the Supplemental Material. The run is automated, so it could not be requested.

## 6. Data and code availability

"Data is available at [82]" (p.5): Zenodo archive, opened in this review.

## 7. Headline claims

1. Response retains the semiclassical KPO instability lobe (abstract). Tier 2.
2. It retains the bistable phase-space topology (abstract). Tier 2.
3. Single-mode reduction fails quantitatively; Stark shift underestimated (abstract, p.4). Tier 2.
4. The failure is due to discarded drive-tone quantum fluctuations (p.2, p.4, p.5). Tier 3.
5. Three-tone quantum description accurately reproduces the experiment (abstract, p.2, p.5). Tier 3.
6. Drive fluctuations dominate over dissipation in a deep few-photon limit (abstract). Tier 2.
7. Potential parametric amplifiers (abstract). Tier 2.
8. Platform for quantum-to-classical crossover / fluctuation-stabilized nonclassical states (abstract, p.5). Tier 2.

## 8. Open questions

- Q-1: How is F = 175 MHz obtained from +12 dBm? (p.3)
- Q-2: Does a pump-only Stark shift with that F match the unbroken resonance in Fig. 2(c)? (p.2, p.3)
- Q-3: Is quantizing three Fourier components of one oscillator as three independent modes consistent with the exact solution of Eqs. (1)-(2)? (p.3)
- Q-4: Is an S21 computed from the three-tone model anywhere? (p.4-5)
- Q-5: Do the simulations use only κD[a], as stated? (p.2)
- Q-6: How was "6.8 MHz" extracted, with what uncertainty? (p.4)
- Q-7: Is any gain, squeezing or nonclassicality measured? (p.1, p.5)
- Q-8: Which tone amplitude and dissipation do the Fig. 4 data use? (p.4)
