# Group C: Results on synthetic diffraction patterns

Figures were re-read at 300 dpi before judging. Calculations used here (my own): relative spot counts vs grain volume (Fig. 2), a one-dimensional nearest-neighbour check (C-05), and the diameter/volume sensitivity D ∝ V^1/3.

### C-01: Intensity recovery across "a wide variety of grain-size distributions"

**Claim (verbatim).** "this hierarchical model allows recovery of diffraction peak intensities across a wide variety of grain-size distributions" (Abstract)

**Internal evidence.** Every synthetic GSD is a unimodal lognormal with σ_lnD = 0.25 ("All lognormal distributions use a standard deviation σ_lnD of 0.25", p. 9), with modes of 3, 4, 6, 8, 10 µm (250 µm spot) and 10, 20, 30, 40 µm (510 µm spot, five patterns pooled). The intensity histogram is shown for 4-10 µm (Fig. 2e-h) and 3 µm (Fig. 6e-h, four detector distances). Intensity recovery is reported as accurate only for 6-10 µm modes (RMSE 0.0192, 0.0097, 0.0072); at 4 µm it is not (0.0540, recovered histogram displaced to larger intensity), and at 3 µm with the baseline geometry it is worse (0.0859, Fig. 6e). For 10-40 µm no intensity histograms are shown (Fig. 3 shows GSDs). No broad, skewed or multimodal GSD is tested although the Introduction motivates the three-component lognormal prior by "potentially multi-modal spot-intensity distributions" (p. 2). Each condition is one simulated pattern (Fig. 3: five patterns), with no replicate scatter. Counting recovered spots, 10 µm gives 328, 8 µm 620 (expected 641 from the D^-3 scaling of grain number), 6 µm 1,180 (expected 1,519; 78 %), 4 µm 2,064 (expected 5,125; 40 %): the recovered catalogue falls well below the grain count as the grains shrink (calculation, assuming recovered spot count ∝ grain number ∝ D^-3 at fixed σ and gauge volume), which agrees with the paper's own statement that overlap defeats recovery.

**Literature.** None cited; the experimental comparison (Group D) is the external test.

**Alternatives.** The 6-10 µm agreement could reflect the narrow σ_lnD = 0.25 (a narrow intensity histogram is easy to place with a lognormal prior) rather than generality.

**Standard practice.** A "wide variety" of distributions would include different widths, skewness and a bimodal mixture (P-25, P-20).

**Strongest reading.** For unimodal lognormal GSDs of width σ_lnD = 0.25 and random orientation, intensity recovery is accurate for modes ≥ 6 µm at 250 µm spot and degrades for finer grains.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3, 6; Sec. 6.2 p. 9
- **Would settle it:** the same analysis for lognormals of σ_lnD = 0.1-1 and for a bimodal GSD, each with several independent realizations.
- **Defence pass (Phase 7).** Strongest reply for the authors: modes from 3 to 40 µm are tested, with two spot sizes, pooling and several detector distances, and the paper states that recovery fails for the smallest grains (p. 3). The review answers this: the variety is one of mode only (one lognormal width, no skewed or multimodal GSD, although the prior is motivated by multimodality), intensity histograms are shown only for 3-10 µm, and each case is a single realization; so the abstract's "wide variety of grain-size distributions" must be narrowed to unimodal lognormal distributions of width 0.25 with modes of about 6 µm and above (single pattern) or 10-30 µm (pooled). Recomputed counts: 328 × (10/D)^3 gives 641, 1,519 and 5,125 expected spots at 8, 6 and 4 µm against 620, 1,180 (78 %) and 2,064 (40 %) shown in Fig. 2. Major retained; no change.
- **Summary:** One narrow unimodal family, one realization per case; accurate for modes of 6 µm and above.

### C-02: Intensity recovery across "crystallographic textures"

**Claim (verbatim).** "recovery of diffraction peak intensities across a wide variety of grain-size distributions and crystallographic textures" (Abstract)

**Internal evidence.** The only texture series is Fig. 4: one GSD (8 µm mode), one texture type ([0 0 1] fibre component plus random population), four strengths (1, 25, 45, 65 MRD), one pattern each. Fig. 4 shows grain-size histograms (e-h), not intensity histograms, so intensity recovery under texture is not displayed. GSD RMSE rises 0.0070 → 0.0101 → 0.0161 → 0.0275 (a factor 3.9 over the series) and at 65 MRD the recovered peak sits near 11-12 µm against a true 9-10 µm, with a tail to about 22 µm (read from Fig. 4h at 600 dpi in Phase 7; ± 1 µm), i.e. a shift of about 20 % in the peak diameter (an earlier reading of 14-15 µm, a shift of 45 %, was wrong). The spots counted fall from 620 to 291. Grain size is independent of orientation by construction (Sec. 6.1), so a correlation between size and orientation, which real textured metals show, is not tested.

**Alternatives.** The degradation could come from spot crowding on part of the ring only; the paper does not separate this from the intensity-prior assumption (a common intensity distribution in sparse and dense regions, p. 7).

**Standard practice.** Several texture components and strengths, or an experimental texture; replicates (P-20).

**Strongest reading.** For one 8 µm GSD with a [0 0 1] fibre, GSD recovery is close up to 25 MRD (RMSE 0.0101), degrades by 45 MRD (0.0161) and is visibly biased (about 20 % in peak diameter, with a high-size tail) at 65 MRD (0.0275); intensity recovery under texture is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; Sec. 6.2 p. 9
- **Would settle it:** intensity histograms and GSDs for several texture types (fibre, rolling, cube) at several grain sizes, with replicates, and a case with size-orientation correlation.
- **Defence pass (Phase 7).** Strongest reply for the authors: four texture strengths from 1 to 65 MRD are simulated, the degradation is reported openly in the Fig. 4 caption ("Grain-size recovery degrades for smaller grains and stronger texture") and on p. 4, and the abstract does not say recovery is perfect. The review already answers this: the reported degradation is not the issue; the issue is that "a wide variety of ... crystallographic textures" rests on one fibre type at one grain size, with GSD and not intensity histograms shown, so the claim as written cannot stand and must be narrowed to a [0 0 1] fibre series at an 8 µm mode. Major retained (the bias at 65 MRD is about 20 %, not 45 %, which does not change the narrowness argument).
- **Summary:** One GSD and one fibre texture; GSD (not intensity) shown, biased at strong texture.

### C-03: 6-10 µm accurately recovered despite substantial overlap

**Check.** Fig. 2f-h, j-l: intensity RMSE 0.0192/0.0097/0.0072 and GSD RMSE 0.0168/0.0070/0.0106 for 6/8/10 µm, with recovered histograms overlying the truth within about one bin in the peak. "Substantial overlap" is quantified only at 6 µm (C-05); at 8 and 10 µm the spots are fewer (620, 328) and less crowded. The 10 µm GSD RMSE (0.0106) is larger than at 8 µm because of the small count (328 spots; stray bin near 25 µm in Fig. 2l). Single realization, one σ. "Accurately" is a qualitative judgement for an RMSE of 0.007-0.019 on peak heights of 0.15-0.3, i.e. 5-12 % of the peak.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2 supports 6-10 µm recovery for this GSD family; one realization per case.

### C-04: Smallest grains not recovered

**Check.** Fig. 2e, i (4 µm): RMSE 0.0540 and 0.0548, recovered intensity histogram displaced about half a decade to larger values and narrower; recovered GSD peak near 6 µm against a true 4-5 µm (± 1 µm). Spots recovered 2,064 against about 5,100 expected. The paper's statement is correct.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2e, i show it directly.

### C-05: Overlap statistics at 6 µm

**Check.** The two numbers come from the simulator catalogue and are not shown in a figure, so they cannot be reproduced. They are mutually consistent: for randomly placed spots along a line the probability that a nearest neighbour lies within one FWHM is 1 − exp(−2 × 1/(2 × 0.786)) = 72 % at the quoted mean spacing, against 74.7 % reported (calculation).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Not independently reproducible; internally consistent with a random-spacing estimate.

### C-06: RMSE below 0.02 at 6 µm

**Check.** Fig. 2f prints 0.0192 (intensity) and Fig. 2j prints 0.0168 (GSD), both below 0.02. The text cites panels "b, f, j": b is the pattern, not an RMSE panel (cosmetic).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 0.0192 and 0.0168 are printed on the figure.

### C-07: Grain-size distributions can be inferred from the recovered intensities

**Claim (verbatim).** "From the recovered peak intensities we infer grain-size distributions themselves" (Abstract)

**Internal evidence.** Synthetic: GSD histograms recover the generating distribution for modes 6-10 µm (RMSE 0.0070-0.0168), for 10-30 µm with 5 pooled patterns, and for textured 8 µm up to about 25-45 MRD, with the conversion in B-04 identical in the simulator and in the analysis. The single-scan recovery at 20-40 µm is jagged (174, 61 and 19 spots, Fig. 3b-d) and the pooled 30 and 40 µm panels contain isolated spurious bins near 70-85 µm (Fig. 3g, h). Experimental (Fig. 5): of four Cu-Ti specimens, the XRD GSD agrees in shape and mode with EBSD for 4 and 5 at.% Ti (Fig. 5g, h), is displaced to larger sizes at 3 at.% (mode about 12-15 µm vs EBSD about 5-8 µm, Fig. 5f) and does not agree at 0.7 at.% (XRD mode near 35 µm, EBSD below about 5 µm, Fig. 5e). The 0.7 at.% XRD distribution would require components of about 22,000 µm³ each, the volume of about 670 grains of 4 µm diameter (calculation, spheres), so grains that EBSD shows to be fine were assigned to far larger apparent grains. No uncertainty is given on any recovered GSD (posterior mean only).

**Literature.** The spherical-section transform of [24] (record matched, not opened) is used for the comparison; the intensity model is that of [27] (not opened).

**Alternatives.** Peak shifts in Fig. 5 can come from merging of unresolved spots (the paper's explanation), from conversion errors, from sampling a different position than the EBSD map, from phases or a grain definition mismatch (twins).

**Standard practice.** Independent validation on materials of known GSD (P-6, P-11, P-12); GSD uncertainty from the posterior.

**Strongest reading.** For unimodal lognormal GSDs with modes ≥ 6 µm and weak to moderate texture, simulated from the same model, the volume-weighted GSD is recovered; on four Cu-Ti foils it matches EBSD qualitatively where the grains are 10-15 µm or larger and not where they are below about 5 µm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-5; C-001
- **Would settle it:** analysis of specimens with independently known 3D grain-size distributions and the same conversion inputs, with posterior intervals on the GSD.
- **Defence pass (Phase 7).** Strongest reply for the authors: the sentence says only that the GSDs are inferred from the recovered intensities, which is what Figs. 2-5 show, and the limits are stated openly in the Fig. 4 caption ("Grain-size recovery degrades for smaller grains and stronger texture"), in Sec. 2.2 (p. 5: the 0.7 at.% foil "shows the largest discrepancy") and in the Discussion (p. 6: "good agreement with EBSD in the more favorable experimental cases"). Is it answered in the review? Only in part, so the answer is added here. The abstract motivates the method by the failure of spot counting when spots overlap (fine grains, texture), and presents the inference as the remedy; the evidence shows the inference working where overlap is moderate (modes of 6 µm and above in simulation; the 4 and 5 at.% foils) and failing in the regime that motivated it (4 µm in simulation, RMSE 0.0540; 0.7 at.% foil, XRD mode at about 35 µm against an EBSD mode in the 2.5-5 µm bin; the recovered distribution would need components of about 22,000 µm³, the volume of about 670 grains of 4 µm). The limits the paper states are limits on the regime, and the sentence is written without them, so it holds only in the narrower form given under "Strongest reading". That is a narrowing of a headline, tier 3 claim that survives, so the rubric's headline rule gives Major. Re-rated on the rubric's tests alone: Major retained; no change. Passages: abstract (motivation and claim), Fig. 5e (p. 5).
- **Summary:** Works in simulation for 6 µm and larger; in experiment only the two coarsest-grained foils agree with EBSD.

### C-08: Pooling reduces the GSD RMSE

**Check.** The statement concerns RMSE, but no RMSE value is printed on Fig. 3. Visually the pooled panels (e-h) track the true curve better for 10 and 20 µm (6,358 and 863 spots); for 30 and 40 µm (290, 121 spots) the pooled curves are closer in envelope than the single scans but contain isolated spurious bins near 70-85 µm. The direction of the claim is plausible and consistent with Poisson sampling of grains, but the numbers are not given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** the RMSE values for panels a-h printed on Fig. 3.
- **Summary:** Visually plausible; the RMSE values the claim is about are not shown.

### C-09: More than 1000 spots give smooth recovery

**Check.** Fig. 3a (1,232 spots) and 3e (6,358) are smooth; 3b (174), 3c (61), 3d (19), 3g (290), 3h (121) are not. Panel 3f (863 spots) looks as smooth as 3e, so the 1000-spot value is approximate. The statement is hedged ("seem to").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Holds for the shown panels as a sufficient condition; the threshold is approximate.

### C-10: Texture shifts the recovered GSD to larger sizes

**Check.** Fig. 4: recovered histograms are displaced to larger sizes at 45 MRD (slightly) and at 65 MRD (clearly), with RMSE 0.0070, 0.0101, 0.0161, 0.0275; the 25 MRD change is small. One realization per texture, one GSD. The claim as worded ("in patterns with more spot overlap") matches Fig. 4 and Fig. 2e, i.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4g, h show the shift; single realizations.

### C-11: Mechanism: weaker spots absorbed by brighter neighbours

**Check.** The statement says only that the behaviour is "consistent with" merging of weak spots into bright ones, which the spot counts support (4 µm: about 40 % of the expected number recovered; 65 MRD: 291 vs 620 at random orientation). No component-level diagnostic (merge fraction, matched-catalogue test with the Sec. 6.5 criteria) is shown, and bias from the intensity prior or the fixed response width is not excluded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A hedged consistency statement that the spot-count deficit supports; not tested directly.

### C-12: Overlap can cause over-prediction of XRD-derived GSD

**Check.** Shown in simulation at 4 µm (Fig. 2i) and 65 MRD (Fig. 4h), where recovered peak sizes exceed the true ones by about 45 % in diameter at 4 µm (Fig. 2i: recovered peak bin centre about 6.7 µm, true about 4.5 µm) and about 20 % at 65 MRD (Fig. 4h) (± 1 µm reading, 600 dpi re-read in Phase 7). In the experiments, XRD sizes are larger than EBSD sizes at 0.7 and 3 at.% Ti (Fig. 5e, f); attributing that to overlap is a further step (D-02). The general statement ("can cause") is supported by the simulations.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2i and 4h show over-prediction under overlap.

### C-13: The regimes of grain size and texture where the approach is practical

**Claim (verbatim).** "characterize the regimes of grain size and texture for which this approach is practical" (Abstract)

**Internal evidence.** What exists is a set of single points: modes 4, 6, 8, 10 µm at 1 MRD with a 250 µm spot; 10-40 µm with a 510 µm spot; texture only at the 8 µm mode; detector distance only at 3 µm. No acceptance criterion for "practical" or "adequately recover" is stated (RMSE thresholds are not defined), there is no size × texture map, σ_lnD is fixed, the regime depends on spot size, ring multiplicity and detector distance (Sec. 2.3), and the experimental foils fall in the failing regime for the finest sample. A rough boundary can be read off: ≥ 6 µm at 1 MRD, 8 µm up to about 25-45 MRD, and for grains ≥ 20-30 µm pooling is needed. The experimental result (Fig. 5e, f) shows failure at grain sizes where the simulation boundary already predicts it, which is consistent.

**Standard practice.** A stated performance criterion and a grid over the controlling parameters with replicates (P-20, P-21, P-23).

**Strongest reading.** The paper gives a coarse indication of where recovery works (6 µm and above with weak texture, at the stated geometry), not a characterized regime.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2-4, 6; Sec. 6.2 p. 9
- **Would settle it:** a grid over grain size, σ_lnD, texture strength and spot size with an explicit pass criterion and replicates.
- **Defence pass (Phase 7).** Strongest reply for the authors: Figs. 2, 3, 4 and 6 sweep grain size (3-40 µm), texture (1-65 MRD) and detector distance, and the Discussion (p. 6) says where recovery is adequate and where crowding biases it. The review answers this: the sweeps are single points on separate axes, with one realization each, no pass criterion and no joint size × texture map, so "characterize the regimes" must be weakened to "indicate where recovery works and fails along single axes"; the claim as written does not stand, so the finding is Major by the rubric's test. No change.
- **Summary:** Four-to-five isolated conditions without a stated criterion or joint map.

## Group C summary

- Verdicts: 8 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-04, C-07, C-10, C-12
- Registry changes made in this phase: none
