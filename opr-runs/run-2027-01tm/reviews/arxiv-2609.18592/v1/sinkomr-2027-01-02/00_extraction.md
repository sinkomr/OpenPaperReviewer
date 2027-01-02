# 00 Extraction

## 1. Bibliographic header
- Title: Optical investigation of the electronic structure of a ferromagnetic Weyl semimetal CeAlSi
- Authors as printed: Shin-ichi Kimura, Yue Pan, Hiroshi Watanabe, Akimitsu Kirikoshi, Junya Otsuki, Hiroshi Tanida
- Server: arXiv:2609.18592v1 [cond-mat.str-el], submitted 16 Sep 2026; PDF dated 17 Sep 2026. Publicly available.
- Notices: none on the arXiv abstract page (checked 2027-01-02). No ancillary files.
- The paper reports new measurements (infrared reflectivity), so it is in scope for the batch.

## 2. Abstract (verbatim)
"To investigate electronic states during the ferromagnetic transition in a magnetic Weyl semimetal CeAlSi, we measured temperature-dependent optical conductivity [σ1(ω)] spectra and compared them with DFT+DMFT band calculations. The σ1(ω) spectrum did not change significantly across the ferromagnetic ordering temperature (TC), suggesting that the Ce 4f states are almost localized. DFT+DMFT calculations with almost localized Ce 4f states successfully reproduced the spectral shape and the unchanged σ1(ω) spectra across TC. The dynamic effective mass evaluated from the extended Drude model is very small, which DFT+DMFT calculations also reproduce, but the scattering probability at even lower temperatures suggests ferromagnetic fluctuations. These results suggest that the interaction intensity between the Weyl fermions and Ce 4f states is very weak, as reproduced by DFT+DMFT calculations."

The listing abstract matches the PDF.

## 3. Figures, tables, equations
Readings are from 300 to 900 dpi crops.
- Fig. 1 (p.2): R(ω) and σ1(ω), E∥a. Legend names 5 (blue), 130 (yellow), 200 (orange), 300 K (red); plotted colours are blue, green, yellow, red. R(10 meV) ≈ 0.965–0.98. σ1(0.8 eV), 10³ Ω⁻¹cm⁻¹, ±0.1: blue 6.05, green 5.6, yellow 5.8, red 5.9. Inset b2: phonon near 0.052 eV.
- Fig. 2(a) (p.3): CeAlSi 10 K with DFT, DFT+DMFT (CTQMC, HIA). Experiment: minimum ≈1.2 near 0.11 eV, monotonic rise to ≈5.9 at 0.8 eV with a change of slope near 0.5 eV. CTQMC: peaks ≈5.35 at 0.47 eV and ≈5.2 at 0.85 eV; ≈1.0 at 0.07–0.18 eV. DFT (interband only): ≈5.2 near 0.1–0.15 eV, ≈4.0 near 0.5 eV.
- Fig. 2(b) (p.3): LaAlSi 10 and 300 K with DFT. At 0.15 eV experiment ≈4.5, DFT ≈1.5 (±0.2). Inset guide slopes (10³ Ω⁻¹cm⁻¹ per eV, ±15%): 10 K ≈42, 300 K ≈27, DFT ≈17.
- Fig. 3(a) (p.4): 5 and 40 K with calculated FM and PM. At 0.8 eV: 5 K 6.05, 40 K 5.67; FM 5.28, PM 5.2 (±0.07). At 1.1 eV calculated FM lies below PM. Inset experimental guide: slope 20×10³ per eV, zero intercept 0.07 eV; theory guide: 25×10³ per eV, intercept 0.16 eV.
- Fig. 3(b,c) (p.4): calculated A(k,ω), PM and FM.
- Fig. 4 (p.4): m*/m0 and 1/τ, experiment (5, 10, 130, 200, 300 K; 10–100 meV) and calculation (58 FM, 58 PM, 116, 232, 348 K; to 150 meV). Experimental 1/τ (meV, ±0.15) at 13 / 30 / 49 / 70 meV: 5 K 1.6/2.1/2.85/4.4; 10 K 2.0/2.25/2.9/4.7; 300 K 2.9/3.2/4.3/5.8. Calculated 1/τ ≈0.3–0.6 below 50 meV, ≈0.5–1.1 at 70 meV. m*(13 meV): 300 K ≈0.055, 5 K ≈0.085; calculated ≈0.045–0.056.
- SM Fig. S1 (p.9): R(ω) at 10 and 300 K for as-grown, cleaved and polished surfaces. R at 10 K, 11 / 20 / 40 meV (±0.005): as-grown 0.975/0.963/0.954; cleaved 0.948/0.947/0.945.
- SM Tables I, II (p.9): Weyl points, PM 131.5–174.0 meV above E_F; FM 117.7–180.7 meV above E_F.
- SM Fig. S2–S4 (pp.10–11): spectral functions, Brillouin zone, projected Weyl points.
- No numbered equations.

## 4. Methods
- Samples: "Single crystals of CeAlSi and LaAlSi were grown by the aluminum-self-flux method" (p.2). The abstract names CeAlSi only; the conclusion names CeAlSi and LaAlSi. Data: CeAlSi Figs. 1–4, S1; LaAlSi Fig. 2(b).
- Surfaces: CeAlSi as-grown (~4 mm²) used; cleaved (~1 mm²) and polished compared (SM S2).
- Optics: FTIR 10 meV–1.2 eV, 5–300 K, in-situ Au evaporation reference; synchrotron 1.5–30 eV at 300 K (SM S1).
- KKA: Hagen-Rubens below 10 meV with σDC from ref. [22]; ω⁻⁴ above 30 eV.
- Extended Drude: n = 1×10²⁰ cm⁻³ from ref. [15].
- DFT: Wien2k with SOC. DFT+DMFT: FPLO tight binding, U = 6.30 eV, J_H = 0.79 eV, ε_f = −2.10 eV, CTQMC (density-density) and Hubbard-I; FM by molecular field.
- Unstated: T_C of these crystals and how it was measured; carrier density and resistivity of these crystals; reflectivity uncertainty and repeatability; ε∞ or interband subtraction in the extended Drude analysis; definition of 1/τ; number of Weyl points N and formula used for v_F; temperature of the Fig. 3 calculation; broadening in calculated σ1; LaAlSi surface; Drude subtraction procedure.

## 5. Supplementary material
Supplied inside the arXiv PDF (pp.7–11). The data-availability link of ref. [23] is a placeholder ("https://xxx"). All SM items named in the text are present.

## 6. Data and code availability
No statement.

## 7. Headline claims
1. σ1 unchanged across T_C (abstract 2), tier 2.
2. Ce 4f almost localized (abstract 2), tier 2.
3. DFT+DMFT reproduces spectral shape (abstract 3), tier 2.
4. DFT+DMFT reproduces unchanged spectra across T_C (abstract 3), tier 2.
5. Dynamic effective mass very small (abstract 4), tier 2.
6. DFT+DMFT reproduces it (abstract 4), tier 2.
7. Scattering suggests ferromagnetic fluctuations (abstract 4), tier 2.
8. Weyl–4f interaction very weak (abstract 5), tier 2.

## 8. Open questions
- Q-1 (p.4): What N gives v_F = 1.0×10⁵ m/s?
- Q-2 (p.4, SM Table I): Can interband Weyl transitions occur at 0.13–0.23 eV if the nodes sit 131–174 meV above E_F?
- Q-3 (p.4): Is an interband or ε∞ term removed before the extended Drude analysis?
- Q-4 (p.4): Does the carrier density of ref. [15] apply to these crystals and to all temperatures?
- Q-5 (SM S2): Do cleaved and as-grown surfaces agree well enough for a scattering-rate analysis?
- Q-6 (p.5): Is the 1/τ form specific to the FM phase, given the 10 K curve?
- Q-7 (p.2): Why do the Fig. 1 legend colours differ from the curves?
- Q-8 (p.4 vs SM S3): Do bands near E_F move at the FM transition or not?
- Q-9 (SM S1): How is 1.2–1.5 eV covered?
- Q-10 (p.5): Does ref. [43] concern ferromagnetic fluctuations?
- Q-11 (ref. [23]): The supplement URL is a placeholder.
No text addressed to a reviewer or an AI system was found.
