# Extraction

## 1. Bibliographic header

- Title: Chemical Control of Competing Electronic Orders through Dilute Chain Substitution in ZrTe3
- Authors as printed: Omar Abdul-Aziz, Alexander Bäder, Danilo Comini, Anirudh Machathi, Daniel Wolverson, Felix Lüpke, Paul H. M. van Loosdrecht, Hamoon Hedayat
- Server: arXiv:2612.30730v1 [cond-mat.supr-con], dated 18 Dec 2026; 26 pages, 6 figures
- Public: yes, https://arxiv.org/abs/2612.30730v1
- Notices: none found on the arXiv listing (opened in this run). No ancillary files and no journal reference listed.

## 2. Abstract (PDF text extraction)

"Chemical enhancement of superconductivity in quantum materials typically relies on suppressing competing electronic orders, potentially sacrificing their collective functionalities. In ZrTe3 , substitution of only 0.5% of the Te atoms by Se produces a diamagnetic onset near 4 K, more than three times the bulk transition temperature of the parent, and macroscopic superconducting shielding at 3 K, where pristine single crystals exhibit only filamentary superconductivity. Atomic-scale imaging and first-principles calculations indicate preferential substitution on the chains hosting the charge-density wave (CDW), yet the CDW retains its spatial periodicity, electronic gap signatures, and phase correlations over several periods. Ultrafast spectroscopy on the same crystal exhibiting enhanced shielding reveals a coherent 0.5 THz CDW amplitude mode whose characteristic softening temperature decreases by only approximately 10%. Such a reduction predicts merely a 5-6% enhancement of the superconducting transition temperature within a homogeneous partial-gapping model at fixed gapped fraction and intrinsic pairing scale. Instead, the experimental findings favor enhanced coupling between pre-existing superconducting filaments. These results identify dilute, sublattice-selective chemical substitution as a promising materials-design strategy for enhancing macroscopic superconductivity through coherence engineering while retaining optically accessible collective excitations of a competing electronic order."

The arXiv listing abstract has the same wording.

## 3. Figures, tables, equations

- Fig. 1 (p. 5): a,b structure; c CDW temperature scales vs x (this work: 50-60 K bar at x = 0.015; Zhang 55 K); d Tc vs x (this work onset 4.0 K; tunneling-gap BCS point plotted at about 3.55 ± 0.05 K); e ZFC/FC 4πχ at 10 Oe: -0.43 at 3.0 K, about -1.32 at 1.8 K, FC about -0.07 at 1.8 K.
- Fig. 2 (p. 7): a 70 nm STM topograph; b FFT; c Fourier-filtered CDW (filter width 0.025 nm^-1); d normal-tip dI/dV, suppression ±20 meV, kinks -46/+50 meV; e Nb-tip spectra, peaks ±1.34 meV (Ag) and ±1.67 meV (sample), fits.
- Fig. 3 (p. 9): a,b dark defects (n = 9 and 3 averaged); c simulated contrast (52-88 pm vs measured 15-25 pm); d,e unfolded spectral function; f site energies 0, 29, 387 meV.
- Fig. 4 (p. 11): a Raman spectra; b widths (d 17.6 to 7.3, f 24.0 to 10.7 cm^-1); c width minus anharmonic reference; d 1/|q|; e peak height of d.
- Fig. 5 (p. 14): a oscillatory transients; b mean ΔR, zero near 60 K; c Fourier map and weight; d f/f0: 9 K 1.007, 35 K 0.87, 40 K 0.80, 50 K 0.716 ± 0.01 (read from panel at 600 dpi; error bar 0.68-0.80); panel text "f(50K)/f(9K)=0.71", while caption and Sec. 2.5 give 0.77 and 0.390 THz; e Γ and Q (Q at 50 K about 1.75 ± 0.05 on the panel; text says 1.9); f width changes and activated fits.
- Fig. 6 (p. 17): a-c scenario schematics; d Tc vs CDW temperature of modified ZrTe3.
- Eq. (1) (p. 15): Tc^(1-n) TCDW^n = Tc0.

## 4. Methods

- Samples: "ZrTe2.985Se0.015", CVD/CVT crystals from HQ Graphene, Se content by supplier XRF (no value uncertainty given). Abstract: "the same crystal" for shielding and ultrafast. Sec. 2.1 and Experimental: magnetization and time-resolved reflectivity on one crystal (3.07 mg); STM and Raman on "other crystals of the same composition". Conclusion: "The same crystal that shows the enhanced shielding hosts a coherent 0.5 THz amplitude mode". No pristine crystal was measured with any technique.
- Magnetometry: MPMS3 VSM, field in plane, ZFC 10-10000 Oe, FC 10 Oe, loop 1.8 K, density 6.79 g/cm^3; no demagnetization correction (p. 19).
- STM/STS: 1.4 K, cleaved at room temperature; Ag-indented and Nb tips; Vmod 2 mV and 100 µV (p. 20).
- Raman: 5-300 K, parallel polarization, 532 nm, 0.9 mW, heating not calibrated; 5 Lorentzians + 1 Fano + continuum (p. 20).
- Time-resolved reflectivity: 650 nm pump, 950 nm probe, 150 fs, 150 kHz, 2.1 µJ/cm^2 at 0.4 mW; two exponentials + step + damped cosine; BIC; moving-block bootstrap (p. 20).
- DFT: QE, PBE+U (U = 4.0 eV defect cells, 4.4 eV pristine reference), 2x3x1 cells, 39 or 260 k points (p. 20-21).

Unstated: probe and pump polarization relative to the crystal axes; XRF value and uncertainty; crystal growth temperature; crystal dimensions (for demagnetization); number of crystals measured by each technique beyond "crystals"; tunneling spectra spatial sampling.

## 5. Supplementary material

Not supplied and not in the PDF. The paper says it is "available from the Wiley Online Library or from the author"; no published version and no arXiv ancillary files were found. Items referred to and missing: magnetization loop and field-dependent data; coherence-length estimate; CDW Fourier-peak widths, amplitude statistics, defect-correlation analysis; tunneling fit details; unfolded difference maps and regional weights; DFT relaxed distances; Raman alternative line shapes and starting values; transient fit details, pump-power series, 3-9 K data, synthetic-oscillation tests, heating estimate; Arrhenius/Bose/power-law comparison; Sommerfeld-fraction and gapped-fraction estimates.

## 6. Data and code availability

"available from the corresponding authors upon reasonable request"; no code statement.

## 7. Headline claims

1. 0.5% Se gives a diamagnetic onset near 4 K, over three times the parent bulk Tc (abstract; tier 2).
2. Macroscopic shielding at 3 K (abstract, conclusion; tier 2).
3. Preferential chain-site substitution (abstract; tier 2).
4. CDW retains period, gap signatures, phase correlation (abstract; tier 2).
5. Coherent 0.5 THz amplitude mode on the same crystal (abstract; tier 1-2).
6. Softening temperature lowered by about 10% (abstract; tier 2).
7. That reduction predicts only 5-6% higher Tc in a homogeneous model (abstract; tier 2).
8. Findings favor enhanced coupling of pre-existing filaments (abstract, conclusion; tier 2).
9. Dilute sublattice-selective substitution as a design strategy retaining collective excitations (abstract, conclusion; tier 2).

## 8. Open questions

- Q-1 (p. 4) Are there pristine crystals from the same supplier and growth with no shielding at 3 K?
- Q-2 (p. 2) Is prior bulk superconductivity up to 4 K in Se-free crystals accounted for?
- Q-3 (p. 4) Why does 4πχ reach -1.32?
- Q-4 (p. 6, 16) Is the tunneling-gap BCS temperature 3.7-3.9 K or 3.4-3.7 K?
- Q-5 (p. 13-14) Is f(50 K) 0.390 THz (text) or 0.36 THz (Fig. 5d, 5e)?
- Q-6 (p. 14) Do the parent frequencies carry uncertainties, and were they included?
- Q-7 (p. 6, 10) Can a 5 nm resolution test suppression at defects 4.2 nm apart?
- Q-8 (p. 6) Is the CDW assignment of the tunneling suppression checked against a reference spectrum?
- Q-9 (p. 5) Is the Zhu series Tc in Fig. 1d from susceptibility or resistivity?
- Q-10 (p. 20) What probe polarization was used for the transient reflectivity?
