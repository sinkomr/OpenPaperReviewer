# Phase 5: Methods deep-dive

Sources named below are recorded by their citation ids in the citations table (C-003 Makuła et al. 2018; C-004 Langford and Wilson 1978; C-005 Smits 1958; C-009 Swanepoel 1983). The review confirmed their records and did not open their full text, so statements of "standard practice" that cite them are the review's own judgement, marked as such.

## Topic 1: Deposition and control of the SSD series

**What the paper does.** 0.1 g of powder in a Mo boat, base pressure ≈ 10⁻⁶ mbar, current raised "at a controlled rate", whole charge evaporated, cooling under vacuum, four SSDs (Sec. 2, pp. 3–4). Cleaning of the glass is described in detail (p. 4).

**What standard practice requires.** A study of one deposition parameter states the others and holds them fixed: rate (or boat current profile), substrate temperature, pressure, charge mass and position; it measures the thickness; and it repeats films to give the reproducibility against which changes are read (review's judgement; P-23, P-24).

**Assessment.** Gap. No rate, current, substrate temperature or run structure is given, so SSD is not isolated. The substrate dimension is printed as "50 × 25 × 0.9 cm⁻¹". With 0.1 g fully evaporated, the largest thickness a small cosine-law source can put on the slide at 15–24 cm is 0.1–0.3 µm (calculation in C-05), while the thicknesses behind Table 4 are 1.1–2.3 µm. This mismatch is the main quantitative inconsistency of the paper. The detailed substrate cleaning is a sound part of the method.

**Claims affected.** A-01, A-02, C-02, C-05, D-03, D-06, E-01.

**What would close it.** Deposition rate or current profile, substrate temperature, charge mass and holder geometry for each run, and a measured thickness for each film.

## Topic 2: Film thickness by the envelope method

**What the paper does.** Eqs. 2–4 with S = 1.51, T_M and T_m from Origin, one example trace (Fig. 5); the values are said to be in Table 1, which does not contain them (pp. 7–8).

**What standard practice requires.** The envelope method requires weakly absorbing, uniform films with several interference fringes; the refractive index and thickness are reported together with the fringe order, and the formulae are those of the method's source (C-009; review's judgement). An independent thickness (profilometry, cross-section SEM) is common.

**Assessment.** Gap. Eq. 3 as printed has 2S multiplying both terms and fails the check that n must equal S when T_M = T_m (C-06). The cited source for Eq. 2 is a retracted review of 2D photodetectors. The refractive indices and thicknesses are not shown. The Fig. 4 transmittance traces show fringes only above about 800 nm, where a film of this thickness gives a few extrema, which is workable if the extrema are well resolved. The thicknesses can be recovered from Table 4 through Eq. 7 and agree with the order implied by the absorbance and α (about 2 µm), so the analysis was evidently performed.

**Claims affected.** C-05, C-06, C-07, D-03.

**What would close it.** A table of n(λ), t and fringe orders; the formulae as coded with the correct source.

## Topic 3: XRD and crystallite size

**What the paper does.** One XRD pattern per material, SSD = 18 cm, Cu Kα; phase assignment by JCPDS marks; Scherrer D with k = 0.94 and one value per material (pp. 4, 6–7).

**What standard practice requires.** FWHM per peak, correction for instrumental broadening, the peak used, and a note on strain; per-film patterns across the series (C-004; review's judgement; P-27).

**Assessment.** Gap. The patterns identify the phases, and the amorphous Sb2S3 film shows no Bragg peaks. The CdSe indexing is invalid for a hexagonal cell, the panel labels are interchanged, one D is given for several peaks, no uncertainty is given, and the pattern of a blank glass slide, which would separate the film's hump from the substrate halo in Fig. 3c, is absent. XRD was not measured across the SSD series.

**Claims affected.** A-02, B-01–B-04, B-07, C-04.

**What would close it.** XRD of all 12 films with FWHM and instrument correction, and a blank-substrate pattern.

## Topic 4: Composition by EDX

**What the paper does.** One spectrum per material at SSD = 18 cm, Table 2 listing C, O, Si, Ca with the film elements (p. 5).

**What standard practice requires.** Quantification with stated standards or standardless correction, an uncertainty, attention to line overlap and substrate excitation, and the number of areas averaged (review's judgement; P-29).

**Assessment.** Gap for quantification, sound for presence. The elements are visible. Table 2 contradicts the text about what was excluded (B-06), the ratios depart from the formulae (Cd:Te 0.80, Cd:Se 1.49, Sb:S 0.99 against 0.667) with no comment, Si and Ca of the substrate appear at 10.5 % and 2.2 %, which shows the beam sampled the substrate, and the Sb L, Ca K and Te L lines overlap within a few hundred eV (recollection). The film Sb2S3 is amorphous and its identity rests on this one spectrum.

**Claims affected.** A-04, B-05, B-06.

**What would close it.** EDX at several spots and at each SSD with uncertainty, and a method independent of overlap (XPS, WDS or RBS).

## Topic 5: Optical spectra, absorption coefficient and Tauc analysis

**What the paper does.** UV-Vis transmittance and absorbance for all 12 films, α = 2.303 A/t, Tauc with m = 2, Eg by tangent extrapolation (pp. 7–9).

**What standard practice requires.** State the Tauc fit range and procedure and the exponent tested, check the sensitivity of Eg to the range, treat reflection and interference (α from A ignores reflection), and give an uncertainty (C-003; review's judgement; P-26, P-10).

**Assessment.** Mixed. The measurements cover all 12 films, the band gaps are in the expected ranges and are independent of the thickness error since the intercept does not depend on the vertical scale (C-09). The gaps are quoted to three decimals without uncertainty, the tangent construction and fit range are not described, D4 has no clear straight section, the Sb2S3 films show sub-gap bumps at the edge, only m = 2 is tried, α is computed from A with no reflection correction, Fig. 6 mixes wavelength and energy axes, and Table 1, to which the text refers for Eg and t, holds neither.

**Claims affected.** C-01–C-04, C-07–C-12, E-01–E-03.

**What would close it.** Tauc plots with the fit window marked, Eg against window, an uncertainty, and α from T and R with the independent thickness.

## Topic 6: Electrical measurement

**What the paper does.** I–V at ±5 V, dark, room temperature, "four-probe configuration" and Keithley 2450; ρ from Eq. 7 with t; σ = 1/ρ (Sec. 3, Sec. 4.4).

**What standard practice requires.** A stated probe spacing and sample size, the correction factors for the geometry, a definition of V (between inner probes), a blank-substrate control for high-resistance films, and attention to electrometer loading (C-005; review's judgement; P-28, P-6).

**Assessment.** Gap. R, the quantity measured, is consistent between Fig. 8 and Table 4 and σ = 1/ρ is exact. Everything that makes the number mean ρ is missing: probe geometry, the voltage definition (the axis says "Applied voltage"), the thickness, a blank, and the electrodes. At 3–7×10¹⁰ Ω, leakage on the substrate or fixture can contribute and the conductivity of all three materials lies within a factor of 2.4 (not tested).

**Claims affected.** D-01–D-06, E-01.

**What would close it.** Probe geometry and V definition, a blank slide, and R at a second probe spacing or by a second method.

## Topic 7: Replication, uncertainty and statistics

**What the paper does.** One film per SSD per material, no repeats, no uncertainty on any value (Tables 3–4, Figs. 7–9).

**What standard practice requires.** Reproducibility between nominally identical films is the scale against which the effect of a parameter is read; derived quantities carry propagated uncertainties (P-3, P-4, P-19, P-20, P-22).

**Assessment.** Gap, and the main reason the SSD dependences are not established. The Eg and σ changes (0.01–0.06 eV; ±15–25 % in σ) cannot be judged against scatter. Values are quoted to three or four digits. Trends are read by joining points with lines.

**Claims affected.** C-02, C-03, D-06, E-01.

**What would close it.** At least three films at each of two SSDs, with Eg, t and σ for each, so that the difference can be compared with the film-to-film scatter.

## Topic 8: Consistency of labels, tables and figures

**What the paper does.** Twelve sample codes, tables and figures that cross-refer.

**What standard practice requires.** The same sample names and values everywhere and axis labels that match captions (P-15, P-17).

**Assessment.** Gap, mostly cosmetic. Fig. 3 and Fig. 4 captions have panels (a) and (b) interchanged; Table 1 labels B1–B4 as CdTe and holds none of the quantities its caption and the text attribute to it; Table 4 has "D4" twice and no D3 and its caption omits Sb2S3; Fig. 6's caption says wavelength for energy-axis panels; the EDX text and Table 2 disagree. The numerical content of Table 4 is internally consistent and agrees with Fig. 8 and Fig. 9.

**Claims affected.** A-03, B-06, B-07, C-12, D-05.

**What would close it.** A corrected set of tables and captions.

## Topic 9: Availability of data and code

**What the paper does.** No statement about data or code; the figures' data are not given as numbers except Eg and Table 4.

**What standard practice requires.** A pointer to the spectra, I–V curves and XRD patterns, or a stated reason why not (C-AVAILABILITY; P-1, P-2).

**Assessment.** Gap. The analysis steps are not specified precisely enough to repeat (Tauc range, envelope picking, Eq. 7 inputs).

**Claims affected.** None directly; reproducibility of C-02, C-05, D-03.

**What would close it.** Deposition of the raw spectra and I–V data in a repository and a description of the analysis.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability statement | departs | Topic 9 |
| P-2 | Analysis repeatable | departs | Topics 2, 5, 6, 9 |
| P-3 | Uncertainty on headline quantities | departs | C-02; Topic 7 |
| P-4 | Uncertainty propagated into α, ρ, σ | departs | D-03, D-06; Topic 7 |
| P-5 | Instrument calibration described | not enough detail to tell | Sec. 3; Topics 3–6 |
| P-6 | Control where effect is absent | departs | D-03; Topics 6, 7 |
| P-7 | Alternatives to the interpretation tested | departs | C-04 |
| P-8 | Processing steps described | departs | B-06; Topics 4, 5 |
| P-9 | Raw next to processed data | departs | D-01; Topic 5 |
| P-10 | Eg robust to fit range | not enough detail to tell | C-02; Topic 5 |
| P-11 | Evidence in proportion for tier-2 claims | departs | E-01–E-03 |
| P-12 | Independent lines of evidence | departs | D-04; E-02 |
| P-13 | Conclusions matched to results | departs | C-03, E-01 |
| P-14 | Values beyond limits | complies | C-09 (values are in the usual ranges; Sb2S3 Eg above the paper's own quoted range is noted) |
| P-15 | Same samples and values everywhere | departs | A-03, D-05; Topic 8 |
| P-16 | Derived numbers recomputable | complies | σ = 1/ρ in Table 4; D-03 (t not given for ρ) |
| P-17 | Figures show what text says | departs | B-07, C-07, C-12; Topic 8 |
| P-18 | Separate panels show different data | complies | Figs. 4, 6, 7, 8 show distinct traces; Fig. 3 panels differ |
| P-19 | Independent films and depositions | departs | D-06; Topic 7 |
| P-20 | Effect sizes with uncertainties | departs | C-02, D-06 |
| P-21 | Analysis choices fixed or disclosed | departs | Topics 3, 5 |
| P-22 | Scatter fits the measurement | not enough detail to tell | D-06 (no replicates to compare) |
| P-23 | Thickness compatible with source mass | departs | C-05; Topic 1 |
| P-24 | Deposition parameters reported and fixed | departs | Topic 1 |
| P-25 | Envelope formulae, source, n and t reported | departs | C-05, C-06; Topic 2 |
| P-26 | Tauc procedure, exponent, uncertainty | departs | C-02, C-08; Topic 5 |
| P-27 | Scherrer details | departs | B-04; Topic 3 |
| P-28 | Four-probe details | departs | D-02, D-03; Topic 6 |
| P-29 | EDX quantification and identity | departs | A-04, B-06; Topic 4 |

## Effect on verdicts

No verdict changed.
