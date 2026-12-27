# Phase 0: Extraction map

## 1. Bibliographic header
- Title: Constraining the Superconducting Gap of Monolayer FeSe/SrTiO3 via Statistical Analysis and Tip-Height-Dependent Tunneling Spectroscopy
- Authors as printed: Dongwon Shin, Xiyou Peng, Kaleb McClure, Paolo Vilmercati, Chris Howard, Petro Maksymovych, Norman Mannella, Hanno H. Weitering, Wonhee Ko
- arXiv:2611.03978v1, submitted 2 Nov 2026; 20 pages; publicly available. https://arxiv.org/abs/2611.03978v1
- Notices: none on the arXiv listing (no withdrawal or comment field seen). No ancillary files listed.

## 2. Abstract (verbatim, from the PDF; the arXiv listing matches apart from LaTeX markup)
"Monolayer FeSe grown on SrTiO3 (001) exemplifies interface-enhanced superconductivity, exhibiting a transition temperature nearly ten times that of bulk FeSe. Yet, its tunneling spectra lack clearly identifiable superconducting coherence peaks, preventing an unambiguous determination of the gap magnitude. Here, we use ultralow-temperature scanning tunneling spectroscopy as a function of temperature, tip-sample separation, and lateral position to disentangle tunneling contributions by statistical analysis. Decay rates extracted by regression of tip-height-dependent spectroscopy reveal three energy regimes: Andreev-reflection-dominated tunneling below 6 meV, mixed Andreev and quasiparticle tunneling between 6 and 13 meV, and predominantly quasiparticle tunneling above 13 meV. Spatially resolved spectroscopy and correlation analysis further reveal that the tunneling conductance is predominantly localized near defects below 6 meV but becomes spatially extended at higher energies. Together, these results constrain the superconducting gap to lie between 6 and 13 meV. Our findings establish statistical analysis of spectroscopy as a powerful approach to constraining superconducting gap structures when complex spectral features prevent the unambiguous identification of coherence peaks."

## 3. Figures, tables, equations
- Fig. 1a (p.5): atomically resolved topograph (100 mV, 50 pA), 4 nm scale bar.
- Fig. 1b (p.5): spatially averaged dI/dV at 0.3 K and 4.2 K (4.2 K offset by 0.4 µS). Read at 600 dpi (±0.3 mV): 0.3 K conductance at the zero line for |V| ≲ 3.5 mV; first local maxima at ±4.5 mV; further arrows near -5.8/+5.6, ±7, ±9.2, ±12 and ±15.5 mV. 4.2 K curve: smooth rise, weak shoulders at ±9 and ±15.5 mV, no distinct local maximum at ±9.
- Eq. (p.6): dI/dV(z) ∝ exp(-κz); G_A(z) ∝ G_N²(z) ∝ exp(-2κ_N z).
- Fig. 2a (p.8, vector art): 13 distinct plotted colours of dI/dV spectra at 0.3 K over 140 pm (labelled 0 pm and -140 pm); individual z values not given. Largest conductance ≈ 27 µS at +17 mV.
- Fig. 2b (p.8, vector art): κ/κ_N, κ_N at -25 mV. Read from the vector path (±0.02): κ/κ_N = 2.0–2.45 for |V| ≲ 2 mV; >1.8 only for |V| ≤ 2.3 mV; dips to 1.07 near +2.8 mV and 1.28 near -2.7 mV; 1.45–1.75 at ±3.5–4; 1.29–1.32 at ±4.5; 1.15–1.20 at ±5; 1.13–1.16 at ±6; ≈1.04–1.07 at ±10; ≈0.9–1.0 at ±13 and above (0.8 near +24). Median over 4 ≤ |V| < 6 mV: 1.18. Dashed lines at ±6 and ≈±13–14 mV.
- Fig. 3a (p.10): topograph of the mapped region (25 mV, 5 nA), 5 nm bar.
- Fig. 3b (p.10): dI/dV maps at ±0.5, ±3.5, ±6, ±7, ±10, ±13, ±17 mV (two rows, rows not labelled); colour scale 0.06–0.30 µS, lower values black.
- Fig. 3c (p.10): scatter plots (-10, -8) mV positive; (+17, -0.5) negligible; (-10, +5) negative.
- Fig. 3d (p.10): Pearson C(Vb1,Vb2), scale -1 to 1. Estimated by inverting the colour map (±0.05): median over blocks 0.5–5.5 mV × 6.5–12.5 mV (all sign combinations) between -0.02 and -0.11; C(-10,+5) ≈ -0.28; C(-10,-8) ≈ +0.5; C(+7.5,+11.5) ≈ -0.04; C(-7.5,-11.5) ≈ +0.25.
- ToC graphic (p.20).
- No tables. One numbered-free definition of the Pearson coefficient (p.9).

## 4. Methods (pp. 11–12)
- Sample: ML FeSe by MBE on 0.5 wt% Nb-doped SrTiO3(001); substrate degassed <500 °C, annealed 1000 °C under Se flux 45 min; growth 450 °C, anneal 1 h at 480 °C and 17 h at 370 °C; RHEED, STM, ARPES (Figs. S1, S2); Se-capped for ex-situ transfer, decapped in UHV.
- STM: Unisoku USM1300, base 0.3 K, pressure < 5.3e-10 mbar; Pt/Ir tips prepared on Au(111); lock-in 873 Hz, 50 µV peak (Fig. 3), 100 µV (Figs. 1, 2).
- Analysis: exponential fit of dI/dV vs z at each bias; normalisation to -25 mV; Pearson correlation of conductance maps.
- Sample lists: methods give one film recipe; no number of samples, films, tips, or locations is stated in abstract, results or conclusion. Results mention "different surface locations" for κ (Figs. S7, S8).
- Not stated: number of z positions and their values; stabilisation setpoint for Fig. 1b and Fig. 2a; fit procedure (weighting, noise floor/offset handling, fit range, error definition); calibration of z; map grid size; effective electron temperature value (in SI); area averaged in Fig. 1b.

## 5. Supplementary material
"Supporting Information. The following file is available free of charge." (p.12) with no file named; none supplied and no arXiv ancillary files. Referenced and unavailable: Figs. S1–S8 (growth, ARPES, temperature dependence and thermal convolution, Pb Dynes fit, Au noise, κ extraction, fit-range dependence, other locations).

## 6. Data and code availability
No statement.

## 7. Headline claims
1. Three regimes from κ: AR-dominated below 6 meV, mixed 6–13, quasiparticle above 13 (abstract, p.6–8). Tier 2.
2. κ/κ_N reaches nearly twice and stays nearly constant ≈2 below ~6 meV (p.6). Tier 2.
3. Fully open SC gap with minimum of order 6 meV (p.6, p.9). Tier 2.
4. Conductance localised near defects below 6 meV, extended above (abstract, p.7). Tier 1.
5. Anticorrelation between <6 meV and 6–13 meV, tied to defect in-gap states (p.9). Tier 2.
6. Gap constrained to lie between 6 and 13 meV (abstract). Tier 2.
7. Energy scales obtained without assigning peaks to coherence peaks (p.10). Tier 1.
8. Statistical analysis of spectroscopy established as a powerful approach (abstract, conclusion). Tier 2.

## 8. Open questions
- Q-1 Does Fig. 2b show κ/κ_N ≈ 2 up to 6 meV? (p.6, p.8)
- Q-2 Are the in-gap conductances used for κ above the noise floor at the farther tip heights? (p.8)
- Q-3 How many tip heights, at which z, and how is κ fitted? (p.6)
- Q-4 Is a single exponential adequate over 140 pm at conductances up to ~27 µS (≈0.35 G0)? (p.8)
- Q-5 Could the constant-current map setpoint (25 mV, 5 nA) produce the anticorrelation? (p.9–10)
- Q-6 Is the 4.2 K curve showing "prominent peaks"? (p.4)
- Q-7 Are within-gap-edge correlations positive for all bias pairs? (p.9)
- Q-8 Why is the Supporting Information absent? (p.12)
- Q-9 Are the κ error bars (faint in Fig. 2b) defined? (p.8)
- Q-10 Do cited works support the STM/ARPES gap ranges and the Andreev factor of two? (p.3, p.6)
- No text addressed to a reviewer or AI system was found.
