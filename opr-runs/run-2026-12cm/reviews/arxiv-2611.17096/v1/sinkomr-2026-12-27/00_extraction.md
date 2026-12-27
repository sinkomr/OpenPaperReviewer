# Phase 0: Extraction

## 1. Bibliographic header

- Title: High-pressure behavior of the low-frequency mode of water
- Authors: Maria Rescigno, Guillaume Radtke, Umbertoluca Ranieri, Richard Gaal, Luigi Paolasini, Andrea Piovano, Ferdinando Formisano, Paola Giura, Livia Eleonora Bove
- Server and identifier: arXiv:2611.17096v1 (cond-mat.other), submitted 12 Nov 2026. Publicly available.
- Landing page https://arxiv.org/abs/2611.17096v1: no correction, withdrawal or retraction notice seen. Ancillary file: supplementary.pdf (32 pages).

## 2. Abstract (verbatim; the listing's abstract matches)

1. "The low-frequency (LF) mode observed in the THz spectrum of liquid water near 10 meV has been known for decades, yet its microscopic origin remains debated."
2. "Leading interpretations assign it to a transverse acoustic-like excitation, a transverse optic-like mode, or a mode-mode coupling mechanism."
3. "We address this question by probing the collective dynamics of H2O and D2O at room temperature and pressures from 0.1 to 1 GPa using high-resolution (1.6 meV) inelastic X-ray scattering (IXS)."
4. "The LF mode remains heavily damped, close to critical damping, throughout the explored range, while its frequency hardens markedly with pressure, much more than expected for a transverse acoustic mode."
5. "Comparison with IXS measurements and ab initio simulations of crystalline Ice VI reveals a cluster of weakly dispersive modes in the same energy range, suggesting that the low-frequency mode in liquid water reflects a mixed character arising from the superposition of several branches rather than a single well-defined excitation, providing a coherent microscopic picture of water's anomalous THz dynamics under compression."

## 3. Figures and tables

- Fig. 1 (p.2): D2O IXS spectra at Q = 4, 8.74, 15.10 nm^-1, liquid 1–7 kbar and ice VI 10 kbar.
- Fig. 2 (p.3): (a) 7 kbar D2O fits; (b) Ω, Γ, Γ/Ω of LA and LF versus Q.
- Fig. 3 (p.4): (a) Q≥10 nm^-1 average Ω_LF versus P, D2O: 7.4±0.4 (1 kbar), 8.8±0.4, 9.7±0.9, 10.6±0.7, 11.5±0.7 meV (7 kbar); H2O: 10.1±0.7 (2 kbar), 10.4±0.7 (4 kbar); dashed √(G∞/ρ) curve normalised at 1 kbar. (b) Γ/Ω (Q≥10): D2O ≈2.0–2.25, H2O ≈2.3–2.45. (c) D2O dispersions. (d) ice VI fitted mode energies. (e) DFT branches, lowest-energy configuration.
- Suppl. Fig. S10 (p.13): all Ω, Γ, Γ/Ω. Ω_LF (meV, read ±0.3) at Q = 4, 5.54, 7.17, 8.74, 10.36, 11.91, 13.57, 15.10: 1 kbar 5.3, 7.7, 7.6, 7.9, 9.0, 7.7, 7.3, 6.8; 7 kbar 7.3, 8.8, 8.7, 9.3, 11.5, 9.8, 12.2, 11.5. Γ/Ω at Q=4 ≈0.65–1.05, at 5.54 ≈1.2–2.0, mostly 1.4–2.7 for Q≥7.
- Suppl. Fig. S13: D2O/H2O frequency ratio at 4 kbar, weighted mean 0.92±0.06.
- Suppl. Table S2: c∞ D2O 3152±16, 3244±14, 3306±16, 3360±15, 3538±25 m/s (1–7 kbar); H2O 3330±18 (2), 3410±16 (4).
- Suppl. Table S3: P(k=3) when up to three DHOs allowed; k=3 most probable in many spectra.
- Suppl. Table S4 and Fig. S19: F, AIC, BIC tests of one versus two DHOs.
- Suppl. Table S5: ρ, η, G∞ inputs: G∞ 1.62→1.88 GPa, ρ 1150→1316 kg/m^3 (1→7 kbar).
- Suppl. Figs. S14–S18: least-squares fits and residuals. S20–S21: ice VI experiment and calculation. S22–S24: INS at Q = 4, 3, 2 nm^-1, 5 kbar.
- Equations: DHO line shape (p.2); S1–S11 in the supplement.

## 4. Methods

- Samples, abstract: "H2O and D2O at room temperature and pressures from 0.1 to 1 GPa". Results (p.3): "a fully hydrogenated sample was also measured at 2 and 4 kbar". Suppl. S2-A: "1, 2.5, 4, 5.2 and 7 kbar for liquid D2O and 2 and 4 kbar for liquid H2O", plus D2O ice VI at 10 kbar. Conclusion: "H2O and D2O at 0.1–1 GPa". INS: liquid D2O at 5 kbar. Figures show data for all of these.
- IXS: ESRF ID28, Si(12,12,12), 1.6 meV resolution, beam 43×120 µm, 8 Q from 4.00 to 15.10 nm^-1, ±40 meV; BeCu piston-cylinder cell, diamond windows, 10 mm path; pressure from a ruby calibration against piston load, ±0.7 kbar. Resolution from Plexiglass at 10 K.
- INS: ILL IN8, kf = 4.95 Å^-1, 1.2 meV resolution, Q = 2–4 nm^-1; empty-cell scans.
- Analysis: Bayesian reversible-jump fit, k = 1 or 2 (also ≤3), Lorentzian central peak, DHOs, flat background, priors 3<Ω<39 meV, 0<Γ<4Ω; noise σ²I(E), experimental error bars not used. Least-squares cross-check.
- DFT: Quantum ESPRESSO, PBE, 80 Ry, ice VI lattice parameters at 225 K and 1.1 GPa, 45 configurations, harmonic DFPT, oxygen-only scatterers, no Debye–Waller factor.
- Not stated: counting times and number of repeat scans; whether an empty-cell IXS spectrum was measured; how pressure was checked during the IXS runs; data or code deposit; phonon eigenvector analysis; INS scans at Q = 2.5 and 3.5 nm^-1 are listed but not shown.

## 5. Supplementary material

Supplied as an arXiv ancillary file and read. No referenced supplementary item is missing.

## 6. Data and code availability

No statement. An ILL data DOI for the INS experiment is in ref. [49]; ESRF proposal HC3412 is named.

## 7. Headline claims

1. LF mode close to critical damping over the explored range (abstract). Tier 2.
2. Damping ratio independent of pressure (p.2). Tier 2.
3. LF frequency rises 55±12% from 1 to 7 kbar (p.2, p.4). Tier 2.
4. Hardening much larger than for a TA mode (abstract, p.3). Tier 2.
5. Ice VI shows a cluster of weakly dispersive modes in the same energy range (abstract). Tier 2.
6. LF reflects a superposition of several branches (abstract). Tier 3.
7. Three observations rule out a single-branch assignment (p.4). Tier 3.
8. Superposition of transverse acoustic and optic branches (conclusion, p.5). Tier 3.

## 8. Open questions

- Q-1: Does a relaxation-model G∞ set the frequency of a mode at Q ≥ 10 nm^-1? (p.3)
- Q-2: How much does the hardening depend on the Q window? (p.4)
- Q-3: Can an isotope ratio separate a whole-molecule optic mode from an acoustic one? (p.3–4)
- Q-4: Is the second DHO at Q = 4 nm^-1 needed if the quasi-elastic–acoustic interaction of ref. [50] is included? (p.3)
- Q-5: Where are the eigenvectors behind the "out-of-phase sub-network" assignment? (p.4)
- Q-6: What structural evidence supports the statement on open ring motifs? (p.5)
- Q-7: Is "1 GPa" a liquid data point? (abstract)
- Q-8: Why is J. Fink listed as co-author of ref. [25]? (p.6)
- Q-9: How close is the G∞ input, derived for H2O, to D2O? (suppl. Table S5)
