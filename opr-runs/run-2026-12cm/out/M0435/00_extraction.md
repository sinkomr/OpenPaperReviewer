# Phase 0: Extraction

## 1. Bibliographic header

- Title: Non-integer high harmonic generation from many-body nonadiabatic gating
- Authors (as printed): Mingyao Guo, Luting Wang, Murali Suganya, Biqiong Yu, Martin Greven, Sritharan Krishnamoorthi, Raman Sankar, Yao Wang, David Hsieh
- Server: arXiv:2611.31383v1 [cond-mat.str-el], submitted 23 Nov 2026. 53 pages (10 main, 43 supplementary), 5 main figures. Publicly available.
- Landing page (https://arxiv.org/abs/2611.31383v1): no withdrawal, correction or retraction notice; no ancillary files; no journal reference.
- Scope: experimental (new HHG and transient-reflectivity measurements) with simulations. In scope for the batch.

## 2. Abstract (verbatim; arXiv listing is the same text)

"High harmonic generation (HHG) in solids typically produces a rigid frequency comb locked to exact integer multiples of the drive photon energy. In strongly correlated materials, however, the light field can dynamically transform the electronic state on the timescale of harmonic generation itself, potentially violating this rule. Here, we report giant blueshifted, non-integer HHG in a cuprate Mott insulator Sr2CuO3 produced by mid-infrared excitations. Concurrent transient reflectivity measurements and time-dependent exact-diagonalization simulations of a driven Hubbard model support a many-body temporal gating mechanism that suppresses light emission on the trailing edge of the pulse, thereby blueshifting radiated harmonics in the frequency domain. Our findings establish HHG emission energy as a sensitive probe of quantum many-body dynamics and pave the way for exploration and manipulation of correlated electronic phases of matter with strong-field spectroscopy."

## 3. Figures, tables, equations

- Fig. 1 (p.2): a, spectra at 8 fields, 11.5–44 MV/cm, 7550 nm; b, polarization; c, yields, exponents α5=4.8, α9=5.6, α13=5.1, α17=6.0; d, centroid shift vs field, HH5–HH19. Read at 300 dpi at the top field: HH19 ≈ 0.27 eV, HH17 ≈ 0.24, HH15 ≈ 0.17, HH13 ≈ 0.12, HH11 ≈ 0.08, HH9 ≈ 0.056, HH7 ≈ 0.031, HH5 ≈ 0.016 eV (±0.005). Onset ≈16 MV/cm. No error bars.
- Fig. 2 (p.3): a–c, ΔR/R maps at 10.6, 24.5, 43.3 MV/cm; d, ΔR/R at 1.8 eV, 250 fs, with Zener fit to low fields; e,f, time cuts; g, peak times.
- Fig. 3 (p.4): shift vs field at 6885 nm (HH17 ≈ +0.13 eV max), 6200 nm (red then blue; HH7 red throughout), 5625 nm (red only, to ≈ −0.065 eV).
- Fig. 4 (p.5): ED at 12.6, 25.1, 41.9 MV/cm: fidelity, doublon density, current.
- Fig. 5 (p.6): schematic.
- Fig. S3 (p.15): line shapes and centroids, 7550 nm. Fig. S4: schematic of line shape.
- Fig. S5 (p.18): GaAs, InP, Ge at 6885 nm.
- Fig. S6 (p.19): Sr2CuO2Cl2 at 7700 nm; shift at 44.8 MV/cm ≈ 0.006 (HH9) to 0.095 eV (HH17).
- Fig. S7–S9: wavelength spectra, polarization, scaling (α7=3.9, α11=5.2, α15=5.5, α19=5.4).
- Fig. S10 (p.23): shift vs temperature 80–320 K, "7700 nm ... identical to Figs. 1 and S6 at 42 MV/cm".
- Fig. S11 (p.24): ΔR/R at 18 fields. Sec. 10: internal field Ein = 0.55 Evacuum; γK = 0.287 at 16 MV/cm.
- Figs. S12, S13 (pp.25–26): two-Lorentzian fit; carrier density nc ≈ 0.11 per Cu at 43.3 MV/cm.
- Eqs. S4–S10, Figs. S14–S16 (pp.27–31): propagation model; |ΔEq| < 2.8 meV; reflected MIR spectra 5.3–39 MV/cm.
- Figs. S17–S19 (pp.32–37): three-level Floquet and optical Bloch equations.
- Eqs. S17–S24, Figs. S20, S21 (pp.37–40): nonadiabatic phase.
- Figs. S22–S27 (pp.41–45): ED size, scaling, wavelet, fidelity, V=0, 2D. S25: A0 = 4, 8, 12. Sec. 16.4: A0 = 3, 4 fidelity recovers to 0.99, 0.9; A0 = 6 to 0.12.
- Figs. S28–S33 (pp.46–52): semiconductor Bloch equations (SBE). Eq. S37: 1/T2 = 1/T2,0 + αN(t); ħα = 0.7, 2.2, 4.4, 8.5 eV; N up to ≈0.1. S33 wavelengths 10000, 6500, 4000 nm.

## 4. Methods

- Samples: floating-zone Sr2CuO3 single crystals (main data); Sr2CuO2Cl2 (Fig. S6, S10b); GaAs(001), InP(100), Ge(100) (Fig. S5). Number of crystals, surface preparation: not stated.
- Sample lists: abstract names Sr2CuO3; results add Sr2CuO2Cl2, GaAs, InP, Ge; Sec. 1 describes growth of the two cuprates only.
- HHG: Ti:sapphire 1 kHz, OPA + GaSe DFG, ~100 fs MIR, not CEP stable, reflection at 10°, peak vacuum field up to 45 MV/cm, 80 K unless stated, InGaAs array and Si CCD, corrected for optics response. >10^4 pulses per spectrum.
- Transient reflectivity: sapphire supercontinuum 1.7–2.55 eV, pump at normal incidence, probe 10°.
- Peak energy: intensity-weighted centroid (Eq. S1) over a "contiguous spectral interval around the local maximum while excluding the spectral background and neighboring orders".
- ED: 12-site chain (checked 14, 16), U = 8th, V = −th, Ω = 0.273th, Peierls phase A0; 4×4 2D cluster.
- Left unstated: integration limits and background model for the centroid; field calibration (spot size, pulse energy, their uncertainty); spectrometer wavelength calibration and resolution for harmonics; repeat measurements; uncertainties on any shift; how simulated field in MV/cm maps to experimental vacuum or internal field.

## 5. Supplementary material

Supplied in the same PDF (Secs. 1–17). Nothing referred to is missing.

## 6. Data and code availability

"The data supporting the findings of this study are provided in the main text or the supplementary materials." No code statement.

## 7. Headline claims

1. Blueshifted non-integer HHG in Sr2CuO3 (abstract, Fig. 1); tier 2.
2. Shift grows with field and order, to 0.27 eV at HH19 (p.2); tier 2.
3. Transient reflectivity and ED support a gating mechanism that suppresses trailing-edge emission (abstract); tier 2.
4. That gating is what blueshifts the harmonics (abstract, pp.5–6); tier 3.
5. HHG emission energy is a sensitive probe of many-body dynamics (abstract, discussion); tier 2.

## 8. Open questions

- Q-1: Which field (internal or vacuum) do the ED values 12.6, 25.1, 41.9 MV/cm correspond to (p.5 vs p.24)?
- Q-2: Do the simulated ED spectra show any blueshift of any harmonic (pp.41–43)?
- Q-3: Does the propagation model include a free-carrier (Drude) response at the MIR photon energy (pp.27–28)?
- Q-4: Main text says "nanometer-scale skin depth" (p.2); SI says MIR attenuation depth 8.4–41.6 µm (p.28). Which holds?
- Q-5: Does the SBE argument compare α, or αN, with the bandwidth and U (pp.47–48)?
- Q-6: Does Ė/E depend on drive wavelength at fixed pulse duration (p.38)?
- Q-7: Fig. S10 says 7700 nm and "identical to Figs. 1", which used 7550 nm (p.23)?
- Q-8: What uncertainties do the centroid shifts carry, and how sensitive are HH17–19 to the background treatment (p.15)?
- Q-9: Text says polarization patterns shown to HH19; Fig. S8 shows up to HH17 (p.21)?
