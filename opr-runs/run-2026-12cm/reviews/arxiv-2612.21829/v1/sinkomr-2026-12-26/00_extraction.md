# Phase 0: Extraction

## 1. Bibliographic header

- Title: Superresolution Interferometric Tracking Distinguishes Environment-Driven and Intrinsic Photodegradation in 2D Perovskites
- Authors: Enrique Arévalo Rodríguez, Zara Gouw, Ferry Prins
- Server: arXiv, cond-mat.mtrl-sci. Identifier arXiv:2612.21829v1, submitted 14 December 2026. Publicly available.
- Notices: none seen on the listing page https://arxiv.org/abs/2612.21829v1 (no comment, journal reference, withdrawal or ancillary files).

## 2. Abstract

"Light-induced degradation is a major barrier to the commercialization of metal halide perovskites, yet its kinetics are hard to isolate because the standard readout, photoluminescence (PL) imaging, requires above-bandgap excitation that itself drives degradation. Here we use interferometric scattering (iSCAT) microscopy, which relies on a below-bandgap probe, together with simultaneous PL to track degradation fronts in (PEA)2 PbI4 flakes with superresolution precision. Under uniform 385 nm illumination, degradation advances from the flake edges at 80–100 nm/s and slows to below 50 nm/s as the front progresses, a behavior captured by a Deal–Grove model of oxidation limited by transport through the degraded layer. Away from the edges, a focused 405 nm laser induces a different behavior: a fast, power-dependent initial stage near the laser spot, followed by a slow (∼1–3 nm/s), linear and anisotropic expansion of the degraded region, which we attribute to defect-assisted degradation. Edges of PMMA-encapsulated flakes also show linear propagation at 1–10 nm/s, matching the slow interior stage and an over an order of magnitude below air-exposed edges. These results show that exposure to the atmosphere sets the degradation dynamics at flake edges, and they establish iSCAT as a spatially resolved probe of degradation kinetics that complements PL."

The listing abstract reads the same, without the final full stop.

## 3. Figures, tables, equations

- **Fig. 1 (p. 4).** PL (a) and iSCAT (b) frames at 0, 50, 150 s with detected edges; 2 µm bar. PL at 150 s shows dark patches inside the emissive area.
- **Fig. 2 (p. 6).** (a) edge displacement to 224 s, one flake, with Deal-Grove and √t fits; iSCAT ≈ 9.1 µm and PL ≈ 7.1 µm at 220 s (±0.2). (b) running speed from 10 s: ≈ 110 nm/s at start, mostly 20-40 nm/s after 75 s; negative excursions (≈ -55 nm/s iSCAT, ≈ -40 nm/s PL).
- **Fig. 3 (p. 7).** (a) iSCAT frames of the laser experiment; (b) displacement along 4 directions from 15 s; (c) 120° radius with two-step fit (v_f = 35, v_s = 0.5 nm/s, t_c = 7.2 s) and Deal-Grove; insets t_c ≈ 25, 7.2, 5.8 s and median v_f ≈ 22, 47, 125 nm/s for 1.3, 6.3, 18 µW; (d) v_f(φ) ≈ 34-112 nm/s (median 47), v_s(φ) ≈ 0.35-1.9 nm/s (mean 1.1); (e) polar radii, ≤ about 1 µm at 150 s.
- **Fig. 4 (p. 8).** (a) two PMMA-coated edges, linear fits (second has ≈100 s of little motion). (b) fitted speeds, read ±5 %: bare 44, 39 (PL), 46, 35 (iSCAT) nm/s; coated 4.9, 6.4, 1.5 (PL), 4.3, 6.3, 1.9 (iSCAT) nm/s; laser fast ≈ 24, 77, 195 and slow ≈ 3, 1.2, 3 nm/s.
- **Eq. 1, 2 (p. 9).** two-step velocity and position law.
- **Fig. S1 (p. 21).** mean v_s 2.3, 1.05, 2.6 nm/s at 1.29, 6.3, 18 µW.
- **Fig. S2 (p. 22).** 12 directions (caption says 16), shared v_f = 77 nm/s, t_c = 5.7 s, ΔBIC +4 to +70.
- **Fig. S3 (p. 22).** threshold 0.08-0.22: v_f ≈ 210 to 14 nm/s; mean v_s ≈ 1.2-1.4 nm/s.
- **Fig. S4, S5 (p. 23).** polar fits and rms residuals for the other two powers.
- **Fig. S6 (p. 24).** dose + linear model and BIC by direction.
- **Fig. S7 (p. 24).** measured pump profile (≈ 0.07 of peak at 0.34 µm, ≈ 0.01 at 1.4 µm); doses at final radius ≈ 2.3, 8.5, 7 µJ/µm² (measured pump), ≈ 5e-5, 4, 8e-8 (Gaussian).

## 4. Methods as stated

- (PEA)2PbI4 from PEAI and PbI2 2:1 in DMF, 0.2 M, drop-cast on glass, dried at 70 °C; synthesis and PMMA step in N2 glovebox. PMMA (A2) drop-cast on re-exfoliated smaller flakes, 100 °C, 5 min.
- Nikon Ti2, 100x 1.45 NA, total 150x; iSCAT 760 nm pulsed diode; LED 385 nm; pump 405 nm CW, 6.3 µW main (also 1.3, 18 µW), FWHM 250 nm; FLIR Blackfly 28S5 cameras, 800 fps (iSCAT), 80 fps (PL).
- Edge detection (LED): change-map ridge (iSCAT), Otsu threshold (PL), smoothing; jitter ≤126 nm (iSCAT), ≤72 nm (PL). Laser: fixed 12 % intensity threshold.
- Samples by section: abstract, "(PEA)2PbI4 flakes"; methods, one synthesis, bare and PMMA-coated flakes; results, one bare flake in Figs. 1-2, two bare and three coated flakes in Fig. 4b, one laser flake per power (three); conclusion, "(PEA)2PbI4 flakes".
- Unstated: LED irradiance; atmosphere, humidity and temperature during measurement (only "in air", p. 11); flake thickness; PMMA thickness; probe irradiance; how flakes and edges were chosen; details of the laser edge detection beyond the threshold.

## 5. Supplementary material

In the PDF (pp. 20-24). The SI list on p. 13 announces "Edge detection in laser experiments"; no section of that name was found. No ancillary files.

## 6. Data and code availability

Stated as openly available at github.com/EaRodriguez3/iSCAT_degradation; not opened in this run.

## 7. Headline claims

A-03 superresolution tracking (tier 1); B-01 edge speeds (1); B-04 Deal-Grove, transport-limited (2); C-07 slow linear anisotropic stage (2); C-08 power-dependent fast stage (2); D-04 PMMA speeds (1); E-01 atmosphere sets edge dynamics (2); E-02 slow front independent of environment (2); E-03 iSCAT as complementary probe (1).

## 8. Open questions

- Q-1: Was any atmosphere variation used to test "independent of environmental species"? (p. 11)
- Q-2: Is the top face of a bare flake closed to air and water? (p. 10)
- Q-3: Was the PMMA film shown to exclude oxygen or water? (p. 10)
- Q-4: What irradiance did the LED deliver, and was it the same for bare and coated flakes? (p. 8, 10)
- Q-5: Why do the PMMA speeds carry cm²/s? (p. 11)
- Q-6: Is the fast speed range 47.2-74.7 nm/s consistent with Fig. 3d? (p. 10)
- Q-7: Is the crossover dose about 1 µJ/µm², given Fig. S7? (p. 10)
- Q-8: Does Fig. S7 allow "outside the laser spot" to be dark? (p. 8, 24)
- Q-9: Why do Figs. 3c-d and Fig. S2 show different v_f and t_c for one dataset? (p. 7, 22)
- Q-10: What causes the backward motion of the front in Fig. 2b? (p. 6)
- Q-11: Is Deal-Grove worse than the two-step model in all datasets, given Fig. S5? (p. 9, 23)
- Q-12: Where is the SI section on laser edge detection? (p. 13)

No text addressed to a reviewer or an AI system was found. The acknowledgments state that AI tools helped write parts of the analysis code (p. 14).
