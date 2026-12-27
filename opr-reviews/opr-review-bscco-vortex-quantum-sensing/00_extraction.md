# Phase 0: Intake and extraction

Intake: standard review, stated in the request (automated run; no question asked). No concerns given.

## 1. Bibliographic header

- **Title:** Signatures of vortex dynamics in Bi2Sr2CaCu2O8+x revealed by multimodal quantum sensing
- **Authors (as printed):** Kai-Hung Cheng (1,*), Zeeshawn Kazi (1,*), Rhine Samajdar (1), Yifan F. Zhang (1), Hideyuki Watanabe (2), Genda Gu (3), David A. Huse (4), Sarang Gopalakrishnan (1), Philip Kim (5,6), Nathalie P. de Leon (1,†). *Equal contribution; †corresponding author.
- **Affiliations (as printed):** (1) Dept. of Electrical and Computer Engineering, Princeton University; (2) National Institute of Advanced Industrial Science and Technology (AIST), Tsukuba; (3) Condensed Matter Physics and Materials Science Division, Brookhaven National Laboratory; (4) Dept. of Physics, Princeton University; (5) John A. Paulson School of Engineering and Applied Sciences, Harvard University; (6) Dept. of Physics, Harvard University.
- **Venue:** arXiv preprint, primary category quant-ph, cross-listed cond-mat.supr-con.
- **Identifier:** arXiv:2612.16119, version v1 (submitted 10 Dec 2026; PDF dated 11 Dec 2026). 30 pages: main text pp. 1-7, figures pp. 8-12, Methods pp. 1-11 (second numbering), Extended Data Figs. 1-15.
- **Public:** yes (arXiv).
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2612.16119v1, opened 2026-12-12) shows only v1, no journal reference, no withdrawal, correction or retraction notice, and no ancillary files.

## 2. Abstract (verbatim)

"Cuprate superconductors exhibit high superconducting critical temperatures and rich phase diagrams, which have motivated intensive study since their discovery [1–7]. Despite this long history, a full picture of the nature of superconductivity in these systems remains elusive. In particular, the dynamics in cuprates comprise multiple coexisting physical phenomena that contribute overlapping observational signatures [8–14]. In this work, we perform spatially resolved, multimodal measurements of Bi2Sr2CaCu2O8+x (BSCCO) using ensembles of nitrogen vacancy centers in diamond, leveraging a combination of static magnetic field sensing and magnetic noise spectroscopy with wide-field imaging to disentangle distinct dynamical phenomena in the superconducting state [15, 16]. We directly image superconducting vortices and observe temperature-dependent vortex lattice order and creep [7, 17]. Noise spectroscopy at several applied magnetic fields reveals temperature-dependent signatures in both the MHz and GHz bands, which we describe using models of thermally activated flux hopping and viscous jitter of vortices. In addition, near the critical temperature, we observe spatially delocalized magnetic noise that can be ascribed to supercurrent fluctuations. Our work demonstrates the power of multimodal magnetometry with high spatial resolution to illuminate complex superconducting dynamics in cuprates with quantitative multiparameter estimation. This framework can be immediately applied to probing other phases in BSCCO [3, 4, 14], and will find broad applications in studying a variety of quantum materials [15, 16]."

## 3. Structure

| Section | Location | Content |
|---|---|---|
| Abstract | p. 1 | As above. |
| I. Introduction | p. 1 | Cuprate vortex physics; NV sensing modes; prior NV noise study of BSCCO [29]; outline. |
| II. Quantitative magnetic field imaging of superconducting vortices | p. 2 | Exfoliated ~500 nm BSCCO on NV diamond (~120 nm NV depth); FC/ZFC field maps; vortex spacing vs field; flux per Voronoi cell 20.68(3) G·µm². |
| III. Temperature-dependent vortex ordering and reorganization | p. 2 | ZFC/FC structure factors 20-70 K; g(r), g6(r), ξ6, ξT; difference maps at 15 K and 65 K (Δt ≈ 30 min). |
| IV. Noise associated with flux motion | pp. 2-3 | Γ1 (GHz) and Γ2 (MHz) maps at 60 K; wide-field-averaged Γ1, Γ2 vs T at fields to 129 G; Arrhenius hopping model (Eq. 1); Γ2 cutoff tied to melting line of [8]; viscous jitter model (Eq. 2). |
| V. Noise associated with supercurrent fluctuations near Tc | pp. 3-4 | Vortex vs far-from-vortex Γ1 at ~0.5 G; residual Γ1′ after subtracting hopping and jitter; supercurrent-decay model (Eqs. 3-5) with field-induced and BKT free vortices; TBKT = 91.4 ± 0.5 K; scaling plot Fig. 4e. |
| VI. Multiparameter estimation, phase diagram, conclusions | pp. 4-5 | Joint 22-parameter fit, reduced χ² = 1.18; d = 6.18 nm, Γ0 = 1.6×10⁹ Hz, B0 = 1044 G, U0 = 624 K, U0SC = 944 K; phase diagram Fig. 5b; outlook. |
| References [1]-[62] | pp. 5-7 | 62 entries; [33] is "See supplementary information." |
| Data/code availability, acknowledgments, contributions | p. 7 | Data and code "available from the corresponding author upon reasonable request." |
| Figures 1-5 | pp. 8-12 | See section 4. |
| Methods I-XIII | Methods pp. 1-11 | Setup; experiment details; diamond-BSCCO integration; NV charge-state tests; temperatures (Table I); g(r)/g6 definitions; hopping model; jitter model; supercurrent model; joint fit (Table II); sample ageing; alternative models (Table III); fits without thermal vortices (Table IV). |
| Extended Data Figs. 1-15 | pp. 11-19 (Methods numbering) | See section 4. |

## 4. Figures, tables and numbered equations

- **Fig. 1** (sample with Tc = 86.4 K): (a) schematic; (b) NV fluorescence image, flake edge; (c) FC (~16 G, 20 K) field map with point features and line defects, ZFC ODMR contrast map at 20 K; (d) vortex spacing vs 1/√B at 60 K (FC) against Abrikosov/GL lattice constant (five points, error bars); (e) cumulative flux vs number of vortices, slope 20.68(3) G·µm², Voronoi inset. Supports vortex identification (B-claims).
- **Fig. 2** (Tc = 86.4 K sample): (a) ZFC and FC contrast maps and structure factors at 20-70 K; (b) first-peak heights of g6(r) and g(r), ξ6/a0 and ξT/a0 vs T; (c) difference maps at 65 K and 15 K with Δt ≈ 30 min. Supports ordering and creep claims (C).
- **Fig. 3** (Tc = 95.4 K sample): (a) schematic; (b) Γ1 and Γ2 maps at 60 K, FC 15 G, with autocorrelation insets ("red dots ... guide to the eyes"); (c) Γ2 and Γ1 vs T at 40 G with hopping, jitter and SC-fluctuation components; (d) Γ2 (13-129 G) and Γ1 (0.5-129 G) vs T with joint-fit curves; inset T*(B) fitted to the melting line of [8] with α = 1.55 fixed. Supports D-claims.
- **Fig. 4** (Tc = 95.4 K sample): (a) excess-FWHM map at 70 K, 0 G applied, "vortex" and "far" regions; (b) Γ1 and ΔΓ1 vs T, inset ΔΓ1 with "Hop + Jitter"; (c) Γ1′ vs T at six fields, offset 0.6 kHz, with model fits; (d) schematic; (e) Γ1′/A(T) vs log10[1/(τSC ω)] with y/(1+y²). Supports E-claims.
- **Fig. 5**: (a) schematic of phenomena vs frequency band and T; (b) field-temperature phase diagram (Tc(B) squares, Γ2 drop points and fitted melting line, supercurrent-peak diamonds and fitted line, TBKT triangle).
- **Table I** (Methods V): temperatures used, measured or fitted (Tc 86.4 K and 95.39 K; Tc(B) 96.75 K at 0 G and 94.50 K at 90.9 G; Tm0 94.06 ± 0.18 K; TU 95.7 ± 0.6 K; TBKT 91.4 ± 0.5 K; TMF 114 ± 11 K; T*(B) 88.5-69.5 K).
- **Table II** (Methods X): 22 joint-fit parameters with 1σ errors (Γ0/2π = 1.6×10⁹ Hz and Umin = 568 K have no error).
- **Table III** (Methods XII): alternative models for the near-Tc Γ1 peak against three observations.
- **Table IV** (Methods XIII): joint-fit objective J for this model (231.7), M1 (355.7), M2 (308.9); Γ1 χ² at 0.5 G 7, 144, 94.
- **Eqs. 1-5** (main): Arrhenius hopping rate; jitter decay rate k/η; supercurrent decay rate 8πD n_v; field-induced free-vortex density; decay rate with BKT term. **Eqs. S1-S34** (Methods): g(r), ψ6, g6, correlation-length fit; London/Pearl vortex field and interaction; cage stiffness; hopping asymmetry and rate (S13); telegraph and log-normal spectra (S14-S15); amplitude (S16); Langevin jitter (S17-S21); conductivity and supercurrent noise (S22-S30); alternative diffusion forms (S32-S34).
- **Extended Data Figs.**: 1 pulse sequences; 2 sample stack; 3 shallow-NV quenching and spacer; 4 T2 with ALD dielectric; 5 field maps 10-80 K FC 16 G; 6 structure factors 20-75 K; 7 average field vs T (ZFC, FC); 8 raw g(r), g6(r) and exponential fits; 9 pinning and cage energy (U0 = 614 K label); 10 hopping spectra; 11 jitter spectra; 12 τSC and Tx(B); 13 ageing of one sample (defect fraction 27% to 15%, Tc 86.4 to 87.5 K); 14 static-field power and Γ2 near T* (~18 G, 79-82 K); 15 Γ1 fits without the free-vortex term.

## 5. Methods summary

- **Samples:** optimally doped BSCCO (stated in Introduction), grown by G.G. (contributions). Flakes ~500 nm thick, exfoliated directly onto diamond (piranha-cleaned, thinned below 80 µm). Two flake/diamond samples: Figs. 1-2 sample, NV ~120 nm deep (100 keV implant), Tc = 86.4 K; Figs. 3-4 sample, NV ~100 nm deep (85 keV), Tc = 95.39 K. Flake thickness from optical contrast against an AFM database; per-flake thickness not given. Doping level not measured ("our current experimental capabilities do not allow us to measure the doping level", Methods XI). Isotopically purified diamond growth (contributions).
- **Instrument:** home-built wide-field NV microscope, closed-cycle cryostat (Montana Instruments S100), 100×, NA 0.9 objective; 532 nm laser ~30 mW over 20 µm × 20 µm; EMCCD (no gain); microwave from SMATE200A with amplifier and PCB. Thermometer type, location and calibration not stated. Diamond crystal orientation and NV axis relative to the applied field not stated.
- **Procedures:** ODMR per pixel, Lorentzian fit, Δf = 2γB with γ = 2.8 MHz/G. ZFC: cool to 20 K at zero field, apply field, warm in 5 K steps. FC: warm above Tc, cool in field. High-pass filtering of field maps before vortex location; structure factor from Fourier transform of autocorrelation. Γ1 (T1 relaxation) and Γ2 (Hahn echo, 1/T2) wide-field; on-BSCCO minus off-BSCCO subtraction. Noise maps at 60 K, FC 15 G. Temperature sweeps 15-100 K at 0.5, 13.0, 40.4, 56.7, 90.9, 129.1 G (Γ2 at the five non-zero fields).
- **Sample sizes:** joint fit uses 185 Γ1 points (six fields) and 168 Γ2 points (five fields), N = 353; number of NVs per pixel, number of repetitions per point and how error bars were obtained are not stated. Difference maps: one pair of frames per temperature shown.
- **Statistics/fitting:** weighted least squares, Γ1 weighted by error bars, Γ2 "weighted equally"; 22 free parameters; λ0 = 200 nm, d_f = 500 nm, z0 = 100 nm, Tc = 95.39 K, α = 1.55 held fixed; several starting points; 1σ errors from covariance matrix; reduced χ² = 1.18 quoted.
- **Processing:** background subtraction (off-flake), high-pass filtering, Voronoi segmentation of field maps, exponential fits to g(r) and g6(r) peak heights over r ≤ 5 a0, subtraction of fitted hopping and jitter components to form Γ1′.
- **Unstated:** thermometer and laser heating of the sample; how temperature of the sample under 30 mW illumination relates to the sensor; field calibration and NV-axis projection; how many flakes were measured and how many showed the effects; NV depth determination (stated "approximately"); error-bar origin for Γ1, Γ2; dates of the Figs. 1-2 and Figs. 3-4 measurements relative to the ageing in Methods XI.

## 6. Supplementary material

The main text cites "[33] See supplementary information" for Methods Sections I-XIII, Tables I-IV and Extended Data Figs. 1-15. All of these are included in the 30-page PDF. The arXiv page lists no ancillary files and no separate supplement. No item referred to was found missing. Note: main text cites "[33, Table III]" for the alternative models, which is Methods Table III (present).

## 7. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon reasonable request." "The code related to the data analysis of this study is available from the corresponding author upon reasonable request." (p. 7)

## 8. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | Point-like features are superconducting vortices ("unambiguously identify") | Sec. II, Fig. 1d,e | 1 |
| H2 | Temperature-dependent vortex lattice order (thermally activated ordering) and creep observed | Abstract; Sec. III, Fig. 2 | 2 |
| H3 | MHz and GHz noise shows T-dependent signatures described by thermally activated flux hopping | Abstract; Sec. IV, Fig. 3 | 2 |
| H4 | Γ2 cutoff marks vortex solid-to-liquid transition; MHz noise associated with vortex solid/glass, described by viscous jitter | Sec. IV, Fig. 3d inset, Ext. Data Fig. 14 | 2 |
| H5 | Near-Tc Γ1 peak is spatially delocalized and a distinct channel | Abstract; Sec. V, Fig. 4b | 2 |
| H6 | Near-Tc noise ascribed to supercurrent fluctuations from free vortices; TBKT = 91.4 K, TBKT/Tc = 0.96 | Abstract; Sec. V, Fig. 4c-e | 2 |
| H7 | Joint 22-parameter fit gives good agreement (reduced χ² = 1.18) and microscopic parameters (d, Γ0, B0, U0) consistent with independent measurements | Sec. VI, Table II | 2 |
| H8 | Field-temperature phase diagram with vortex solid, liquid and transition | Sec. VI, Fig. 5b | 2 |
| H9 | Multimodal NV magnetometry disambiguates hopping and jitter from supercurrent fluctuations (significance) | Abstract; Sec. VI | 2 |

## 9. Open questions

- Q-1. Two "Tc" values (86.4 K and 95.39 K) for two flakes both described as optimally doped BSCCO; 95.4 K is above the commonly quoted optimal Tc of BSCCO (about 91-92 K). How was sample temperature measured, and is there an offset between sensor and flake under ~30 mW of laser light over 20 µm × 20 µm?
- Q-2. Table I lists Tc(B) = 96.75 K at 0 G (end of screening) and Tc = 95.39 K (midpoint) for the same sample, and Tm0 = 94.06 K, where in the hopping model λ(T) diverges, below both. The supercurrent-fluctuation peak at 0.5 G sits near 94 K (Fig. 4b). Is the model's use of a λ(T) that diverges at Tm0 consistent with a superfluid stiffness that the supercurrent model extrapolates to zero only at TMF = 114 K?
- Q-3. The quoted reduced χ² = 1.18 with N = 353 and 22 parameters implies an objective of about 391; Table IV gives J = 231.7 for the same fit (J/331 ≈ 0.70). Also Γ2 points are "weighted equally", so a χ² for them is not defined without a noise model. How was 1.18 computed?
- Q-4. Γ0/2π = 1.6×10⁹ Hz (Table II) is called Γ0 = 1.6×10⁹ Hz in the main text; it and Umin = 568 K carry no uncertainty. Ext. Data Fig. 9 gives U0 = 614 K against 624 ± 51 K in Table II.
- Q-5. Methods XI: the aged sample was "measured in late 2025", stored "≈ 7 months", compared "After 10 months", "11 months apart" (Ext. Data Fig. 13a), dates "September, 2025" vs "October, 2025", and linewidth data "December, 2025" vs "October, 2026". Which dates apply, and which sample state do Figs. 1-2 (Tc = 86.4 K, the Dec 2025 value in Ext. Data Fig. 13c) represent?
- Q-6. Fig. 1e quotes 20.68(3) G·µm² against Φ0 = 20.68 G·µm². Is the uncertainty statistical only? What NV axis projection and γ value (2.8 vs 2.8025 MHz/G) were used, and how is the uniform background field and the flux spreading at 120 nm stand-off handled in the Voronoi integration?
- Q-7. Fig. 4e collapses Γ1′/A(T) against y = 1/(τSC ω), where both A(T) and τSC are fitted to the same data. How much of the collapse is independent evidence?
- Q-8. The T*(B) fit (Fig. 3d inset) uses five points with α fixed at 1.55 from [8] and two free parameters; is B0 = 1044 G a test or an input? What did [8] report for its field scale?
- Q-9. The ZFC ordering (Fig. 2) is measured while the average vortex density rises with T (Ext. Data Fig. 7, ~4 to ~12 G). How is the change in density separated from the change in order?
- Q-10. Ext. Data Fig. 14 (melting signature) shows T* ≈ 82 K at 17.6 G, while the Figs. 3-4 sample has T*(13 G) = 88.5 K. Which sample is Ext. Data Fig. 14?
- Q-11. Is a 500 nm flake (about 160 unit cells, about 330 CuO2 bilayers, taking c ≈ 3.07 nm) a "quasi-two-dimensional superconductor" for the purpose of BKT vortex unbinding, and how does the BKT universal-jump condition apply to a stack of layers?
- Q-12. How many flakes were measured, and do the noise features (Γ2 cutoff, Γ1 peak) reproduce in a second sample?
- Q-13. The drag coefficient c ≈ 41 times Bardeen-Stephen; is this physically reasonable and how sensitive are other parameters to it?
- No text addressed to a reviewer or an AI system was found.

## 10. Summary

The authors place thin flakes of the cuprate superconductor BSCCO directly on a diamond containing a dense layer of nitrogen-vacancy (NV) centres and use a camera-based NV microscope to map static magnetic fields and magnetic noise across the flake. They image hundreds of vortices, confirm that each carries one flux quantum, and follow how vortex order and motion change with temperature. NV relaxation (GHz) and decoherence (MHz) rates rise and fall with temperature and field; the authors model these with thermally activated vortex hopping between pinning sites, an overdamped "jitter" of vortices in the vortex solid that cuts off at the melting line, and, just below Tc, a spatially uniform noise peak attributed to thermal supercurrents relaxed by free vortices (with a BKT component at low field). A single 22-parameter fit to all data yields microscopic parameters and a field-temperature phase diagram.
