# Phase 5: Methods deep-dive

## Topic 1: Samples and specimens

**What the paper does.** Flux-grown Sr2IrO4 crystals (SrCl2 flux, 1:7) following [9]; one crystal for RXD/XPCS ("using single-crystal of Sr2IrO4", Sec. II); powder for XPD ground from crystals of the same batch. No composition, oxygen stoichiometry, magnetization, or independent TN measurement. Phase identity by powder XRD (Fig. 1(f)).

**What standard practice requires.** For a claim that one crystal hosts two magnetic components with different ordering temperatures, evidence that the crystal is a single grain and that the components are not separate regions (T-CRYSTAL-GROWTH 7; CL-EXOTIC-GROUND-STATES 2), and that the specimen whose structure is refined is equivalent to the one whose magnetism is measured (T-CRYSTAL-GROWTH 8).

**Assessment.** Gap. The two-component (1 2 0) rocking curve (Fig. 1(g)) with ~0.1° offset is what two crystallites would give, and the paper's TN ≈ 244 K for the minor component is higher than the 224–229 K reported for other crystals [C-001, C-002, C-008], while its T3D ≈ 225 K matches them. Sample-dependent oxygen content or strain is a known source of TN variation in iridates and is not checked. The structural (powder) and magnetic (crystal) data are compared across specimens.

**Claims affected.** B-05, B-09, C-08, C-09, D-04, E-06.

**What would close it.** A charge-Bragg rocking curve on the same crystal; magnetization of the crystal and of the powder; a second crystal.

## Topic 2: Resonant X-ray diffraction and the critical-exponent analysis

**What the paper does.** Rocking scans of (1 2 0) and (3 2 4̄) at the Ir L3 edge (energy scans in SM Figs. 2–3), 100–300 K, unfocused ~200 µm beam; integrated intensities referenced to the highest-temperature point; Eq. 3 (seven parameters) fitted over 100–250 K; single power laws for (3 2 4̄); FWHM fits for ν.

**What standard practice requires.** Exponents from fits close to Tc (1 − T/Tc ≲ 0.1), with the fit range, how Tc was fixed, background treatment, and range dependence of β stated (CL-PHASE-TRANSITIONS 5); parameter correlations and residuals (T-MODEL-FITTING 2, 4, 7). Vale et al. [C-002] is an example on this material: 1 − T/TN from 10⁻³ to 10⁻¹, χ² profile in TN, β = 0.195(4).

**Assessment.** Gap. Fits span 100–250 K (to T/TN ≈ 0.4) and so give effective exponents; uncertainties (e.g. ± 0.03 K on T3D) are not credible for the data spacing; residuals and correlations are absent; the TN in Table I (244 K) differs from the text (240 K); the Pk2 label in Fig. 2(b) conflicts with the text (B-04). Sound: resonance is demonstrated by energy dependence (SM Figs. 2–3), and the data themselves (SM Fig. 4) are shown.

**Claims affected.** B-05 to B-11, C-08, C-09.

**What would close it.** Near-TN fits with range dependence, residuals and a χ² profile in TN; L-scans to test the dimensionality of each component.

## Topic 3: Powder diffraction and Rietveld refinement

**What the paper does.** 75 keV powder diffraction, 15–375 K in 5 K steps; Rietveld refinement of lattice and atomic parameters (SM Table I: GOF 61.8–66.4, Rwp 14–15 %); octahedral rotation, bond lengths and their derivative plotted without error bars (Fig. 3); "total scattering" measured but no PDF analysis.

**What standard practice requires.** A refinement whose model is physically plausible and whose parameter uncertainties are stated (T-XRD 6); comparison with established structural values; for oxygen positions in a heavy-atom oxide, evidence that they are determined by the X-ray data.

**Assessment.** Gap. GOF ≈ 65, a negative Uiso for Sr at 15 K, an O1 Uiso that decreases on warming, and constrained O1 = O2 Uiso point to an imperfect model or data-weighting problem. The refined rotation (8.3–9.2°), basal bond (1.963–1.965 Å) and apical/basal ratio (1.06–1.077) differ from single-crystal neutron values (11.8°, 1.981 Å, 1.037) [C-008]. The anomalies interpreted (0.002 Å in d(Ir–O1), ~0.9° in θoct, derivative minima) are not compared with the parameter uncertainties. Lattice parameters (C-01) are robust; oxygen-derived quantities are not shown to be.

**Claims affected.** C-02 to C-12, E-08.

**What would close it.** Refinement details and esd's for O1 x and O2 z; PDF analysis of the total-scattering data that were collected; a neutron or single-crystal cross-check.

## Topic 4: Background subtraction for the c-axis strain

**What the paper does.** Δcmag = c minus a linear fit to T > 340 K (Fig. 3(c) inset); the main panel plots "dc(T)/dT − High-T slope" with a baseline at 1.0 and fits a power law.

**What standard practice requires.** A non-magnetic background with physical form (Debye/Grüneisen) fitted over a range well above TN, and a test of sensitivity to that choice (C-PROCESSING 3); the plotted quantity should be the one fitted.

**Assessment.** Gap. The linear baseline over 340–375 K has a slope about 2.5 times that of 250–340 K (Fig. 2(d)), so Δc accumulates from ~330 K, far above TN (C-11). The fitted quantity and its units do not match the text (C-12).

**Claims affected.** C-11, C-12, C-09.

**What would close it.** Δcmag with two or three background models and the fit on Δcmag itself.

## Topic 5: XPCS acquisition, normalization and controls

**What the paper does.** CHX, ~50 µm focused beam at the Ir L3 edge, Eiger 1M (75 µm pixels) at 1.5 m, 1 Hz for 30 min per temperature after 1 h equilibration; scikit-beam multi-tau correlation on percentile-selected ROIs; background from a Savitzky–Golay-filtered time average; |F|² from g2 with β and g∞ fitted (SM Fig. 9) or g∞ = 1 (main text).

**What standard practice requires.** Speckle contrast compared with that expected from coherence and pixel size (P-31; Sutton [C-011], not opened); stationarity shown with two-time correlation maps (P-32; [C-012], not opened); X-ray-induced dynamics excluded by flux variation (P-33) [C-010]; raw g2 with g2 = 1 and a consistent normalization (P-34); a drift control such as a lattice Bragg speckle, as in the cited method paper [C-003]; series several times longer than the longest τ.

**Assessment.** Gap, and the one that matters most for the headline dynamics claims. Expected speckle size (~3 µm) is far below the 75 µm pixel; measured decay amplitudes are 0.003–0.012. g2(∞) is 1.085 and 1.073 at 200 and 210 K but 1.004 and 1.002 at 215 and 220 K, and g2(1) − 1 falls 14-fold between 200 and 215 K, unexplained. The text and SM state different g∞ rules. Slow τ (1000–3000 s) is comparable to or longer than the 1800 s series. No two-time maps, dose test, repeat series or reference speckle. Sound: the raw g2 curves and fitted parameters are shown in the SM, which made these checks possible.

**Claims affected.** A-03, D-02, D-04, D-06, D-08 to D-12, E-06.

**What would close it.** Two-time correlation maps; per-pixel (symmetric) normalization; attenuated-beam repeats; a charge-peak reference series; longer series at 100 K.

## Topic 6: Consistency between techniques and temperatures

**What the paper does.** Combines TN from RXD (244/240 K, 225–227 K), structural onsets (243, 240 K), α minima (210, 240 K), and XPCS (100 K, 170–220 K).

**What standard practice requires.** Quantities obtained in different ways agree in value and label (C-CONSISTENCY 1).

**Assessment.** Gap. TN is 244 K (Table I) and 240 K (text); 210 K is called T3D in the Fig. 3(b) caption and T2D−3D in the text; structural onsets match the minority magnetic component rather than the majority 3D order; Pk2's temperature range differs between text and Fig. 2(b); references [13]/[40] are duplicates and [62]/[63] carry other papers' identifiers. Sound: lattice parameters agree between Fig. 2(c,d), SM Table I and SM Fig. 5.

**Claims affected.** B-04, B-05, C-05, C-08, C-09, E-05.

**What would close it.** A single table of transition temperatures with uncertainties, used consistently.

## Topic 7: Availability

**What the paper does.** Supplementary PDF on arXiv; no data or code statement; software named (scikit-beam) without scripts.

**What standard practice requires.** Data for the main figures and analysis code, or a stated reason (C-AVAILABILITY 1–2).

**Assessment.** Gap. The XPCS normalization questions (Topic 5) can only be resolved with the image stacks or the correlation code.

**Claims affected.** D-02 to D-12.

**What would close it.** Deposit of reduced g2 data, refined structural parameters with esd's, and the analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code or analysis detail | departs | Topic 7; SM Sec. I partly describes the pipeline |
| P-3 | Same value everywhere | departs | B-04, B-05, C-05; Topic 6 |
| P-4 | Derived numbers recomputable | complies | D-07 (⟨γ⟩ = 1.80); C-04 (θ from d and a) |
| P-5 | Figures show what text says | departs | B-04, C-11, C-12, D-08 |
| P-6 | Null comparison | departs | Topic 5 (no reference speckle); C-11 (no non-magnetic test) |
| P-7 | Alternatives tested | departs | B-09, D-02, D-06, E-06 |
| P-8 | Tier-3 evidence strength | departs | E-06, E-07, E-09 |
| P-9 | Independent lines of evidence | departs | C-08, C-09 (one structural line; c-strain fails) |
| P-10 | Conclusions matched to results | departs | E-06 to E-09, D-10 |
| P-11 | Processing steps described | not enough detail to tell | Topics 2, 4, 5 |
| P-12 | Unprocessed data shown | complies | SM Figs. 4, 7–9 show raw rocking curves and g2 |
| P-13 | Robustness to processing | departs | C-11 (background), D-06/D-08 (g∞) |
| P-14 | Sample size, replication | departs | Topic 1; D-02, D-09 (one series per T) |
| P-15 | Effect sizes with uncertainties | departs | B-06, B-08, C-08, C-09 |
| P-16 | Scatter matches uncertainties | departs | B-05 (± 0.03 K), C-05, C-12 |
| P-17 | Uncertainties stated | departs | Fig. 3(a,b) no error bars; ν without uncertainty |
| P-18 | Uncertainties propagated | departs | C-05 (derivative), C-12 |
| P-19 | Order parameter measured | complies | Fig. 2(a) magnetic intensities |
| P-20 | Critical-fit range and Tc | departs | Topic 2; B-05 to B-11, C-07 |
| P-21 | Transition width / Tc spread | departs | B-05, B-09; Topic 1 |
| P-22 | Order from main phase | not enough detail to tell | B-09 (minority component's origin) |
| P-23 | Disorder quantified | departs | E-07; Sec. IV.A.1 speculation untested |
| P-24 | Growth, composition, single grain | departs | Topic 1 |
| P-25 | Normalization, momentum coverage | departs | B-02 (no L-scans) |
| P-26 | Refinement plausibility | departs | Topic 3; C-10 |
| P-27 | Model, parameters, residuals | departs | B-05, C-07, D-02 |
| P-28 | Beam damage, resolution, configuration | departs | Topic 5 (no dose test); configuration largely reported |
| P-29 | Number of samples | departs | Topic 1 |
| P-30 | Stationarity, decades of τ | departs | A-03, D-06, D-10 |
| P-31 | Speckle contrast vs expected | departs | Topic 5 |
| P-32 | Two-time correlation / stationarity | departs | A-03; Topic 5 |
| P-33 | X-ray-induced dynamics test | departs | Topic 5 |
| P-34 | g2 normalization and baseline | departs | D-08; Topic 5 |
| P-35 | q-dependence for ballistic relaxation | departs | D-12, E-05 |
| P-36 | Accepted class exponents, discrimination | departs | B-06, B-08, C-08 (2D XY quoted as 0.26 vs 0.23 [C-009]) |

## Effect on verdicts

No verdict changed.
