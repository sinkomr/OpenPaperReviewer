# 00 Extraction

## Bibliographic header
- Title: Strongly coupled ultracompressed self-cavity plasmon polaritons at millikelvin temperatures
- Authors (as printed): Luojia Zhang, Andrew T. Pierce, Xuepeng Wang, Simon Reinhardt, Kenji Watanabe, Takashi Taniguchi, Kin Fai Mak, Jie Shan, Debanjan Chowdhury, Valla Fatemi
- Server: arXiv cond-mat.mes-hall, arXiv:2610.00473v1, submitted 30 Sep 2026 (title page dated October 2, 2026). 9 pages. Public.
- Landing page https://arxiv.org/abs/2610.00473v1: opened 2026-12-22; no correction, withdrawal or concern notice seen; no ancillary files (source archive holds only the .tex, .bib, four figure PDFs and a README).

## Abstract (verbatim)
"Van der Waals heterostructures exhibit self-cavity resonances from sub-terahertz to terahertz frequencies and thus offer an attractive route toward realizing cavity-modified phases of matter. Spectroscopy of such systems calls for high frequency resolution at millikelvin temperatures, which is extremely challenging with existing methods. Here we demonstrate a new platform for realizing and probing such systems. Superconducting layers define self-cavity structures with electromagnetic volume compression of order 10^7. With an integrated graphene layer, we observe underdamped cavity plasmon polaritons at frequencies as low as 0.04 THz and which exhibit avoided crossings with cavity modes. To measure such spectra, we deploy a millikelvin-compatible sub-THz spectrometer based on a superconducting circuit. This work paves the way for simultaneous spectroscopy and transport measurements of cavity-matter hybrid systems at millikelvin temperatures."
The listing abstract is the same ("10^7" rendered as TeX).

## Figures, tables, equations
- Fig. 1, p.2: (a) schematic (labels ≈λ/1000 vertical, ≈λ/100 lateral); (b) mode sketches; (c) frequency vs power boxes: Josephson ≈5e-3 to 0.2 THz, P_abs ≈1e-15 to 1e-9, P_inc ≈1e-11 to 1e-7 W (read ±0.5 decade); optical time-domain ≥0.1 THz.
- Fig. 2, p.3: (a) circuit; (b) NbN/hBN/NbN side view; (c) v_p/c vs E_vac at 100 GHz, "This work" ≈1.1e-2, ≈600 V/m (±20%); coplanar-strip region ≈3 to 130 V/m; (d) I-V, peaks/dips at V_JJ ≈103, 216, 311, 341 µV (±2); (e) Re Zin/R_bias: sharp peak ≈49.8 GHz (FWHM ≈2 GHz, from the 2d peak width ≈4 µV; ±1 GHz), bump ≈105 GHz, dip ≈150 GHz, small dip ≈165 GHz labelled "First 2D mode"; fit window 10-150 GHz (dashed). Caption: v_p ≈3.4e6 m/s.
- Fig. 3, p.4: (a) NbN/hBN/graphene/hBN bilayer, 34 µm; (b) experiment, gate -5 to +1 V, broad features ≈120-140 GHz and weak ≈40 GHz, colour scale 0-0.18; (c) L_k vs hole density 1e13-1e11 cm^-2, RPA and Drude curves, data v_p 2.1-2.7e6 m/s (L_k ≈26-71 pH/sq), L_k,NbN=37 pH/sq; (d) simulation τ=10 ps, density -6.5 to +1.5e12 cm^-2; λ/2 and 3λ/2 labels.
- Fig. 4, p.6: (a) NbN/hBN/graphene/hBN/NbN; (b) experiment ±6 V, left panel <48 GHz colour scale 0-0.01 (SNGP λ/2 faint, ≈35-48 GHz), right panel modes: λ/2 62, coupler 94, 3λ/2 SNGP ≈123, λ* ≈136, coupler 149, KIBC 3λ/2 ≈172 GHz (±1); blue arrows ≈165 GHz at ≈+2 and -3 V; (c) infinite-system dispersion: KIBC λ/2 ≈58, λ* ≈116, 3λ/2 ≈174 GHz; SNGP λ/2, 3λ/2, 5λ/2; crossing of 5λ/2 with 3λ/2 at ≈2.6e12 cm^-2; (d) simulation τ=15 ps: λ/2 ≈60, λ* ≈135, 3λ/2 ≈184 GHz, crossings at ≈±3e12 cm^-2.
- No numbered equations; in-text: ω_J/2π = 2eV_JJ/h ≈483.6 GHz/mV × V_JJ; f_max = 4Δ/h ≈190 GHz; I_DC = I0² Re[Zin]/2V_JJ; v_p ∝ (εL_k/d)^-1 ≈ c/100; σ_sheet → iωe²/q² Π(q,ω).

## Methods (as stated)
- Samples: (1) NbN/hBN/NbN bilayer KIBC ("superconductor-superconductor bilayer cavity"); (2) NbN/graphene bilayer (with hBN) ("superconductor-graphene"); (3) NbN/graphene/NbN trilayer. Stated in intro ("a sequence of three cavity-matter structures") and figures 2, 3, 4. One device each as far as shown. Abstract: "With an integrated graphene layer" (samples 2, 3). Conclusion: "superconducting KIBCs".
- Fabrication: sputtered disordered NbN; Al Josephson junction; Nb electrodes and couplers; Pt biasing line; second Si chip with voltage divider.
- Measurement: T_base ≈10 mK; DC I-V of the junction, Re Zin/R_bias extracted (procedure in SI). Gate voltage on NbN (bilayer) / bottom NbN (trilayer).
- Modelling: effective circuit model of spectrometer and cavity with shunt resistive loss; multi-parameter fit (Fig. 2e); RPA with vF renormalization; L_k,NbN = 37 pH/sq, ε_hBN = 3.5 ε0; τ = 10 ps (bilayer), 15 ps (trilayer).
- Left unstated in the main text: hBN thicknesses; device width; NbN thickness and Tc; junction I0 and Δ; R_bias value; gate-voltage-to-density conversion and charge-neutrality voltage; fit parameters and uncertainties; linewidths, Q, coupling strength; number of devices and cooldowns; extraction of Re Zin; frequency resolution measurement.

## Supplementary material
Not supplied, not in the arXiv record. The main text refers to the Supplementary Information for: parameters of the Fig. 1c and 2c comparisons; spectrometer technical detail; extraction of Re Zin; the 2D mode; full circuit model and fit; RPA-transmission-line correspondence; broadening for shorter τ; coupler modes and their sub-GHz hybridization; model parameters for Fig. 4d; the τ≈15 ps estimate. No published version known. The run is automated, so the authors could not be asked for it.

## Data and code availability
No statement.

## Headline claims (tier)
1. New platform for realizing and probing vdW self-cavity systems at mK (abstract; tier 2).
2. SC layers give volume compression of order 1e7 (abstract; tier 2).
3. Underdamped cavity plasmon polaritons down to 0.04 THz (abstract; tier 2).
4. Avoided crossings with cavity modes (abstract, p.5; tier 2).
5. Strong coupling (title, p.5-6; tier 2).
6. Long graphene plasmon lifetime, 10-15 ps, edge limited (p.5-6, Fig. 3 title; tier 3).
7. Josephson spectrometer: mK compatible, sub-GHz resolution (abstract, p.1-2; tier 2).
8. High-KI broadside cavity: v_p ≈ c/100, high Q, low loss (p.1, 3, conclusion; tier 2).

## Open questions
- Q-1 (abstract) Where is the 1e7 volume compression derived, and with which volume definition?
- Q-2 (p.3) Is v_p ∝ (εL_k/d)^-1 the intended scaling (a transmission line gives the -1/2 power)?
- Q-3 (p.5) Should q = π/34 µm read 3π/34 µm for the 3λ/2 mode? "Fig. 3c" for the peak tracking read 3b?
- Q-4 (p.5-6) What are g, κ, γ for the claimed strong coupling, and are two branches resolved in any line cut?
- Q-5 (p.5-6) Why is v_p rather than v_F used to estimate an edge-scattering limit?
- Q-6 (p.5-6) How was τ obtained and what is its range?
- Q-7 (p.1-2) Where are linewidths/frequency resolution and couplings of 1-2 µeV shown?
- Q-8 (p.7) Where is any transport measurement behind "simultaneous, in situ measurements"?
- Q-9 (Fig. 4) Why do simulated KIBC 3λ/2 (≈184 GHz) and experiment (≈172 GHz) differ by more than any observed splitting?
- Q-10 (p.1) Is the broadside high-KI geometry "novel" relative to known superconducting slow-wave lines?
- Q-11 No data or code availability statement.
- No text addressed to a reviewer or AI system was seen.
