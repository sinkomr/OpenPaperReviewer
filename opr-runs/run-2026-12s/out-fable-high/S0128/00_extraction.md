# Phase 0: Extraction

Review mode: standard (no concerns; the intake question was not asked because the run is automated).
Paper read from: the arXiv PDF (20 pages), its `pdftotext -layout` text, and page images of pp. 15–20 (all figures), with panels cropped at 400 dpi for plot readings.

## 1. Bibliographic header

- **Title:** Observation of the Nernst effect driven by longitudinal spin fluctuations
- **Authors as printed:** Fuyuki Ando, Hiroto Adachi, Hossein Sepehri-Amin, Takamasa Hirai, Keisuke Hirata, and Ken-ichi Uchida
- **Venue:** arXiv preprint, cond-mat.mtrl-sci
- **Identifier:** arXiv:2609.26407 (https://arxiv.org/abs/2609.26407v1)
- **Version reviewed:** v1, submitted Tue, 22 Sep 2026 13:41:27 UTC (the only version listed)
- **Publicly available:** yes (CC BY 4.0 on the arXiv listing)
- **Notices on the landing page:** none found. The listing (opened in this run) shows no comment, no journal reference, no withdrawal or replacement notice and no ancillary files.

## 2. Abstract (verbatim; the arXiv listing and the PDF agree)

"The Nernst effect, which converts a heat current into a charge current in the orthogonal direction, is generally classified into the ordinary effect due to an external magnetic field applied to conductors and the anomalous effect due to static magnetization in magnetic materials. Thus, one expects that the anomalous Nernst effect disappears at the Curie temperature following the magnetization. Here, we observe the Nernst effect which rather manifests around the Curie temperature. In a series of ferromagnetic (Mn,Cr)Sb samples, the Nernst coefficients exhibit finite values even across the Curie temperatures, whereas the anomalous Hall resistivity disappears, suggesting the breakdown of the Mott relation. These surviving Nernst and vanishing Hall effects result in a peak behavior of the transverse thermoelectric conductivity around the Curie temperature, which we theoretically reproduce by introducing longitudinal fluctuations of spins without accounting for an exotic spin texture, a non-trivial electronic structure, or magnon- and phonon-drag effects. The Nernst effect driven by the longitudinal spin fluctuations reveals that not only the static magnetic order but also the spin fluctuations can be a driving force of the Nernst effect in magnetic materials, opening another way for boosting transverse thermoelectric conversion."

## 3. Figures, tables and equations

There are no tables. Plot readings below were made on panels cropped at 400 dpi; the reading uncertainty is given with each group of values.

- **Eq. (1), p. 2.** Transverse field: −E_yx = S_xy ∇_x T = S_ONE (H_z × ∇_x T) + S_ANE (m_z × ∇_x T).
- **Eq. (2), p. 2.** S_ANE = S_I + S_II = ρ_xx α_xy − ρ_AHE α_xx. The text defines ρ_AHE as "the transverse electrical resistivity due to the anomalous Hall effect"; no sign convention linking ρ_AHE to S_xy is given.
- **Fig. 1, p. 15.** Concept schematic: ANE falling to zero at T_C, SFNE with a cusp at T_C, ONE. No data.
- **Fig. 2, p. 16.** (a) crystal structure; (b) powder XRD for a = 0, 0.2, 0.4, 0.6 with a MnSb reference pattern; (c) M–H at 300 K, sintered samples: μ0M at 1.5 T ≈ 0.80, 0.68, 0.45, 0.10 T for a = 0, 0.2, 0.4, 0.6 (±0.02 T); (d) T_C vs a: 480, 450, 385, 295 K (text, p. 3; no uncertainty given).
- **Fig. 3, p. 17.** LIT Ettingshausen measurement.
  - (b) topography at three base temperatures (grey scales 310–360 K, 380–430 K, 450–500 K); the four bars sit at different surface temperatures in one frame.
  - (c), (d) A_odd and φ_odd images at f = 1 Hz, μ0H = ±0.33 T, I = 1 A. φ_odd ≈ 0° for a = 0 and 0.4, ≈ 180° for a = 0.2 (current direction reversed).
  - (e) A_odd vs f "around room temperature": at 1 Hz ≈ 2.9, 2.3, 0.55, ≈0 mK for a = 0, 0.2, 0.4, 0.6 (±0.1 mK; plotted error bars ≈ ±0.2 mK); fitted curves extrapolate to ≈ 3.2, 2.25, 0.62 mK at 0 Hz.
  - (g) A_odd^0Hz/j (10⁻⁹ K m² A⁻¹) vs T. a = 0: 4.4 (335 K), 4.45 (353), 4.5 (371), 4.55 (388), 4.45 (407), 4.0 (423), 3.6 (441), 3.35 (459), 2.6 (480), 1.2 (498), 0.8 (516), 0.5 (534), 0.3 (551), 0.65 (563), ≈0.8 (573); reading ±0.1, plotted error bars ±0.3–0.5 below 550 K and ≥ ±1 above 560 K. a = 0.2: 3.2 (344 K) rising to 3.75 (396–414), 3.45 (430), 2.4 (447), 0.85 (465), 0.5 (485), ≈0.25 (503 and above). a = 0.4: 1.05 (348 K), 0.8 (368), 0.65 (386), ≈0.15 (400 and above); error bars ≈ ±0.35. a = 0.6: ≈0–0.2 throughout (lowest point ≈ 350 K). The points above 560 K do not appear in Fig. 4.
- **Fig. 4, p. 18.** Right-hand axes carry negative values increasing upward (units 10⁻⁷ V K⁻¹).
  - (a) a = 0, T_C = 480 K. S_xy: −0.93 (335 K), −0.90 (353), −0.87 (371), −0.84 (388), −0.82 (407), −0.72 (423), −0.65 (441), −0.61 (459), −0.50 (480), −0.23 (498), −0.16 (516), −0.11 (534), −0.06 (551); reading ±0.02, plotted error bars ≈ ±0.06 to ±0.11. S_II: −0.37, −0.43, −0.48, −0.53, −0.55, −0.52, −0.48, −0.33 (459), −0.07 (480), then 0 at 498–551 K; no error bars. S_I: −0.58, −0.49, −0.39, −0.32, −0.28, −0.20, −0.17 (441), −0.28 (459), −0.44 (480), −0.24 (498), −0.16, −0.11, −0.06; error bars as for S_xy. μ0M_s (left axis): 0.72 T at 335 K falling to 0 at 480 K.
  - (b) a = 0.2, T_C = 450 K. S_xy: −0.66 (344 K), −0.67 (362), −0.69 (381), −0.68 (396), −0.65 (414), −0.57 (430), −0.39 (447), −0.13 (465), −0.07 (485), −0.04 (503), −0.02 to −0.03 (521–556); error bars ≈ ±0.05–0.08. S_II: −0.44, −0.47, −0.47, −0.41, −0.32, −0.23 (430), −0.11 (447), 0 from 465 K. S_I: −0.22, −0.20, −0.22, −0.27, −0.33 (414), −0.34 (430), −0.28 (447), −0.13 (465), −0.07, −0.04, …
  - (c) α_xy (10⁻² A K⁻¹ m⁻¹) vs T/T_C, window 0.8–1.2 only. a = 0: −0.91 (0.81), −0.77 (0.85), −0.55 (0.88), −0.45 (0.92), −0.73 (0.955), −1.11 (1.00), −0.59 (1.035), −0.39 (1.075), −0.26 (1.11), −0.15 (1.147); error bars ±0.19 to ±0.33 (at 1.00: −0.835 to −1.375). a = 0.2: −0.44 (0.805), −0.48 (0.847), −0.66 (0.92), −0.66 (0.955), −0.52 (0.993), −0.235 (1.033), −0.13 (1.077), −0.075 (1.117), −0.04 (1.157), −0.045 (1.195); error bars ±0.09 to ±0.18. Solid curve α_xy^SFNE (Q = 0.5): −1.25 at T/T_C = 1.00, ≈ −0.49 at 1.035, ≈ −0.27 at 1.077, −0.11 at 1.2, −0.045 at 0.8. The a = 0 points at T/T_C = 0.70, 0.735 and 0.77 (335–371 K, shown in panel a) lie outside the plotted window.
- **Extended Data Fig. 1, p. 19.** SEM-EDX maps; Cr-rich spots (few μm) in a = 0.2, 0.4, 0.6; scale bar 30 μm.
- **Extended Data Fig. 2, p. 19.** a = 0 only for (a), (b). (a) M–H, 300–480 K: at 480 K μ0M ≈ 0.12 ± 0.02 T at μ0H = 0.33 T and ≈ 0.21 T at 1.5 T. (b) Arrott plot 440–485 K, linear fits; the 480 K line has an intercept near zero. (c) μ0M_s(T) for all four samples.
- **Extended Data Fig. 3, p. 19.** (a) S_xx, all negative: a = 0 ≈ −6 (300 K), −9.9 (407 K), −12.9 (480 K), −14 (550–600 K) ×10⁻⁶ V K⁻¹, with a change of slope near 470–490 K; (b) ρ_xx: a = 0 from 3.1 (300 K) to 3.27 (337 K), 3.6 (407 K), 4.0 (480 K), 4.2 (600 K) ×10⁻⁶ Ω m; a = 0.2 from 4.2 to 5.6; (c) κ_xx: a = 0 ≈ 4.2 (335 K), 4.65 (440 K), 4.9 (460 K), 5.65 (480 K), 5.85 (500 K) W m⁻¹ K⁻¹, i.e. a step of about 15 % between 460 and 480 K.
- **Extended Data Fig. 4, p. 20.** (a), (b) ρ_xy_odd(H) to 3 T, isotherms labelled 60 K … 380 K (a = 0), 60 K … 300 K (a = 0.2) and 500 K; about a dozen isotherms per sample, the individual temperatures above 380 K not labelled except 500 K. At 500 K (a = 0) the curve is ≈ 0 ± 0.05 below ≈ 0.8 T and rises to ≈ 0.5 ×10⁻⁸ Ω m at 3 T; for a = 0.2 the two highest-temperature curves are noisy, 0.2–0.5 at 3 T. (c) ρ_AHE(T), positive: a = 0: 1.65 (335 K), 1.8, 1.92, 2.03, 2.02 (407), 1.83, 1.62 (441), 1.07 (459), 0.2 (480); a = 0.2: 2.5 (344 K), 2.46, 2.31, 1.98, 1.5 (414), 1.02 (430), 0.5 (447) ×10⁻⁸ Ω m. No point is plotted above 480 K (a = 0) or 447 K (a = 0.2). The temperatures of the points coincide with the LIT temperatures of Fig. 4a,b.
- **Extended Data Fig. 5, p. 20.** (a) diagram for SFNE; (b) F(Q) vs T/T_C for Q = 0.5, 1.0, 2.0, cusps of height 0.5, 1.0, 2.0 at T_C. Caption refers to "Eq. (12)"; the paper's equations end at (11).
- **Eqs. (3)–(6), p. 9.** H-even and H-odd LIT components from the complex amplitudes at ±H.
- **Eqs. (7)–(11), pp. 10–11.** Gaussian action with propagator D_q⁻¹ = ε0 v0 [μ_GL + ξ0² q² + |ω_m|/Γ]; μ_GL = |a_GL| + b_GL m_eq², a_GL = (T − T_C)/T_C; Eq. (9) V_y^SFNE(q) = −Λ_xy q_x with "a phenomenological constant Λxy"; Γ = Γ1 + iΓ2; Eq. (10) α_xy^SFNE = [|e| Λ_xy Γ2 / (12π² ξ0² ε0 v0)] F(Q); Eq. (11) F(Q) = Q + μ_GL Q / [2(Q² + μ_GL)] − (3√μ_GL/2) tan⁻¹(Q/√μ_GL). Fig. 4c uses Q = 0.5 and prefactor −0.025.

## 4. Methods (as stated)

- **Samples (p. 3, p. 8).** "Mn1-aCraSb (a = 0, 0.2, 0.4, 0.6) alloys"; induction melting and casting, anneal 750 °C for 24 h, grinding, spark plasma sintering 700 °C, 20 min, 50 MPa; relative density > 95 %. Sample lists: abstract, "a series of ferromagnetic (Mn,Cr)Sb samples"; p. 3 and Methods, "a = 0, 0.2, 0.4, 0.6"; results (Fig. 4, Extended Data Fig. 4), "a = 0 and 0.2 having higher TC"; conclusion, "the ferromagnetic (Mn,Cr)Sb samples with different TC". Data shown: XRD, M(H) at 300 K, M_s(T), S_xx, ρ_xx, κ_xx and LIT for all four; M–H isotherms and Arrott plot for a = 0 only; Hall data, S_I, S_II and α_xy for a = 0 and 0.2 only.
- **Characterization (p. 8).** XRD with Cr-Kα; SEM-EDX; SQUID-VSM with oven (MPMS3); Arrott plot for M_s and T_C.
- **LIT (pp. 4, 8–9).** Bars ≈ 8 × 2 × 1 mm fixed on sapphire with ceramic adhesive on a Cu stage; black ink, emissivity > 0.94; high vacuum; CaF2 window; infrared intensity calibrated against a reference thermometer; in-plane field ±0.33 T; square-wave current 1 A, f = 1, 2, 4, 5, 10 Hz; first harmonic; H-odd part by Eqs. (5), (6); steady-state value from a fit of a one-dimensional heat-diffusion solution; sample temperature taken from the topography image.
- **Transport (p. 9).** S_xx, ρ_xx: ZEM-3. κ_xx: laser flash, DSC and density. ρ_xy: PPMS, home-made heater pack with T-type thermocouple above 400 K, bars ≈ 10 × 2 × 1 mm, 100 mA dc, out-of-plane field ±3 T; ρ_AHE "defined as the intercept value of linear fitting for ρxy_odd in the range of 2–3 T".
- **Theory (pp. 9–11).** Semi-phenomenological; Kubo formula; two parameters set by hand in Fig. 4c.
- **Statistics.** One sample per composition; no statement of how error bars were obtained.

Left unstated:

- The formula that converts A_odd^0Hz/j into S_xy (the text says "see Methods"; the Methods give none), including which κ, which dimension and which factor for the square-wave first harmonic.
- The boundary conditions and parameters of the heat-diffusion fit, and whether the f dependence was measured at every temperature or only near room temperature.
- The actual dimensions of each bar ("approximately").
- What the error bars in Figs. 3g and 4 represent, and whether the uncertainties of S_II and κ_xx enter those of S_xy, S_I and α_xy.
- The sign convention that relates ρ_AHE (out-of-plane field, PPMS) to S_xy (in-plane field, LIT).
- How ρ_AHE at the LIT temperatures was obtained from the Hall isotherms, and the values used above T_C.
- The temperature uncertainty of each instrument and any cross-calibration between them.
- The field dependence of the LIT signal (only ±0.33 T is reported).
- The magnetization at 0.33 T for a = 0.2 near T_C, and the demagnetizing geometry of the magnetometry samples.
- The composition of the matrix after Cr precipitation, and the Mn:Sb ratio.

## 5. Supplementary material

The paper has no separate supplementary file; its Extended Data Figs. 1–5 are in the PDF and were read. The arXiv listing has no ancillary files. The caption of Extended Data Fig. 5 refers to an Eq. (12) that does not exist in the paper.

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding authors upon reasonable request." No code statement.

## 7. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | Conventional ANE is expected to vanish at T_C with the magnetization | Abstract; p. 2 | 1 |
| H2 | S_xy keeps finite values across T_C in (Mn,Cr)Sb | Abstract; p. 5; Fig. 4a,b | 2 |
| H3 | ρ_AHE (and S_II) vanish at T_C | Abstract; p. 5; Extended Data Fig. 4 | 2 |
| H4 | S_I shows a peak-like behaviour around T_C | p. 5; Fig. 4a,b | 2 |
| H5 | α_xy peaks near T/T_C = 1 | Abstract; p. 5; Fig. 4c | 2 |
| H6 | A longitudinal-spin-fluctuation calculation reproduces the α_xy peak | Abstract; p. 6; Fig. 4c | 2 |
| H7 | The paper demonstrates a Nernst effect driven by longitudinal spin fluctuations | Title; p. 6; p. 7 | 3 |

## 8. Open questions

- Q-1 (pp. 4, 8): S_xy is measured in an applied field of 0.33 T, while M_s and ρ_AHE are zero-field extrapolations. Is the finite S_xy at and above T_C the response to the field-induced magnetization (0.12 T at 480 K for a = 0, Extended Data Fig. 2a)?
- Q-2 (p. 2, Fig. 4, Extended Data Figs. 3a, 4c): with ρ_AHE plotted positive and S_xx negative, Eq. (2) gives S_II = −ρ_AHE α_xx > 0, but Fig. 4 plots S_II negative. Which sign convention was used, and how was the relative sign of the Hall and Ettingshausen measurements fixed?
- Q-3 (Fig. 4a,c): does the S_I and α_xy "peak" for a = 0 rest on the single point at 480 K?
- Q-4 (Fig. 4c): why does the plotted window start at T/T_C = 0.8, when the a = 0 points at 335–371 K give larger |α_xy| than the peak?
- Q-5 (Fig. 4b,c): for a = 0.2, is the maximum at T/T_C ≈ 0.92–0.96 and not at T_C?
- Q-6 (p. 5): "see Methods" for the S_xy analysis, but the Methods contain no conversion formula. What was used?
- Q-7 (Fig. 4): do the error bars of S_I include the uncertainty of S_II? They look identical to those of S_xy.
- Q-8 (Extended Data Fig. 4): how were the ρ_AHE values at the LIT temperatures obtained, and what is ρ_xy at 0.33 T near T_C?
- Q-9 (pp. 8–9): how well do the temperature scales of the infrared camera, the magnetometer oven, the home-made Hall heater, the ZEM-3 and the laser flash agree near T_C?
- Q-10 (Extended Data Fig. 3c): is the step in κ_xx of a = 0 at 460–480 K real, and how much of the S_xy value at 480 K does it carry?
- Q-11 (Eqs. 9, 10): the calculated α_xy^SFNE contains no factor that is odd in field or magnetization, with Λ_xy constant through T_C. How does it describe a signal that is odd in H?
- Q-12 (p. 11): Q and the prefactor are set by hand. Is there any independent estimate of their size?
- Q-13 (Fig. 3g): a = 0.4 shows a finite signal at its T_C (386 K). Why is its Hall and α_xy analysis not shown?
- Q-14 (p. 10): the Kubo formula is cited to ref. 52, an experimental preprint on SrRuO3. Is the citation number wrong?
- Q-15 (Extended Data Fig. 5 caption): "Eq. (12)" does not exist.
- Q-16 (p. 3; ref. 35): ref. 35 describes canted spin structures in Cr-substituted MnSb and a spin reorientation in MnSb. Is "without accounting for an exotic spin texture" consistent with it?
- Q-17 (Fig. 3e vs 3g): A_odd^0Hz ≈ 3.2 mK and A_odd^0Hz/j ≈ 4.4 ×10⁻⁹ K m² A⁻¹ imply j ≈ 7.3 ×10⁵ A m⁻², i.e. a cross-section of ≈ 1.4 mm², against the nominal 2 mm². Which dimensions were used?
- Q-18 (abstract): phonon drag is named in the abstract as not needed; it is not discussed in the body. On what basis?

No text addressed to a reviewer or to an AI system was found in the paper or on the listing page.
