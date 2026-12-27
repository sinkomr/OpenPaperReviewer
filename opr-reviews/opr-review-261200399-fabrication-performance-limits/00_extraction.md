# Phase 0: Intake and extraction

## Intake

Mode: standard. The request stated a standard review and said the run is automated, so the intake question was not asked (intake = stated_in_request). No concerns were given.

## 1. Bibliographic header

- **Title:** Fabrication and performance limits of dc nanoSQUID-on-tip sensors
- **Authors (as printed):** C. Zhang, E. Redekop, C. L. Tschirhart, O. I. Sheekey, T. B. Arp, B. A. Foutty, R. Zhang, W. Zhou, G. Babikyan, D. Gong, A. Keough, M. E. Huber, A. F. Young
- **Affiliations (as printed):** Department of Physics, University of California, Santa Barbara; Departments of Physics and Electrical Engineering, University of Colorado, Denver
- **Venue:** arXiv preprint, category cond-mat.supr-con
- **Identifier:** arXiv:2612.00399
- **Version reviewed:** v1, submitted 30 Nov 2026 (6 pages, 4 figures per the arXiv comments field)
- **Publicly available:** yes
- **Notices:** the arXiv landing page (https://arxiv.org/abs/2612.00399, opened 2026-12-12) lists only v1 and shows no withdrawal, correction or other notice. No ancillary files are listed.

## 2. Abstract (verbatim)

"nanoSQUID-on-tip (nSOT) sensors fabricated on the apex of pulled quartz pipettes are excellent tools for low-temperature scanning magnetometry, combining nanoscale spatial resolution with high magnetic sensitivity. We report an optimized fabrication procedure for indium nSOT sensors along with structural and electrical characterization of the resulting devices. Our cryogenically cooled evaporation yields a polycrystalline film with nanoscale grain structure. Above the 1/f noise knee of 2 kHz, our sensors show flux sensitivity as good as 25 nΦ0 Hz−1/2, corresponding to magnetic field noise of a few nT Hz−1/2 for 150 nm diameter tips. Notably, we find a flux noise of 500–600 nΦ0 Hz−1/2 at 1 Hz, several times better than in literature studies of planar SQUIDs. Time-domain measurements reveal that the regime of negative differential conductance results from self-heating rather than the intrinsic nonlinearity of junctions, leading to dramatically reduced measurement bandwidth. Our results motivate further improvements in nSOT magnetometry with lower on-tip dissipation."

Abstract sentences are referred to below as Abs-1 to Abs-7 in this order.

## 3. Structure

The paper is a short letter without numbered section headings.

| Location | Content |
|---|---|
| p. 1, col. 1, paras 1–2 | Introduction: nSOT background; open questions on RCSJ modelling and flux-noise origin; outline of the work (~50 sensors) |
| p. 1 col. 1 – p. 2 col. 2 | Fabrication: pipette notching, Cr/Au contacts, Cr/Pt shunt, O2 ashing, cryogenic In evaporation, apex temperature, slow warm-up |
| p. 2 col. 2 | Structural characterization: SEM, TEM, AFM roughness and inferred 114 K tip temperature during deposition |
| p. 2 col. 2 – p. 3 col. 1 | Readout circuit (SSAA, quasi-voltage bias), interference pattern, transfer function, white-noise sensitivity of 47 sensors |
| p. 3 col. 2 | Low-frequency (1/f) flux noise and comparison with planar SQUIDs; interpretation of its origin |
| p. 3 col. 2 – p. 5 col. 1 | Voltage-state operation: I–V curves, negative differential conductance, critique of the RCSJ model, time-domain measurements, self-heating estimate, bandwidth and frequency-dependent transfer function |
| p. 5 col. 2 | Summary and outlook (dispersive readout) |
| p. 5–6 | Acknowledgments; 41 references |

## 4. Figures, tables and equations

- **Fig. 1(a)** Schematic of three-step deposition on a grooved pipette. Supports the fabrication description.
- **Fig. 1(b)** Rendering of the cryogenically cooled evaporation set-up (cryostat anchoring, Al cap, baffles). Supports the fabrication description.
- **Fig. 1(c)** SEM image of a completed In nSOT (0.2 nA, 10 kV; scale bar 300 nm). Supports "continuous films extending to the tip apex".
- **Fig. 1(d)** TEM cross-section showing SiO2, polycrystalline In film and a sacrificial Pt coat. Supports the polycrystalline-film claim (Abs-3).
- **Fig. 1(e)** AFM height histograms for films on the tip and on flat quartz at 5, 30, 70, 120 K; inset Rq vs deposition temperature with a linear fit, giving an effective tip temperature of 114 K.
- **Fig. 2(a)** Readout scheme (shunt Rs, SSAA in flux-locked loop).
- **Fig. 2(b)** It(B, Iin) map for a 160 nm nSOT at 2.6 K. Supports the interference period (103 mT, 160 nm).
- **Fig. 2(c)** Transfer function ∂It/∂B extracted from (b).
- **Fig. 2(d,e)** Field and flux noise spectra (0–6 kHz) of five sensors, 140–350 nm. Support white-noise values (1–8 nT, 30–200 nΦ0) and the 2 kHz knee.
- **Fig. 2(f)** White-noise field sensitivity vs diameter for 47 sensors at f ≈ 1.5 kHz, with flux-noise isograms and literature points (nSOT refs 4,6; planar refs 26,27). Supports diameter-independent flux noise, best ~25 nΦ0 and sub-5 nT sensitivity (Abs-4).
- **Fig. 3(a)** SSAA output current-noise spectra (0.05–40 Hz) for a 340 nm nSOT at 9, 32 and 53 mT and in the current state.
- **Fig. 3(b)** The same as input-referred flux noise; 1 Hz values.
- **Fig. 3(c)** 1 Hz flux noise of two nSOTs (160 and 340 nm) against four literature values (refs 29–32) vs diameter. Supports Abs-5.
- **Fig. 4(a,b)** It–Iin and It–Vt curves of a 160 nm nSOT at 0.36, 0.25, 0.15 Φ0, up and down sweeps; NDC and hysteresis.
- **Fig. 4(c)** Time traces of Iin and It after steps to 110, 118, 127 µA at 1.59 K, 0.25 Φ0; transient overshoot and relaxation. Supports Abs-6 (self-heating).
- **Fig. 4(d,e)** Steady-state (1.59 K) and transient (t = 7.5 µs, 1.59–1.85 K) It vs Iin and It–Vt curves. Supports self-heating and the ~250 mK estimate.
- **Fig. 4(f)** Frequency-dependent |∂It/∂Φ| at three NDC working points from an ac field of a nearby wire, in vacuum; 3 dB cut-offs (arrows). Supports reduced bandwidth (Abs-6).
- **Fig. 4(g,h)** Current noise and inferred flux noise spectra (10 Hz – ~8 kHz) at those working points.
- **Equations:** none numbered. In-text: βC = 2πIcRn²C/Φ0; Vt = (Iin − It)Rs.

## 5. Methods summary

- **Samples:** In nSOTs on pulled quartz pipettes (outer diameter 1 mm) with four longitudinal grooves; 10 nm Cr / 50 nm Au side contacts and 10 nm Cr / 15 nm Pt on-tip shunt by e-beam evaporation; O2 plasma ashing (0.3 mTorr, 50 W, 30 s); thermal evaporation of In (>99.99995 %) at 0.5–1 Å/s onto a pipette anchored to a LHe flow cryostat (Lakeshore ST500), with LN2 shield, Al cap, baffles, He exchange gas (5×10⁻³ mbar) between steps; deposition source voltage ramped over 50 s and held 40 s before opening the shutter; warm-up ~8 h. In film thickness is not stated. Number fabricated not stated; "∼50 sensors" reported, "47 measured nSOTs" in Fig. 2(f). Fabrication yield not given.
- **Structural characterization:** SEM (0.2 nA, 10 kV); TEM of a tip cross-section (preparation, e.g. FIB, not described beyond a sacrificial Pt layer); AFM at ~1 mm from apex, Rq = 810 pm over 1 µm², compared with films deposited on flat quartz at 5, 30, 70, 120 K; linear fit gives 114 K. Apex temperature 5–6 K inferred from in situ observation of the Pb (Tc = 7.2 K) superconducting transition (where and how measured not stated).
- **Electrical:** quasi-voltage bias with Rs = 3–8 Ω; SSAA in flux-locked loop (ref 33); Rn ≈ 2–4 Ω (no data shown). Transfer function by numerical differentiation of It(B) maps. Flux/field noise = SSAA output noise (audio spectrum analyzer) ÷ transfer function; Fig. 2(f) values at f ≈ 1.5 kHz from spectra or lock-in. Temperatures: 100 mK, 300 mK, 1.6 K, >2 K for Fig. 2(f); 2.6 K for Fig. 2(b); 1.6 K / 1.59 K for Fig. 4. Temperature for Fig. 3 not stated. Spectrum averaging, analyzer settings and number of spectra not stated.
- **Time domain:** steps of Iin from 98 µA to targets; It(t) over ~80 µs; instrument bandwidth ~50 kHz; transient taken at t = 7.5 µs; He exchange gas 0.5–2 mbar for Fig. 4(a–e); bath temperatures 1.59–1.85 K.
- **Bandwidth:** ac current in a micron-scale wire 150 nm below the tip, in high vacuum (<1×10⁻⁵ mbar); 3 dB points; ac drive amplitude and wire calibration not stated.
- **Uncertainties:** no quantity carries a stated uncertainty. No error bars in any figure.
- **Not stated:** In film thickness; how the 1 Hz value was extracted (single bin, fit, average); Fig. 3 temperature; which sensors in Fig. 2(f) were measured at which conditions; the thermometry for the 1.59–1.85 K bath temperatures; the flux at which Fig. 4(f–h) was taken (Ic ≈ 81 µA stated).

## 6. Supplementary material

None supplied and none referred to by the main text. The arXiv page lists no ancillary files.

## 7. Data and code availability

No data- or code-availability statement in the paper.

## 8. Headline claims

| # | Claim (location) | Tier |
|---|---|---|
| H1 | An optimized fabrication procedure for In nSOTs (Abs-2; p. 1–2) | 1 |
| H2 | Cryogenically cooled evaporation yields a polycrystalline film with nanoscale grain structure (Abs-3; Fig. 1(d)) | 1 |
| H3 | White-noise flux sensitivity as good as 25 nΦ0 Hz−1/2, a few nT Hz−1/2 for 150 nm tips, above a 2 kHz knee (Abs-4; Fig. 2) | 2 |
| H4 | Diameter-independent flux noise, so larger sensors reach < 5 nT Hz−1/2, not previously reported (p. 3; Fig. 2(f)) | 2 |
| H5 | 1 Hz flux noise of 500–600 nΦ0 Hz−1/2 (Abs-5; Fig. 3) | 2 |
| H6 | That 1 Hz noise is several times better than in planar SQUIDs (Abs-5; Fig. 3(c)) | 2 |
| H7 | Negative differential conductance results from self-heating, not junction nonlinearity (Abs-6; Fig. 4(c–e)) | 2 |
| H8 | Self-heating dramatically reduces measurement bandwidth (Abs-6; Fig. 4(f)) | 2 |
| H9 | Self-heating induces hysteresis and limits bandwidth; calibration depends on it (Summary, p. 5) | 2 |

## 9. Open questions

- Q-1. The abstract gives 1 Hz flux noise of 500–600 nΦ0 Hz−1/2; the text (p. 3) gives 600–1000 nΦ0 Hz−1/2 for the 340 nm sensor. Are the abstract values the best working point only?
- Q-2. The abstract and text place the white-noise floor above 2 kHz, but Fig. 2(f) values are "extracted at f ≈ 1.5 kHz". Do some Fig. 2(f) values include 1/f contributions?
- Q-3. At what temperature was Fig. 3 measured, and how does it compare with the temperatures of the literature values in Fig. 3(c), given that 1/f flux noise is temperature dependent?
- Q-4. Ref. 30 (Bylander 2011) is a flux qubit, yet Fig. 3(c)'s caption calls refs 29–32 "planar dc SQUIDs". Is the plotted value a 1 Hz measurement or an extrapolation?
- Q-5. The text states a "universal" bound of 1–4 µΦ0 Hz−1/2, but Fig. 3(c) plots Anton 2013 at ~0.9 µΦ0 Hz−1/2. Which is intended?
- Q-6. Ref. 4 (Vasyukov 2013), cited elsewhere, reported ~0.5 µΦ0 Hz−1/2 at 1 Hz for small Pb nSOTs. Why is it not in the Fig. 3(c) comparison?
- Q-7. The apex temperature "as low as 5–6 K" is evidenced by a Pb transition at 7.2 K; how does a transition at 7.2 K establish 5–6 K?
- Q-8. The 114 K tip temperature rests on AFM ~1 mm from the apex and four calibration films; what is its uncertainty and does it apply at the apex?
- Q-9. Fabrication statements (ashing "increases the cumulative fabrication yield"; Au shunt "effectively shorts the junctions"; Rn ≈ 2–4 Ω) have no data. What are the yields?
- Q-10. The 250 mK heating estimate equals the span of the calibration range (1.59–1.85 K). Is it bounded by that range? Is the 7.5 µs transient already partly heated?
- Q-11. Fig. 4(f–h) were measured only at NDC working points. What is the bandwidth at a positive-slope working point or in exchange gas?
- Q-12. Fig. 4(f) caption gives Ic ≈ 81 µA, while the text gives Ic ≈ 115 µA at 0.25 Φ0 for the same 160 nm sensor (Fig. 4(a)). At which flux were panels f–h taken?
- Q-13. Input-referred 1 Hz noise differs by up to ~1.7× between working points (Fig. 3(b)). Does that leave room for critical-current noise rather than input flux noise?
- Q-14. No uncertainties are given for any quantity.
- No text addressed to reviewers or AI systems was found.

## 10. Summary

The paper describes how the group fabricates indium nanoSQUID-on-tip sensors by evaporating indium onto a cryogenically cooled quartz pipette, and characterizes the films (SEM, TEM, AFM) and about 50 sensors. At kilohertz frequencies the best sensors reach about 25 nΦ0 Hz−1/2 flux noise; because flux noise barely depends on loop size, larger tips reach field noise below 5 nT Hz−1/2. At 1 Hz, two sensors show 0.5–0.6 µΦ0 Hz−1/2, which the paper says is lower than in planar SQUIDs. Time-resolved current steps show that the negative differential conductance of the sensor appears only on a ~10 µs time scale, which the authors attribute to self-heating of the tip by up to 250 mK; in vacuum the sensor response rolls off at a few kHz. The authors conclude that self-heating limits bandwidth and recommend non-dissipative readout.
