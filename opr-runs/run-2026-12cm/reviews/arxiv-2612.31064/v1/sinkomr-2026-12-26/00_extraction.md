# Extraction

## 1. Header

- Title: Josephson dynamics in a continuously driven polariton molecule revealed by multiport homodyne detection
- Authors (as printed): Elena Rozas, Enrico Greppi, Juliane Rütter, Siddhartha Dam, Simon Betzold, Sven Höfling, Guillaume Malpuech, Dmitry Solnyshkov, Marc Aßmann
- Server: arXiv (cond-mat.quant-gas); arXiv:2612.31064v1, submitted 18 December 2026. Publicly available.
- Notices: the arXiv abstract page (https://arxiv.org/abs/2612.31064v1) showed v1 only and no withdrawal or comment beyond "21 pages, 5 figures". No ancillary files were listed. The supplement (Notes 1-8, Supplementary Figs. 1-11) is appended to the same PDF (47 pages).

## 2. Abstract (verbatim)

"The coherent dynamics of macroscopic quantum states have long been explored in superfluid helium and Bose–Einstein condensates. When coupled through a tunnel barrier, these systems can exhibit nonlinear Josephson physics. Exciton-polariton condensates extend this phenomenology to driven-dissipative systems, where Josephson oscillations have so far only been observed as a transient response following pulsed excitation. Whether such oscillations can instead persist under stationary continuous-wave (cw) excitation, remains largely unexplored. Here, we investigate a polariton molecule formed by two coupled micropillars under cw excitation using multiport homodyne detection to access their phase and amplitude statistics. By introducing a relative time delay between the detected fields with picosecond resolution, we reveal spontaneous dynamical correlations that are concealed in time-averaged observables. When out of equilibrium, condensation occurs in both energetically split bound and anti-bound states of the molecules. Correlation measurements show spatio-temporal Josephson oscillations of both amplitude and phase, demonstrating that the two mode condensates are in a coherent superposition. These oscillations vanish when condensation occurs in the ground state only. The decrease of correlations versus delay measures the condensate's coherence time. Our homodyne technique reveals hidden coherent dynamics and opens new possibilities for probing a wide range of non equilibrium driven-dissipative systems."

The arXiv listing abstract says the same.

## 3. Figures, tables, equations

- Fig. 1 (p. 4): a, scheme; b, c, level diagrams; d, PL intensity vs P_L/P_th; e, linewidth (peak ≈165 µeV below threshold, ≈86 µeV near 4 P_th); f, real-space images for P_R = 0, 0.4, 1.3 P_th; g, spatially resolved spectra (ΔE = 370, 280 µeV, single mode).
- Eq. 1 (p. 4): tight-binding Hamiltonian, ΔE = 2√(δ²+J²).
- Fig. 2 (p. 6): experimental and simulated Husimi Q at τ = 0, ΔE = 370 µeV; ring radius larger in L. 7 million data points.
- Eqs. 2-5 (pp. 7-8): Pearson ρ(τ); first-harmonic model; ρ(τ) formula; circular variance. Text p. 7: Husimi width "2√(a₁² + σ²)".
- Fig. 3 (p. 9): a-c experiment, d-f model; ρ (blue) and Var(φ_r) (black), 0-50 ps. Digitized from the embedded 3070×1306 image (reading uncertainty about ±0.01 in ρ and Var, ±0.2 ps in peak position):
  - a (370): single-sine fit period 10.96 ps, amplitude 0.22; cycle-to-cycle peak spacing 9.6-13.3 ps; Var mean 0.76, range 0.62-0.93.
  - b (280): period 14.2-14.7 ps (ρ and Var fits), amplitude 0.23; Var mean 0.47.
  - c (S): ρ ≈ +0.04 to +0.08, flat; Var ≈ 0.14 at 0, ≈0.45 near 47 ps.
  - d: period 11.00 ps, amplitude 0.19; Var ≈ 0.72-0.86. e: period 14.5 ps, amplitude 0.27. f: ρ ≈ +0.03, Var 0.04 at 0, 0.25 at 50 ps.
- Fig. 4 (p. 10): 100-200 ps, ΔE = 370. Digitized a: fit period 10.92 ps, fitted amplitude 0.048 overall (0.039, 0.089, 0.076, 0.044 in successive 25 ps windows); point-to-point scatter rms ≈ 0.019. Var rises from ≈0.8 to ≈0.95. b: smooth simulation, amplitude ≈0.15 to 0.12.
- Fig. 5 (p. 15): (A_L − A_R, φ_r) histograms at 0, 7.5, 200 ps (experiment), 0, 7.5, 500 ps (model).
- Eqs. 6-13 (pp. 12-14): stochastic GPE with reservoirs; parameters; ρ formulae; with the paper's parameters ρ ≃ −0.25 cos ω₀τ.
- Supp. Figs. 1-2: delayed relative phase (model). 3-4: conservative-model Var(τ). 5-6: distribution vs dynamics. 7-8: histograms for 280 µeV and S (in S the experimental A_L − A_R is centred near +1 and the model near −0.5; at 280 near 0 and −1). 9: model z(t). 10: model variances vs τ. 11: windowed amplitude imbalance, experiment and theory.

## 4. Methods

- Sample: MBE 5λ/2 GaAs microcavity, 12 × 13 nm GaAs QWs, 33/38 Al0.15GaAs/AlAs DBR pairs; pillar dimer, diameter 6 µm, centre distance 4.5 µm; detuning −14 meV, Rabi splitting 15 meV, exciton 1.531 eV.
- One dimer; three pumping conditions (P_R = 0, 0.4, 1.3 P_th; P_L = 4 P_th).
- Excitation: two cw beams at 1.644 eV, ≈4 µm spots; chopped at 500 Hz, 50% duty.
- Detection: 10 K; 50× objective; horizontal polarization; spatial filter per pillar; pulsed LO (400 fs, 75 MHz, ≈7 million pulses, 1.5157 eV); 100 MHz balanced detectors; 16-port homodyne; delay line in the left-channel LO.
- Model: Eqs. 6-8; per regime J = 0.087/0.12/0.15 meV, δ = 0.16/0.08/0.035, γ_H = 0.035/0.02/0.04, P_L = 100/100/110, P_R = 50/59/79, k = 1/1.5/1; detection scale λ = 0.15; simulated window 3×10⁴ ps. The third set is labelled "ΔE = 0 µeV".
- Left unstated: quadrature (vacuum-noise) calibration; how pump-off (chopper) pulses were removed; relative efficiency of the two channels; delay step, acquisition time and number of samples per delay; interferometric stability; uncertainties of ρ, Var, ΔE and periods; spectrometer resolution.

## 5. Supplementary material

Appended to the PDF. Nothing referred to is missing.

## 6. Data and code availability

"The data presented in the main text are available via [Link XXX]." No code statement.

## 7. Headline claims

1. Josephson oscillations had only been seen after pulsed excitation (abstract). Tier 2.
2. Condensation in both bonding and antibonding states (abstract; Fig. 1). Tier 1.
3. ρ(τ) oscillates in the two-mode regimes (Fig. 3a,b). Tier 2.
4. The periods match ΔE (p. 7; Discussion). Tier 2.
5. No oscillations with ground-state-only condensation (Fig. 3c; abstract). Tier 1.
6. Amplitude and phase correlations show Josephson oscillations (abstract). Tier 2.
7. They demonstrate a coherent superposition, not a mixture (abstract; Discussion). Tier 2.
8. The delay reveals correlations hidden from time averages (abstract). Tier 2.
9. The decay of correlations measures the coherence time (abstract). Tier 2.
10. Optical tuning controls the period and suppresses oscillation (p. 3). Tier 1.

## 8. Open questions

- Q-1 (p. 12): How many samples enter each delay point, and why does Fig. 4a scatter far more than 1/√(7×10⁶)?
- Q-2 (p. 10): Were pump-off LO pulses removed?
- Q-3 (p. 14): Would two mutually independent condensates give the same ρ(τ) and Var(τ)?
- Q-4 (abstract): Where is a coherence time extracted?
- Q-5 (p. 7): Is the Husimi width formula consistent with Eq. 4?
- Q-6 (p. 12): Why is the S parameter set labelled ΔE = 0 when 330 µeV is measured?
- Q-7 (Supp. Figs. 7-8): Why does A_L − A_R differ in sign or offset between experiment and model?
- Q-8 (p. 15): The data link is a placeholder.
- Q-9 (p. 3): Does [8] (transverse laser patterns) concern Josephson oscillations; does [4] concern cw pumping?
- Q-10 (abstract): Is there earlier cw work showing delay-resolved oscillating correlations between coupled condensates?
