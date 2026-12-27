# Review of "Grain-size distribution characterization from single-shot x-ray diffraction using hierarchical Bayesian multi-emitter analysis"

| | |
|---|---|
| Paper | arXiv:2611.24755, v1 (18 Nov 2026) |
| Notices on the paper | none found (arXiv listing, opened 2026-12-19) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: seven outside sources were read (the instrument paper [23], the method paper [18] and [28] in full text; [22], the partiality model [27], the astronomy joint-fitting paper [21] and the multi-chain diagnostic paper of Gelman and Rubin (C-009) by abstract, the last three through their Crossref records); the full text of [27], the stereology source [24], the chapter [20] and a few others could only be checked as records, so statements that rest on them are marked unverified below.

## 1. Summary

The paper proposes recovering a grain-size distribution (GSD) from one 2D transmission x-ray diffraction pattern even when diffraction spots overlap, by fitting an unknown number of spots with reversible-jump MCMC and a shared, learned intensity prior, converting spot intensity to grain volume with a partiality model, and comparing the result with EBSD on four Cu-Ti foils. The simulations show that the method recovers the generating distribution for unimodal lognormal distributions with modes of about 6 µm and larger (more with pooled patterns), and that recovery degrades with finer grains and strong fibre texture. The experimental comparison agrees qualitatively with EBSD for the two coarsest-grained foils (4 and 5 at.% Ti), and fails by a factor of at least seven in size for the finest foil (0.7 at.%). The single most important reason for caution is that the evidence for the volume-from-intensity conversion, which turns the fit into a grain-size distribution, is a synthetic test that generates and inverts data with the same intensity model, plus an unquantified EBSD match on two foils whose comparison conditions (exposure, positions, texture, phases, EBSD grain counts) are not given. The method-level claims (that the model recovers spot intensities across a wide variety of GSDs and textures, and that it removes the need for prescribed priors) are broader than the single-family, single-realization simulations and the bounded priors justify.

**In plain language.** The authors want to tell how big the crystals (grains) in a metal are by shining x-rays through it and measuring how bright each diffraction spot is. When grains are small, the spots pile up and cannot be counted; the authors use a statistical program to separate them. On computer-generated patterns it works for medium-size grains but not for very small ones or for strongly aligned grains. On real copper-titanium foils it gives roughly the right answer for the two coarser samples and a badly wrong one for the finest, so it is not yet shown to work on fine-grained material or to be fast enough for high-throughput use.

## 2. What the paper establishes

- A fully specified Bayesian multi-emitter model for ring-shaped diffraction data, with a shared mixture-of-lognormal intensity prior, an unknown number of spots and a stopping rule based on the Monte Carlo standard error (B-03, Supported; the method basis [18] and [28] were opened and support their use, C-004, C-005).
- In simulated patterns from the same model, intensity and GSD histograms are recovered with RMSE of about 0.007-0.019 for lognormal modes of 6-10 µm (σ_lnD = 0.25, random orientation) despite substantial spot overlap at 6 µm (C-03, C-05, C-06, Supported), and are not recovered for 4 µm modes (C-04, Supported). Pooling five patterns improves recovery for 10-40 µm modes (C-09 Supported; C-08 visually plausible but RMSE not shown).
- Increasing [0 0 1] fibre texture at fixed GSD pushes the recovered distribution to larger sizes, consistent with merging of weak spots into bright ones (C-10, C-11, C-12, Supported).
- The 4 at.% and 5 at.% Ti foils show XRD- and EBSD-derived GSDs with similar modes and widths (D-03, D-06, Supported), and the sphere-section transform used to compare 3D and 2D distributions is the standard construction (D-01, Supported).
- In the simulation, detector distance reduces the recovery error (E-01, Supported), and the instrument of [23] indeed improves angular resolution with distance.
- The paper states several of its own limits openly (overlap with small grains or strong texture; a common-intensity assumption; the need for adequate grain counts), which narrows what can be said about the method's reach.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

Phase 7 re-rated two findings that first stood as Major to Minor after a defence pass (B-02 and D-07, which are Discussion sentences and not headline claims); the reasons are in the scrutiny blocks and in `07_verification.md`, and the findings are kept under section 4. The defence pass left the other Major findings unchanged.

#### I-1: The intensity-to-grain-volume conversion is not independently tested, and the synthetic recoveries do not test it (B-04, C-07)

The conversion from integrated spot intensity to grain volume (Eq. 7-8, a lookup built from the partiality model of [27]) is what makes the fitted spot catalogue a grain-size distribution. In the simulator the intensity of each grain follows the same relation (p. 9, "Relative integrated intensity is proportional to equivalent grain volume, squared basis structure factor, polarization and excitation weight [27]"), and the analysis inverts that relation, so agreement in Figs. 2-4 and 6 tests the sampler and the decomposition, not whether real foils scatter that way. The only test against independent data is the EBSD comparison (Fig. 5), where two of four foils agree qualitatively. The inputs for the experimental conversion (flux calibration, structure factor with Ti in solid solution, the angular parameter B, the offset distribution) are not given, the simulated flux (5.1 × 10^6 photons/s) is not the nominal flux of [23] (about 10^8 photons/s) without explanation (B-06), and no uncertainty on the diameter is propagated. Because D ∝ V^1/3 the diameter is only mildly sensitive to calibration (a 30 % volume error is a 9 % error in D; calculation), so calibration alone cannot explain the 0.7 at.% failure, but it would shift every well-matched case by several per cent. Only the abstract of the source of the model [27] could be read (Crossref record, C-002): it describes a partiality model for still data from protein crystals, and its equations were not read, so whether they apply to metal grains in a convergent Kα doublet beam is unverified. The grain-size distributions the paper reports (C-07: "From the recovered peak intensities we infer grain-size distributions themselves") rest on this conversion, and C-07 itself is narrower than written: the abstract motivates the method by the failure of spot counting under overlap, and the inference fails in that regime (4 µm in simulation, the 0.7 at.% foil in experiment). What would resolve it: a specimen with independently measured 3D grain volumes (HEDM or DCT) analysed with stated conversion inputs, a data set generated with a different intensity law, and an uncertainty budget for D.

#### I-2: The experimental comparison with EBSD is qualitative, covers two favourable foils, and omits the conditions needed to interpret it (D-08)

Fig. 5 is the paper's only test against reality. The XRD distribution of the 0.7 at.% foil peaks near 35 µm while the EBSD area is concentrated below about 5 µm (a factor of 7 to 10: the EBSD mode lies in the 2.5-5 µm bin, which the y-axis clips); the 3 at.% foil is displaced by about a factor of two; the 4 and 5 at.% foils agree in mode and width, with a peak about 60 % higher in XRD at 4 at.% and an XRD tail not seen in EBSD at 5 at.% (read from the 300 dpi crop, ± one 2.45 µm bin). No agreement metric, XRD interval or EBSD uncertainty is given; there is one pattern and one EBSD map per composition; the EBSD grain counts and area, the positions of the two measurements along a compositional gradient of about 6.4 at.% Ti, the XRD exposure, the texture, the phase content (the companion paper [23] reports Cu4Ti and peak broadening in the Ti-rich foils, C-001) and twin handling under the 15° threshold are not given. The explanations offered for the differences between foils (strong texture for 0.7 at.%, a 22 % weaker ring from texture for 4 at.%) have no texture measurement behind them (D-04 Unsupported); the paper's own spot counts show more recovered components at 4 at.% (3,643) than at 3 at.% (2,177), the opposite of "less spot crowding" (D-05); and the experimental over-prediction (at least about 7 in D) is several times larger than any over-prediction shown in simulation (up to about 1.5 in D, D-02). The abstract sentence itself says only that a comparison is made, but Sec. 2.2 (p. 4) opens "We validate our analysis method", and the data show agreement where spots are least overlapped and failure where they are most, which is a demonstration of a boundary rather than a validation. What would resolve it: every composition of the gradient with matched positions, several XRD patterns and EBSD maps per composition, grain counts, bootstrap intervals and an agreement metric.

The related Discussion sentence, "good agreement with EBSD in the more favorable experimental cases" (D-07), is already limited by the paper to the favourable cases and is listed under the minor points.

#### I-3: The synthetic study covers a narrow family and does not characterize regimes (C-01, C-02, C-13)

The abstract speaks of recovery "across a wide variety of grain-size distributions and crystallographic textures" and of characterizing "the regimes of grain size and texture for which this approach is practical". All distributions are unimodal lognormals of one width (σ_lnD = 0.25, p. 9), although the prior is motivated by multimodal intensity distributions. The only texture test is one 8 µm distribution with one [0 0 1] fibre series, and it reports grain-size, not intensity, histograms (Fig. 4); the recovery error grows by a factor of 3.9 from 1 to 65 MRD and the recovered peak is about 20 % too large at 65 MRD (about 11-12 µm against 9-10 µm, with a tail to 22 µm). Detector distance is explored at one size (3 µm). Each condition is one realization (five for Fig. 3), so differences such as RMSE 0.0070 to 0.0106 (Fig. 2k, l) cannot be separated from scatter. No success criterion is defined, and there is no size × texture map, so "regimes" are a handful of isolated points (about 6 µm and above at 1 MRD with a 250 µm spot; 8 µm up to about 25-45 MRD). Grain size is independent of orientation by construction, which real textured metals violate. What would resolve it: sweeps of width, bimodal mixtures, texture types and strengths with replicates and a stated pass criterion.

#### I-4: Usefulness for short-exposure, high-throughput work is not demonstrated (F-01)

The abstract rests its significance on "short exposure times of single-shot x-ray diffraction". The synthetic exposure is 150 s (Sec. 6.2), the experimental exposure is not stated (the Cu-Ti study of [23] used 30 s per point), no recovery test at the 1-10 s the Discussion quotes is shown, no analysis time is given (the method of [18] took about 8 hours for 12,000 frames, C-004, and each fit here runs up to 150,000 retained states per chain), and recovery of grains of 20 µm and larger needed five pooled patterns (Fig. 3), so "single-shot" holds for mid-sized grains only. The statement is hedged ("expected to be"), and the instrument's ability to acquire patterns in 1 s is supported by [23] (C-001). What would resolve it: recovery at 1, 10 and 30 s simulated exposure and wall-clock time per fit.

## 4. Minor and cosmetic points

- B-02 (Discussion sentence, not a headline claim; was Major, lowered in Phase 7): "removes the need to prescribe fixed intensity or grain-size expectation" (p. 6) holds in that no single value is imposed, and the paper states the bounds in Sec. 6.3 (p. 10: the intensity-population means are uniform over "explicitly supplied bounds", the log-σ is bounded, ρ = 0.005 per pixel, α_c = 1, response widths fixed). Because intensity maps monotonically onto volume (Eq. 7), a bound on the intensity populations bounds the diameters that can be assigned, and the bound values used for the simulations and for the experimental fits are not reported, nor is any sensitivity to them. What would resolve it: the bounds used, and results under bounds widened by one and two decades and with altered ρ, α_c.
- D-07 (Discussion sentence, not a headline claim; was Major, lowered in Phase 7): "good agreement with EBSD in the more favorable experimental cases" (p. 6) is already restricted by the paper to two foils and all four are shown. What the sentence cannot say is how good: there is no metric or interval, one pattern and one map per composition, "favorable" is defined afterwards, and the peak of the 4 at.% XRD distribution is about 60 % above the EBSD peak (I-2 carries the consequence for the validation).
- A-02: "infeasible for many situations of practical interest" is not quantified; the paper's own method fails at 4 µm and 65 MRD.
- A-06: the claim that the method "extends" [11], [13], [25] was not checkable (sources not opened; no common-data comparison).
- B-01: the benefit of the shared intensity prior is not isolated by an ablation; [20] is cited for it but its title (deformation mapping by EBSD) does not obviously fit (not opened).
- B-06, B-07: simulated flux is about 20 times lower than the nominal flux in [23]; the 510 µm "maximum spot size" is not in [23], and neither is the 370 µm used for the experiment.
- C-08: the RMSE values behind "Pooling results reduced the GSD RMSE" are not printed on Fig. 3.
- D-02: the experimental over-prediction (at least about 7 in D) is several times larger than the simulated one.
- E-02: the premise "a given diffraction spot subtends a fixed solid angle" is the opposite of the fixed-pixel-width assumption that Fig. 6 uses; the conclusion matches [23].
- E-03, E-04: efficiency versus EBSD and smaller-grain recovery with a smaller gauge volume or lower-multiplicity ring are asserted without timings or tests.
- F-02: "∼ 1 s to 10 s per point" is supported only in the sense of [23]'s "as short as 1 s"; the data analysed here were 30 s (in [23]) or 150 s simulated.
- F-04: "demonstrated ability to accommodate crowding and texture" rests on the narrow simulation set.
- Cosmetic: Sec. 2.1 cites "fig. 2 b, f, j" where panel b is the pattern; Fig. 4e repeats Fig. 2k without saying so; the EBSD histogram in Fig. 5e is clipped by the y-axis; the title-page date is "September 2026"; [27] is cited by an IUCr URL only and the analysis software has no reference entry; [3] is a note on the naming of the Scherrer equation.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [23] (opened, full text): supports the instrument, 1 s acquisition and that the Cu-Ti foils were measured at 30 s per point; does not contain the 510 µm maximum spot size or the quoted flux; reports Cu4Ti and peak broadening in the Ti-rich foils, which the paper does not discuss (C-001).
- [18] (opened): supports the description of the RJMCMC method and its separate intensity-prior step; reports its own computing cost (C-004).
- [28] (opened) and [22] (abstract): support the stopping rule and the mixture-of-finite-mixtures prior (C-005, C-006).
- [27] by abstract only (Crossref record, C-002; the IUCr page is refused by the network allow-list): it describes a partiality model for still data from protein crystals, equations not read. [24], [20] could not be opened (network allow-list); [3] only in preview; [21] and Gelman and Rubin (C-009) by abstract through Crossref (supporting only the statements attached to them); the others were checked as records. Statements resting on them are unverified.
- All 15 records with a DOI or arXiv identifier matched; no correction or retraction notice was found.

## 7. Methods

The model specification, priors, move set and acceptance probabilities are described in enough detail to reimplement, chains start from empty and non-empty catalogues, the benchmark matches fitted components to a known catalogue with a stated tolerance, and the EBSD preparation (mechanical polish plus ion milling) is thorough. Gaps: the simulator and the inversion share the intensity law; one realization per condition; prior bounds and recipe constants and their influence are not reported; convergence is judged by within-chain Monte Carlo error only and no credible intervals are shown; the experimental exposure, azimuthal range, gap masking, response widths, phases and texture are not stated; EBSD grain counts, areas, twin handling and positions are not given; no data or code availability statement (Topics 1-7 of `05_methods.md`).

## 8. What would settle the open questions

1. A specimen with independently measured 3D grain volumes, analysed with stated conversion inputs and an uncertainty budget (I-1).
2. Matched-position XRD and EBSD on all compositions of the gradient, several patterns and maps per composition, with grain counts, intervals and a metric (I-2).
3. Synthetic sweeps over σ_lnD, bimodal GSDs, texture type and strength, size-orientation correlation and exposure, with 20 or more replicates and a stated pass criterion; data generated with a different intensity law (I-1, I-3, F-01).
4. The prior bounds and recipe constants used, and results under widened bounds and altered ρ, α_c; a between-chain convergence diagnostic and GSD credible bands (B-02, section 4).
5. Wall-clock time per fit and recovery at 1-30 s exposure (F-01, I-4).
There is no Critical finding; the smallest set that would settle the Major findings about the headline conclusions is items 1 and 2.

## 9. Assessment of the headline claims

| Headline claim | Assessment | Severity |
|---|---|---|
| B-04: intensities are converted to volumes and diameters with a reflection-specific coefficient | established in part | Major |
| C-01: recovery of peak intensities across a wide variety of GSDs | established in part | Major |
| C-02: recovery across crystallographic textures | established in part | Major |
| C-07: grain-size distributions are inferred from the recovered intensities | established in part | Major |
| C-13: the regimes of grain size and texture where the approach is practical are characterized | established in part | Major |
| D-08: application demonstrated against EBSD on Cu-Ti | established in part | Major |
| F-01: usefulness for high-throughput work (short exposures, minimal preparation) | established in part | Major |

B-02 and D-07, listed as headline claims in earlier phases, are Discussion sentences that the abstract does not make; Phase 7 marked them not headline and rated them Minor.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The distribution of grain sizes in a polycrystalline material can be… | 1 | Supported | none | Medium |
| A-02 | As a result, the spot-counting approach to grain size determination is… | 1 | Partially Supported | Minor | Medium |
| A-03 | The well-known Scherrer equation allows determination of an average grain size… | 1 | Supported | none | Medium |
| A-04 | But EBSD also has some limitations, including the need for careful… | 1 | Supported | none | Medium |
| A-05 | DCT can be performed in the laboratory but struggles to reliably… | 1 | Supported | none | Low |
| A-06 | Our hierarchical Bayesian approach, which jointly infers the intensity prior, extends… | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Joint inference enables intensity information to be shared across the diffraction… | 2 | Partially Supported | Minor | Medium |
| B-02 | Joint inference removes the need to prescribe fixed intensity or grain-size… | 2 | Partially Supported | Minor | Medium |
| B-03 | GSD histogram convergence, and therefore completion of our analysis, is defined… | 1 | Supported | none | High |
| B-04 | The inferred full integrated intensities are converted to apparent component volumes… | 3 | Partially Supported | Major | Medium |
| B-05 | we ascribe 2/3 of the flux to a Kα1 incident beam… | 1 | Supported | none | Medium |
| B-06 | Baseline simulations use parameters matching the physical configuration of our XRD… | 1 | Partially Supported | Minor | Medium |
| B-07 | we additionally set our X-ray spot size to 510 µm: the… | 1 | Unsupported | Minor | Medium |
| C-01 | this hierarchical model allows recovery of diffraction peak intensities across a… | 2 | Partially Supported | Major | High |
| C-02 | recovery of diffraction peak intensities across a wide variety of grain-size… | 2 | Partially Supported | Major | High |
| C-03 | But in larger regimes (6 µm to 10 µm) the intensity… | 2 | Supported | none | Medium |
| C-04 | For the smallest grain sizes, diffraction spot overlap is severe and… | 1 | Supported | none | High |
| C-05 | the mean nearest-neighbor spacing of the spots is approximately 0.786 times… | 1 | Supported | none | Medium |
| C-06 | the root mean squared error (RMSE) of the intensity distribution recovery… | 1 | Supported | none | High |
| C-07 | From the recovered peak intensities we infer grain-size distributions themselves | 3 | Partially Supported | Major | Medium |
| C-08 | Pooling results reduced the GSD RMSE when compared to single diffraction… | 1 | Partially Supported | Minor | Medium |
| C-09 | histograms with greater than 1000 counted spots seem to show smooth… | 1 | Supported | none | Medium |
| C-10 | increasing the strength of the texture causes a shift in recovered… | 1 | Supported | none | Medium |
| C-11 | This behavior is consistent with unresolved intensity from weaker diffraction spots… | 1 | Supported | none | Medium |
| C-12 | overlap associated with smaller grain size or texturing can cause over-prediction… | 1 | Supported | none | Medium |
| C-13 | characterize the regimes of grain size and texture for which this… | 2 | Partially Supported | Major | High |
| D-01 | we converted the GSD from the XRD measurements (which are based… | 2 | Supported | none | Medium |
| D-02 | The small grain sizes and strong texture of this specimen are… | 2 | Partially Supported | Minor | Medium |
| D-03 | For the 4 at.% Ti sample, the agreement between the XRD… | 2 | Supported | none | Medium |
| D-04 | Although it is not apparent from the figure, the integrated intensity… | 2 | Unsupported | Minor | Medium |
| D-05 | A smaller volume of scattering crystals, with similar grain-size distribution, implies… | 2 | Unsupported | Minor | Medium |
| D-06 | Even closer agreement is observed for the 5 at.% Ti sample,… | 2 | Supported | none | Medium |
| D-07 | shows good agreement with EBSD in the more favorable experimental cases | 2 | Partially Supported | Minor | Medium |
| D-08 | we demonstrate the application of our technique by comparing grain-size distributions… | 2 | Partially Supported | Major | Medium |
| E-01 | As expected, under a fixed pixel-width assumption, the histogram RMSE decreases… | 1 | Supported | none | Medium |
| E-02 | To a reasonable approximation, a given diffraction spot subtends a fixed… | 1 | Partially Supported | Minor | Medium |
| E-03 | Compared to EBSD, accessing these experimental volume regimes through XRD by… | 1 | Unsupported | Minor | Medium |
| E-04 | It is additionally possible to recover even smaller grains by characterizing… | 1 | Unsupported | Minor | Medium |
| F-01 | This method of grain-size distribution determination is expected to be particularly… | 2 | Partially Supported | Major | Medium |
| F-02 | is fast (∼ 1 s to 10 s per point with… | 1 | Partially Supported | Minor | High |
| F-03 | Our approach to grain-size distribution determination from single-shot XRD patterns is… | 1 | Supported | none | Medium |
| F-04 | the presented framework is a promising approach for autonomous and high-throughput… | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Park et al., Automated laboratory x-ray diffractometer and fluorescence spectrometer for high-throughput materials characterization, arXiv:2511.14905  (arXiv:2511.14905) | full_text | confirmed |
| C-002 | Kroon-Batenburg, Schreurs, Ravelli, Gros, Accounting for partiality in serial crystallography using ray-tracing principles, Acta Cryst. D 71, 1799 (20 (doi:10.1107/s1399004715011803) | abstract | confirmed |
| C-003 | Van der Jagt, Vittorietti, Sedighiani, Bos, Jongbloed, Estimation of 3D grain size distributions from 2D sections in real and simulated microstructure (doi:10.1016/j.commatsci.2025.113949) | metadata | unverified |
| C-004 | Fazel et al., Bayesian Multiple Emitter Fitting using Reversible Jump Markov Chain Monte Carlo, Scientific Reports 9, 13791 (2019) (doi:10.1038/s41598-019-50232-x) | full_text | confirmed |
| C-005 | Jones, Haran, Caffo, Neath, Fixed-Width Output Analysis for Markov Chain Monte Carlo, Journal of the American Statistical Association 101, 1537 (2006) (arXiv:math/0601446) | full_text | confirmed |
| C-006 | Miller, Harrison, Mixture models with a prior on the number of components, arXiv:1502.06241 (2015); published in Journal of the American Statistical A (arXiv:1502.06241) | abstract | confirmed |
| C-007 | Holzwarth, Gibson, The Scherrer equation versus the 'Debye-Scherrer equation', Nature Nanotechnology 6, 534 (2011) (doi:10.1038/nnano.2011.145) | abstract | unverified |
| C-008 | Brewer, Field, Merriman, in Electron Backscatter Diffraction in Materials Science (Springer, 2009), p. 251 (doi:10.1007/978-0-387-88136-2_18) | metadata | unverified |
| C-009 | Gelman, Rubin, Inference from iterative simulation using multiple sequences, Statistical Science 7, 457 (1992) (doi:10.1214/ss/1177011136) | abstract | confirmed |
| C-010 | Vehtari, Gelman, Simpson, Carpenter, Burkner, Rank-normalization, folding, and localization: an improved R-hat for assessing convergence of MCMC, Baye (doi:10.1214/20-BA1221) | metadata | unverified |
| C-011 | Humphreys, Review: Grain and subgrain characterisation by electron backscatter diffraction, Journal of Materials Science 36, 3833 (2001) (doi:10.1023/A:1017973432592) | metadata | unverified |
| C-012 | Feder, Portillo, Daylan, Finkbeiner, Multiband Probabilistic Cataloging: A Joint Fitting Approach to Point-source Detection and Deblending, The Astron (doi:10.3847/1538-3881/ab74cf) | abstract | confirmed |
| C-013 | Farrer, Michael, Carter, in Electron Backscatter Diffraction in Materials Science (Springer, 2000), p. 299 (doi:10.1007/978-1-4757-3205-4_24) | metadata | unverified |
| C-014 | McDonald et al., Tracking polycrystal evolution non-destructively in 3D by laboratory X-ray diffraction contrast tomography, Materials Characterizatio (doi:10.1016/j.matchar.2020.110814) | metadata | unverified |
| C-015 | Wilkinson et al., The FAIR Guiding Principles for scientific data management and stewardship, Scientific Data 3, 160018 (2016) (doi:10.1038/sdata.2016.18) | metadata | unverified |
| C-016 | Munafo et al., A manifesto for reproducible science, Nature Human Behaviour 1, 0021 (2017) (doi:10.1038/s41562-016-0021) | metadata | unverified |
| C-017 | Joint Committee for Guides in Metrology, Evaluation of measurement data: Guide to the expression of uncertainty in measurement, JCGM 100:2008 (2008) (doi:10.59161/JCGM100-2008E) | metadata | unverified |

## Appendix C: Limits of this review

- Not opened in full: [27] (the partiality model behind the intensity-to-volume conversion; only its abstract, through Crossref, was read), [24] (the stereology source), [20], and the sources [11], [13], [25] behind the "extends previous approaches" statement; only [3] in preview. Statements resting on these are unverified (A-05, A-06, B-01, B-04 as to the applicability of the equations of [27], D-01).
- The simulator repository [26] and the analysis software were not available to this review; no code was run and no figure was regenerated. Values read off plots carry reading uncertainties of one bin (about 2.45 µm in Fig. 5, about 1 µm in Figs. 2-4).
- No supplementary file or data was available beyond the paper's own supplement (Sec. 6, read in full); the experimental exposure, XRF composition at the measured points, EBSD grain counts and the texture of the foils are not available, so those items are open questions rather than findings.
- The review reads the paper's figures from the arXiv PDF only. The statements about [23] come from the extracted text of that paper; figures there are not text-searchable.
- This review was produced by an AI model without a human check; a qualified person should check it before it is relied on.
