# Phase 0: Extraction

## 1. Bibliographic header

- Title: Dark matter search over a 1 GHz band with a continuously tuned high-Q superconducting cavity
- Authors: D. Maiello, D. Ahn, C. Braggio, G. Carugno, R. Di Vora, A. Ortolan, G. Sardo Infirri, G. Ruoso
- Server: arXiv:2612.21163v1 [hep-ex], dated 13 Dec 2026; public
- Landing page https://arxiv.org/abs/2612.21163v1 opened: no withdrawal or correction notice seen; no ancillary files

## 2. Abstract (verbatim)

"We report a dark-photon dark-matter search using a continuously tunable, Nb3Sn-coated superconducting microwave cavity. The cavity maintains an intrinsic quality factor Q0 ≥ 10^6 while tuning from 7.74 to 8.75 GHz, corresponding to dark-photon masses of 32.0 − 36.2 µeV. We track the cavity resonance in real time by injecting broadband noise during mechanical tuning-by-opening and scan a total bandwidth of 1 GHz over a 42-day campaign. No dark-matter candidate was observed, and we derived 95% confidence-level constraints on the kinetic mixing between dark photons and ordinary photons, for both the fixed and the random polarization scenario, reaching a mean sensitivity of εfix ∼ 8.7 × 10^−13 and εrand ∼ 2.1 × 10^−13, respectively."

The arXiv listing's abstract is the same.

## 3. Figures and equations

- Fig. 1 (p. 2): setup. C1 (top, β1 ∼ 1), C2 (bottom, β2 ≃ 0.01); noise on L1, tone on L2, readout L3; HEMTs at 3 K and room temperature.
- Fig. 2 (p. 2): mode map. Read from the panel at 500 dpi: TM010 runs from 8.77 ± 0.01 GHz (0 revolutions) to 7.735 ± 0.01 GHz (≈65 revolutions); TM011 from 9.04 to 8.00 GHz; lines do not cross. Map taken in 2.6 h at 10,000 steps/s.
- Fig. 3 (p. 3): (a) one spectrum (0.2 s of FFTs) and its N = 27 average; (b) four representative spectra, N = 27, 7, 9, 9. Read: floor 0.0175 ± 0.0005 aW, peak 0.0265 ± 0.001 aW (ratio ≈ 1.5), full width at half height ≈ 25 ± 5 kHz; neighbouring peaks ≈ 11 kHz apart.
- Fig. 4 (p. 4): one "10 h long" base dataset, 8.081–8.105 GHz; 2M = 24; σR = 3 × 10^−20 W; (b) residuals; (c) residual histogram with Gaussian fit.
- Fig. 5 (p. 5): exclusion limits. Inset read at 600 dpi: random-polarization limit ≈ 1.3–3 × 10^−13; fixed-polarization limit ≈ 6 × 10^−13 to 1.2 (± 0.1) × 10^−12, highest near 3.2–3.24 × 10^−5 eV. No gaps are visible. Caption: values above ε ∼ 8.7 × 10^−13 excluded over 7.74–8.75 GHz; all limits "taken from Ref. [5]".
- Eqs. (1)–(3): bin power from the Lorentzian fit, local mean, 5σR candidate threshold (pp. 3–4).
- Eqs. (4)–(9): overlap factor F, P0, ε limit (p. 4).

## 4. Methods

- Cavity: Nb3Sn-coated, two niobium halves, tuning by opening; in a dilution refrigerator, data at 3.0 K (minimum reached 40 mK) (pp. 1–2).
- β1 measured every 5 MHz; ≈1 except 8.35–8.67 GHz, minimum 0.5 at 8.55 GHz (p. 2).
- Campaign: 42 days, duty cycle 74%, 7.7418–8.7456 GHz, v ∼ 10 steps/s, step 5.8 µrad ≈ 20 Hz, 23.9 MHz/day (pp. 1–2).
- Linewidth "from about 5 to 35 kHz"; Qeff_L ≃ 0.7 QL (pp. 2).
- Injected noise: signal-to-noise ≈ 1.5; "increasing the measurement time by about 23%" (p. 3).
- GA 68.6 dB, relative standard deviation ≈15%; Tsys (14 ± 2) K; gains measured about every 24 h (p. 3).
- Spectrum: 20 FFTs, 300 kHz span, 100 Hz resolution, 0.7 s per spectrum (p. 3).
- Grouping within Γ/10; bins of width ½ max(Γrep, ΓDM); one representative spectrum per bin; local mean over 2M neighbours, M ∼ 3–30 chosen to minimise residual spread; σR 1.3 × 10^−20 to 1.7 × 10^−19 W (pp. 3–4).
- 90 base datasets; no candidate; cos²θ = 1/3 (random), ∼0.019 (fixed, [5]); Veff(f) from simulation [17] (p. 4).
- Coverage 94% after rescans (pp. 3–4).

Left unstated: values of Veff, Qeff_L and β as used per bin; V_eff uncertainty; cavity orientation; any signal-injection or recovery-efficiency test; uncertainty budget on ε; list of uncovered intervals; number of bins; frequency of Figs. 3 data; how Qeff_L/QL = 0.7 was measured.

Samples: one cavity; no list of samples elsewhere.

## 5. Supplementary material

None supplied; the paper refers to none.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Q0 ≥ 10^6 from 7.74 to 8.75 GHz (abstract), tier 2.
2. Real-time tracking by injected broadband noise (abstract), tier 2.
3. 1 GHz scanned in 42 days (abstract, conclusions; 94% analysed), tier 1.
4. No candidate (abstract, conclusions), tier 2.
5. 95% CL limits, mean ε_fix ∼ 8.7 × 10^−13, ε_rand ∼ 2.1 × 10^−13 (abstract, conclusions), tier 2.

## 8. Open questions

- Q-1 (p. 2): Was Q0 measured anywhere in this campaign, and does [17] cover 7.74–7.9 GHz?
- Q-2 (p. 2): Is a 35 kHz linewidth compatible with Q0 ≥ 10^6 and β ≤ 1?
- Q-3 (p. 3): How does a noise increase of ×1.5 give 23% more measurement time?
- Q-4 (p. 2): Do v ∼ 10 steps/s, 20 Hz per step, 23.9 MHz/day and 24 MHz in a 10 h dataset agree?
- Q-5 (p. 4): Was the pipeline's recovery of an injected signal measured?
- Q-6 (p. 4): Which confidence level does cos²θ = 0.019 belong to?
- Q-7 (p. 5): Is 8.7 × 10^−13 a mean or a bound that holds at every frequency?
- Q-8 (p. 5): Can limits published after 2021 be "taken from Ref. [5]"?
- Q-9 (p. 1): Does the TM010 mode reach 9.0 GHz in this apparatus?
