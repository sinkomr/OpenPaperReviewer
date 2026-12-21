# Phase 0: Extraction

Page numbers are PDF page numbers of the arXiv v2 file (36 pages). Values "read from" a figure carry the reading uncertainty the axis allows. The paper's own numbering of figures and equations is irregular (see Open questions); the numbers below are the ones printed in the PDF.

## 1. Bibliographic header

- Title: Nano-Nb Superconducting 3D Josephson Junctions Arrays in Cu-Normal Matrix: Superconducting Phase Coherence and Quantum Fluctuations Properties
- Authors as printed: R. L. de Almeida, J. Albino Aguiar, C. A. C. Passos, S. K. Sharma, J. A. H. Coaquira
- Venue: arXiv preprint, cond-mat.supr-con; arXiv:2610.36482. Submitted 27 Oct 2026 (v1), last revised 2 Nov 2026 (v2, the version reviewed; PDF 36 pages, produced with LibreOffice).
- Publicly available: yes (arXiv). Landing page https://arxiv.org/abs/2610.36482v2 opened in this run. No correction, expression of concern or retraction notice is shown on it. No ancillary files are listed.
- The landing-page abstract differs from the PDF abstract in three places: it says the emphasis is on the "5 and 15" compositions (PDF: Cu10wt%Nb and Cu20wt%Nb); it gives the Hall sensor size as 5.0 x 0.2 x 0.01 micrometre^3 (PDF: mm^3); and it labels the lower transition "T_c(H)" where the PDF says "T_cJ(H)". The PDF is the version reviewed.

- Earlier version: v1 (PDF, 42 pages, 1,750 KB) was also opened in this run, as the earlier version of the same paper. It contains the material that v2 leaves out: six figures of photographs and SEM images (its Figs 1-6), the Cu20wt%Nb phase diagram (its Fig. 25) and the critical-current figure (its Fig. 26). v2 replaces these by captions "Shown in Ref. [18]" and by the placeholder "Ref. [XX]". The review judges the claims as written in v2; where the evidence for a claim is a figure that exists only in v1, the claim block says so and cites it as "v1 Fig. N, p. M". No other difference between the versions was examined.

## 2. Abstract (verbatim, PDF p. 1)

We investigate the superconducting behavior, phase coherence and quantum fluctuation properties of three-dimensional arrays of nanometric Nb Josephson junctions embedded in a normal Cu matrix (Cu–x wt% Nb, x = 3, 5, 15 and 20), with emphasis on the Cu10wt%Nb and Cu20wt%Nb compositions. Magnetic properties were measured by dc magnetization as a function of temperature and field in a SQUID magnetometer and by ac susceptibility. Transport properties, including magnetoresistance, V(I) curves and the critical current Ic(H,T), were measured at fields up to 90 kOe. A micro-Hall sensor with ten transverse voltage bridges (5.0 × 0.2 × 0.01 mm³) was used to calibrate the magnetic field actually applied to the sample. Magnetization and transport reveal a double superconducting transition that depends on the applied field and current: Tc(H), with Tc(0)=8.2 K, associated with the intragranular (volumetric) response of the Nb grains, and a lower TcJ(H), associated with Josephson coupling between grains through the Cu matrix. The response combines that of bulk Nb with signatures of weakly coupled grains, consistent with a collection of superconducting grains in a non-superconducting matrix. The characteristic fields Hc1=400.03 Oe and Hc2 = 15 kOe (grains), and Hc1J = 99.93 Oe and Hc2J=199.25 Oe (intergranular coupling), were determined. The critical current I c(H,T) shows a central maximum at low fields, followed by a long tail and small oscillations of period ΔH≈24 Oe, attributed to quantum interference between coupled grains. At higher fields, magnetic flux gradients destroy phase coherence and randomize the phase θ of the order parameter ψ = |ψ|eiθ, suppressing the oscillations. Magnetic and transport results are correlated and described by an effective-medium theory for superconducting grains in a normal matrix under magnetic field and current, supporting a three-dimensional Josephson junction array in a Cu matrix.

## 3. Figures, tables and equations

The paper has Figures 1 to 18, Tables 1 and 2 and Eqs. (1) to (62). Several further figures are cited but are not in the PDF: "Ref. [XX]" (p. 13, 30, 31, 32), "figure 19" (p. 16, 17), "graph 25", "graph 15", "figure 20, 21", "figure 26" (p. 31, 32). The one that matters most is the I_c(H) curve with the 24 Oe oscillations and the model fit (cited as "Ref. [XX]" and "figure 26"; its caption appears unattached on p. 32). **That figure is not in the PDF.** Neither are the SEM images: the captions on p. 4-6 read "Shown in Ref. [18]: Photo ..." and "Shown in Ref. [18]: Electron microscopy images ..." but no image is printed; the SEM statistics are "found in the graph of Ref. [16]" (p. 6), also not in the paper. The only embedded raster images are Table 1 and Figs 1-18 (checked with `pdfimages`).

**Table 1 (p. 5).** Sample properties. Cu-10wt%Nb-10-01: dimensions l x w x t = 0.50 x 0.15 x 0.016 cm^3, mass (0.0270 ± 0.0001) g, rectangular. Cu-20wt%Nb-11-02: 0.40 x 0.20 x 0.01 cm^3, mass (0.0210 ± 0.0001) g, rectangular. The caption says more than 50 samples were prepared and only these two are discussed.

**Table 2 (p. 19).** Penetration depth λ(0) in Å: Al 500, Cd 1300, Hg 380-450, In 640, Nb 470, Pb 390, Sn 510, Tl 920, YBCO 1700; from Lynton [38] and Blatter et al. [39].

**Eq. (1)-(3), p. 4-5.** Radiative and Fourier heat-flow expressions; result "∂T/∂l ... ≈ 2800 K/s" (Eq. 3), derivation not shown. Text gives the Cu thermal conductivity as "3.8 J/cm 2oC", sample drop time 0.3-0.5 s, cut-off at 1000 °C.

**Eq. (4)-(5), p. 7.** Condensation energy in a coherence volume: U ≈ n (Δ/E_F) ξ^3 Δ with n = 10^22 cm^-3, Δ = 1 meV, E_F = 5 eV, ξ = 1000 Å, result "≈ 1.0 eV".

**Fig. 1 (p. 8).** M(T), Cu10wt%Nb-10-01, ZFC/FC, a) H = 15 Oe: T_cJ ~ 7.01 K (label), T_c(H) onset read about 7.4 ± 0.2 K; ZFC M at 2 K read about -9.5e-3 emu. b) H = 35 Oe: T_cJ ~ 6.8 K (label); T_c about 7.4 K; ZFC at 2 K about -9.5e-3 emu (axis ends at -10e-3).

**Fig. 2 (p. 9).** Same sample. a) H = 65 Oe: T_cJ ~ 6.6 K; b) H = 150 Oe: T_cJ ~ 6.5 K (labels). ZFC at 2 K about -15.5e-3 emu (65 Oe) and -18e-3 emu (150 Oe).

**Fig. 3-6 (p. 10-12).** ac susceptibility χ'(T), χ''(T), Cu20wt%Nb-11-02, 75 Hz, h_exc = 5 Oe. Labels: H = 1 Oe: T_cJ(χ) ~ 6.87 K, T_c(H) ~ 7.64 K; H = 2 Oe: 6.81 K, 7.57 K; H = 3 Oe: 6.67 K, 7.44 K; H = 5 Oe: 6.36 K, 7.31 K. χ' at the lowest temperature read about -4.5 (H = 1, 2 Oe, T ~ 2.5 K), about -7 (3 Oe, T ~ 3 K), about -2 (5 Oe, T ~ 3 K); y-axis units not stated and no normalisation to -1 is given. χ'' is positive and small, with no maximum visible.

**Eq. (6)-(10), p. 15, 17.** ξ = ħ v_F / (π Δ), 2Δ = 3.5 k_B T_c, v_F ≈ 1 x 10^8 cm/s for Nb [36]; "ξ x T_c ≈ 1 μm K" (Eq. 7); ξ = 122 nm at T_c = 8.2 K (Eq. 8); ξ(T_cJ) = 143 nm at 7.01 K (Eq. 10), said to be "21 Å greater than the coherence length from bulk pure Nb".

**Fig. 7 (p. 13).** H-T phase diagram, Cu10wt%Nb: points H_c(T) from 15 kOe at T about 2.5 K (label "Hc2(T=2 K) ~ 15 kOe") to about 2 kOe at about 6.1 K, then a steep drop to zero field near 6.2 K; points on the H = 0 axis between about 4.6 and 6.2 K. Temperature axis spans 2 to 6 K. Read uncertainty about ± 0.1 K, ± 0.5 kOe.

**Fig. 8 (p. 14).** Inset of Fig. 7, 4.55 K to 5.75 K, H axis 0 to 0.02 kOe (0-20 Oe): H_cJ(T) points rising from 0 at about 5.7 K to about 12 Oe at about 5.1 K, then a steep rise beyond 20 Oe.

**Fig. 9 (p. 14).** M(H) loops, Cu20wt%Nb, T = 2.0 K, "2 loops"; M axis in 10^-2 emu (peaks about ±3); H axis printed "H [kOe]" from 0 to 300 although text and markers refer to H_c1J, H_c2J in the 100-200 Oe range and H_c2 = 15 kOe. Labels H_c1J, H_c2J, H_c1, H_c2 = 15 kOe.

**Fig. 10 (p. 15).** M(H) loop, Cu10wt%Nb, T = 3.0 K, H to ±15 kOe, M axis 10^-2 emu; H_c2(3 K) ~ 12 kOe (label).

**Fig. 11 (p. 16).** Low-field inset of Fig. 10, Cu10wt%Nb, 3 K: H_c1J(3 K) ~ 3.61 Oe, H_c2J(3 K) ~ 43.9 Oe (labels). The M(H) data are visibly scattered by more than the plotted differences between the labelled points (M axis 10^-3 emu, scatter of order 10-20 % of the plotted range).

**Fig. 12 (p. 16).** M(H), T = 2 K, panel labelled Cu20wt%Nb; caption says "sample Cu10wt%Nb"; range -25000 Oe to +25000 Oe (caption says "-25000 Oe ≤ H ≤ 2500 Oe"). Labels H_c2 ~ -15 kOe; inset H_c1 ~ 400.03 Oe, H_c2 ~ 15 kOe. The caption also states H_c1J(2 K) = 99.93 Oe and H_c2J(2 K) = 199.25 Oe, which do not appear in the panel ("see for more details the figure 19").

**Fig. 13 (p. 17).** Low-field M(H), Cu20wt%Nb, 2 K, range about ±1000 Oe, M axis 10^-3 emu; arrows mark H_c1 ~ 400.03 Oe, H_c2J ~ 199.25 Oe, H_c1J ~ 99.93 Oe. The M(H) loop has a maximum of M near +200 Oe and a second feature near +400 Oe (read ± 30 Oe). Data point spacing in the plot is roughly 20-40 Oe.

**Eq. (11)-(14), p. 18.** ξ^2(T) = Φ0 / (2π H_c2(T)) x (1 - T/T_c) (Eq. 12; Eq. 11 prints H_c1J on the left with the same right-hand side). Results: ξ(2 K) = 187.5 Å from H_c2 = 15 kOe (Eq. 13); ξ_J(2 K) = 1248 Å "in the region next to H_c2J" (Eq. 14). The numerical steps of Eq. 13 and 14 are not printed.

**Eq. (15)-(18), p. 18-19.** London λ from n_s = 10^22 cm^-3 gives λ0 = 600 Å; mean with Table 2 value for Nb (470 Å) gives λ0 = 535 Å; λ(2 K) = 535.94 Å (Eq. 17, printed also as "53.594 nm"); κ = λ/ξ = 535.94/187.5 = 2.858 (Eq. 18); "very small differences" claimed against pure Nb. Also ΔT_c = 9.25 K - 8.20 K = 1.05 (p. 19). T_c(Nb bulk) = (9.25 ± 2.02) K is attributed to [1] (p. 3, 29).

**Magnet residual field, p. 20.** Two Hall calibrations: 0.19 Oe and 0.23 Oe; mean 0.21 Oe subtracted from the nominal field.

**Fig. 14 (p. 20).** R(T) of Cu20wt%Nb, ac mode, θ = 0, H = 0 to 10 kOe (legend: 0, 1, 5, 20, 50, 100, 500, 1000, 2000, 3000, 5000, 6000, 7000, 8000, 10000 Oe). Normal-state R about 1.56e-4 Ω (panel b: 1.551-1.563 e-4 Ω scale, noise about ±0.2e-4 ... ±0.05e-4 Ω); onset "Tc = 8.2 K". Text under the figure says 0 to 1 T; legend ends at 10 kOe = 1 T. Panel a carries a Portuguese annotation ("1 K menor que a Tc do Bulk"). Caption says "without strict control" of the ac excitation.

**Fig. 15 (p. 21).** R(T) with controlled ac excitation, θ = 45° and 90°, H = 0 to 1 T, T_c-onset(0) = 8.2 K.

**Eq. (19)-(20), p. 21.** R = ρ L / A; with ρ = 1e-24 Ω cm, L = 0.20 cm, A = 0.01 x 0.40 cm^2: "≈ 5e-24 Ω".

**Eq. (21)-(26), p. 22.** Maxwell two-phase formula, reduced for ρ_Nb = 0 to ρ_alloy = ρ_Cu (1 - 3f) (Eq. 25); ρ_Cu ≈ 2.12e-9 Ω cm from [42] gives 8.48e-10 Ω cm for f = 0.2 (Eq. 26).

**Fig. 16 (p. 23).** V(I), Cu20wt%Nb, T = 2 K, many H curves (legend unreadable), V axis 10^-6 V, I axis "10^-1 A" from 0 to 1.8 (up to 0.18 A), criterion line V = 1e-7 V, inset blow-up near 0.3-1.5 (x 10^-1 A).

**Fig. 17 (p. 23).** V(I), Cu20wt%Nb, T = 4.0 K. Left: H = 1.9 to 20 Oe (legend), curves nearly coincide, V reaches the 0.1 μV level at I about 35-40 mA, I axis 0-100 mA. Right: H = 66 to 86 Oe, I axis 0-60 mA, curves overlap within about ±10 % in V, with scatter.

**Fig. 18 (p. 24).** V(I), Cu20wt%Nb, T = 4.0 K, V axis 10^-6 V (0-0.3), criterion V = 1e-7 V. Left panel: I axis in mA (0.05-0.25 printed), right panel I axis "I [A]" 0 to 0.20, H = 0, 2, 4, 6, 8, 10, 12, 14, 16 Oe. I_c at the criterion read from the right panel: about 0.16 A at 0 Oe, decreasing to about 0.10 A at 16 Oe (± 0.01 A), a smooth decrease, no oscillation visible within 0-16 Oe.

**Text values, p. 24:** "J_C^{Cu20wt%Nb}(H) ≈ 406 A/cm^2 at T = 2 K" and "J_C^{Cu10wt%Nb}(H) ≈ 152.5 A/cm^2 at T = 4 K". Criterion V_cut-off = 1e-7 V. The Hall sensor (10 transverse bridges, 5.0 x 0.2 x 0.01 mm^3) "was put on the PPMS ACT Puck circuit together with the sample and connected in series therewith" (p. 24).

**Eq. (27)-(31), p. 26.** H = -Σ J_ij cos(φ_i - φ_j - A_ij) (Eq. 27, sign not printed), A_ij = (2π/Φ0) ∫ A.dl; E_J = Φ0 I_J / 2π (Eq. 30); E_J ≈ k_B T_cJ (Eq. 31).

**Eq. (32)-(37), p. 27.** From "T_cJ^{MxT}(H)" = 7.31 K and 7.64 K: E_J^{MxT} = 1.0093e-22 and 1.0549e-22 J; from T_cJ^χ = 6.36 and 6.87 K: 0.87812e-22 and 0.94854e-22 J.

**Eq. (38)-(46), p. 28-29.** Order parameter ψ = <e^{iφ}>; free energy; differential equation for the pseudo-phase γ (Eq. 42) with λ_c from Rosenblatt [23] (Eq. 44 not legible); I_c(H) = I_c(0) 0.82 [1 - (1/γ_s) sin γ_s]^{1/2} H/H_1 (Eq. 45, printed form), γ_s ≈ 2.7 (R/λ_c)(H/H_1) (Eq. 46).

**Eq. (48)-(56), p. 31-32.** ζ ≈ γ_s/H ≈ 2.7 (R/λ_j)(1/H_1) ≈ 0.065 (Eq. 48 as printed); R/λ_c = R/λ_j ≈ 1.5; R = L/2 = w/2 = 0.1 cm; λ_j ≈ 0.06 cm (Eq. 52); Eq. 54 replaces γ_s by ζH; Eq. 55 changes the exponent 1/2 to 2 "to see the oscillations ... in greater amplitude"; period "ΔH ≈ 24 Oe" read from the exponent-2 curve (Eq. 56); H_cJ = 15 Oe "measured in the curve M x H (T = 4 K)" used for H_1 (not shown); I_c(0) = 156 mA (p. 30, 32).

**Eq. (57)-(62), p. 32-33.** Φ0 = 2.0678e-7 G cm^2 ≈ 24 Oe x <a>; <a> ≈ 8.6e-9 cm^2; <a> = π <R>^2; "<R> ≈ 0.52368 x 10^-5 m"; <d> = 2<R> ≈ 1.0475 μm, "in excellent agreement" with SEM <d_m> ≈ 1.20 μm.

**v1 Fig. 26 (v1 p. 37; not in v2).** I_c/I_c0 against H, Cu20wt%Nb, T = 4 K, criterion V = 1e-7 V, I_c(0) = 156 mA, points every 5 Oe from 0 to 200 Oe, no error bars. Read values (± 0.02): 1.00 (0 Oe), 0.89 (5), 0.77 (10), 0.69 (15), 0.61 (20), 0.51 (25), 0.43 (30), 0.41 (35), 0.38 (40), 0.33 (45), 0.29 (50), then 0.02 (55), 0.10 (60), 0.10 (65), 0.07 (70-85), 0.04 (100), 0.08 (110), 0.02 (120), 0.08 (135), 0.02 (140), 0.07 (150), 0.02 (180), 0.06 (200). Vertical dotted guide lines are drawn at 40, 65, 89, 112 and 136 Oe. A solid line (model, exponent 1/2) decays smoothly, and a dotted line (exponent 2) has weak bumps at the guide lines but lies at about 0.12-0.23 where the data are at 0.02-0.10. Inset: M(H) at 4 K, H* ≈ H_c1J = 15 Oe, minimum of M near 350 Oe.

**v1 Figs 4-6 (v1 p. 9-10; not in v2).** SEM of Cu10wt%Nb-10-01 (Fig. 4, x6000, 2 μm bar): bright spheres of about 0.3-0.5 μm, widely separated. SEM of Cu20wt%Nb-11-02 (Fig. 6, x650, 20 μm bar of about 85 px; image about 190 x 140 μm): roughly 3 x 10^2 particles of 4-6 μm apparent diameter, centre spacing of order 10 μm, i.e. about 0.01 particles per μm^2 (visual count, ± 30 %), with random-looking positions and some dark rings. All three SEM images carry an overlay "Taxa de Resfriamento dT/dt ≅ 2800 °C/s".

**v1 Fig. 25 (v1 p. 34; not in v2).** H-T diagram of Cu20wt%Nb: H_c line from about 12 kOe at 4.4 K to near 0 at T_c(H=0) = 8.2 K; H_cJ line below 0.3 kOe with T_cJ(H=0) = 7.01 K; inset M(T) at 15 and 100 Oe.

## 4. Methods (as stated)

Samples (p. 3-6):
- Cu-x wt%Nb, x = 3, 5, 10, 15, 20 prepared "from materials with high purity" Cu "≈99.999%" and Nb "≈9.99%" [sic]; "more than 50" samples, two discussed (Table 1).
- Arc-furnace melting, then RF-furnace melting in "molten mass levitation configuration"; Nb migrates to the sample periphery ("cocoon effect", to be "reported elsewhere", ref. [16]).
- Cooling rate estimated as about 2800 K/s (Eq. 3, derivation not shown), drop time 0.3-0.5 s to a cooled Cu crucible.
- Final anneal in a resistive furnace: ramp 100 °C/h to 1100 °C, hold "one to two hours", cool at 250 °C/h (p. 6); the Conclusion says 48 hours near 1100 °C (p. 33).
- SEM (JEOL, backscatter, 30 kV); statistics on sample 11-02 reported only as three numbers (p. 6): d_m about 1.2 μm, D_m > 2.2 μm, grain density 1.785 grains/μm^2; "Nb grains ... smaller than 1 μm" (p. 5 figure note). EDS/EDX "will be showed elsewhere" (p. 6).
- Strips for physical measurements, "at least five times smaller" than the SEM pieces (p. 5).

Magnetic (p. 7-19):
- dc magnetization with SQUID (MPMS, "H_ext max = 70 kOe and 50 kOe", p. 33); ZFC/FC; ac susceptibility on a PPMS option, 75 Hz, h_exc = 5 Oe, dc fields 1, 2, 3, 5 Oe.
- Field direction relative to the strip, demagnetisation factor, SQUID scan length and background subtraction: not stated.

Transport (p. 19-24):
- PPMS, up to 90 kOe; R(T,H,θ) with ac excitation (frequency and amplitude not given); I-V curves; I_c from a V = 1e-7 V criterion; Hall sensor in series with the sample for field calibration (residual field 0.19 and 0.23 Oe; mean 0.21 Oe subtracted).
- Contact geometry (voltage-contact spacing), current direction relative to the strip, number of cooldowns, pulsed or dc current and sample heating: not stated. Fig. 14 vs Fig. 15 is described both as "ac" mode and (p. 23-24) as "completely ac and dc" in the I-V measurements.

Left unstated:
- Any uncertainty on T_c, T_cJ, H_c1, H_c1J, H_c2J, H_c2, I_c, J_c, ΔH or the SEM values.
- Criteria for reading H_c1J, H_c2J, H_c1, H_c2 and T_cJ from the curves.
- Field step sizes in the M(H) and I-V series.
- Sample demagnetisation corrections.
- Which sample, temperature and measurement each quoted I_c, J_c value belongs to.
- Any repeat measurement or second sample for the I_c(H) oscillation.
- Any I-V data for Cu10wt%Nb (the text quotes J_C for it).
- Fit procedure, free parameters and goodness-of-fit for Eq. 45/54/55.

## 5. Supplementary material

Supplied with v2: none. v1 (see the header) shows the SEM images, the Cu20wt%Nb phase diagram and the I_c(H) figure. The PDF contains a section headed "SUPPLEMENTARY MATERIAL" holding a note in Portuguese addressed to a co-author (it says the text turned out long, that the EDS and EDX curves would be put in supplementary information, and asks for the co-author's opinion). No supplementary items are supplied.

Referred to in the text and not available: the SEM images and the grain statistics ("Shown in Ref. [18]", "graph of Ref. [16]"); the I_c(H) oscillation figure ("Ref. [XX]", "figure 26"); the Cu20wt%Nb phase diagram ("Ref. [XX]", p. 30); "figure 19" and "graphs 15, 20, 21, 25"; magnet residual-field calibration data ("elsewhere or at the supplementary material section", p. 20); the statistical analysis of the SEM images ("additional information", p. 32); EDS/EDX; the "cocoon" data (ref. [16]).

## 6. Data and code availability

No data or code availability statement is given.

## 7. Headline claims

1. Magnetization and transport reveal a double superconducting transition depending on field and current (Abstract; p. 3; Figs 1-6, 14-15). Tier 2.
2. The two transitions are the intragranular T_c(H), T_c(0) = 8.2 K, and a lower T_cJ(H) from Josephson coupling between grains through Cu (Abstract; p. 3; Figs 1-8). Tier 2.
3. The critical current shows small oscillations of period about 24 Oe (Abstract; p. 30-32; the figure is not in the PDF). Tier 3.
4. The oscillations are attributed to quantum interference between coupled grains, with the period giving a junction diameter of 1.0475 μm in "excellent agreement" with SEM (Abstract; p. 32-33). Tier 3.
5. The samples are three-dimensional Josephson junction arrays of Nb grains in a Cu matrix (Title; Abstract last sentence). Tier 2.
6. The work addresses "quantum fluctuation" properties (Title; Abstract first sentence). Tier 3.

Further abstract and conclusion statements (flux-gradient suppression of the oscillations, description by the Rosenblatt effective-medium theory, characteristic fields, preparation route, "nanometric" grains, "unprecedented" oscillations, coherence-length and resistivity estimates) are registered in Phase 2 as non-headline claims.

## 8. Open questions

- Q-1 (p. 13, 30-32). Where is the I_c(H) figure with the 24 Oe oscillations and the fit, cited as "Ref. [XX]" and "figure 26"? Without it nothing shows the oscillations the Abstract reports.
- Q-2 (p. 24, Fig. 18 right). Does the visible I_c(H) at 0-16 Oe at 4 K decrease smoothly, and what do the other measured fields (up to about 200 Oe) show?
- Q-3 (p. 23 Fig. 17 vs p. 24 Fig. 18). Both are Cu20wt%Nb at 4.0 K and overlapping fields (about 2-20 Oe). Fig. 17 shows V reaching 0.1 μV near 35-40 mA with almost no field dependence; Fig. 18 shows I_c of about 0.10-0.16 A with clear field dependence. Are these the same sample, cooldown and contacts?
- Q-4 (p. 5). Are the Table 1 masses (0.0270 g, 0.0210 g) consistent with the listed dimensions? The listed volumes give densities of about 22.5 and 26 g/cm^3 (Cu 8.96, Nb 8.57 g/cm^3).
- Q-5 (p. 6, 33, 5). The mean grain diameter is given as > 2.2 μm (p. 6), about 1.0475 μm (Conclusion p. 33) and "smaller than 1 μm" (SEM note, p. 5); the title says "nano". Which is it, and how do a grain density of 1.785 per μm^2 (centre spacing about 0.75 μm) and a gap of 1.2 μm fit with D > 2.2 μm?
- Q-6 (p. 27 Eq. 32-33). The values 7.31-7.64 K are used as "T_cJ^{MxT}" for 15-150 Oe, but the text on p. 12 and Figs 3-6 give 7.31-7.64 K as T_c(H) of the ac data (1-5 Oe), and Figs 1-2 give T_cJ of 6.5-7.0 K for 15-150 Oe. Which values enter E_J^{MxT}?
- Q-7 (p. 13-14, Figs 7-8 vs 1-2). Fig. 7 shows the H_c(T) line reaching zero field near 6.2 K, and Fig. 8 shows H_cJ(T) of 0-20 Oe between about 5.1 and 5.7 K, while Figs 1-2 show T_c about 7.4 K and T_cJ = 6.5-7.0 K at 15-150 Oe for the same sample. How are the points of the phase diagram defined?
- Q-8 (p. 16-17, Figs 9, 11-13). On what criterion are H_c1 = 400.03 Oe, H_c1J = 99.93 Oe and H_c2J = 199.25 Oe read from loops whose point spacing is of order 20-40 Oe, and with what uncertainty? Why are the values given to 0.01 Oe?
- Q-9 (p. 16). Fig. 12 is labelled Cu20wt%Nb in the panel and Cu10wt%Nb in the caption. Fig. 9 is plotted against an axis printed in kOe (0 to 300) while the labelled features are at 100-200 Oe. Which is correct?
- Q-10 (p. 16, p. 31). H_c1J is 3.61 Oe at 3 K (Cu10wt%Nb), 99.93 Oe at 2 K (Cu20wt%Nb) and 15 Oe at 4 K (Cu20wt%Nb, the inset not shown). Is this variation intended, and what is the temperature dependence?
- Q-11 (p. 18). How does Eq. 13 give 187.5 Å, and Eq. 14 give 1248 Å, from the stated inputs? Why does Eq. 12 carry the factor (1 - T/T_c) together with H_c2(T)?
- Q-12 (p. 17). "1430 Å ... is 21 Å greater than the coherence length from bulk pure Nb": 1430 - 1220 = 210 Å, and 1220 Å is for the sample's T_c, not for pure Nb.
- Q-13 (p. 21). Is the R about 1.56e-4 Ω in Figs 14-15 the normal-state resistance (above T_c)? The Conclusion lists it as a result next to ρ ≈ 1e-24 Ω cm "for the resistivity".
- Q-14 (p. 21-22). Eq. 20 uses L = 0.20 cm and A = 0.01 x 0.40 cm^2 for a strip of l x w x t = 0.40 x 0.20 x 0.01 cm; should L be 0.40 cm and A = 0.20 x 0.01 cm^2? As printed the arithmetic gives 5e-23, not 5e-24 Ω.
- Q-15 (p. 22). Eq. 25 is a linearisation for small f; at f = 0.2 the full Maxwell expression gives (1-f)/(1+2f) = 0.57, not 0.4. Is the comparison of a normal-state alloy resistivity (8.48e-10 Ω cm) with the 1e-24 Ω cm bound for the superconducting state meaningful?
- Q-16 (p. 24). The text quotes J_C for Cu10wt%Nb (152.5 A/cm^2 at 4 K) but all I-V figures are labelled Cu20wt%Nb. J_C = 406 A/cm^2 at 2 K for Cu20wt%Nb implies I_c about 0.8 A for A = 0.002 cm^2, while Fig. 16 reaches about 0.18 A. Which curves give these values?
- Q-17 (p. 24). A Hall sensor "connected in series" with the sample carries the full transport current; what current does it carry up to 0.18 A, how does the transport current affect its reading, and what is its calibration uncertainty?
- Q-18 (p. 27). Eq. 31 sets E_J ≈ k_B T_cJ while Eq. 30 gives E_J = Φ0 I_J / 2π; what single-junction I_J does that imply, and is it compatible with the measured I_c(0) = 156 mA and the number of junctions?
- Q-19 (p. 30-32). Which value of H_1 enters Eq. 45-55 (H_c1J = 99.93 Oe, H_cJ = 15 Oe, or other)? With R/λ = 1.5 and H_1 = 15 Oe the period 2π/ζ is about 23 Oe; with ζ = 0.065 as printed it would be about 97 Oe. Is the 24 Oe period an input or an output of the fit?
- Q-20 (p. 31). λ_j ≈ 0.06 cm (0.6 mm) is derived from R/λ_j ≈ 1.5 with R = 0.1 cm; it is not tested against an independent estimate.
- Q-21 (p. 32). Why is the exponent changed from 1/2 (Eq. 54) to 2 (Eq. 55), and is the 24 Oe period read from the modified expression only?
- Q-22 (p. 33). Eq. 61 prints <R> ≈ 0.52368e-5 m; the value consistent with <d> = 1.0475 μm is 0.52368e-6 m (5.2368e-5 cm).
- Q-23 (p. 33). <d> from the period is the diameter of a circular contact area; <d_m> from SEM is the distance between grains. Are they the same quantity?
- Q-24 (p. 4-6 vs 33). Annealing is "one to two hours" at 1100 °C (p. 6) or "48 hours" (p. 33); 1100 °C is above the quoted Cu melting point of 1083 °C.
- Q-25 (p. 3, 29). The ref. [1] (Kamerlingh Onnes, 1911 and 1922) is cited for T_c of Nb = (9.25 ± 2.02) K. Is that a plausible source for this value, and why "± 2.02 K"?
- Q-26 (p. 2, 29, 31). Ref. [18] (a fuel-cell anode paper) is cited for intrinsic Josephson effect in layered perovskites and appears as "Shown in Ref. [18]" under photos and SEM images. Ref. [47] (Bean and Livingston, surface barrier) is cited for the Bean critical-state model.
- Q-27 (p. 34). The Final Remarks section says the I_c measurements were not initially intended and that the model is "quite complete"; is the comparison with Rosenblatt's model the first test of the model's predictions against the data (no parameter free of choice)?
- Q-28 (p. 34). The "SUPPLEMENTARY MATERIAL" section is a draft note to a co-author. It contains no instruction to a reviewer or an AI system; it is noted here as a draft remnant.
- Q-29 (p. 7-8). From U ≫ Δ the paper concludes that "imperfections ... grain boundaries, dislocations ... have no impact whatsoever on the consistency of superconductivity in the samples". Does that follow, given that the paper's own double transition is attributed to weak links?
- Q-30 (Title, Abstract). What measurement addresses "quantum fluctuations"? The paper discusses charging effects only to exclude them (p. 25) and the only energy comparison is classical (k_B T = E_J).
- Q-31 (p. 2-3, 35). Ref. [22] (a thesis) is in the list but is not cited in the text, and the Introduction contains a stray equation fragment about E_J and Eq. (27) and (29) mid-sentence (p. 3). Several locations are unfilled placeholders ("Ref. [XX]", "values ??"). Are further references or figures missing?
