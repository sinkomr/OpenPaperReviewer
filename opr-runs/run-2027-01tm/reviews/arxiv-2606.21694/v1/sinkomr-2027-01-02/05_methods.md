# Methods deep-dive

## Topic 1: Effective-mass extraction

**What the paper does.** FFT of ΔR over 5–14 T (ΔM over 4–14 T), peak height against T fitted with x/sinh x, x = Γ m T/B (Eq. 3, Figs. 6b, 8b–d). The field B is not stated.

**What standard practice requires.** B is an effective field tied to the window, and is stated [C-013].

**Assessment.** Gap. Procedure used for this review, on the vector data of Figs. 5, 6 and 7:

1. Marker centres were read from the PDF drawing commands and mapped with the axis ticks; each temperature set was resampled on an even 1/B grid.
2. FFT peak heights of the Fig. 5(c) data over 1/14–1/5 T⁻¹ reproduce the Fig. 6(b) points to an rms of 0.007. For x = 0.01 and 0.30 the Fig. 6(b) points are matched better by a window of about 8–14 T (rms 0.010, 0.016) than by 5–14 T (0.061, 0.056), so the window may differ between samples.
3. Fitting the Fig. 6(b) points with the Table II masses requires B = 12.3–12.6 T (x = 0.01 α and β, 0.30, 0.64).
4. Simulating Eq. 1 with the Table II parameters over 5–14 T, the FFT peak height follows x/sinh x at B = 9–10 T.
5. Global LK fit of all temperatures together (shared m, TD, F, phase, amplitude; quadratic background per temperature; no FFT): α = 0.219, 0.208, 0.197 me (x = 0.01, 0.30, 0.64), β = 0.134 me. With backgrounds of order 0–4 and windows 5–14 or 8–14 T, α changes by 0.002 me at most; a 5–9 T window gives 0.235, 0.216, 0.203.
6. The same fit to Fig. 7 (three orbits; fourth-order background): α = 0.237, 0.306, 0.320, 0.338 me at y = 1.00, 0.25, 0.05, 0.00, against 0.298, 0.327, 0.385, 0.413 in Fig. 9(b). A second-order background gives 0.237, 0.296, 0.323, 0.302 with much larger residuals for y < 1.

An independent re-extraction and refit in Phase 7 gave the same α masses to 0.001 me (SdH) and 0.005 me (dHvA, fourth-order background).

Estimated systematic uncertainty of the refit: about ±0.02 me (SdH), ±0.04 me (dHvA α, y < 1). β and γ dHvA values are not robust and are not used.

**Claims affected.** E-01, E-02, E-03, F-01 to F-04.

**What would close it.** State B; publish ΔR, ΔM and the fit script.

## Topic 2: Background subtraction and Fourier analysis

**What the paper does.** Polynomial background (order and range unstated), FFT with about 8 T bin spacing (SdH), band-pass and peak counting for α in Fig. 9(a).

**What standard practice requires.** State polynomial order, window and apodization; give frequency uncertainties.

**Assessment.** Gap for the weak signals; sound for the strong ones: global fits of the plotted data return Table II frequencies within 0.3 T. The SdH γ "peak" in Fig. 6(a) sits in the first FFT bins and is not distinguishable from background there; the dHvA γ oscillation in Fig. 7(d) is plainly visible.

**Claims affected.** D-05, D-06.

**What would close it.** Spectra for every point of Fig. 9(a) with stated processing.

## Topic 3: Samples, composition and disorder

**What the paper does.** XRD on six batches; y labels nominal; one crystal per composition in the figures.

**Assessment.** XRD is sound (R1 about 1 %). Gaps: y not measured for 0.05–0.15, though the one refined mixed batch is 40 % above nominal; batch quality varies (RRR 1.4–7.7); TD rises with Ta.

**Claims affected.** A-05, B-02, B-03, D-05.

**What would close it.** Measured composition and RRR for each batch used.

## Topic 4: CDW phase boundary

**What the paper does.** Onset from the highest-temperature kink in ρ and M/H.

**Assessment.** Sound for y = 0 and 0.05, where both probes agree to a few kelvin and with Ref. [37]. Gap at y = 0.10 (ρ only) and for the order of the transition along y.

**Claims affected.** C-02, C-05.

**What would close it.** Diffraction or heat capacity at y = 0.10 and an intermediate composition.

## Topic 5: Berry phase

**What the paper does.** Phases from single-temperature LK fits at 2 K with fixed δ and ε.

**Assessment.** Reproducible (my fits agree within a few hundredths of a cycle under the paper's convention), but the convention has the opposite sign to Refs. [52] and [56] [C-004], [C-002], and δ and the transport regime are assumed.

**Claims affected.** E-04, E-05.

**What would close it.** Hall data, angle dependence, fan diagram.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**Assessment.** Gap. The vector figures allowed a partial reanalysis.

**Claims affected.** E-01, D-05.

**What would close it.** Deposit of M(B, T), R(B, T) and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis repeatable | departs | Topics 1, 2 |
| P-3 | same samples and values | departs | D-04, B-03; Topic 3 |
| P-4 | numbers recomputable | departs | E-01, F-03 |
| P-5 | figures match text | departs | B-04, D-04 |
| P-6 | separate data distinct | complies | Figs. 5, 7 differ in noise and shape; B-07 |
| P-7 | alternatives tested | departs | B-06, D-07, F-01 |
| P-8 | evidence and conclusions matched | departs | F-04, B-02 |
| P-9 | processing described | departs | Topic 2 |
| P-10 | number of samples | departs | Topic 3 |
| P-11 | uncertainties | departs | D-05, E-03 |
| P-12 | field in mass fit | departs | E-01; Topic 1 |
| P-13 | Berry-phase extraction | departs | E-04; Topic 5 |
| P-14 | one band tuned in m–kF | departs | F-01, F-04 |
| P-15 | CDW boundary probes | departs | C-02, C-05; Topic 4 |

## Effect on verdicts

No verdict changed.
