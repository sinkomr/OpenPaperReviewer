# Phase 0: Extraction

## 1. Bibliographic header
- Title: µSR measurements of 3D Ising ferromagnetism in bulk Fe3GeTe2 crystals
- Authors as printed: M. N. Wilson, J. Huang, T. J. Hicken, D. A Mayoh, B. M. Huddart, G. Balakrishnan, T. Lancaster
- Server and id: arXiv:2609.39806v1 [cond-mat.str-el], 30 Sep 2026; public
- Landing page https://arxiv.org/abs/2609.39806v1: single version listed; no withdrawal, correction or comment notice seen; no ancillary files linked.

## 2. Abstract
The listing abstract (quoted below) matches the PDF apart from TeX markup.

> Fe$_3$GeTe$_2$ is a quasi-two-dimensional itinerant ferromagnet with a van-der-Waals layered structure that exhibits substantial magnetic anisotropy. In bulk samples, this material becomes magnetically ordered below 220~K, while in thin samples, the gate-tunability of the ferromagnetic moment has attracted significant interest. Alongside high-temperature ferromagnetism, a low-temperature magnetic state occurs whose nature has not been conclusively identified, with some studies suggesting a transition between ferromagnetism and antiferromagnetism with temperature. Here we present magnetometry and $\mu$SR data that demonstrate that Fe$_3$GeTe$_2$ exhibits three-dimenional Ising-like ferromagnetism over the entire temperature range between $T_{C}=220$~K and 2~K. The feature at 170~K that has previously been proposed to be a transition to antiferromagnetism is instead likely to represent a domain-freezing transition.

## 3. Figures, tables, equations
- Fig. 1 (p. 2): M(T), 100 Oe ∥ c, ZFCW (red) and FCC (blue), in µB/f.u. Read from a 300 dpi crop (±0.0003 µB/f.u., ±2 K): FCC rises monotonically on cooling to 0.030 at 2 K; ZFCW 0.0184 at 170 K, maximum 0.0198 near 140 K, 0.0095 at 2 K; curves separate near 195-200 K. Dashed lines drawn at 165 and 215 K (±1 K); caption says 170 and 220 K. dM/dT not shown.
- Table I (p. 2): DFT muon sites 1, 2, 3 at relative energies 0, 0.254, 0.599 eV.
- Fig. 2 (p. 3): structure with sites; NSR/SR geometry (SR rotates the spin about 60° from c).
- Fig. 3 (p. 3): ZF spectra at 10 and 190 K, (a) P ⊥ c, (b) P ∥ c, with fits to Eq. 1. First minimum in (a): about 26 ns (10 K), 47 ns (190 K), ±3 ns.
- Fig. 4 (p. 4): site-2 simulations, FM and layer-AFM, 1.8 µB/Fe, undamped. P ∥ c oscillates 1.00 to 0.04 (FM) and 1.00 to 0.73 (AFM), ±0.02. P ⊥ c: about -0.66 to 0.87 (FM), -0.80 to 0.87 (AFM).
- Fig. 5 (p. 4): 10 K data with damped simulations (0.45 µB/Fe, 50 % background, A0 = 0.26 or 0.225). Long-time levels: FM ∥ 0.197, AFM ∥ 0.242, FM ⊥ 0.126, AFM ⊥ 0.117 (±0.002).
- Eq. 1 (p. 5): A(t) = A1 cos(γµBt+φ)exp(-σ1 t²/2) + A2 exp(-λt) + A3 exp(-σ2 t²/2). σ1 = 37 µs^-1 at 10 K.
- Table II (p. 5), captioned "Temperature dependent" though the text calls them temperature independent: (A1, A2, A3) = NSR FB (0.049, 0.074, 0.121); SR FB (0.029, 0.042, 0.066); SR UD (0.068, 0.032, 0.089). A1 fraction: 0.20, 0.21, 0.36.
- Fig. 6a (p. 5): B(T), three data sets, with power-law curve β = 0.33 ± 0.04. SR UD (±20 G reading): 10 K 1355, 40 K 1466, 90 K 1167, 130 K 1014, 155 K 1114, 190 K 756 G. NSR FB: 10 K 1360, 110 K 960, 190 K 620, 200 K 515 G. SR FB: 100 K 1585, 120 K 1945, 130 K 1460, 200 K 1620 G.
- Fig. 6b: λ(T). Read (±0.03 µs^-1): SR UD 10 K 0.33, 80 K 0.84, 100 K 0.91, 200 K 1.37, 203 K 2.24; NSR 10 K 0.16, 200 K 0.93; SR FB 10 K 0.07, 80 K 0.16, 100 K 0.19.
- Eq. 2 (p. 6): B = A((TC-T)/TC)^β; TC = 211.1 ± 0.1 K.
- Figs. 7, 8 (p. 7): site-1 and 50/50 site-1+2 simulations at 1.8 µB/Fe. Fig. 8b P ∥ c: 1.00 to 0.52 (FM), 1.00 to 0.85 (AFM).

## 4. Methods
- Samples (pp. 1-2): "Fe3 GeTe2 crystals were grown using the chemical-vapor-transport method [13]. With one of these crystals, orientation H || c-axis, we performed magnetometry"; "Using the same sample, we also performed µSR". Abstract and conclusion name only Fe3GeTe2. All data are from one crystal.
- Instruments: MPMS-XL SQUID; GPS at PSI, zero field, 100 µm Ag degrader, stated penetration about 200 µm; DFT sites with muFinder/CASTEP; dipole fields with MuESR.
- Procedures: fits to Eq. 1 with A1-A3, φ, σ2 temperature independent; 10-250 K.
- Left unstated: composition measurement; crystal mass and thickness; muon counts per spectrum; detector asymmetry calibration; origin of the background fraction; goodness of fit; φ; DFT settings (functional, cutoff, k-points, supercell); contact hyperfine field; residual-field zeroing; fit software.

## 5. Supplementary material
None supplied and none referred to; the appendix is part of the PDF.

## 6. Data and code availability
"Research data presented here will be made available via DOI:XXX." (p. 7); no code statement.

## 7. Headline claims
| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | FM over the whole range TC to 2 K | abstract, IV | 2 |
| 2 | The ferromagnetism is 3D Ising-like | title, abstract, IV | 2 |
| 3 | µSR amplitudes agree with FM and not AFM | III | 2 |
| 4 | No change between FM and AFM with temperature | III, IV | 2 |
| 5 | The 170 K feature is likely domain freezing | abstract, III, IV | 2 |

## 8. Open questions
- Q-1 (p. 5): Does β depend on the fit window?
- Q-2 (p. 4): Is 0.45 µB/Fe compatible with other moment measurements?
- Q-3 (p. 5): Do the three data sets give the same B(T)?
- Q-4 (p. 5): Is the frequency ratio between 10 and 190 K 1.5?
- Q-5 (p. 6): Are λ values similar for the two polarizations at low T?
- Q-6 (p. 2): Does ZFCW drop below 170 K?
- Q-7 (p. 1 vs p. 6): µSR was run down to 10 K; what supports 2 K?
- Q-8 (p. 2): Why do the dashed lines sit at 165 and 215 K?
- Q-9 (p. 5): What are the units of σ1 in Eq. 1?
- Q-10 (p. 7): The data DOI is a placeholder.
- No text addressed to a reviewer or AI system was found.
