# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Ultrafast Successive Control and Electrical Detection of Long-Lived Valley Polarization in Room-Temperature Germanium
- **Authors (as printed):** Ami M. Shirai, Yuta Murotani, Shunta Aoki, Shunsuke A. Sato, Tomohiro Fujimoto, Kota Aikyo, Changsu Kim, Hidefumi Akiyama, Jun Yoshinobu, Toshiya Ideue, Ryusuke Matsunaga
- **Venue:** arXiv preprint (cond-mat.mtrl-sci), arXiv:2611.23998v2, v1 18 Nov 2026, v2 4 Dec 2026. Publicly available. 20 PDF pages.
- **Notices:** none on the arXiv abstract page (https://arxiv.org/abs/2611.23998v2), checked 2026-12-27. No ancillary files listed.

## 2. Abstract (verbatim, from the PDF; the arXiv listing matches in wording)

"Germanium (Ge) hosts four degenerate valleys in the conduction band minima, and their highly anisotropic effective masses offer a valley degree of freedom in transport phenomena via anisotropic conductivity. Using time- and polarization-resolved terahertz spectroscopy combined with deformation potential theory, we reveal a valley relaxation time reaching 10 ps near the band edge of Ge(001) at room temperature, long enough to detect the valley polarization in electrical transport measurements. We also demonstrate sub-picosecond complete reversal of valley polarization by off-resonant light pulses at extremely low energy consumption. These results pave the way for room-temperature valleytronics based on bulk indirect-gap semiconductors compatible with existing electronics."

## 3. Figures, tables, equations

- **Fig. 1 (p. 9):** Brillouin zone, pumping scheme, detection geometry (schematics).
- **Fig. 2 (p. 10):** (a) pulse sequence. (b) 2D maps of ΔEx, ΔEy (1700 nm pump). (c) ΔEy(t_pump), 1700 nm, 11 µJ/cm2 (p. 4), with fast and slow components; a small bump near 3 ps. (d) slow times ≈ 10.3, 6.4, 4.2, 4.4, 4.1 ps and fast ≈ 1.5, 1.17, 0.54, 0.46, 0.46 ps at ħω−Eg ≈ 0.011, 0.029, 0.049, 0.070, 0.092 eV (read from the panel, ±5 %); no error bars. (e) calculated τe ≈ 5.3 ps at ε = 0, 3.6 ps at 28 meV, 1.3 ps at 50 meV, 0.78 ps at 100 meV; τh ≈ 0.72 ps at 10 meV to 0.17 ps at 90 meV (±10 %). (f) Pv ≈ 1.4, 1.3, 3.3, 4.3, 4.1 % (±0.1).
- **Fig. 3 (p. 11):** (a) mechanism sketch. (b) pulse sequence, MIR ~100 ps after NIR. (c) single MIR pulse, label 15 µJ/cm2; peak ≈ 0.046 at 0.3 ps, bump ≈ 0.018 at 2.8 ps. (d) two orthogonal pulses, label 15 µJ/cm2 × 2; positive peak ≈ 0.043, negative peak ≈ −0.045 at ≈ 1.0 ps, second dip at 3.5 ps (read ±0.002). (e) 53 µJ/cm2: experiment (log) and Monte Carlo Pv, MC peak ≈ 0.13 % (factor ~1.3 reading). (f) relaxation times: experiment 3.6, 4.0, 3.6, 3.8 ps at 7, 15, 28, 53 µJ/cm2; MC 3.3, 3.6, 2.9, 2.5, 2.7 ps at 7, 15, 28, 40, 53 (±0.1).
- **Fig. 4 (p. 20):** (a) Hall-bar transport scheme. (b) transverse voltage (normalised) vs pump polarization, 1.8 µJ/cm2, amplitude ≈ 0.048, peaks near 45°/225°. (c) phase ≈ 45° for ≈1–10 µJ/cm2. (d) amplitude ≈ 0.016, 0.045, 0.07, 0.10, 0.14 at ≈1.1, 1.8, 3.2, 5, 9.9 µJ/cm2; THz ΔEy ≈ 0.037, 0.063, 0.104 at ≈6, 11.5, 19 µJ/cm2.
- **Eqs. (1)–(4) (p. 17):** L–L electron intervalley and hole–phonon scattering rates. **Eq. (5) (p. 5):** σani = (1/m∥ − 1/m⊥) Nc e² τD Pv/(1 − iωτD).
- **Numbers in text:** MoS2 valley lifetime 75 fs (p. 2); Si > 1.5 ps (p. 2); m_l/m_t 5.1 (Si), 19.5 (Ge) (p. 3); Eg = 0.66 eV; fast 1.4 ps, slow ~10 ps (p. 4); θani ≈ 0.013 (p. 5); MIR Pv ~0.6 %, θani ~2×10⁻³ at "53 µJ/cm2" (p. 6); pulse interval 0.87 ps (p. 6); MC ≈3 ps, experiment ≈4 ps (p. 6–7); ~1 aJ/µm3 (p. 7); carrier density below 10^17 cm^-3 (p. 17).

## 4. Methods

- Sample: "a 100-μm-thick bulk Ge crystal", Ge(001), room temperature (p. 3); "intrinsic Ge" (p. 18). This is the only sample description anywhere; abstract says "Ge(001)".
- NIR pump 1650–1850 nm from an OPA; THz probe from GaP, EO sampling with 1030 nm gate (<100 fs); pump polarization ∥[110] or [1̅10]; probe ∥[100]; two wire-grid polarizers; difference of Ey for the two pump polarizations (p. 3–4).
- Double-exponential fit convolved with Gaussian IRF (p. 4).
- MIR drive 4 µm, about 100 ps after NIR (p. 6).
- Transport: DC bias along [100], Hall bar, lock-in at pump repetition rate, 1800 nm pump between electrodes, background offset subtracted (p. 18).
- Monte Carlo: MIR acceleration, L–L intervalley and intravalley phonon scattering, Fermi–Dirac start (p. 19).
- **Unstated in the main text:** resistivity or doping; NIR and MIR spot sizes and pulse durations; repetition rate; carrier density in each experiment; fit uncertainties; number of scans; fit window; bias voltage and its range; contact/sample geometry; probe delay used; scattering parameters (deferred to Supplemental Material).

## 5. Supplementary material

Not supplied. Ref. [32] reads "See Supplemental Material at [link]". No ancillary files on arXiv; no published version found. Referred to for: setup and analysis, fits, σani→Pv conversion, θani, carrier density under MIR drive, energy estimate, deformation-potential parameters, the Si/Ge comparison, Monte Carlo details. Run is automated, so the items could not be requested.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Valley relaxation time reaching 10 ps near the band edge at room temperature (abstract, p. 1; p. 7). Tier 2.
2. Long enough for electrical detection; transverse DC voltage (abstract; Appendix B). Tier 2.
3. Sub-picosecond complete reversal of valley polarization by off-resonant pulses (abstract; Fig. 3d). Tier 2.
4. Extremely low energy consumption, ~1 aJ/µm3 per pulse (abstract; p. 7). Tier 2.
5. Deformation-potential theory separates electron and hole relaxation (p. 3, p. 5). Tier 2.

## 8. Open questions

- Q-1 (p. 6, p. 11): text gives 53 µJ/cm2 for Fig. 3(c); the panel is labelled 15 µJ/cm2. Which is right, and at which fluence is Pv ~0.6 %?
- Q-2 (p. 10): can a slow time of 10 ps arise when the calculated τe never exceeds 5.3 ps?
- Q-3: why does a lifetime measured over ~10 ps depend on pump photon energy at 300 K?
- Q-4 (p. 11): is the two-pulse trace the sum of two single-pulse traces?
- Q-5 (p. 11): MC Pv peak vs measured 0.6 %.
- Q-6 (p. 18–20): were bias reversal, zero bias and a hole-only geometry measured?
- Q-7 (p. 10, 11): what is the bump near 2.8 ps?
- Q-8: no uncertainties on any relaxation time or Pv.
- Q-9 (p. 7): how does an energy density compare with an energy per bit?
- Q-10: no text addressed to a reviewer or AI system was found.
