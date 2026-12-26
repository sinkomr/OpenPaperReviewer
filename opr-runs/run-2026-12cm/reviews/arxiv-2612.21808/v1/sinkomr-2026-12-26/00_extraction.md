# Phase 0: Extraction

## 1. Bibliographic header
- Title: Optically induced charge transfer in a topological insulator observed with 10.8 eV time-resolved photoemission spectroscopy
- Authors as printed: Ruslan Chulkov, Vishal Shokeen, Alexander Yaroslavtsev, Simone Laterza, Erik. V. Janetta, Frederico Cilento, Fulvio Parmigiani, Hermann A. Dürr
- Server: arXiv:2612.21808v1 [cond-mat.mtrl-sci], submitted 14 Dec 2026; public. PDF of 26 pages (abstract page says 21 pages, 4 figures).
- Notices: none on https://arxiv.org/abs/2612.21808v1 (no withdrawal, no journal reference, no ancillary files).

## 2. Abstract (verbatim; the listing's text is the same)
"We combine time-of-flight photoelectron detection with 10.8 eV probe pulses of high repetition rate, energy resolution, and time resolution. This enables time- and angleresolved photoelectron spectroscopy (TR-ARPES) experiments over a large electron momentum region for investigating electron dynamics in complex materials. With this tool, we study the optically induced electron dynamics of the Bi2Se3 topological surface state and find that on the fs to ps timescale it is dominated by electronic charge transfer processes between bulk and surface states."

## 3. Figures, tables, equations
- Fig. 1 (p. 22): (A) optical layout; (B, C) probe and pump spots, FWHM 220x180 µm and 520x250 µm; (D) photocount rate vs Xe pressure, peak about 26 kHz near 55 mbar (the caption also announces 9th-harmonic pulse energies at several 3rd-harmonic energies; one curve is drawn); (E) normalised intensity at E-EF = 0.6 eV vs delay (the text gives 0.525 eV).
- Fig. 2 (p. 23): (A) kx-ky maps; (B, C) dispersions along K-Γ-K and M-Γ-M, Dirac point near -0.35 eV; (D, E) MDCs at EF ± 25 meV with double-Lorentzian fits; fits miss a large intensity between the two peaks.
- Fig. 3 (p. 24): (A) equilibrium E vs |k| with energy intervals 1-6 (-0.35 to 0.6 eV); (B) difference averaged -0.6 to +9.6 ps; (C) interval intensities vs delay with fits (interval 1 fit drawn only to 2 ps); (D) sum over intervals: baseline 1.0, peak 1.36-1.37 at 0.6 ps, about 1.21 at 2 ps, 1.075 at 4 ps, 1.025 at 6 ps, 1.01 at 9 ps (read from the curve, ±0.005).
- Fig. 4 (p. 25): (A) EDCs at -2.0, 0.6, 2.0, 4.0, 6.0, 9.1 ps; (B) log plot; (C) ratio N(-2 ps)/N(9 ps) against the ratio of Fermi-Dirac functions at 300 K and 395 K; data scatter about noise above about 0.3 eV.
- Table 1 (p. 26): intervals (eV) 1: -0.20±0.15; 2: 0.05±0.10; 3: 0.2±0.05; 4: 0.30±0.05; 5: 0.40±0.05; 6: 0.53±0.08; all: 0.13±0.48. trise (ps): 0.64, 0.68, 0.60, 0.58, 0.55, 0.47; all 0.67±0.03. tdecay (ps): ∞, 3.91, 2.81, 2.00, 1.57, 1.24; all 1.96±0.07. tonset (ps): 0.12, 0.17, 0.11, 0.10, 0.07, 0.00; all 0.18.
- Eq. (1) E = hν - W - EB; Eq. (2) k∥ = 1/h √(2mE) sin θ (printed with h); Eq. (3) I ∝ |M(E,k,ħω)|² A D f; Eq. (4) (p. 10) I(t) = A erf(2√ln2 (t-tonset)/trise) exp(-(t-tonset)/tdecay).

## 4. Methods
- Sample: one Bi2Se3 single crystal (>99.995 %, 4.5 × 3.5 × 0.5 mm³, HQ Graphene), tape-cleaved in load lock (~1e-8 mbar); measured at <2e-10 mbar, room temperature (p. 6). Samples are named once; all data figures are from it. Doping and carrier type are not stated.
- Laser: CARBIDE, 1030 nm (~1.2 eV), 190 fs, 120 kHz (p. 3). Pump 1.5 eV, 120 fs, ~0.2 mJ/cm² (p. 6). Probe 10.8 eV: 9th harmonic via BBO SHG, THG, Xe tripling (pp. 3-5); 10-20 meV bandwidth, 460±20 fs duration (p. 2).
- Geometry: 26° incidence, pump-probe angle 1.5° (p. 5). Analyzer: ARTOF 2, angle-resolved mode, 30° (pp. 2, 5). Count rate ≤30 kHz (p. 6).
- Processing: MDC double-Lorentzian fits (p. 8); azimuthal average over all k∥, matrix-element changes ignored (p. 9); fits of Eq. (4) (p. 10); Fermi-Dirac ratio comparison (p. 13).
- Left unstated: doping / Fermi level position relative to bulk bands; absorbed or incident fluence; energy resolution measurement; intensity normalisation between delays; number of scans, acquisition time and repeats; meaning of the ± values; polarisation of pump and probe; how EF and the zero of delay were set; fit ranges; background treatment.

## 5. Supplementary material
None supplied and none referred to.

## 6. Data and code availability
"The data that support the findings of this study are available from the corresponding author." (p. 14). No code statement.

## 7. Headline claims (with tier)
1. Fs-ps surface-state dynamics dominated by bulk-surface charge transfer (abstract; tier 2).
2. The setup combines ARTOF detection with 10.8 eV pulses giving large momentum coverage, high energy and time resolution (abstract; tier 1).
3. Total surface-state population rises by almost 30 % up to ~1 ps (p. 11; tier 2).
4. Significant electron transfer from bulk to surface state during first 0.6 ps (p. 14; tier 2).
5. (Supporting statement, not in the registry headline set) Non-exponential decay shows back transfer to bulk (p. 11; tier 2).
6. Non-equilibrium, non-Fermi-Dirac surface distribution persists to ~6 ps (pp. 12-14; tier 2).
7. (Supporting) Fermi-Dirac description before time zero and after 6 ps with 300 K and 395 K (p. 13; tier 2).
8. Original population re-established around 6 ps (p. 14; tier 2).

## 8. Open questions
- Q-1: Does Eq. (4) as printed describe a rise from zero? (p. 10)
- Q-2: Is the decay in Fig. 3D non-exponential? (p. 11)
- Q-3: Does Fig. 3D show "almost 30 %" or more? (p. 11)
- Q-4: Are 300 K and 395 K consistent with the slopes of the EDCs in Fig. 4B? (p. 13)
- Q-5: Is a Fermi-Dirac function tested at intermediate delays? (pp. 12-13)
- Q-6: How would an energy-dependent matrix element or bulk conduction-band intensity change the integrated counts? (p. 9)
- Q-7: Do the Table 1 times support that depletion below EF peaks with the highest-energy interval? (p. 10)
- Q-8: Is the energy resolution measured anywhere? (pp. 8, 13)
- Q-9: Is space charge tested by varying the probe intensity? (pp. 6, 8)
- Q-10: Do refs 27/45 and 29/46 duplicate, and are the text's figure callouts right (Fig. 2B for 3B, 3B for 3D, Table 1 "Fig. 2C" for 3C)? (pp. 9, 12, 26)
- Q-11: Has a comparable surface-population increase been reported before? (p. 11)
No text addressed to a reviewer or AI system was found.
