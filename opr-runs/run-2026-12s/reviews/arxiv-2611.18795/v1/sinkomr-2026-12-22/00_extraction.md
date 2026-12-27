# 00 Extraction

## 1. Bibliographic header

- Title: Lower Bound of Thermal Conductivity in Graphene
- Authors as printed: Yan Gao, Yafei Ding, Hongbin Xu, Zhaoxuan Tang, Fuqing Duan, Wenmei Luo, Zhensheng Zhang, Xiaohang Zhang, Guimei Zhu, Yahui Xue, Baowen Li
- Server: arXiv, cond-mat.mtrl-sci, arXiv:2611.18795v1 (13 Nov 2026). Public. 24 pages, Supporting Information included.
- Notices: the arXiv abstract page (fetched this run) shows no withdrawal or replacement notice and no journal reference.

## 2. Abstract (verbatim)

"The intrinsic thermal conductivity (κ) of graphene remains highly controversial because of physical and metrological complexities. Although the thermal bridge method enables reliable measurements, sample fabrication remains challenging. Here, we develop a highly efficient patterning and transfer technique to systematically fabricate and characterize suspended bilayer graphene (BLG) thermal bridges with lengths of 1–30 μm. Suspended BLG with unavoidable polymer residues exhibits length-independent thermal conductivity of ~570 W/(m·K) at room temperature, remaining nearly constant from 250 to 350 K and robust to rigorous surface cleaning and amorphous silicon nitride substrates. Homogeneous non-equilibrium molecular dynamics (HNEMD) simulations show that amorphous carbon coverage of only ~0.01 monolayer is sufficient to suppress out-of-plane flexural acoustic (ZA) phonons. These findings challenge the prevailing view that rigid substrates suppress ZA phonons more strongly than surface contamination and identify a robust lower bound of κ governed by amorphous surface scattering. This lower bound reflects heat conduction in graphene under realistic device conditions and provides a reference for fundamental phonon transport studies and the integration of graphene into thermal-management applications in electronic devices and chips."

## 3. Figures, tables, equations

- Fig. 1 (p3): fabrication scheme; optical/SEM images; Raman with four-Lorentzian 2D fit. g–n: SEM of samples 2, 5, 7, 10, 15, 20, 25, 30 µm, width 4 µm.
- Fig. 2 (p5): a bridge schematic; b–d R_total vs L at 30, 150, 300 K (one point per sample; error bars SD of three repeats); e κ(T); f R_c(T).
  - 300 K (d): about 28 points at L = 1–30.5 µm; intercept ≈ 0.21 ± 0.02 ×10^7 K/W; slope ≈ 0.064 ± 0.001 ×10^7 K/W/µm. At L = 15 µm points span 1.13–1.29 ×10^7.
  - 30 K (b): at L = 15 µm points span ≈ 9 to 120 ×10^7 K/W; at L = 10 µm ≈ 47 to 200.
  - e: κ ≈ 550 (240 K), 567 (255 K), ≈575 (270–330 K), 568 (345 K), 557 (360 K), ±5.
  - Text (p4): κ(300 K) = 572.7±10.3 W/(m·K); R_c = 2.05±0.13×10^6 K/W; R_total(10 µm) = 8.47±0.15×10^6 K/W; R_c share ~24%.
- Fig. 3 (p6): a,b SEM before/after 3 mW vacuum laser; c G(T) of S1–S4 before/after H2/Ar, CO2, vacuum laser, air laser (sample lengths not given); d PPC-transferred; e SiNx-supported; f κ(300 K) bars; g,h TEM; i EELS.
  - c, ≈303 K, ×10^-7 W/K, ±0.02: S2 1.66 before, 1.53 after CO2; S4 1.68 before, 1.61 after air laser; S3 0.66/0.66; S1 1.15 after H2/Ar (before hidden). S1 before/after H2/Ar: 122 K 0.42/0.31; 152 K 0.64/0.57; 182 K 0.82/0.75; 212 K 0.97/0.92; 272 K 1.09/1.03.
  - f, W/(m·K): PMMA 950K 577±16; PMMA 50K 597±25; laser cleaned 573±4; PPC 635±15; substrate 630±25 (reading ±5).
- Fig. 4 (p8): MD. a models; b corrected κ(θ) with fit κ/κ0 = −0.17 − 0.1 ln(θ+10^-7); c in/out-of-plane fractions; d PDOS; e G(ω); f κ(ω); g MFP.
  - b: ≈1990, 1050, 690, 590, 630±70, 635±30 at θ = 0, 0.001, 0.005, 0.01, 0.04, 0.07 ML.
  - c: out-of-plane ≈50, 37, 27, 24, 19, 23 %.
  - g: clean MFP reaches ≈3000 nm at ω→0.
- Eq. 1–6 (p11–12): HNEMD, force-error correction 1/κ = 1/κ0 + ασ_tot (Eq. 2), σ_tot² = σ_lan² + σ_NEP² (Eq. 3), NEMD, PDOS, MFP. Correction factor 1.55 from the 0.01 ML model applied to all coverages.
- Fig. S1 (p17): Raman at three positions. Fig. S2 (p18): R_total(L) at 30–360 K; caption states R² > 0.95 at 90 K and above. Fig. S3 (p18): Raman before/after cleaning; broad D band after H2/Ar and CO2. Fig. S4 (p19): one SiNx-supported device, bare SiNx, circuit; Eqs. S1–S5 (p20).
- Fig. S5 (p20): uncorrected κ ≈ 1280, 670, 440, 380, 405, 410. Fig. S6 (p21): 1/κ (m K/W) ≈ 0.00300, 0.00324, 0.00376 at σ_tot ≈ 113, 142, 181 meV/Å; intercept ≈ 0.0019.
- Eqs. S6–S17 (p21–24): noise, radiation, gas conduction, error budget (ΔW/W = 0.0122, Δh/h = 0, h = 0.68 nm).

## 4. Methods

- Devices (p9–10): two SiNx islands on six beams each, Pt serpentines; 150 nm SiO2 + 300 nm SiNx.
- Graphene (p10): exfoliated natural graphite; EBL-patterned PMMA mask, O2 RIE; PMMA 950K (default), 50K or PPC carrier; PDMS stamp, water delamination; acetone 55 °C 60 min, IPA, CO2 critical-point drying.
- Measurement (p10): <10^-5 mbar; DC 15 µA on heater; AC 0.5 µA ~2 kHz; R_total = (ΔT_h² − ΔT_s²)/(Q ΔT_s); κ and R_c from the slope and intercept of R_total(L).
- Cleaning (p11): H2/Ar 400 °C 4 h; CO2 500 °C 2 h; 532 nm laser 3 mW 300 s vacuum; 12 mW 240 s air. TEM/EELS on separate membrane-supported specimens.
- MD (p11–12): GPUMD, NEP trained on optB88-vdW data (RMSE 14.6 meV/atom, 101.5 meV/Å); Bernal BLG, h = 0.68 nm, 1.1% 13C; HNEMD 26.6×26.9 nm², NEMD 26.6×53.9 nm²; F_e = 0.1 µm^-1; 4 runs.
- Sample lists: abstract "lengths of 1–30 μm"; results "about 30 BLG samples" (p4), Fig. S2 all PMMA-assisted; cleaning: four samples S1–S4 (Fig. 3c); Fig. 3f five categories with no sample counts; one supported device (Fig. S4).
- Left unstated: lengths of S1–S4 and of the PMMA 50K, PPC and supported samples; number of samples per Fig. 3f bar; raw R_total and R_bare of the supported device and the R_c used for it; TCR calibration uncertainty; lead-heating term in Q; whether SEM imaging preceded thermal measurement; exclusion of failed devices; residue coverage.

## 5. Supplementary material

Included in the PDF (Figs. S1–S6, sections 1–3). Nothing referred to is missing. No arXiv ancillary files.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Suspended BLG bridges, 1–30 µm, fabricated and characterized | abstract 3 | 1 |
| H2 | κ length-independent | abstract 4 | 2 |
| H3 | κ ≈ 570 W/(m·K) at room temperature | abstract 4, conclusions | 2 |
| H4 | nearly constant 250–350 K | abstract 4 | 1 |
| H5 | robust to rigorous surface cleaning | abstract 4 | 2 |
| H6 | robust to amorphous SiNx substrates | abstract 4 | 2 |
| H7 | ~0.01 ML a-C suppresses ZA phonons (MD) | abstract 5 | 2 |
| H8 | challenges view that substrates suppress ZA more than contamination | abstract 6 | 3 |
| H9 | robust lower bound of κ | title, abstract 6 | 3 |
| H10 | reflects realistic device conditions; reference | abstract 7 | 2 |

## 8. Open questions

- Q-1 (p6): Do Fig. 3c's annealed samples really show "no significant changes"?
- Q-2 (p19): How was R_c fixed for the supported device, and is Eq. S1 the right circuit for a monolithic SiNx bridge?
- Q-3 (p12): Why is one multiplicative factor used when Eq. 2 is additive in 1/κ?
- Q-4 (p8): Does the printed log fit return κ/κ0 = 1 at θ = 0?
- Q-5 (p21): Why does Eq. S10 use the DC current as the AC excitation current?
- Q-6 (p5): Is there any residue-free reference sample?
- Q-7 (p6): Were SEM images (possible electron-beam carbon deposition) taken before thermal measurement?
- Q-8 (p2): Does the quoted 200–300 lower end of the literature range match ref. 7?
- Q-9 (p7,p8): Does "~70% reduction" and "585" depend on the correction?
- Q-10 (p9): Is prior work on residue-bearing BLG fully reported?

No text addressed to a reviewer or AI system was found.
