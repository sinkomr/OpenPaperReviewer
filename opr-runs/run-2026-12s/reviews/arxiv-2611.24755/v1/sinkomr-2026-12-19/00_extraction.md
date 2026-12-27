# Phase 0: Extraction

Page numbers are the printed page numbers of the 15-page arXiv PDF (page 1 = title and introduction). Values read off plots were read from the panel enlarged at 300 dpi.

## 1. Bibliographic header

- **Title:** Grain-size distribution characterization from single-shot x-ray diffraction using hierarchical Bayesian multi-emitter analysis
- **Authors as printed:** Hyun Sang Park, Gannon Murray, Rohit Berlia, David Elbert, Timothy P. Weihs, Todd C. Hufnagel
- **Venue:** arXiv preprint, cond-mat.mtrl-sci; manuscript dated "September 2026" on the title page; arXiv submission 18 Nov 2026.
- **Identifier:** arXiv:2611.24755, version v1 (the only version on 2026-12-19).
- **Publicly available:** yes (arXiv PDF, https://arxiv.org/pdf/2611.24755v1).
- **Landing page (https://arxiv.org/abs/2611.24755v1, opened 2026-12-19):** no correction, expression of concern, withdrawal or retraction notice; no comments field; no ancillary files listed; one version (v1).
- No published (journal) version was found referenced on the landing page.

## 2. Abstract (verbatim from the paper, p. 1)

> The distribution of grain sizes in a polycrystalline material can be determined from a 2D x-ray diffraction pattern by counting and characterizing diffraction spots, so long as the spots are discrete. This approach breaks down if there is substantial overlap of the reflections due to either a large number of grains in the scattering volume or crowding of spots caused by crystallographic texture. As a result, the spot-counting approach to grain size determination is infeasible for many situations of practical interest.
> We address this limitation by applying hierarchical probabilistic learning using a reversible-jump Markov chain Monte Carlo framework to jointly infer diffraction spot populations and their intensity distributions. Using synthetic diffraction patterns, we show how this hierarchical model allows recovery of diffraction peak intensities across a wide variety of grain-size distributions and crystallographic textures. From the recovered peak intensities we infer grain-size distributions themselves and characterize the regimes of grain size and texture for which this approach is practical. Finally, we demonstrate the application of our technique by comparing grain-size distributions in Cu-Ti alloy specimens obtained from 2D x-ray diffraction patterns with those from electron backscatter diffraction (EBSD). This method of grain-size distribution determination is expected to be particularly useful in the context of high-throughput experimentation, where the minimal sample preparation requirements and short exposure times of single-shot x-ray diffraction are substantial advantages relative to microscopy techniques.

The abstract on the arXiv listing is identical to the paper's (apart from the "Abstract:" prefix and the paragraph break).

## 3. Figures, tables and equations

There are no numbered tables. Eqs. (1)-(9) are in the supplement.

**Fig. 1 (p. 2)** Workflow schematic: target GSD (a) → synthetic XRD pattern (b) → RJMCMC reconstructed spot intensities (c) → inferred GSD (d). Simulated Cu {1 1 1} ring. No numerical values.

**Fig. 2 (p. 3)** Synthetic lognormal GSDs, modes 4, 6, 8, 10 µm, random orientation (1 MRD), 250 µm beam. Rows: pattern with ring window (a-d); histograms of "fraction of total intensity/bin" vs "apparent reflection volume" (e-h); histograms of "fraction of total grain volume/bin" vs "3D equivalent-sphere grain diameter" (i-l). Printed values:
  - Intensity-histogram RMSE (e-h): 0.0540 (4 µm), 0.0192 (6 µm), 0.0097 (8 µm), 0.0072 (10 µm).
  - GSD-histogram RMSE (i-l): 0.0548, 0.0168, 0.0070, 0.0106.
  - "spots counted": 2,064; 1,180; 620; 328.
  - Text, p. 3: at 6 µm mode the mean nearest-neighbour spacing is "approximately 0.786 times the nominal full widths at half-maximum", 74.7 % of spots have a neighbour within one FWHM, RMSE "less than 0.02 (fig. 2 b, f, j)".
  - Visually (4 µm, panels e, i): recovered histogram is shifted to larger values and narrower than truth; peak of recovered GSD in (i) ≈ 6 µm vs truth ≈ 4-5 µm (±1 µm, bin width read from plot).

**Fig. 3 (p. 4)** Larger lognormal modes 10, 20, 30, 40 µm, 510 µm beam; single scan (a-d) vs aggregate of five scans (e-h). Printed "spots": single 1,232 / 174 / 61 / 19; aggregate 6,358 / 863 / 290 / 121. No RMSE values are printed on this figure. The single-scan recoveries for 30 and 40 µm are visibly jagged, with isolated spikes (40 µm single scan: spike near 25-30 µm of height ≈ 0.14 against truth ≈ 0.04); the aggregate panels (g, h) show isolated bins near 70-85 µm that are absent from truth.

**Fig. 4 (p. 4)** 8 µm mode, [0 0 1] fibre texture 1, 25, 45, 65 MRD. RMSE (e-h): 0.0070, 0.0101, 0.0161, 0.0275; spots counted 620, 609, 466, 291. At 65 MRD the recovered histogram peaks near 11-12 µm against truth ≈ 9-10 µm (±1 µm; re-read at 600 dpi in Phase 7; earlier reading of 14-15 µm was wrong), with a tail to 22 µm. Panel (e) has the same RMSE (0.0070) and spot count (620) as Fig. 2 (k); the captions do not say it is the same realization.

**Fig. 5 (p. 5)** Experimental Cu-Ti films (caption says "200 µm thick"): patterns (a-d) at 0.7, 3, 4, 5 at.% Ti; histograms (e-h) of "fraction of total section area / bin" vs "2D section equivalent-circle diameter", EBSD (filled) vs XRD posterior mean (dashed), 2.45 µm bins. "spots": 4,484; 2,177; 3,643; 740. Values read from the 300 dpi crop (± about one 2.45 µm bin on position, ± 0.02 on fraction):
  - 0.7 at.% (e): EBSD mass concentrated at 0-5 µm (first bin extends above the plotted y-range of 0.4, so the axis clips it; second bin ≈ 0.21); XRD is broad with a maximum near 35 µm (≈ 0.10) spanning ≈ 10-50 µm. Essentially no overlap in position of the two modes.
  - 3 at.% (f): EBSD mode ≈ 5-8 µm (≈ 0.23); XRD mode ≈ 12-15 µm (≈ 0.21); XRD shifted to larger sizes.
  - 4 at.% (g): XRD sharp peak ≈ 5-7 µm (≈ 0.30) vs EBSD ≈ 0.19 at the same bin; XRD has a long tail to ≈ 35 µm (≈ 0.02).
  - 5 at.% (h): EBSD and XRD both peak at 10-15 µm (≈ 0.10-0.12); XRD has an excess tail between 25 and 50 µm.
  - Patterns: (a) shows strong, nearly continuous rings with intensity concentrated near the left and right azimuths, plus detector gap lines; (d) shows discrete spots. Colour scale log(1+counts/pixel), 0-4.
  - Text, p. 5: 4 at.% integrated intensity around the {1 1 1} ring "about 22% lower" than 3 at.%, interpreted as "likely due to texture". No quantitative agreement metric (RMSE, distance between distributions, mean size) is given for the experimental comparison.

**Fig. 6 (p. 6)** Synthetic 3 µm lognormal GSD, 1 MRD, sample-to-detector distance 139.0, 447.4, 755.8, 1372.6 mm (caption: "139 mm to 447.4 mm to 755.8 mm to 1372.6 mm"); intensity-histogram RMSE (e-h): 0.0859, 0.0474, 0.0303, 0.0178. Caption: spot pixel widths held constant while the distance grows.

**Eqs. (1)-(9), pp. 9-13:** (1) excitation error; (2) lognormal-mixture log-intensity density; (3) joint posterior; (4) RJ acceptance probability; (5) position-intensity matching criterion |I_fit/I_true − 1| ≤ 0.25; (6) per-draw histogram fractions; (7) volume/diameter/area from integrated intensity with a coefficient C_h(V); (8) C_h(V) from Kroon-Batenburg et al. (the paper says it inverts "eqs. 2-3" of [27]); (9) spherical-section diameter d_sec = sqrt(D² − 4z²).

## 4. Methods (as stated)

**Synthetic data (pp. 7, 9; Sec. 4.1, 6.1, 6.2).**
- Simulator "2D xray generator" [26] (GitHub link); grains sampled until cumulative volume reaches a target gauge volume; orientations from ODFs with [0 0 1] fibre + random population; MRD 1 to 65.
- FCC Cu, a = 0.3613 nm; In Kα1 0.05121251 nm, Kα2 0.05165571 nm; detector 1000 × 1000 pixels, 75 µm, 138.98 mm from sample; thickness 200 µm; photon flux 5.10848 × 10^6 photons/s "matching a calibrated response from the physical instrument"; scan time 150 s; {1 1 1} ring unless otherwise stated; Kα1:Kα2 flux 2:1 (p. 12).
- Sweeps: Fig. 2: modes 4, 6, 8, 10 µm, 1 MRD, 250 µm spot (one pattern each as shown). Fig. 3: 5 patterns each of 10, 20, 30, 40 µm, 1 MRD, 510 µm spot. Fig. 4: 8 µm mode, 1/25/45/65 MRD. Fig. 6: 3 µm mode, 1 MRD, four distances. All lognormals use σ_lnD = 0.25.
- Grain model "does not enforce a space-filling microstructure or partial illumination of individual grains" (p. 9). Spots simulated with radial Voigt profile and Gaussian tangential profile; grains as volume-preserving ellipsoids.
- Poisson counting noise drawn from expected counts; relative intensity ∝ equivalent volume × |F|² × polarization × excitation weight [27].

**Bayesian model and sampling (pp. 7-8, 10-12; Sec. 4.2, 6.3, 6.4).**
- Fixed detector response, additive background, Poisson likelihood; each reflection family analysed independently; all pixels in the selected annulus enter one joint likelihood.
- Spot responses: paired Gaussians (Kα1/Kα2 doublet) "as we used in our synthetic pattern analysis" (p. 8).
- Shared intensity prior: mixture of up to 3 lognormal populations; P(S = s) = 1/4 for s = 0..3; population means uniform on "explicitly supplied bounds (m_min, m_max)"; log σ uniform between log 0.24 and log 4.5; Dirichlet(1,…,1) weights.
- Spatial prior: ρ = 0.005 components per supported pixel, α_c = 1 ("supplied whole-ring recipe"); background prior: 1/2 mass at 0, 1/2 exponential rate 50/e truncated at 3 counts/pixel.
- Moves: birth, death, position, log-intensity, split, merge, redistribution, ratio 2:2:5:4:2:2:1; two chains (empty and non-empty start); 253,600 warm-up component proposals; ≤150,000 retained states/chain; component capacity 8,192.
- Stopping rule: RMS Monte Carlo standard error of GSD histogram bars (top bins covering 98 % of volume) < 0.003 for two consecutive checks (first check after 5,000 states; then every 1,000).
- Software "grainsize-xrd version 0.2.0" (Python, NumPy, SciPy, Numba, ArviZ); no repository or archive location is given.
- Recovery benchmark (Sec. 6.5): known-catalog matching within 0.25 FWHM and 25 % intensity; histogram RMSE between recovered and true binned fractions; 1 µm bins through 200 µm for stopping criterion. The bin width and number of bins used for the RMSE values in Figs. 2-6 are not stated (figure axes suggest ~1 µm bins in GSD histograms; log-spaced bins in intensity histograms).

**Intensity → size (pp. 8, 12-13; Sec. 4.3, 6.6).** Integrated intensity I_j (both doublet lobes) → apparent volume V_j = C_h(V_j) I_j via a lookup table from the Kroon-Batenburg et al. [27] partiality equations; D_j = (6V/π)^{1/3}; A_j = πD²/4. C_h "conditional on the exposure, reflection and calibration convention." For the experimental data, "the same intensity conversions utilized for analyzing synthetic microstructures are used" (p. 8).

**3D → 2D comparison (p. 13, Eq. 9).** XRD volume-weighted GSD converted to area-weighted section-diameter fractions by a spherical-section transformation [24]: probability of intersecting a plane ∝ D; offset uniform on [−D/2, D/2].

**Samples (p. 8; Sec. 4.4).**
- Free-standing Cu/Ti nanolaminate foils (200 µm thick), magnetron sputtering onto polished brass; 2 OFHC Cu targets (99.99 %) and 1 shielded Ti target (99.95 %); compositional gradient ≈ 0.1 to ≈ 6.5 at.% Ti vertically across each substrate; 1.8 mTorr Ar, base pressure 5 × 10^-6 Torr; carousel 2.5 Hz; 800 W Cu, 770 W Ti; delaminated; solutionized 900 °C, 10 h, vacuum 1 × 10^-6 Torr, oil quench; all specimens heat treated together.
- Samples named in the results: 0.7, 3, 4, 5 at.% Ti (Fig. 5). Samples named in the methods: a gradient from ≈ 0.1 to ≈ 6.5 at.% Ti; the number of foils is not stated. The method of determining the at.% Ti of each analysed point is not stated in this paper.
- EBSD: foils mechanically polished (SiC P4000, 0.05 µm colloidal silica), ion-beam milled (5 kV, 3 mA, 10 min); Tescan MIRA 3 GM SEM with Oxford Symmetry detector, 20 kV; step sizes 0.01 µm to 2 µm "depending on the grain size of each specimen"; Oxford AZtecCrystal; area-weighted GSD as equivalent circle diameter; HAGB threshold 15°.
- XRD: "samples generated from the same batch but were not mechanically polished"; spot size 370 µm (p. 5 and p. 8); laboratory In Kα system described in [23]; the exposure time for the experimental patterns is not stated.

**Left unstated that a reader would need:**
- Exposure/count time, detector distance, beam energy and flux for the experimental patterns of Fig. 5 (the simulations use 150 s and 138.98 mm).
- Whether each EBSD map and each XRD pattern were taken at the same position on the compositional gradient; how composition (at.% Ti) was assigned to each; the area and number of grains of each EBSD map.
- How many foils/specimens/positions; whether more than one XRD pattern or EBSD map per composition was measured.
- Phases present in each analysed sample (the companion paper [23] reports Cu4Ti in the Ti-rich samples, which are not discussed here), texture of the experimental samples (no ODF/pole figure), twin handling in EBSD.
- Azimuthal range of the experimental ring analysed and treatment of detector gaps visible in Fig. 5a-d; fixed spot-response parameters and intensity-population bounds (m_min, m_max) used for each fit.
- How the C_h(V) lookup table inputs (flux calibration, structure factor with Ti in solid solution, B parameter, mosaic spread) were set for the experimental data.
- Run time per fit; number of independent simulated realizations per condition and any spread of the RMSE.
- Any quantitative measure of agreement between XRD and EBSD histograms.
- Any location of the code (grainsize-xrd 0.2.0) or the data.

## 5. Supplementary material

The paper contains its own "Supplemental information" (Sec. 6.1-6.6, pp. 9-13), which is part of the 15-page PDF and was read. No separate supplementary file, ancillary file or data file exists on the arXiv listing. The main text refers to no supplementary item that is missing. The simulator repository [26] (a GitHub link) and the instrument paper [23] (arXiv:2511.14905) are external; [23] was opened for Phase 4.

## 6. Data and code availability (as stated)

No data availability statement and no code availability statement. The simulator is cited as a GitHub repository [26]; the analysis software is named "grainsize-xrd version 0.2.0" (p. 12) with no location.

## 7. Headline claims

| # | Claim (verbatim, trimmed) | Location | Tier |
|---|---|---|---|
| H1 | "this hierarchical model allows recovery of diffraction peak intensities across a wide variety of grain-size distributions and crystallographic textures" | Abstract | 2 |
| H2 | "From the recovered peak intensities we infer grain-size distributions themselves" | Abstract | 3 (recovering a size distribution from overlapping spots in a single stationary pattern exceeds the cited spot-counting approaches) |
| H3 | "characterize the regimes of grain size and texture for which this approach is practical" | Abstract | 2 |
| H4 | "we demonstrate the application of our technique by comparing grain-size distributions in Cu-Ti alloy specimens obtained from 2D x-ray diffraction patterns with those from electron backscatter diffraction (EBSD)" | Abstract; Sec. 2.2 | 2 |
| H5 | "shows good agreement with EBSD in the more favorable experimental cases" | Sec. 3, p. 6 | 2 |
| H6 | "This method … is expected to be particularly useful in the context of high-throughput experimentation, where the minimal sample preparation requirements and short exposure times of single-shot x-ray diffraction are substantial advantages" | Abstract | 2 |
| H7 | "Joint inference removes the need to prescribe fixed intensity or grain-size expectation before running analysis." | Sec. 3, p. 6 | 2 |
| H8 | "Pooling results reduced the GSD RMSE when compared to single diffraction scans in all cases shown." | Sec. 2.1, p. 3 | 1 |
| H9 | "the histogram RMSE decreases monotonically with increasing detector distance" | Sec. 2.3, p. 5 | 1 |
| H10 | "The inferred full integrated intensities are converted to apparent component volumes using a reflection-specific volume/count coefficient, and then to spherical-equivalent diameters." (intensity-to-size conversion is valid) | Sec. 4.3, p. 8; Sec. 6.6 | 3 (no direct test against independent size data other than the EBSD comparison) |
| H11 | "increasing the strength of the texture causes a shift in recovered GSD towards higher relative grain sizes" | Sec. 2.1, p. 4 | 1 |
| H12 | "Our hierarchical Bayesian approach, which jointly infers the intensity prior, extends previous approaches to intensity distribution recovery [11, 13, 25]." | Sec. 3, p. 6 | 1 |

H8, H9, H11 and H12 are specific supporting results; in the Phase 2 registry the headline flag is given only to claims the title and abstract rest on (H1-H7, H10).

## 8. Open questions

- Q-1 (p. 5, Fig. 5e): The XRD GSD of the 0.7 at.% Ti sample peaks near 35 µm while EBSD puts almost all area below ≈ 5 µm. Is this a factor-of-roughly-seven mismatch that "over-prediction" describes?
- Q-2 (p. 5): The 0.7 and 3 at.% Ti samples are said to have "strong texture", but no texture measurement (EBSD ODF, pole figure, MRD) is given for any experimental sample. Where does the texture assignment come from?
- Q-3 (p. 5): The 4 at.% Ti sample's {1 1 1} ring is "22% lower" in intensity than the 3 at.% sample and this is attributed "likely" to texture. Could composition, thickness (sputtered gradient), phase content or beam position produce the same difference? Is the 22 % shown anywhere?
- Q-4 (pp. 5, 8): The XRD pattern and EBSD map for each composition: same foil, same position on the compositional gradient? A gradient of ≈ 6.4 at.% Ti spans the substrate; "same batch" does not say they sampled the same point.
- Q-5 (p. 5, Fig. 5): What is the quantitative agreement for 4 and 5 at.% Ti? No metric, no EBSD sampling uncertainty (grains per map, area, step size) and no XRD credible interval are given.
- Q-6 (p. 6 vs pp. 9, 12): The Discussion says exposures of "∼ 1 s to 10 s per point" but simulated patterns use 150 s, and the companion paper [23] reports a 30 s collection time for the Cu-Ti study. What exposure do the Fig. 5 patterns have, and how does recovery degrade at 1-10 s?
- Q-7 (p. 9): Simulated flux 5.10848 × 10^6 photons/s "matching a calibrated response from the physical instrument"; [23] gives a nominal flux of ∼1 × 10^8 photons/s. Are these the same quantity?
- Q-8 (pp. 2, 3): Abstract and Introduction speak of "a wide variety" of GSDs and "multi-modal" intensity distributions; all synthetic GSDs are unimodal lognormals with σ_lnD = 0.25. Was any bimodal or broader GSD tested?
- Q-9 (pp. 3-4): Each condition in Figs. 2, 4, 6 appears to be one simulated pattern (Fig. 3 has five). Are RMSE differences between conditions larger than realization-to-realization scatter?
- Q-10 (p. 3, Fig. 3): The text says pooling "reduced the GSD RMSE … in all cases shown", but no RMSE values are printed on Fig. 3. Where are they?
- Q-11 (p. 3): "histograms with greater than 1000 counted spots seem to show smooth recovery" but panel 3(f) (863 spots) looks as smooth as 3(e) (6,358). What is the evidence for a 1000-spot threshold?
- Q-12 (pp. 5-6, Fig. 6): Section 2.3 starts from the premise that "a given diffraction spot subtends a fixed solid angle", yet Fig. 6 holds the spot width fixed in pixels while the detector moves 10-fold away. Do the two assumptions describe the same detector?
- Q-13 (pp. 8, 9, 12): The synthetic data are generated with the Kroon-Batenburg et al. intensity model and converted back with the inverse of the same model. Is any independent test of the volume–intensity relation (a sample of known grain volumes) offered?
- Q-14 (p. 12): The conversion needs reflection-, exposure- and calibration-dependent coefficients "external to component fitting". How sensitive is the recovered diameter to a 10-30 % error in flux, structure factor, or mosaic/partiality parameters? Was this propagated?
- Q-15 (p. 8): Experimental fits use paired Gaussian spot responses with fixed response parameters. How were the widths set for real spots, including the peak broadening that [23] reports for Ti-rich samples?
- Q-16 (p. 7): "This approach does, however, assume that sparsely populated and densely populated regions are populated by spots with a common intensity distribution." Is this tested when texture and grain size are correlated (here grain size is independent of orientation by construction)?
- Q-17 (p. 10): Intensity-population mean bounds (m_min, m_max) are "explicitly supplied." Were they chosen with knowledge of the true intensities in the synthetic tests? What values were used for the experimental fits?
- Q-18 (pp. 7, 11): Convergence is defined by the Monte Carlo standard error of the GSD histogram, which measures sampler precision. Is there evidence that chains started from an empty and a non-empty catalog agree (R-hat or equivalent) and that the posterior mean is not stuck in a mode?
- Q-19 (pp. 5, 8): The paper does not say whether the experimental samples contain a second phase. [23] reports Cu4Ti in the Ti-rich samples and broadened peaks; does the 5 at.% specimen contain it, and does it fall on the {1 1 1} ring analysed?
- Q-20 (p. 8): EBSD uses a 15° HAGB threshold. Are Σ3 annealing twin boundaries counted as grain boundaries? Twins change the EBSD GSD substantially in annealed Cu alloys.
- Q-21 (p. 1, 6): The "single-shot" claim: Fig. 3 requires five aggregated patterns for grains of 20 µm and larger. Is the title claim limited to the 4-10 µm range?
- Q-22 (p. 6): "high-throughput" claims no analysis run time. What is the wall-clock time of one RJMCMC fit (up to 150,000 retained states per chain × 344 proposals each)?
- Q-23 (p. 2): [20] (Brewer, Field, Merriman, a chapter on mapping plastic deformation by EBSD) is cited together with [21] for "Joint inference enables intensity information to be shared across the diffraction ring". Does [20] address joint inference?
- Q-24 (p. 5, Fig. 5): The EBSD histogram in 5(e) clips at the top of the y-axis. What is the first-bin value, and how many grains lie below the 2.45 µm bin edge given a 2 µm maximum step size?
- Q-25 (pp. 10-12): No data or code availability statement; the analysis software is named but not located.
No text addressed to a reviewer or to an AI system was found in the paper.
