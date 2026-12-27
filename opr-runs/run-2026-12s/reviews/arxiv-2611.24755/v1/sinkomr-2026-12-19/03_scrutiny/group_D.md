# Group D: Comparison with EBSD on Cu-Ti foils

Fig. 5 was read from a 300 dpi crop (positions ± about one 2.45 µm bin, fractions ± 0.02). The XRD patterns are said to come from the study of [23] (opened, C-001), which supplies composition from simultaneous XRF at each scan point, 30 s per point in that study, and states that the Ti-rich foils (samples 5 and 6, up to about 6.5 at.% Ti) contain Cu4Ti and show broadened peaks.

### D-01: Spherical-section conversion of the XRD GSD to EBSD-comparable fractions

**Check.** Eq. 9 and the area weighting are the standard sphere-section (Wicksell) construction: a random plane meets a sphere of diameter D with probability ∝ D and cuts a chord of diameter sqrt(D² − 4z²), z uniform on [−D/2, D/2]; fractions are weighted by the section area. The paper converts a volume-weighted XRD distribution to number weights and then sections it. The construction assumes spherical grains of the apparent diameter. Real annealed Cu-alloy grains are not spheres, and grains that contain annealing twins appear as several sections in EBSD under a 15° threshold. [24] (the source of the method) was not reachable (C-003, metadata only); no test of non-spherical shape or of the added uncertainty is made (P-27). The conversion is applied in the same way to all four samples, so it does not by itself explain differences between them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Correct standard sphere-section transform; sphericity untested.

### D-02: The 0.7 at.% discrepancy is consistent with over-prediction seen in simulation

**Claim (verbatim).** "The small grain sizes and strong texture of this specimen are consistent with conditions for which grain sizes were over-predicted in analyzing synthetic data (Figures 2 and 4)." (p. 5)

**Internal evidence.** In the simulations over-prediction of the volume-weighted peak diameter is about 45 % at 4 µm (Fig. 2i) and about 20 % at 65 MRD (Fig. 4h; 600 dpi re-read in Phase 7) at the worst cases tested, and about 40 % in intensity-diameter terms at 3 µm (Fig. 6e: recovered intensity peak about 3 times the true one, so about 1.4 in diameter, D ∝ V^1/3). In the experiment the XRD mode (about 35 µm) exceeds the EBSD size (the EBSD mode lies in the 2.5-5 µm bin, clipped by the y-axis, so the bin edge of 5 µm and centre of 3.7 µm give factors of 7 and 9-10; 600 dpi re-read in Phase 7) by a factor of about 7 or more (Fig. 5e). The experimental over-prediction is therefore several times larger than any over-prediction shown in simulation. The sample's texture is described as "strong" but no texture measurement (ODF, pole figure, MRD) is given for any experimental specimen, although EBSD maps exist. [23] reports that Ti-rich foils contain a second phase, which is not discussed for these samples; and the grain definition (twin boundaries counted or not) and the sampling position are not stated, so ordinary alternative explanations are untested. Q-1, Q-2, Q-4 and Q-20 remain open.

**Strongest reading.** The direction of the discrepancy (XRD larger than EBSD for fine, textured material) matches the direction of the simulated bias; its size is not explained by it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e vs Figs. 2i, 4h, 6e
- **Would settle it:** simulating the 0.7 at.% specimen with its EBSD-derived GSD and measured texture, and comparing the recovered GSD with the experimental one.
- **Summary:** Same direction as the simulated bias, but several times larger than any simulated over-prediction.

### D-03: Better agreement at 4 at.% Ti

**Check.** Fig. 5g: both distributions peak at about 5-8 µm; the XRD peak (about 0.30) is higher than EBSD (about 0.19) by roughly 60 %, and XRD has a tail to about 35 µm (about 0.02/bin) that EBSD lacks. Compared with 0.7 and 3 at.% the agreement is better, so the comparative statement holds. No numerical measure is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Better than 0.7 and 3 at.% in Fig. 5g; peak height differs by about 60 %.

### D-04: A 22 % lower ring intensity points to a lower crystal volume, "likely due to texture"

**Claim (verbatim).** "Although it is not apparent from the figure, the integrated intensity around the {1 1 1} ring is about 22% lower for the 4 at.% Ti sample than for the 3 at.% Ti sample, suggesting that the total volume of crystals contributing to the {1 1 1} ring is also lower, likely due to texture." (p. 5)

**Internal evidence.** The 22 % is stated in the text only; no figure, count time, normalization or uncertainty is given. The ring in Fig. 5c is visibly fainter and more continuous, but ring intensity depends on texture, thickness, composition-dependent structure factor and absorption, exposure/flux at the point, and phase fraction, and the foils have a compositional (and possibly thickness) gradient. No texture measurement supports "texture". The XRD patterns of both samples were collected from a gradient where [23] reports a Cu lattice parameter that varies with Ti (3.615 to 3.64 Å), so the position of the ring is not the same either.

**Alternatives.** Thickness or beam-position differences, a different fraction of Ti in a second phase, a different count time, or intensity redistribution to other rings by texture are all ordinary alternatives; none is excluded.

**Strongest reading.** The ring is about 22 % less intense at 4 at.% Ti than at 3 at.% Ti for reasons the paper does not establish.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2 p. 5; C-001
- **Would settle it:** the EBSD texture (MRD) of both foils and ring intensities normalized to transmitted flux and thickness at the exact positions measured.
- **Summary:** One number stated in text; texture is not measured and alternatives are open.

### D-05: Smaller scattering volume means less crowding at 4 at.% Ti

**Check.** The logic (fewer diffracting crystals, same size distribution → fewer, hence less crowded, spots) is sound if the premise holds. The premise rests on D-04. The paper's own spot counts point the other way: 3,643 recovered components at 4 at.% against 2,177 at 3 at.% (Fig. 5f, g), i.e. 67 % more, while the ring is 22 % fainter. If crowding is read from recovered components per ring length, the 4 at.% pattern is not less crowded than the 3 at.% pattern. Counts of fitted components are affected by noise on a fainter ring, so this is not a contradiction, but the evidence the paper provides does not show reduced crowding.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Fig. 5f, g spot counts
- **Would settle it:** the spot density per FWHM (as in the statistic of C-05) computed for the 3 and 4 at.% patterns.
- **Summary:** Premise unmeasured; the recovered spot counts are higher at 4 at.% than at 3 at.%.

### D-06: Closer agreement at 5 at.% Ti

**Check.** Fig. 5h: the two histograms overlay closely from 0 to about 25 µm (both peak at 10-15 µm at about 0.10-0.12); XRD has an excess between about 25 and 50 µm (up to about 0.03/bin) that EBSD does not show. The pattern (Fig. 5d) has discrete spots (740 recovered), so this is the least overlapped case. [23] reports Cu4Ti in the most Ti-rich foils; whether the ring analysed is free of it is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 5h shows close agreement below about 25 µm and an XRD excess tail.

### D-07: "Good agreement with EBSD in the more favorable experimental cases"

**Claim (verbatim).** "shows good agreement with EBSD in the more favorable experimental cases" (p. 6)

**Internal evidence.** The two cases are 4 and 5 at.% Ti (Fig. 5g, h; D-03, D-06): modes coincide within about one bin and shapes are similar, with peak-height differences of about 60 % (4 at.%) and an XRD tail not seen in EBSD (both). There is no metric (no RMSE, moment comparison or distance between distributions), no uncertainty on either side, one XRD pattern and one EBSD map per composition, and neither the number of grains nor the area of the EBSD map is stated (the EBSD step size ranges 0.01-2 µm). Position matching is not described: the foils carry a compositional gradient of about 6.4 at.% Ti over the substrate, so grain size changes across the foil, and XRD was taken on samples "from the same batch" but not on the polished EBSD specimens (p. 8). EBSD is sensitive to a 15° HAGB threshold and twin handling that the paper does not state. "Favorable" is defined after the fact (the cases that agree).

**Alternatives.** Agreement at 5 at.% could be easy (discrete spots) and unrelated to the method's treatment of overlap; at 4 at.% the spots are still crowded.

**Strongest reading.** In two of four foils, the XRD- and EBSD-derived distributions are qualitatively similar in mode position and width, with differences of tens of per cent in peak height and a high-size XRD tail; the level of agreement is not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5g, h; Sec. 4.4 p. 8
- **Would settle it:** several XRD points and several EBSD maps per composition at matched positions, with the number of grains, and a stated agreement metric with intervals.
- **Defence pass (Phase 7).** Strongest reply for the authors: the sentence restricts itself to "the more favorable experimental cases", Fig. 5 shows all four foils including the worst, the text says the 0.7 at.% sample "shows the largest discrepancy" (p. 5), and in Fig. 5g, h the modes coincide and the shapes are similar (recomputed from the 300 dpi crop: XRD peak about 0.29 against EBSD about 0.18 at 4 at.%, a ratio of 1.6; at 5 at.% the peaks differ by about 0.12 against 0.10). The review's points (no metric, no intervals, one pattern and one map per composition, unmatched positions, "favorable" defined afterwards) are real, but they qualify what "good" means and do not change what Fig. 5g, h show; the paper has already narrowed the claim itself to the favourable cases. Re-rated on the rubric's tests alone: a caveat after which the conclusion stands as written. The sentence is in the Discussion (p. 6) and the abstract does not make it (its experimental claim is D-08), so under the registry's definition (claims the title and abstract depend on) it is marked not headline. Severity lowered from Major to Minor; passages: Discussion p. 6 ("in the more favorable experimental cases"), Sec. 2.2 p. 5, Fig. 5. The consequence for the experimental validation as a whole is carried by D-08, which stays Major. Verdict stays Partially Supported ("good" is not quantified).
- **Summary:** Qualitative match for two of four foils; no metric, uncertainties or position matching.

### D-08: Demonstration against EBSD on Cu-Ti

**Claim (verbatim).** "we demonstrate the application of our technique by comparing grain-size distributions in Cu-Ti alloy specimens obtained from 2D x-ray diffraction patterns with those from electron backscatter diffraction (EBSD)" (Abstract)

**Internal evidence.** The comparison is made (Fig. 5), on four of the foils of the gradient series. The outcome is one gross disagreement (0.7 at.%), one partial (3 at.%: XRD mode shifted by about a factor 2) and two qualitative agreements. Section 2.2 opens "We validate our analysis method", which the evidence does not support as written, since validation implies agreement across the tested conditions. The experimental XRD patterns were collected for another purpose ("not optimized for spottiness or grain-size distribution recoverability", p. 4-5), at a 370 µm spot and an exposure not stated here (30 s in [23], C-001); no experimental exposure test is made. The EBSD side is a single GSD per sample without grain counts. The set of foils shown is four of a continuum of compositions; why these four is not stated (P-22).

**Strongest reading.** The paper applies the method to four real patterns and shows how its output compares with EBSD, including a failure at the finest grain size; this demonstrates that the method can run on experimental data, and that it agrees qualitatively where grains are larger.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Sec. 2.2 pp. 4-5; C-001
- **Would settle it:** the same comparison on all compositions of the gradient with matched positions, stated exposure and an agreement metric.
- **Defence pass (Phase 7).** Strongest reply for the authors: the abstract sentence says only that a comparison is made, which is true; all four foils are shown, including the failure at 0.7 at.% Ti, which the text calls "the largest discrepancy" (p. 5); the XRD data come from a study not designed for grain-size recovery (p. 4-5), and the Discussion limits agreement to "the more favorable experimental cases" (p. 6). The review answers part of this: the abstract wording is modest, but Sec. 2.2 (p. 4) opens "We validate our analysis method using experimentally-measured XRD patterns", and the only experimental evidence is two qualitative matches, one factor-2 miss and one failure by at least a factor of 7, with grain counts, exposure, positions, texture and phases unreported. Recomputed from the 300 and 600 dpi crops: 0.7 at.% XRD mode about 35 µm against the EBSD mode bin 2.5-5 µm (factor 7-10); 3 at.% about 15 µm against about 7 µm (about 2); spot counts 4,484, 2,177, 3,643 and 740. Re-rated on the rubric's tests alone: "validate" and the experimental support of the method must be narrowed to a qualitative demonstration for the coarser foils, which is a narrowing of a substantial conclusion that survives. Major retained; passage: Sec. 2.2 p. 4. The abstract sentence itself, read narrowly, would be nearer Supported; the verdict is given for the claim together with the "validate" framing of Sec. 2.2.
- **Summary:** Comparison carried out; two of four foils agree qualitatively, so "validate" overstates.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07, D-08
- Registry changes made in this phase: none
