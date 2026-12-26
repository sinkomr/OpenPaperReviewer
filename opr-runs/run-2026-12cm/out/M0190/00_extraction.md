# 00 Extraction

## 1. Bibliographic header

- Title: Nanoscale quality-factor collapse and avoided-crossing phonon conversion at a van der Waals step
- Authors (as printed): Yichao Zhang, Swarit Ahmed Shadman, David J. Flannigan
- Server and identifier: arXiv:2612.21089v1 [cond-mat.mtrl-sci], submitted 13 Dec 2026. Publicly available.
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2612.21089v1) when read in this run; no ancillary files listed. No published version located.
- Version reviewed: v1 (40 pages, main text plus supplement in one PDF).

## 2. Abstract (verbatim; line breaks removed). The arXiv listing abstract agrees in content.

Atomic and multilayer surface steps interrupt every two-dimensional van der Waals crystal, yet whether an individual step drains nanomechanical cavity coherence or converts gigahertz vibrational modes remains unknown. Using polarization-selective, multi-tilt four-dimensional ultrafast electron microscopy across a 16-layer (9.8-nanometer) step in freestanding hexagonal molybdenum disulfide (2H-MoS2), we uncover a nanoscale radiative damping and mode-conversion mechanism. First, local thickness-breathing cavity quality factors plunge by nearly 80% approaching the step despite freestanding suspension in vacuum. Second, tilting onto the [0001] zone axis extinguishes vertical breathing contrast and directly images directional 6.7-kilometer-per-second in-plane Lamb wavepackets frequency-locked across both terraces; elastodynamic modeling shows that unbalanced cross-plane Poisson stress at the step converts trapped vertical modes across an avoided crossing into guided waves, closely reproducing the qualityfactor collapse. Third, step-edge frequency softening extends fivefold to sixfold beyond welded SaintVenant limits, revealing an order-of-magnitude softer boundary-layer interlayer shear compliance.

## 3. Figures, tables, equations

| Item (page) | What it shows | Values used later |
|---|---|---|
| Fig. 1 (p5) | Tilt schematic, BF images at 29°, 19°, 0°, frequency map, ROIs | 43L 26.4 nm, 59L 36.3 nm |
| Fig. 2A (p7) | Two 59L strip waveforms | 579 nm Q = 127; 39 nm Q = 16.8 |
| Fig. 2B,C (p7) | Q(d) and decay rate per strip, 29° | 59L Γ ≈ 3–4 ns⁻¹ at 200–400 nm, ≈ 2 ns⁻¹ beyond 430 nm (read from panel C, ± 0.5 ns⁻¹) |
| Fig. 2D (p7) | Binned Q(d), five scan/terrace sets | 29° 59L ≈ 24, 30, 37, 42, then ≈ 90 beyond 480 nm; increased-mag 59L ≈ 32, 69, 57, 65, 57, 47, 53 (read, ± 10 %) |
| Fig. 3A,B (p9) | [0001] space–time maps, 25–52 GHz | 6.71 km/s line is a calculated overlay; 59L fronts visible to ≈ 1000 nm, 43L to ≈ 350–400 nm |
| Fig. 3C,D (p9) | Forward 2D-FFT with calculated S0, S1 | 59L peak (k = 0.0346 rad/nm, 42–43 GHz); window FWHM 7.2 GHz, 0.0041 rad/nm |
| Eq. 1 (p9) | k* = 2πf/vS0 | 0.0405 rad/nm on 59L |
| Fig. 4 (p12), Eq. 2 | Frequency centroids, exponential fits, modulus inversion | δ1 = 76.2 ± 41.7, δ2 = 89.9 ± 42.7 nm; Ceff44 0.69, 0.94 GPa; welded 13.1, 18.0 nm |
| Fig. 5 (p14) | Lossless 2D FDTD, 59L | plotted flat-plate "Q" ≈ 470; stepped near-step ≈ 50; recovery by ≈ 300–400 nm; flux 11.6–21.0 % |
| Table 1 (p14–15) | Summary | Q 146.6→34.0, 69.5→14.0; ΔΓ 4.19, 7.59 ns⁻¹; 19° frequencies 57.43, 41.82 GHz |
| Eq. 3 (p15) | Q⁻¹ = Q∞⁻¹ + Qstep⁻¹ | |
| Fig. S1 (S3) | Registration shifts and their spectra; uncropped 43L profile | smoothed Δx still ≈ 3 nm amplitude near 31 GHz, ≈ 1.8 nm near 45 GHz (panel B, ± 0.3 nm) |
| Table S1 (S4) | Seven scans | per-scan Q changes −32 % to −91 % |
| Fig. S2 (S5–S6) | Kernel; variable-C44 fit | |
| Figs. S3, S4, Tables S2, S3 (S8–S10) | Synthetic controls, 17 variants | welded-truth recovery 18.8 ± 4.1 and 26.0 ± 3.6 nm; variants 57.3–95.7 and 30.1–95.9 nm |
| Fig. S5 (S11) | Sequential vs randomized profiles; wide-band map | |
| Fig. S6 (S13) | Dispersion, group speed, FDTD spectrum | FDTD forward spectrum peaks ≈ 33–35 GHz on S0 and 50–55 GHz on S1; no power near 43 GHz |
| Fig. S7, Table S4 (S15) | Sliding windows | δ2 from 8 to ≈ 200 nm across window centres |

## 4. Methods

- Sample (p17): one freestanding exfoliated 2H-MoS2 crystal on a 2000-mesh Cu grid, one step ("Step A"), 43 ± 1 and 59 ± 1 layers, thickness from Ref. 20. All results come from this one step.
- 4D-UEM (p17): 200 kV; 515 nm pump, 120 µm spot, absorbed 1.4 mJ/cm²; 20 kHz; about 1 ps probe.
- Seven scans (p17, Table S1): one primary sequential 29°, two randomized 29°, two increased-magnification 29°, one 19°, one [0001].
- Processing (p17–19, S2): despiking; phase-correlation drift shifts, Gaussian-smoothed in acquisition order (σ = 6 steps); SVD demodulation per strip; damped-cosine fits over 14–215 ps; inverse-variance binning; exponential fit; moving-block bootstrap (block 4 strips, 1000 replicates).
- Theory and simulation: 28-node Chebyshev Rayleigh–Lamb; 2D Virieux FDTD (3.0 nm × 0.615 nm, 0.025 ps).
- Elastic constants: C11 = 238, C13 = 23, C33 = 52.0, C44 = 19.0 GPa, ρ = 5.06 g/cm³ (Ref. 10).

Not stated: acquisition dates relative to Ref. 20 and whether any scan was analysed there; specimen temperature; how the sequential primary scan was chosen; the fluence in each session; the registration smoothing's effect on fitted Q and frequency; the FDTD estimator plotted in Fig. 5D in full.

## 5. Supplementary material

Supplied in the PDF: sections S1–S6, figs. S1–S7, tables S1–S4. Not available: Movies S1, S2 and Data S1 (scripts), stated as staged for release on publication; no arXiv ancillary files.

## 6. Data and code availability

Data, movies and scripts "staged for open public release" in DRUM "upon publication and are available from the corresponding author upon request" (p23).

## 7. Headline claims

1. Q falls by nearly 80 % approaching the step (abstract; tier 2).
2. A nanoscale radiative damping and mode-conversion mechanism is found (abstract; tier 3).
3. Zone-axis tilt isolates directional in-plane waves launched at the step (abstract; tier 2).
4. 6.7 km/s Lamb wavepackets frequency-locked across both terraces (abstract; tier 2).
5. Conversion of vertical modes across an avoided crossing into guided waves (title, abstract; tier 3).
6. The model closely reproduces the Q collapse (abstract; tier 2).
7. Softening extends fivefold to sixfold beyond welded Saint-Venant limits (abstract; tier 3).
8. This reveals an order-of-magnitude softer boundary-layer shear compliance (abstract; tier 3).

## 8. Open questions

- Q-1 (p7, p14): Does the lossless model's added decay rate match the measured 7.6 ns⁻¹?
- Q-2 (p7, p14): Why is measured excess damping present at 200–400 nm on 59L where the model shows almost none?
- Q-3 (p9, S13): Can a 43 GHz packet on 59L travel at 6.7 km/s on the paper's own dispersion?
- Q-4 (p9, S13): Why does the FDTD spectrum have no power at the observed 43 GHz?
- Q-5 (p11, S5): What mechanism in the model turns a lower C44 into a frequency red-shift?
- Q-6 (p15, S3): Why do interior frequencies differ by 1.4–2.6 GHz between 29° and 19°?
- Q-7 (p16, S3): Why does the 250–300 nm design rule use the frequency length and not the damping length?
- Q-8 (S2–S3): What does the drift smoothing leave in the 30–45 GHz band, and what does it do to the fits?
- Q-9 (p17): Are the 29° data the same as those of Ref. 20?
- Q-10 (p4): Is Ref. 19 an all-optical measurement, and is Ref. 50 vibrational EELS?
- No text addressed to a reviewer or AI system was found. The acknowledgments state that AI tools helped with scripts, consistency checking and editing.
