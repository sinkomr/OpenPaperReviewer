# Phase 0: Extraction

## Bibliographic header
- Title: Quantifying thermal and driven magnon populations with femtosecond noise correlation spectroscopy
- Authors as printed: F. S. Herbst, M. A. Weiss, A. Leitenstorfer, M. Lammel, N. Beaulieu, J. Ben Youssef, R. Schlitz, S. T. B. Goennenwein
- arXiv:2609.07421v1 [cond-mat.mtrl-sci], 7 Sep 2026 (PDF dated September 9, 2026). Publicly available. 12 pages incl. appendix and supplementary material.
- Notices: none found on https://arxiv.org/abs/2609.07421v1 (single version; no ancillary files).

## Abstract (verbatim; the listing abstract is the same text)
"Precise knowledge of the total number of magnons, including both coherent and incoherent (e.g. thermal) excitations, is imperative for the advancement of fundamental spin-wave physics and the development of next-generation magnonic devices. In particular, quantifying magnons is key to understanding magnon transport phenomena, the nonlinear regime, or ultrafast magnetization dynamics. Typically, incoherent magnons are accessed by frequency-domain techniques, which lack the temporal resolution required for ultrafast processes, while ultrafast time-domain methods are generally sensitive only to the coherent dynamics. In this work, we demonstrate that femtosecond noise correlation spectroscopy enables a fully quantitative, time-domain measurement of both thermal and coherently excited magnon modes in bismuth-substituted yttrium iron garnet driven by a free-running microwave. We model the experimental data and extract the magnon number by simulating the magnon band structure of the sample, the magneto-optical response function, and the optical spot size used in the experiment. Our analysis establishes a connection between magnon mode calculations and experimentally accessible magnetic properties and fiducially reproduces the waveform and amplitude of the magneto-optical correlation signal for different experimental conditions. These results open a new pathway towards the optical tomography of magnon modes in non-linear or non-equilibrium conditions and can be readily extended to study ultrafast incoherent dynamics in other condensed matter systems."

## Figures, tables, equations
- Fig. 1a (p2): thermal C(Δt), 61-350 mT, no drive; lowest three scaled by 1/4.
- Fig. 1b-d (p2): C(Δt) at 154 mT, f_dr 5.30 GHz, P 0.01 mW; decomposition into thermal (peak ≈15 A²/m²) and driven (≈17 A²/m²) parts.
- Fig. 1e (p2): C_dr(0) and C_th(0) vs P_dr with right axes θ and n. Read at 900 dpi: n = 1e22 m^-3 sits at C = 1.66e4 A²/m² (±3 %), i.e. n/C = 6.0e17 m^-1 A^-2; θ = 1e-3 rad sits at C = 1e4. C_th ≈ 14 A²/m²; its error bars reach zero above about 5 mW. C_dr ≈ 1.4e4 at 10 mW, ≈6e4 at ≈300 mW.
- Fig. 1f (p2): flip-chip sample on coplanar waveguide (d0 1070 µm, d1 280 µm).
- Eq. 1 (p2): C(Δt) = <M^z(t) M^z(t+Δt)>. Eq. 2 (p3): spot-weighted M^z. Eq. 3 (p3): C = (Msat ħγ / 4π² d^z) ∫d²k n_k cos(2π f_k Δt) s_k ψf ψp Ψ, s_k = exp(-k²R²/4). Eq. 4 (p4): n = (1/V) Σ n_k s_k = C(0)/(Msat ħγ ψp Ψ).
- Fig. 2a (p3): s_k at z = 0, 10, 20 µm. 2b: dispersion at 238 mT; k→0 ≈ 7.38 ± 0.05 GHz; minimum ≈ 4.9 ± 0.1 GHz (φ=0, k/2π ≈ 1 µm^-1). 2c: C(0) vs z, peak ≈13 A²/m², half maximum near |z| ≈ 5-6 µm, model in red. 2d/e: measured and simulated spectra vs z. 2f: C(Δt) at z=0 with model; C(0) ≈ 13.
- Fig. 3 (p4): (a) |S21| map, (b) C(0) map at 5 dBm, (c) thermal spectrum vs field, (d) domain state (transition 120 mT).
- Fig. 4 (p7): per-frequency-bin fits of z-dependence; extracted dominant k vs f; one point at ≈7.5 GHz, beyond the k→0 frequency of Fig. 2b.
- Table I (p9): Cα,ave 4.60(77) µV/µrad² (17 %); C_M 0.56(8) (14 %); Msat 145(5) kA/m (3.5 %); γ 1.76(3)e11 (1.7 %); d^z 2.5(3) µm (12 %); ψf 0.127(5) (3.9 %); ψp 0.5; Ψ 0.86(25) (25 %). No R0 entry.
- Eqs. 12-13 (p8): thickness-mode integrals, ψp = (4/π²) Σ 1/(2i+1)² = 1/2. Eqs. 14-17 (pp8-9): ellipticity; ε = sqrt(H/(H+Meff)), 0.78 at 120 mT to 0.91 at 350 mT.
- SM Fig. 1 (p10): Faraday microscopy. SM Fig. 2 (p11): probe power 0.5-3 mW; C(0) ≈22 → 18.7 A²/m², f_center 2.8 → 3.0 GHz. SM Fig. 3 (p12): coherent response at 5.82 and 5.90 GHz; peaks ≈5 MHz wide in 40 MHz windows.

## Methods
- Sample: one film, d^z = 2.5 µm Y1.6Bi1.4Fe5O12, (111), LPE on sGGG; flip-chip on CPW. Abstract: "bismuth-substituted yttrium iron garnet"; introduction: "a dz = 2.5 µm thick bismuth-substituted yttrium iron garnet (Bi:YIG, Y1.6 Bi1.4 Fe5 O12 ) film"; conclusion: "a magnetic garnet film". All data are from this one film.
- FemNoC: 767/775 nm, 300 fs, delay ±1900 ps, 1 s per point, multiple scans; spot R0 = 1.2(1) µm; beam power 1.5 mW (SM).
- Microwave: free-running drive; maps: ±240 mT in ≈10 mT steps, 0.1-7.9 GHz in 0.04 GHz steps, 5 dBm; VNA |S21|.
- Modelling: TetraX dispersion; Gaussian spot; Bose-Einstein occupation; factors ψf, ψp, Ψ.
- Calibration: Cα,ave and C_M "as in [23]".
- Unstated: laser repetition rate; number of scans; TetraX input parameters (exchange stiffness, anisotropy, Meff); how C_M was measured for this sample; the refractive index n in Eq. 5 and z_f; fit procedure and uncertainties for Fig. 1e; how many k/thickness modes enter the simulation; FMR linewidth.

## Supplementary material
Supplied in the same PDF. No missing items.

## Data and code availability
Data for figures "made available" on KONDATA with identifier "PLACEHOLDER"; other information on request; no code statement.

## Headline claims
1. FemNoC gives a fully quantitative time-domain measurement of thermal and driven magnon modes (abstract) - tier 3.
2. The model reproduces waveform and amplitude of the correlation signal (abstract, conclusion) - tier 2.
3. The absolute magnon number density generated by microwaves is extracted (abstract, conclusion) - tier 2.
4. The coherent population scales linearly with power (conclusion) - tier 1.
5. Onset of non-linear scattering at n ≈ 1e22 m^-3 (conclusion) - tier 2.

## Open questions
- Q-1 (p8): does ψp = 1/2 follow, given normalisation of the thickness modes?
- Q-2 (p3, p4): does Fig. 1e's n axis follow Eq. 4?
- Q-3 (p4): does Eq. 4 apply to thermal data without ψf, and to the uniform mode with ψp, Ψ?
- Q-4 (p9): why is R0 absent from the uncertainty budget?
- Q-5 (p3): is a second-order Suhl threshold consistent with a cone angle of about 1e-3 rad?
- Q-6 (p3): how well is the thermal background constrained at high drive power?
- Q-7 (p5): "about 1.5 GHz higher than the minimum of the dispersion" versus Fig. 2b.
- Q-8 (p4): how independent is the model-data amplitude agreement, given Ψ is applied to the curves?
- Q-9 (p5): data identifier is a placeholder.
- Q-10 (p8): Eq. 12 states the parity of the non-vanishing modes; is it correct?
No text addressed to reviewers or AI systems was found.
