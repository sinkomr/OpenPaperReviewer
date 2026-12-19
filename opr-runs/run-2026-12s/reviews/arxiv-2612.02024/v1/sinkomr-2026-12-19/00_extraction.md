# Phase 0: Extraction map

Page numbers are those of the arXiv PDF (12 pages); "SM p." is the page of the Supplemental Material PDF (12 pages, an ancillary file of the arXiv listing). Values "read" from plots were read from panels cropped at 300 dpi; reading uncertainty is given.

## 1. Bibliographic header

- **Title:** Quantifying Electronic, Thermal, and Photonic Contributions to the Spatiotemporal Dynamics of Amorphous Silicon Thin Films
- **Authors (as printed):** Anton Kyrylenko and Matthew Y. Sfeir (CUNY Graduate Center; CUNY Advanced Science Research Center; Georgia Institute of Technology)
- **Venue:** arXiv preprint, cond-mat.mtrl-sci (cross-lists physics.app-ph, physics.optics); "Dated: December 2, 2026"; submitted 1 Dec 2026. No journal reference.
- **Identifier:** arXiv:2612.02024v1 (arXiv-issued DOI 10.48550/arXiv.2612.02024, "pending registration" on the listing).
- **Version reviewed:** v1 (the only version), with the ancillary Supplemental_Material.pdf (dated December 1, 2026).
- **Publicly available:** yes (arXiv).
- **Notices on the landing page** (https://arxiv.org/abs/2612.02024v1, opened 2026-12-19): no correction, expression of concern or retraction. Listing comments: "12 pages, 6 figures; supplemental material included as ancillary file". Ancillary file: Supplemental_Material.pdf (obtained and read in full).

## 2. Abstract (verbatim; the listing abstract is identical to the one in the paper)

"Understanding the microscopic optoelectronic properties of amorphous semiconductors is essential to improve their applicability in photovoltaic and photoelectrochemical devices. Time-resolved optical methods can provide high-throughput, contactless probing of charge carrier relaxation and transport by detecting transient changes in a material's optical constants. However, amorphous semiconductors in the thin film limit pose several challenges that preclude a straightforward interpretation of transient data since they exhibit enhanced thermal effects due to non-radiative decay of charge carriers and electromagnetic interference effects that modulate the initial carrier distribution. Here, we use hydrogenated amorphous silicon (a-Si:H) as a model system to develop a transferable model capable of separating electronic, thermal, and photonic contributions to the ultrafast optical response of amorphous semiconductor films. In addition to carrier recombination, our model accounts for progressive carrier localization in time and thermally driven changes to electronic structure near the absorption edge, allowing us to properly extract the temporal and depth-resolved evolution of charge carriers. We use this approach to quantify the carrier dynamics in a 233 nm thin film with strong interference effects and determine that both higher-order recombination and carrier diffusion lead to homogenization of carrier density within 100 ps. This addresses long-standing uncertainties concerning the dominant order and rate of recombination in a-Si:H films."

## 3. Figures, tables and equations

- **Fig. 1 (p.2).** Schematic of pump-probe geometry; a-Si:H microscopic sketch; conduction-band DOS sketch with a "mobility edge at ∼1.76 eV" and mobility labels μ ≤ 1 and μ ≥ 5 cm² V⁻¹ s⁻¹.
- **Fig. 2 (p.3), 233 nm film.** (a) Steady-state R, T, A = 1−R−T spectra (FT spectrometer, 500–1000 nm) with TMM fits; (b) ε₁, ε₂ from the Cody–Lorentz (CL) model; (c) Q_abs(z, λ) map; (d) Q_abs(z) at 520 nm. Read: Q_abs(z=0) ≈ 6.1 ± 0.2 × 10⁻³ nm⁻¹, local maxima near 50, 112, 174 nm, minima near 88 (≈ 2.0×10⁻³ nm⁻¹), 146 (≈ 0.9×10⁻³) and 204 nm (≈ 0.33×10⁻³) (±4 nm; minima corrected in Phase 7 by pixel extraction at 600 dpi); ε₂ peak ≈ 21 at ≈ 340 nm; ε₁ ≈ 12 at 1000 nm. In (a) the A trace ≈ 0.6 at 500 nm, ≈ 0.3 at 600 nm, ≈ 0.2 at 620 nm (±0.05), ≈ 0 beyond ≈ 660 nm; T maximum ≈ 0.97 at ≈ 825 nm; R minimum ≈ 0.04 at ≈ 825 nm.
- **Table I (p.3).** CL parameters: ε₁(∞)=1; E_g=1.7185 eV; E_t=1.7624 eV; E_p=1.8225 eV; E_u=0.05 eV; Γ=2.6167 eV; A_L=110.63 eV; E₀=3.605 eV. No uncertainties. (E_t − E_g = 0.0439 eV.)
- **Eq. (1a–e) (p.3).** Cody–Lorentz ε₂ and Kramers–Kronig ε₁. **Eq. (2) (p.4).** Q_abs = ½ ω ε₀ ε₂ |E|². **Eq. (3) (p.4, App. A p.10).** ΔAbs = −log(1 + ΔR + ΔT) with ΔR = R·(ΔR/R), ΔT = T·(ΔT/T); log base not stated.
- **Fig. 3 (p.4), 233 nm film.** Surface plots of ΔR/R (±0.03), ΔT/T (±0.01) and ΔAbs (±0.01), probe 520–1000 nm, delay 0.1 ps–2 ns (log axis); colourbars labelled "arb. units". ΔT/T negative throughout; ΔAbs positive throughout.
- **Eq. (4a–e) (p.5).** Extended three-temperature model: ∂N/∂t = ∂/∂z(D ∂N/∂z) − AN − BN² − CN³ + S/E_s; C_e ∂T_e/∂t = −G_ep(T_e−T_p) + E_g C N³ + S ΔE/E_s; C_p ∂T_p/∂t = G_ep(T_e−T_p) − G_pl(T_p−T_l) + E_g(AN+BN²); C_l ∂T_l/∂t = k_l ∂²T_l/∂z² + G_pl(T_p−T_l); S = Φ Q_abs(z)(2πσ²)^(−1/2) exp(−t²/2σ²).
- **Fig. 4 (p.6), 233 nm film, Φ = 50 μJ cm⁻².** Model N(z,t) (colourbar to ≈ 7×10¹⁸ cm⁻³), ΔT_e (≈ 5–15 K), ΔT_p (≈ 1–4 K), ΔT_l (≈ 0.2–1 K), delay 0.1 ps–2 ns.
- **Table II (p.7).** A = 1×10⁵ s⁻¹; B = (1.3 ± 0.5)×10⁻⁹ cm³ s⁻¹; C = (1.5 ± 0.5)×10⁻²⁷ cm⁶ s⁻¹. Text values (p.6–9): effective lifetime τ_c⁻¹ = A + BN + CN² "approximately 10 ps near the surface" at 50 μJ cm⁻² (233 nm); ⟨N₀⟩ ≈ 8.6×10¹⁷ cm⁻³ (355 nm film, 21 μJ cm⁻²) and ≈ 3.3×10¹⁸ cm⁻³ (233 nm, 50 μJ cm⁻²); N* = B/C ≈ 9×10¹⁷ cm⁻³; Esser et al. B = (6 ± 0.5)×10⁻⁹ cm³ s⁻¹ (fit "constrained to early delay times of less than ∼20 ps"); Scholz et al. k₃ = (2.3 ± 0.6)×10⁻²⁹ cm⁶ s⁻¹ "at carrier densities of 10¹⁹–10²⁰ cm⁻³, approximately 65 times lower than ours"; after 100 ps surface N "decayed by a factor of ∼4", spatially integrated N by 2.4.
- **Fig. 5 (p.7), 233 nm film.** (a,b) Spectral contributions Δε₂,DS, Δε₂,BF, Δε₂,BG at 1 ps (|Δε₂| ≲ 4×10⁻²) and 2000 ps (≲ 8×10⁻³); (c,d) Δε₂(z, λ); (e,f) model (black) vs data for ΔR/R, ΔT/T, ΔAbs at 1 ps and 2000 ps. Read from (e): ΔR/R peak ≈ +2.5×10⁻² (± 0.1) at ≈ 835 nm, dip ≈ −1.2×10⁻² at ≈ 800 nm; ΔAbs ≈ +0.5×10⁻² near 830 nm. From (f): ΔR/R data peak ≈ 0.34×10⁻² (± 0.03) at ≈ 610 nm, model ≈ 0.44×10⁻² (± 0.02); data dip near 630 nm ≈ −0.2×10⁻², model ≈ −0.27×10⁻². No residuals or goodness-of-fit value is given.
- **Eq. (5)–(8) (p.7–8).** Δε_r = Δε_DS(N,ΔT_e) + Δε_BF(N,ΔT_e) + Δε_BG(ΔT_p); Drude–Smith (Eq. 6) with m* = 0.12 m₀, τ_D ≈ 0.5 fs, C_S ∈ [−1, 0] (cites [60]); band-filling Δε₂,BF = −C_BF ΔT_norm N ε₂ / (exp[(ħω−E_F)/k_BT]+1); band-gap shift Δε_BG = ε_r(E_g−ΔE_BG, E₀−ΔE_BG) − ε_r(E_g, E₀), ΔE_BG ∝ ΔT_p. Text values: C_S ≈ −0.4 "after a delay time of approximately 5 ps"; dE_g/dT = −(8 ± 1)×10⁻⁴ eV K⁻¹ ("by adjusting the magnitude of ΔE_BG … at late times for several values of T_p").
- **Fig. 6 (p.8), 233 nm film.** (a) ΔT_e, ΔT_p, ΔT_l vs delay (depth not stated): ΔT_e ≈ 12 K at ≈ 0.1 ps, plateau ≈ 3.6 K at 1–5 ps, → ≈ 1 K by ≈ 100 ps; ΔT_p ≈ 3.3 K at ≈ 5 ps; ΔT_l → ≈ 1.0 K by ≈ 100 ps and flat to 2 ns (±0.2 K). (b) D(t) and L_D(t): D ≈ 17.5 ± 0.5 nm² ps⁻¹ at ≈ 0.07 ps, plateau ≈ 6.8 ± 0.3 at 1–3 ps, ≈ 2.5 ± 0.3 at ≥ 100 ps (≈ 0.025 cm² s⁻¹, i.e. μ ≈ 1 cm² V⁻¹ s⁻¹ at 295 K); L_D ≈ 19 nm at 0.05 ps, minimum ≈ 11 ± 1 nm at ≈ 1 ps, ≈ 85 ± 3 nm at 2 ns. (c) N(z) at 1, 10, 100, 1000 ps: surface ≈ 7.0×10¹⁸ (± 0.2) at 1 ps, ≈ 1.5×10¹⁸ at 100 ps, ≈ 0.4×10¹⁸ at 1000 ps (± 0.1).
- **Fig. S1 (SM p.2).** Ellipsometry sin2Ψ cos Δ, two angles, 1–4 eV, data and model; no residuals, thickness or parameter uncertainties given.
- **Figs. S2–S7 (SM p.5–10).** 233 nm film (50 μJ cm⁻²) and 355 nm film (21 μJ cm⁻²): ΔR/R, ΔT/T, ΔAbs maps, data vs calculation (S2, S5), and spectra at 1, 10, 100, 1000 ps with fixed parameters (S3, S6) or with two parameters floated per delay (N scaling within 1 ± 0.1; dE_g/dT within −(8 ± 1)×10⁻⁴ eV K⁻¹) (S4, S7). Read from S6 (355 nm, 1 ps, 300 dpi crop; ± 1×10⁻³): ΔR/R peak near 845 nm data ≈ 9.2×10⁻³, model ≈ 12×10⁻³; peak near 675 nm data ≈ 4–6×10⁻³, model ≈ 8.5×10⁻³; dip near 825 nm data ≈ −4×10⁻³, model ≈ −6×10⁻³. The 233 nm fits (S3) agree visibly better.
- **SM equations S1–S5 (SM p.4).** Diffusive-transport (DT) Drude variant: Δε_D = −(Ne²Dγ_D/ε₀k_BT)/(ω²+iωγ_D); μ_e = e/(m*γ_D) = 7.3 cm² V⁻¹ s⁻¹; D = μ_e k_BT/e; m* = k_BT/(Dγ_D).

## 4. Methods (as stated)

Samples (p.2):
- a-Si:H on fused silica by PECVD, Oxford PlasmaPro 100; 210 sccm of 10% SiH₄/90% Ar, RF 10 W, ≈ 0.5 nm s⁻¹. "Our samples include 233 nm and 355 nm a-Si:H films". Two films, one recipe stated. Abstract and conclusions discuss the 233 nm film; the main text shows pump-probe data only for 233 nm; the 355 nm film appears in the SM (single fluence 21 μJ cm⁻²) and in the text for the density ⟨N₀⟩ ≈ 8.6×10¹⁷ cm⁻³.
- Hydrogen content, dangling-bond density, thickness measurement method, and film growth reproducibility: not stated.

Instruments and procedures:
- Ellipsometry (p.3): J.A. Woollam VASE, 50° and 60°, 300–1300 nm, WVASE32 least squares; CL model [41]; numerical KK.
- Steady-state R, T (p.3): Bruker Invenio R FT spectrometer, Si photodiode, 500–1000 nm, near-normal; reflectance referenced to a silver mirror.
- TMM (p.3–4) for E(z); Q_abs from Eq. (2).
- Pump-probe (p.4): "on-on-off-off" burst mode; 90 kHz line-rate CMOS; pump 520 nm, 100 fs FWHM, 767 μm FWHM diameter at 7°, area 4.7×10⁻³ cm²; supercontinuum probe 500–1000 nm, 63 μm FWHM at 15°, area 3.2×10⁻⁵ cm²; fluence 12.5–50 μJ cm⁻². ΔAbs from ΔR/R, ΔT/T and linear R, T (Eq. 3). (My check: π/4·(767 μm)²/cos 7° = 4.65×10⁻³ cm² and π/4·(63 μm)²/cos 15° = 3.23×10⁻⁵ cm², both agree with the text.)
- eTTM (p.5–6): mesh 4 nm ("finer meshes did not result in any significant changes"); 1-D diffusion and heat conduction; parameters "previously reported [19, 23, 44–58] except for B and C"; B and C from "a set of transient optical measurements over which the fluence is varied from 12.5 to 50 μJ cm⁻²"; uncertainties "estimated from the range of values that still reproduce the measured kinetics of both films".
- SM parameters: G_ep = 1.44×10¹⁷ W m⁻³ K⁻¹ (ref. SM[3]); C_e = τ_ep G_ep = 4×10⁴ J m⁻³ K⁻¹ "although not explicitly measured or reported, was approximated … and held constant"; τ_ep ≈ 0.3 ps (SM[2]); C_l = 1.87×10⁶ J m⁻³ K⁻¹ (ρ = 2200 kg m⁻³, c_p = 850 J kg⁻¹ K⁻¹); C_p = 10% of C_l (consistent with "5-17%" [SM12]); G_pl = 1.87×10¹⁶ W m⁻³ K⁻¹, τ_pl = C_p/G_pl ≈ 10 ps (SM[4,5]); k_l = 1.6 W m⁻¹ K⁻¹; mobility μ_e = μ_d + a(T_e − T_l) bounded by μ_d = 1 and 7.3 cm² V⁻¹ s⁻¹, a = 0.5 cm² V⁻¹ s⁻¹ K⁻¹ (no source); isolated boundary conditions at both interfaces; C_BF = 1.5×10⁻²¹ cm³, E_F = 2.8 eV, Fermi factor at constant 295 K; ΔT_norm = (T_p−T_l)/max(T_p−T_l); C_S = −0.4(1 − ΔT_p,norm); N scaling factor 1 and dE_g/dT = −8×10⁻⁴ eV K⁻¹ fixed except in Figs. S4 and S7.

Left unstated (as far as the paper and SM say): how fluence is defined (peak or average, incident or absorbed); film thickness determination and uncertainty; fit uncertainties and goodness of fit for the CL parameters; the objective function, parameter bounds, and which data were fitted jointly for B, C, C_BF, dE_g/dT, C_S; the fluence series (12.5–50 μJ cm⁻²) data; the time resolution, chirp and time-zero treatment (no data shown at < 1 ps although Fig. 6a,b start at 0.05–0.1 ps); the source for a, E_F, C_p, the value of A; the thermal boundary conductance at the a-Si:H/fused-silica interface; the depth to which Fig. 6a refers; the log base in Eq. (3); repeat measurements or sample-to-sample variation.

Sample list as given in each place: abstract: "a 233 nm thin film"; methods p.2: "233 nm and 355 nm a-Si:H films on fused silica substrates"; results p.9: "355 nm film at Φ = 21 μJ cm⁻²" and "233 nm film at Φ = 50 μJ cm⁻²"; conclusions: no sample named; figures: Figs. 2–6 show the 233 nm film only, SM Figs. S2–S4 the 233 nm film, S5–S7 the 355 nm film. Fluence-dependent data (12.5, other fluences) are shown nowhere.

## 5. Supplementary material

Supplied and read: Supplemental_Material.pdf (12 pages; ancillary file on the arXiv listing): Fig. S1, eTTM parameters, optical-model parameters, diffusive-transport model, Figs. S2–S7. The main text cites it as [44] "See Supplemental Material at [URL will be inserted by publisher]" (a placeholder in the preprint). Referred to by the main text but not supplied anywhere: raw transient data for all fluences (12.5–50 μJ cm⁻²); the fit procedure and the fit results for B and C; steady-state R,T for the 355 nm film; any code.

## 6. Data and code availability

p.10: "The data that support the findings of this study are available from the corresponding author upon reasonable request." No code statement.

## 7. Headline claims

1. (Abstract) The model separates electronic, thermal and photonic contributions to the ultrafast optical response of an amorphous semiconductor film, and is "transferable". Tier 2.
2. (Abstract, Sec. III D–E) Including carrier localization (Smith parameter) and thermally driven band-edge changes allows the temporal and depth-resolved carrier evolution to be "properly" extracted. Tier 2.
3. (Table II, Conclusions) Recombination coefficients B = (1.3 ± 0.5)×10⁻⁹ cm³ s⁻¹ and C = (1.5 ± 0.5)×10⁻²⁷ cm⁶ s⁻¹ at ∼10¹⁸ cm⁻³. Tier 2.
4. (Sec. III E) The dominant recombination order depends on the injected carrier density; N* = B/C ≈ 9×10¹⁷ cm⁻³. Tier 2.
5. (Abstract, Conclusions) Higher-order recombination and carrier diffusion homogenize the carrier density within ∼100 ps. Tier 2.
6. (Abstract) The work "addresses long-standing uncertainties concerning the dominant order and rate of recombination in a-Si:H films". Tier 3 (resolves a discrepancy of the literature).
7. (Sec. III E, Conclusions) Single-wavelength kinetics, interpreted without evolving mobility and thermal band-edge terms, can lead to erroneous conclusions about decay rates. Tier 2.
8. (Conclusions) Band-gap temperature coefficient dE_g/dT = −(8 ± 1)×10⁻⁴ eV K⁻¹ and C_S ≈ −0.4 after ∼5 ps, "consistent with carrier localization in the tail states". Tier 2.
9. (Intro p.2, Conclusions) The approach is applicable to films of different thickness and grown under different conditions, and extends to nanoresonators and multilayers. Tier 2.
10. (Sec. III E) Time-dependent D(t) and L_D(t) follow from carrier cooling (T_e, T_p) via the mobility, giving a complete picture of charge and thermal transport. Tier 2.

## 8. Open questions

- Q-1 How is the fluence Φ defined (peak or average, incident or absorbed) and with what uncertainty, given that N ∝ Φ enters B and C as N² and N³? (p.4, SM)
- Q-2 Which measurements were used to fit B and C ("fluence is varied from 12.5 to 50 μJ cm⁻²", "both films")? Only one fluence per film is shown. (p.5–6, SM p.5–10)
- Q-3 How were the ranges "±0.5" for B and C, "±1" for dE_g/dT and the C_S value obtained? No fit criterion, correlation or parameter scan is given. (p.6, 8, Table II)
- Q-4 Is "previously reported parameters … except for B and C" (p.6) correct, given SM statements that C_e was "approximated", that a, C_p, A, E_F, C_BF and C_S are chosen or fitted? (SM p.2–3)
- Q-5 C_e = 4×10⁴ J m⁻³ K⁻¹ compared with the heat capacity of a carrier gas at N ≈ 10¹⁸–10¹⁹ cm⁻³ (a few ×10² J m⁻³ K⁻¹): what physical quantity is "T_e" (Fig. 4b, 6a), and does the mobility law μ(T_e) depend on it? (SM p.2)
- Q-6 Main text: C_S is constant (−0.4) after ≈ 5 ps (p.7). SM: C_S = −0.4(1 − ΔT_p,norm), time-dependent as T_p decays on 1–10 ps scales (SM p.3). Which was used?
- Q-7 SM Eq. (S4) defines m* = k_BT/(Dγ_D), which makes the "diffusive transport" model (S1) algebraically identical to the Drude model (6) with the same m*, γ_D. Is "benchmarked against a diffusive transport Drude-type model and yielded equivalent results" (p.7) an independent test? (SM p.4)
- Q-8 Is D(t) the single-carrier electron diffusion coefficient or an ambipolar one? Holes are not mentioned in the transport model. (p.6, 8–9)
- Q-9 Thermal boundary conditions are "isolated at both interfaces" (SM p.3); no heat flow into the fused silica substrate over 2 ns, although the late-time (2000 ps) spectra calibrate dE_g/dT. (p.8, SM p.3)
- Q-10 The fits to the 355 nm film (SM Fig. S6) show model peaks larger than the data by ≈ 30–100%; no goodness-of-fit measure is given for any fit. Does "reproduces … without additional adjustment" (p.8) hold for both films?
- Q-11 Data are available "upon reasonable request"; no code; the SM URL is a placeholder (p.10, ref. [44]).
- Q-12 Defect density, hydrogen content and film thickness are not characterized, although defect-assisted processes are central to the introduction; A is set to 1×10⁵ s⁻¹ (p.6).
- Q-13 Is E_t (the CL transition energy, 1.7624 eV) an independent determination of the "mobility edge" (p.3–4, Fig. 1b), or a fitted matching point of the CL model?
- Q-14 Fig. 6c shows the surface density falling ≈ 4.7× (7.0 → 1.5×10¹⁸) between 1 and 100 ps; text: "decayed by a factor of ∼4"; and "net rise after 100 ps" at 200 nm: is it visible in Fig. 6c? (p.9)
- Q-15 "absorptance … negligible for wavelengths longer than 620 nm" (p.4): Fig. 2a shows A ≈ 0.2 at 620 nm.
- Q-16 Ref. [63] (a review of carrier cooling in lead halide perovskites) is cited for slow optical-phonon decay in a-Si:H (p.9). Does it support that statement for a-Si:H?
- Q-17 τ_pl ≈ 10 ps is cited to SM[4,5] (a first-principles study of Si–H stretching modes in a-Si:H, and silicon nanocrystals). Do they report this value for optical-to-acoustic decay in a-Si:H? (SM p.2)
- Q-18 "Transferable" and "grown under different conditions" (abstract, p.2): only one deposition recipe is stated; two thicknesses.
- Q-19 Does the comparison with Scholz et al. (65× lower C at 10¹⁹–10²⁰ cm⁻³) explain a difference of the rate at the densities where the two data sets overlap (≈ 5×10¹⁸–10¹⁹ cm⁻³)? (p.9)
- Q-20 No data or fits for delay < 1 ps are shown, although sub-ps cooling, T_e(t) and D(t) at 0.05–1 ps are discussed (Fig. 6a,b).
- Q-21 Eq. (3): the logarithm's base is not stated; Fig. 3 and S2 colourbars for dimensionless quantities read "arb. units".

No text addressed to a reviewer or to an AI system was found in the paper or the supplement.
