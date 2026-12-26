# Phase 5: Methods deep-dive

## Topic 1: Williamson-Hall strain analysis

**What the paper does.** Gaussian fits to four alpha-Ta reflections of about 10 nm films, quadrature instrument correction (0.304°), straight-line fit of β cosθ against 2 sinθ (Sec. IV.C; SI Sec. 6; Fig. S6).

**What standard practice requires.** A fit that describes the data (positive intercept, residuals within errors), per-peak uncertainties, and a check for reflection-dependent broadening. Judgement; the benchmark [C-012] was not opened.

**Assessment.** Gap. The one fit shown has intercept -0.0021 and slope 0.0198 ± 0.0084 (reviewer least squares on digitised points; quoted ± 0.0042). Peaks with Lorentzian tails fitted by Gaussians, combined with a quadrature correction, add a method dependence: pseudo-Voigt widths fitted from Fig. 6b are nearly equal for the three stacks. Only the TaN fit is shown.

**Claims affected.** F-01, F-02, H-03, H-05.

**What would close it.** All three fits with per-peak widths and errors; a second strain method (sin²ψ, or many-reflection theta-2theta / synchrotron data).

## Topic 2: GI-XRD depth sensitivity

**What the paper does.** All spectra at 0.5° incidence (Fig. 2, 5, 6, S2).

**What standard practice requires.** State the probed depth; near the critical angle it is only nanometres. Judgement [C-013].

**Assessment.** Gap (reviewer calculation). For Cu Kα on Ta, with atomic scattering factor f1 = 62-70 and density 15.0-16.6 g/cm³ (recalled constants, not verified) and μ/ρ = 166 cm²/g, the critical angle is 0.47-0.52°, so 0.5° sits at total reflection. The 1/e intensity depth, λ / (4π Im√(α² - 2δ + 2iβ)), is about 4-13 nm, against a 200 nm film. Phase identification of the thick films therefore describes their top few per cent; roughness and oxide change the number somewhat. Resistivity and Tc independently support mostly alpha-Ta in the bulk. The paper's choice of 10 nm films to reach the interface is consistent with this.

**Claims affected.** A-01, A-02 (scope only).

**What would close it.** Theta-2theta scans or an incidence-angle series on the 200 nm films.

## Topic 3: Resonator loss measurement

**What the paper does.** Twelve hanger resonators per chip, circle fit, means with 95 % intervals against photon number, two batches.

**What standard practice requires.** Per-resonator data, TLS power-law fits to separate saturable from residual loss, and a participation argument for location [C-002, C-004, C-005].

**Assessment.** Sound in replication and in reporting intervals; gap in loss decomposition. No TLS fit is made. Reviewer estimate from Fig. 4: 1/Qi for TaN is about 7.7e-6 at <n> ≈ 0.3 and 1.4e-6 at 1e7; for Nb about 6.8e-7 and 7.7e-8. Both the power-dependent part (about 6.3e-6 against 6.0e-7) and the high-power remainder are roughly 10 to 20 times larger for TaN, so the excess is not purely a saturable TLS term over the measured range.

**Claims affected.** D-01, D-02, D-04, E-05.

**What would close it.** TLS fits with F·δ_TLS and residual loss per chip, temperature sweeps, number of resonators fitted.

## Topic 4: Sample preparation and comparability of the seeds

**What the paper does.** Nb sputtered in Ar; TiN and TaN reactively. Sec. IV.A gives 2 sccm N2 for both nitrides; SI Sec. 5 gives TiN 20 % N2 at 2.5 µbar and TaN 10 % at 18 µbar. BOE, CF4 etch with about 20 nm over-etch, 10 min BOE.

**What standard practice requires.** One recipe stated per film, composition of compound seeds, and inspection of etched edges when seeds differ.

**Assessment.** Gap. The TiN recipe is stated two ways; TaN composition is not measured; no trench or sidewall inspection.

**Claims affected.** E-05, E-06, F-05.

**What would close it.** A recipe table, composition (RBS, XPS) and edge cross-sections.

## Topic 5: TEM and Fourier filtering

**What the paper does.** HRTEM, FFT subtraction and IFFT overlay on Si for TaN and Nb stacks; EELS maps.

**What standard practice requires.** Matched imaging, several fields, quantitative strain where strain is claimed. Judgement.

**Assessment.** Partly sound: the band under TaN is visible before filtering (Fig. S7a,b), and the SI states that the method is qualitative. Gap: one lamella each, TiN absent, image scales differ in Fig. 6c and e.

**Claims affected.** G-01, G-02, H-04.

**What would close it.** Geometric phase analysis on all stacks.

## Topic 6: Internal consistency and availability

**What the paper does.** Data on request; no code.

**Assessment.** Small inconsistencies: TiN recipe (p.10, p.20); Tc of TaN 4.7 K in text, 4.86 K in Fig. S5 (p.20); crystallite range "15 to 65 nm" (p.8) against 12.7-64.2 nm (p.22); Fig. S6a legend TaN+Ta, caption Nb+Ta; a 100 °C spectrum cited on p.3 is not in Fig. S2; Table S1 calls β-Ta c = 10.814 against 10.194 Å agreement (6 % apart); the TaN reference lines in Fig. S5a (near 34.1°, 39.5°) do not correspond to a = 4.336 Å (which gives about 35.8°, 41.6°), and the measured peaks near 35.1° and 41.1° suggest a ≈ 4.4 Å rather than the tabulated 4.334 Å (peak positions read by eye, about ±0.3°). Fig. 5d printed values against markers (E-02).

**Claims affected.** E-02, F-05.

**What would close it.** A corrected version and deposited raw diffraction and S21 data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties stated and propagated | departs | F-01, C-01; Topic 1 |
| P-3 | Alternatives tested by measurement | departs | H-01, H-02, F-05 |
| P-4 | Processing described and robust | departs | Topics 1, 5; E-02 |
| P-5 | Conclusions no stronger than evidence | departs | H-01, H-02, H-03, H-05 |
| P-6 | Consistency of values and figures | departs | Topic 6, C-03 |
| P-7 | Sample numbers stated and adequate | departs | D-04, H-03, G-01 |
| P-8 | Williamson-Hall validity | departs | F-01, F-02; Topic 1 |
| P-9 | GI-XRD probed depth | departs | Topic 2 |
| P-10 | TLS loss separated by fits | departs | Topic 3 |
| P-11 | Loss located by participation | departs | E-05; Topic 3 |
| P-12 | TEM on all stacks, quantitative | departs | G-01, H-04; Topic 5 |

## Effect on verdicts

No verdict changed.
