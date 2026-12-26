# Phase 0: Extraction

## Bibliographic header

- Title: Electron Wavefronts Capture Nanoscale Movies of Hypersound at Surfaces
- Authors (as printed): Johannes Otto, Leon Brauns, Benjamin Schröder, Claus Ropers
- Server and identifier: arXiv:2610.32419 [cond-mat.mtrl-sci], version v1, submitted 23 Oct 2026. https://arxiv.org/abs/2610.32419v1
- Public: yes. Notices on the listing: none found (no withdrawal or replacement; v1 only).
- Scope: experimental (ultrafast LEEM measurements); in scope for the batch.
- Text addressed to a reviewer or AI system: none found.

## Abstract (verbatim)

"Acoustic waves transport mechanical energy and elastic strain through solids, with material composition and shape governing their propagation. In the gigahertz hypersound regime [1], acoustic wavelengths reach tens to hundreds of nanometres, comparable to nanoscale device dimensions. Harnessing these waves underpins high-frequency signal processing [2], sensing [3,4], electromagnetic coupling [5,6] and quantum control [7,8]. Acoustic metrology probes elastic modes and internal interfaces [9–11]. Yet directly imaging how nanoscale acoustic waves interact with local structure remains challenging, requiring picometre displacement sensitivity combined with high spatiotemporal resolution. Here we demonstrate full-field imaging of laser-induced hypersound at surfaces using reflected electron wavefronts. We introduce ultrafast low-energy electron microscopy (ULEEM), exploiting the intrinsic surface sensitivity of few-electronvolt electrons. Coherent electron pulses down to femtosecond durations reflect from the topmost atomic layers, imprinting the evolving surface profile onto their wavefronts. Defocus converts phase variations into image contrast. In a thin van der Waals material, we image the thermoelastic generation and propagation of picometre-amplitude acoustic waves. Measured dispersion relations, interpreted through elastodynamic modelling, distinguish substrate-supported and locally detached regions, revealing how interfacial contact shapes propagation. Delayed wave emission reveals scattering at buried mechanical defects. Our results establish electron-wavefront imaging of nanoscale surface dynamics, enabling the exploration of ultrafast energy transport, structural transformations and coupled mechanical, electronic and magnetic phenomena."

The listing abstract matches apart from the citation markers.

## Figures, tables and equations

- Unnumbered eq. (p. 2): phi(r) = 4 pi h(r)/lambda0; lambda0 = 3.88 Å at 10 eV; "a small displacement of only 1 Å results in a phase shift of approximately π".
- Fig. 1 (p. 3): instrument schematic; phase map and height map (colour scale about -4 to +4 pm, read off).
- Eq. (1) (p. 3): I(r, dz) ∝ dz (lambda/lambda0) ∇²h; lambda = 10.0 pm.
- Fig. 2 (p. 4): static crack, focus series at 6 eV. a in focus and dz = -45 µm; b line profiles dz = +18 to -45 µm; c Fourier maps; d transfer function (peak about 3.7 % near q = 8 µm^-1 at -45 µm, about 9 % near 21 µm^-1 at -18 µm, read off ± 0.3 %); e forward model. Text: q_m = 8.1 µm^-1, contrast 4.3 %, amplitude "approximately 35 pm".
- Fig. 3 (p. 5): a SEM; b ULEEM image 10.8 eV; c defocused image and mean intensity (minimum about -7.4 ± 0.3 % near 25 ps, -6.3 % at 0 ps, -4.3 % near 900 ps, read off); d frames 65-215 ps.
- Fig. 4 (p. 6): a supported 70 nm, space-time data and simulation; b second edge region and free-standing 90 nm simulation; c, d simulated deformation x100 at 170 ps (scale bar 100 nm); e, f dispersion maps with semi-analytical lines. Text: fast 18 GHz, 4.7 km/s; slow about 8 GHz, v_ph 1.4, v_gr 1.2 km/s; contrast 20 %; breathing mode "close to 13 GHz".
- Fig. 5 (p. 7): a overview; b delayed V-shaped wave, with simulation of a cavity; c schematic; d elongated region, standing response about 20 GHz (colour scale ±5 %).
- Extended Data Fig. 1 (p. 16): a layout; b LEED; c, e CW dark field, resolution 12.4(9) nm FWHM; d spot widths 0.06 and 0.10 Å^-1, energy width 1.13 eV; f NC to IC transition with 250 fs pulses, response below 0.7(1) ps.
- Extended Data Fig. 2 (p. 17): a AFM (60-75 nm colour scale), "used to determine the local flake thickness in the supported region"; b data and simulation at 100 nm from the edge. Right panel (free-standing), read off ± 1 %: data about -5 % from 0-60 ps while the simulation is about +6 %; near 400-480 ps data 0 to +6 %, simulation about -4 to 0 %.
- Supplementary Table 1 (p. S1): settings. 156D02 16.20 mJ/cm2, 164D04 13.63, 164D06 9.19, 165D01 9.32 (Figs. 4a,e and 5; 10.3 eV; 6.40 ps), 150D05 13.62 (Fig. 4b,f; 15.1 eV; 5.03 ps), 150D20 8.82 (Ext. Fig. 1f). No defocus values listed.
- Supplementary Tables 2-4 (pp. S3-S4): TaS2 C = (178, 30, 11, -5, 39, 10) GPa (C11, C12, C13, C14, C33, C44), rho 6860 kg/m3, Cp 313 J/(kg K), alpha (12,12,11)e-6 /K; Si E 170 GPa, nu 0.28; geometries (cavity 30 nm x 2 nm).

## Methods

- Sample: 1T-TaS2 (HQ Graphene) exfoliated on Si(100) with native oxide, annealed at about 450 K (p. 12).
- Instrument: modified commercial LEEM, W(100) Schottky tip, 515 nm photoemission, 15 keV column, 610 kHz, pump 1030 nm, p-polarised, 70°, short-axis 1/e² diameter about 45 µm, pulses 0.2-7.8 ps, 5e-10 mbar (p. 12).
- Forward model: 1D Fourier optics with Gaussian angle and energy spread (pp. 12-13); sigma_alpha = 0.60 mrad (rounded up from 0.54), sigma_E about 0.5 eV; defocus 44.6(64) µm per 0.001 focus unit (p. S2).
- Data: series registered and averaged, detector background subtracted, Debye-Waller correction by frame mean "Unless stated otherwise"; normalisation by the t>0 mean per pixel; Kaiser window beta 3, factor 1.5 (pp. 13-14).
- Simulations: COMSOL 6.3, 2D plane strain, heat and elasticity, no losses; dispersion from Dispersion Calculator v3.2 (p. 14). Absorption depth 50 nm used against 23.5 nm from ellipsometry; R = 0.23; defocus -50 µm; fluence 8.91 (supported) and 2.61 mJ/cm2 (free-standing, experimental 13.62, "likely resulting from pump-laser misalignment") (p. S4).

Samples: "one 1T-TaS2 flake on a single specimen" for Figs. 2-5 (p. 15). Abstract: "a thin van der Waals material". Extended Data Fig. 1c is Si(100).

Left unstated: thickness measurement for the 90 nm region; defocus used for each movie; number of averaged series, acquisition time and dose; electrons per pulse; pixel size and noise floor; uncertainty of velocities and frequencies; base temperature during pumping.

## Supplementary material

Supplied in the PDF (pp. S1-S5) and as eight ancillary videos (fig2a, 3b, 3cd, 4a, 4b, 5a, 5b, 5d), all downloaded in this run and viewed as frame sheets; fig4a and fig4b were also measured frame by frame. No referenced item is missing.

## Data and code availability

Data "available from the corresponding author upon request"; no code statement.

## Headline claims

| Claim | Location | Tier |
|---|---|---|
| Full-field imaging of laser-induced hypersound with reflected electrons (ULEEM) | Abstract; Sec. 2 | 2 |
| Imaged waves are of picometre amplitude | Abstract; Sec. 3 | 3 |
| Nanometre and picosecond resolution in this imaging | Abstract; Sec. 3 | 2 |
| Generation and propagation are thermoelastic | Abstract; Sec. 2 | 2 |
| Dispersion distinguishes supported from detached regions | Abstract; Sec. 2 | 2 |
| Delayed emission reveals buried mechanical defects | Abstract; Sec. 2 | 2 |
| The results establish the technique | Abstract | 1 |

## Open questions

- Q-1 Do the pump fluences drive the 1T-TaS2 flake through CDW transitions, and does the model include that? (p. 14, S1)
- Q-2 What measurement gives the 90 nm thickness of the second region? (p. 6, p. 17)
- Q-3 Why does the free-standing simulation differ in sign from the data in the first 60 ps? (p. 17)
- Q-4 What displacement amplitude do the imaged waves have? (abstract, Fig. 4c)
- Q-5 What is the spatial resolution in pulsed, defocused operation? (p. 16)
- Q-6 How large are the uncertainties on velocities, frequencies and the 35 pm? (pp. 4-5)
- Q-7 How is a depression consistent with a region lifted from the substrate? (pp. 7-8)
- Q-8 Eq. (1) omits the constant term and the sign of Supplementary Eq. (4). (pp. 3, S2)
- Q-9 Which defocus was used in each measurement? (p. S1)
