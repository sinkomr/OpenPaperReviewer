# Phase 0: Extraction

## 1. Bibliographic header

- Title: Mode-resolved spin-wave spectroscopy by a single paramagnetic center
- Authors: C. Fourniols, M. Umeda, E. Clot, E. Yildiz, I. Joumard, B. Pigeau, O. Klein
- Server: arXiv:2611.34484v2 [cond-mat.mes-hall], v2 of 4 Dec 2026 (v1 25 Nov 2026); manuscript dated 7 December 2026. CC BY 4.0. Public.
- Notices: none found on the arXiv abstract page (no withdrawal, no comments, no journal reference).

## 2. Abstract (PDF, p. 1)

"We demonstrate mode-resolved ferromagnetic resonance (FMR) spectroscopy using optically detected magnetic resonance (ODMR) of a single nitrogen-vacancy (NV) center in (111)-oriented diamond. A two-tone drive couples the magnetization dynamics to the NV spin resonance via the magnon Kerr effect. We show that the NV can detect the change of the static stray field associated with this effect down to precession cone angles θ ≈ 1◦, providing a generic scheme to measure the linear FMR spectrum with the spatial resolution of an atomic-size probe. We validate the approach on a normally magnetized yttrium iron garnet (YIG) microdisk, resolving its intrinsic quantized spin-wave modes. Scanning the probe across the surface, we map the spatial profile of the modes and find quantitative agreement with analytical models."

The arXiv listing differs in one phrase: "detect the static stray field produced by this effect".

## 3. Figures, tables, equations

- Table I (p. 2): tYIG 4.75 µm, RYIG 84 µm, µ0Ms 0.17 T, η0/2π 2 MHz, α 1e-4, γ/2π 28.7 GHz/T.
- Fig. 1(a-d) (p. 1): schematic, principle, optical image.
- Fig. 1(e): Bz from ODMR phase vs FMR frequency at −7, −3, +15 dBm; µ0H0 = 0.185 T, z = 2 tYIG. Read at 900 dpi and from the embedded raster: f_Kittel line 0.857 ± 0.002 GHz; arrow Kθ²/2π from 0.857 to 0.944 GHz (87 ± 3 MHz; text says 80 MHz); weakest-drive dip ≈ 7 ± 1 µT, −3 dBm dip ≈ 14 ± 2 µT (1.8 MHz bins); ON point ≈ −122 µT ≈ −3.5 MHz. Upper axis labelled 0°, 5°, 10°, 15°, 30°; the "30°" label sits at 1.00 GHz, where the axis's own 10° and 15° positions imply about 18°.
- Fig. 1(f): ESR ON and OFF dips; OFF at 2.502 GHz, ON at −3.5 ± 0.2 MHz.
- Fig. 2(a) (p. 3): mode profiles. 2(b): spectrum at µ0H0 = 0.280 T, z = tYIG, power −5 to +7 dBm; peaks 3.353, 3.567, 3.737, 3.879, 4.000, 4.104, 4.195, 4.278 GHz (±0.003) on ticks of predictions; Kittel height ≈ 35-38 µT; HWHM of lower modes about 3-5 MHz after allowing for marker size, mode 3 broader and double-topped.
- Fig. 2(c): dispersion, 0.165-0.200 T, P = 0 dBm; orange predicted dots at 0.1911 T (Kittel 1.00 ± 0.01 GHz); Kittel line reads 1.243 ± 0.01 GHz at 0.200 T, about 0.814 GHz at 0.185 T.
- Fig. 3(a),(b) (p. 4): static ESR shift vs r (z/t = 0.2) and z (r = 0) at 0.216 T, with "fits". 3(c): spectra vs r, 0.216 T, z/t = 2; predicted dots 0 to 22; Kittel dot 1.645 ± 0.003 GHz. 3(d): predicted maps (a.u.), modes 0 and 1. 3(e): measured maps, modes 0 and 1, z/t = 0.8, ±0.6 R, 0.280 T.
- Eq. (1): Bz[θ²] from radial integral. Eq. (2): {θ}. Eq. (3): ω(θ) ≈ ω0 + ωM{θ}²/2. Eq. (4): WKB condition. Text values: β = 8.7, η*/2π = 9.2 MHz; η/2π = 2 MHz; µ0h1,FMR = 2.4 µT at −3 dBm; µ0h1,ESR = 0.1 mT; {θ} = 0.723 θ0; θ0 = 14° (Kerr), 10° (ESR, 4 MHz); coefficient −0.053.

## 4. Methods

- Sample (p. 2): one disk, R = 84 µm, t = 4.75 µm, ion-milled from LPE (111) YIG on GGG. The same disk is used for all data. Abstract, results and conclusion name this one sample.
- Probe: single NV− in a (111) micro-diamond on a cantilever/tuning fork, three-axis actuator. Permanent magnet under the sample, translated for field scans, rotated to minimise Kittel frequency.
- Readout: phase of PL relative to frequency-modulated ESR drive, or PL amplitude at the ESR inflection point; phase-to-field 1.5 µT/° (footnote 40).
- Fits: Duffing curve (β, η* free), Lorentzian (linear peak, not shown), ESR centre fits (open circles).
- Model: WKB with Damon-Van de Vaart local dispersion; no exchange; lowest thickness mode.
- Unstated: how µ0H0 is determined; NV depth and lateral position accuracy; modulation frequency and deviation; integration time per point; noise and uncertainties; antenna geometry and its frequency response; temperature; diamond size; how θ was assumed in the ESR fits; which fit parameters the Fig. 3(a,b) curves have.

## 5. Supplementary material

None supplied; the text refers to none; the arXiv page lists no ancillary files.

## 6. Data and code availability

Data "available from the corresponding author upon reasonable request"; code not mentioned.

## 7. Headline claims

1. The NV detects the Kerr-induced static field change down to θ ≈ 1° (abstract, intro). Tier 2.
2. Linear FMR spectrum / quantized modes resolved, HWHM 2 MHz (abstract, intro, summary). Tier 2.
3. Mode frequencies and field dependence agree with a model without adjustable parameters (intro, summary). Tier 2.
4. Comparing Kerr and ESR shifts quantifies θ (intro, summary). Tier 2.
5. Spatial profiles of modes mapped with quantitative agreement (abstract). Tier 2.
6. Generic scheme with atomic-probe spatial resolution (abstract). Tier 2.
7. ODMR established as quantitative MHz-resolution probe of intrinsic spectrum (summary). Tier 2.

## 8. Open questions

- Q-1 (pp. 1-4): Do the Kittel frequencies at 0.185, 0.1911, 0.216 and 0.280 T agree with one linear γ(H0 − const) law?
- Q-2 (p. 3): Do Eq. (4) and Table I reproduce the ticks and dots at the stated fields?
- Q-3 (p. 3): Why are the Fig. 2(c) predictions at 0.1911 T ("see text", but the text does not say)?
- Q-4 (p. 3): Is the Fig. 2(b) drive (−5 to +7 dBm) linear, when bistability starts at −3 dBm at 0.86 GHz?
- Q-5 (p. 2-3): Where is the Lorentzian fit giving 2 MHz?
- Q-6 (p. 1-2): What measurement shows θ ≈ 1°?
- Q-7 (p. 2): Are the values of refs 20-23 really much higher than 1°?
- Q-8 (p. 3): ESR shift 4 MHz (text) or 3.5 MHz (Fig. 1f)? Kerr shift 80 or 87 MHz?
- Q-9 (p. 3): How does Fig. 3(e) show a power-dependent profile?
- Q-10 (p. 4): Does the sign-reversal radius discriminate edge pinning from other profiles?
- Q-11 (p. 2): Is the disk radius 84 µm, given that ref. 24/32 is about an 80 µm disk?
- Q-12 (p. 1): Is the "30°" axis label in Fig. 1(e) right?
- Q-13 (p. 2): Is heating excluded as a source of the static field change?
