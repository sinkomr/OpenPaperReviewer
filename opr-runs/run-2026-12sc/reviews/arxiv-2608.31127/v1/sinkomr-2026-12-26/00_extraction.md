# Phase 0: Extraction

## 1. Bibliographic header

- Title: Microwave-Induced Optomagnetism in High-Temperature Superconductors
- Authors as printed: Anoop Dhillon, Amir Borji, Hamed Majedi
- Server: arXiv:2608.31127 [cond-mat.supr-con], v1, submitted 31 Aug 2026; only version. Public: yes.
- Notices: none found on the arXiv abstract page (no withdrawal or correction comment).
- Scope check: the paper reports new transport measurements (Fig. 2A, 2B), so it is in scope.

## 2. Abstract (verbatim)

"We report the first experimental observation of a steady-state, microwave-driven inverse Faraday effect in a high-temperature superconductor. Circularly polarized microwave radiation generates a helicity-dependent response in an epitaxial YBa2Cu3O7−δ film, detected using homodyne Hall transport. The optomagnetic response emerges exclusively below Tc, vanishes in the normal state, and exhibits no power-dependent counterpart under linearly polarized excitation. The effective optomagnetic conversion reaches 1.75 T/(W cm−2), surpassing optical benchmarks by several orders of magnitude. At higher microwave powers, the signal collapses when the self-generated field exceeds Bc1, marking the onset of a vortex phase-slip regime, and subsequently re-emerges at mode-locked vortex-washboard harmonics. These results establish steady-state microwave optomagnetism as a route to contactless, non-inductive magnetic control and nonequilibrium vortex spectroscopy in superconducting quantum systems."

The listing abstract is the same text.

## 3. Figures, tables, equations

- Eq. (1), p. 2: <M> = γ(ω) Im[E × E*]. Eq. (2), p. 2: γ = ns e³/(4 ms*² ω³) + (nn e³/(4 mn*² ω³)) ω²τn²/(1+ω²τn²); suppression quoted as ≈ 1e-7 (τn not stated).
- Eq. (3), p. 3-4: two-fluid Hall resistivity.
- Fig. 1, p. 3: (A), (B) schematics; (C) apparatus: RF source HMC-T2220, switch HMC849, 90° hybrid, dual-polarized horn, YBCO 300 nm on r-cut Al2O3, Au pads, Keithley 2400, preamp SR 5113A, lock-in SR850.
- Fig. 2A, p. 5: lock-in "Signal Magnitude" (nV) vs RF source power −4.5 to +10 dBm in 0.5 dB steps; three series. Read by digitizing the embedded raster (reading uncertainty about ±0.003 nV):
  - LR modulated, 80 K, powers −4.5…−2: 0.976, 0.921, 0.833, 0.817, 0.805, 0.783 (SEM 0.084, 0.060, 0.055, 0.059, 0.059, 0.059). −1.5…+4: 0.842, 0.953, 0.917, 0.978, 0.930, 0.798, 0.976, 0.869, 0.941, 0.651 (+3), 0.946, 0.973. +4.5…+10: 0.826, 0.912, 0.814, 0.951, 0.735 (+6.5), 0.898, 0.923, 0.866, 0.869, 0.832, 0.926, 0.787. Weighted mean 0.885; mean SEM 0.067.
  - LR modulated, 110 K: 0.11–0.37 nV, weighted mean 0.262, mean SEM 0.069.
  - Linear, on-off modulated, 80 K: 0.30–0.57 nV, weighted mean 0.464, mean SEM 0.070.
- Fig. 2B, p. 5: "Hall Voltage" (nV), 80 K, −4.5 to +4 dBm, "referenced to the −4.5 dBm baseline": 0.000, 0.056, 0.143, 0.159, 0.172, 0.193, 0.134, 0.023, 0.059, −0.002, 0.047, 0.179, 0.000, 0.107, 0.036, 0.325, 0.030, 0.004. These equal A(−4.5) − A(P) from Fig. 2A to within 0.002 nV. Error bars equal the Fig. 2A SEM of each point alone. Simulation (solid): ≈0.073 at −4.7/−4.5 rising in proportion to linear power to ≈0.154 at −1.25 dBm, then set to zero by hand; dashed continuation ≈0.26 at +1, ≈0.41 at +3 dBm. β = 5.40.
- Fig. 2C, p. 5: simulated mean B (µT, log) vs power for 65, 70, 75, 80 K; Bc1 lines 7.2, 4.5, 2.4, 0.82 µT (read ±5%); crossings +3.3, +2.35, +1.0, −1.25 dBm. Harmonic order n at 80 K (steps): 1 below −2.75, 2 from −2.75 to +0.75, 3 from +0.75 to +3.25, 4 above +3.25 dBm (±0.05).
- Fig. 3, p. 9: three-dimensional rendering of the sample on its PCB (not a photograph).
- Text values, p. 4: sweep T = 80 K; normal state 110 K; factor 29.2; β = 5.40; d = 300 nm, w = 18 mm, λ = 6 cm. p. 6: Bc1(80 K) = 0.82 µT; intensity 0.468 µW/cm² at −1.25 dBm; γeff = 1.75 T/(W/cm²) or 49.5 µT/W; intrinsic γ = 59.9 mT/(W/cm²) or 1.7 µT/W; λab(80 K) = 693.7 nm. p. 7: a0 = 25 nm; peaks +1, +3 dBm; n = 5 at +5.2, n = 6 at +6.5 dBm.

## 4. Methods

- Sample (p. 7): one commercial "M-Type" YBCO film, 300 nm, 18 × 18 mm², r-cut sapphire (Ceraco), with Y2O3 nanoparticles; triangular Au pads 100 nm × 1.8 mm; Al wedge bonds to ENIG PCB; van der Pauw: 1 mA DC along one diagonal, Hall voltage along the other; four-probe resistance "also performed" along the current diagonal (not shown). Sample statements elsewhere: "an epitaxial YBa2Cu3O7−δ film" (abstract); "a high-temperature superconductor" (abstract, conclusion). All data figures are for this one film.
- Cryostat (p. 8): evacuated, liquid-nitrogen cooled, 20 cm acrylic window; horn STH-30-USMA (18.27 dBi) at 0.53 m, 5 GHz; path loss 4.84 dB.
- Modulation (p. 8): RF switch selects hybrid port at fH = 83.099 kHz (LHCP/RHCP). Control: hybrid bypassed, on-off modulation of the H port.
- Readout (p. 8): differential preamp SR 5113A (4 nV/√Hz, gain 10,000), SR850, 2nd-order filter, τ = 3 s, ENBW 42 mHz; each point 100τ, first 10τ discarded, blocks of 10τ, mean and SEM.
- Simulations: Ansys HFSS and COMSOL; parameters only in the missing Supplementary Information.

Left unstated: Tc and R(T); magnetic shielding or ambient field; cooling history; polarization purity (axial ratio) and power balance of the two ports at the sample; whether "Signal Magnitude" is R, X or Y and the lock-in phase; bias-current reversal or zero-bias data; order of the power sweep and any repeat; τn, ns, m*; how Bc1(T) and λab(80 K) were obtained; where β enters the washboard velocity; effective mass and fields used in the simulation.

## 5. Supplementary material

None supplied; arXiv lists no ancillary files. Referred to and missing: Supplementary Information [23] ("URL will be inserted by publisher"): derivations of Eqs. (1)-(3) and the Magnus-force argument, simulation parameters, Jmw(T), η(T), "supplementary experimental results". No published version was found.

## 6. Data and code availability

No statement in the paper.

## 7. Headline claims

1. First observation of steady-state microwave IFE in an HTS (abstract). Tier 3.
2. The response emerges exclusively below Tc and vanishes in the normal state (abstract). Tier 3.
3. No power-dependent counterpart under linear polarization (abstract; p. 4). Tier 2.
4. Effective conversion 1.75 T/(W cm⁻²) (abstract; p. 6). Tier 3.
5. Surpasses optical benchmarks by several orders of magnitude (abstract; p. 6). Tier 3.
6. Signal collapses when the self-generated field exceeds Bc1 (abstract). Tier 3.
7. Re-emergence at mode-locked washboard harmonics n = 3, 4 (abstract; pp. 6-7). Tier 3.
8. Route to contactless magnetic control and vortex spectroscopy (abstract). Tier 2.

## 8. Open questions

- Q-1: Why does the raw 80 K signal fall with power from −4.5 to −2 dBm when Eq. (1) predicts a magnetization rising with power? (p. 4-5)
- Q-2: Is Fig. 2B the −4.5 dBm point minus each later point, and was the simulation referenced the same way? (p. 5)
- Q-3: Do the Fig. 2B error bars include the uncertainty of the baseline point? (p. 5)
- Q-4: What is the ≈0.9 nV power-independent signal at 80 K, and the 0.46 nV linear-control signal? (p. 5)
- Q-5: Can contacts register a Hall voltage in the Meissner state? (p. 3-4)
- Q-6: Was the ambient field screened, given Bc1 = 0.82 µT? (p. 6)
- Q-7: Does the field used in Eq. (1) account for screening by the film (Pearl length ≈3 µm)? (p. 6)
- Q-8: Are the SEM values compatible with the stated preamplifier noise and record length? (p. 8)
- Q-9: What drives a vortex velocity of n × 125 m/s at 1 mA over 18 mm? (p. 7)
- Q-10: Is [28] a measurement? Does [33] concern vortex lattices? (p. 6-7)
- Q-11: What is Tc? Where are the R(T) and four-probe data? (p. 7-8)
- Q-12: "B ∝ β²|E0i|" (p. 4): should the field be squared? (typographical)

No text addressed to a reviewer or an AI system was found.
