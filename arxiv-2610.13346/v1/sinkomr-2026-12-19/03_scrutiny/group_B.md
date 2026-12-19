# Group B: NMR spectra and Ga/Zn site mixing

### B-01: The central line splits into two peaks on cooling

**Check.** Fig. 1a shows a single line at 281-286 K and two lines below about 160 K, for both field orientations, with different shifts. Fig. 1b resolves them at 80 K (about 116.78 and 117.00 MHz, read from the 300 dpi crop, +-0.02 MHz).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** two lines are resolved in the raw spectra of Fig. 1a-b

### B-02: Two inequivalent 71Ga sites, unlike the ideal structure

**Claim (verbatim).** "This observation shows the existence of two inequivalent 71 Ga crystallographic sites, at variance with what is expected based on the ideal crystal structure reported in Ref. 16." (Sec. II, p. 2)

**Internal evidence.** The two lines differ in four independent ways: their shifts differ in sign and size when plotted against the bulk susceptibility (Fig. 1d: slopes of the order of -14 and +71 mT/muB measured; recomputed from the 2 K points, K = 1.6 % at chi = 0.12 emu/mol gives A = 0.016 x 5585 / 0.12 = 74 mT/muB, in line); the 1/T1 values differ by a factor of about 5 (Fig. 1f); the T2 values differ by a factor of about 3 (text); the intensity ratio is 1:2 at all temperatures (Fig. 1c). The weights stay fixed across the temperature range and across three crystals (A-03).

**Literature.** Ref. 16 [C-001] reports one Ga site (2b) and one Zn site (4f) from refinement of powder data, and itself says that Zn and Ga are hard to tell apart. Ref. 19 [C-003] refines Ga on both sites in neutron powder data.

**Alternatives.** (1) A second phase containing Ga: a 1:2 weight at all temperatures with a different K-chi slope is not what a minority phase gives; the refinement of Ref. 19 finds 1.1 wt% garnet in powder. (2) A real structure with two Ga sites in a 1:2 ratio, such as a lower-symmetry cell: this is not excluded by NMR alone, but the broad quadrupolar background (B-07) and Ref. 19 point to disorder. (3) Yb-related disorder changing the Ga environment: not excluded, but also would not preserve a 1:2 weight.

**Standard practice.** Two lines with different hyperfine couplings and relaxation are the usual NMR signature of two sites (P-24). A calculated EFG or hyperfine coupling per site would add a check; its absence does not lower the verdict.

**Strongest reading.** The crystal contains Ga in two distinct crystallographic environments with a 1:2 weight, so the structure of Ref. 16 with a single Ga site does not describe it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a-d, 1f; C-003
- **Summary:** two lines differing in shift, T1, T2 and weight establish two Ga environments

### B-03: Line fractions of 1/3 and 2/3

**Claim (verbatim).** "The fits yield a fraction Ileft /Itotal ≈ 1/3 for the left peak and, thus, Iright /Itotal ≈ 2/3 for the right peak" (Sec. II, p. 2)

**Internal evidence.** Fig. 1c, read from the crop: right peak 0.64-0.69, left peak 0.30-0.35, flat from 9 K to 281 K (reading +-0.01). At 80 K (Fig. 1b) the two lines are clearly separated, so that weight is well defined. Above about 160 K the lines overlap strongly (Fig. 1a), yet the plotted weights scatter by only about +-0.02; the paper does not say whether widths and positions were constrained there. No uncertainty is given on the individual weights, and the T2 values at the pulse spacing used are not reported (the left T2 is said to be about three times the right).

**Literature.** The neutron refinement of Ref. 19 [C-003] (Ga on the Zn site 0.35(1), Zn on the Ga site 0.60(1)) predicts a right fraction 2y/(2y+1-x) = 0.70/1.10 = 0.64, which agrees within about 0.03 with the NMR value of 0.66-0.67.

**Alternatives.** T2 weighting: a three-fold T2 difference at tau = 30 us could bias the weights by tens of percent if the right-peak T2 were of order 100 us; the temperature independence of the ratio and the agreement with Ref. 19 argue against a large bias. Differences in excitation: both lines have large quadrupolar splitting compared to the rf field, so the central-line excitation is the same for both.

**Standard practice.** Intensity quantification normally states T2 and the recovery check (P-24, P-9).

**Strongest reading.** The central lines carry about one third and two thirds of the signal, to within a few per cent, with a systematic uncertainty from T2 that is not quantified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b-c; C-003
- **Summary:** 1:2 weights at all T, agree with the neutron refinement to about 0.03

### B-04: Hyperfine couplings of -6 and 78 mT/muB

**Claim (verbatim).** "ALhf = −6 mT/µB and AR hf = 78 mT/µB" (Sec. II, p. 2; Table S1)

**Internal evidence.** Recomputed from Fig. 1d: with N_A mu_B = 5585 emu/mol, A = K x 5585 / chi. Right: K = 1.6 % at chi = 0.12 emu/mol gives 74 mT/muB (printed measured value 71; re-reading the 2 K point on a new 300 dpi crop in Phase 7 gives chi = 0.124 and K = 1.58 %, hence 71). Left: K of about -0.3 % at chi about 0.12 gives about -14 mT/muB (printed -14). The demagnetisation shift of 7 mT/muB for H perp c follows from mu0 N M with N = 0.069 and one muB per Yb in a cell of 216.7 A^3 containing two Yb (0.108 T x 0.069 = 7.5 mT), which I recomputed from the lattice constants of Ref. 19. The corrected left value from -14 + 7 is -7, printed -6 (rounding). No uncertainties are given on the slopes.

**Literature.** None needed beyond the geometry.

**Alternatives.** The left value is smaller than its own correction, so its size is sensitive to the demagnetisation correction; its sign and the order of magnitude (|A_L| much smaller than |A_R|) are not.

**Standard practice.** A K-chi slope should come with a fit uncertainty (P-3, P-4).

**Strongest reading.** The right line couples to the Yb moments about ten times more strongly than the left for H perp c; the left value is small with an uncertainty that includes the correction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, Table S1, Fig. S1
- **Summary:** values recomputed from Fig. 1d and the sample geometry, uncertainties not given

### B-05: Right line is the 4f (Zn) site

**Claim (verbatim).** "the right line can be assigned to gallium atoms occupying the (4f) Wyckoff site" (Sec. II, p. 4)

**Internal evidence.** The argument is qualitative: the right line couples more strongly and the 4f plane lies closer to the Yb planes. No hyperfine or EFG calculation is shown for either site. The assignment matters: the weight ratio alone gives x = 0.68 if the right line is 4f, but x = 0.32 if it is 2b (Ga 0.67 on 2b, 0.33 on 4f). Under the paper's assignment Ga on 4f is 0.68 per formula unit (0.34 per site); under the reverse assignment it is 0.33 per formula unit (0.17 per site). NMR intensities alone cannot choose.

**Literature.** Ref. 19 [C-003] refines Zn on the Ga (2b) site at 0.60(1) and Ga on the Zn (4f) site at 0.35(1); this agrees with the paper's assignment and excludes the alternative (it would put 0.33 Zn on 2b). The paper does not use this.

**Alternatives.** The reverse assignment (right = 2b) is excluded only by Ref. 19, not by anything in this paper.

**Standard practice.** A site assignment from relative couplings is normally backed by a calculation or a second observable (P-24).

**Strongest reading.** The assignment is correct, as supported by Ref. 19; within the paper it rests on a qualitative argument.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, Sec. II p. 4; C-003
- **Summary:** qualitative in the paper, supported by the neutron site occupancies of Ref. 19

### B-06: Composition x = 0.68 +- 0.02

**Claim (verbatim).** "with x = 0.68 ± 0.02, while the ideal structure would correspond to x = 0" (Sec. II, p. 4; Fig. 1c)

**Internal evidence.** The formula makes the right-line fraction equal to x (Ga on 4f is x/2 per site, Ga on 2b is 1-x; the right/total Ga ratio is x). The data scatter at 0.64-0.69, so a mean of about 0.665 gives x = 0.67 +- 0.01; the printed 0.68 +- 0.02 is within the scatter. The value 2/3 is also what a fully random distribution of Ga over the three cation sites gives (each site 1/3 Ga), which the paper does not say. The +-0.02 covers fit scatter only. It does not include the assignment (B-05), the T2 weighting (B-03) or the difference from the neutron value x = 0.60(1) of Ref. 19 [C-003], which differs by 0.08 (about 3.5 combined standard deviations). The Ga fraction on the Zn site, x/2 = 0.34, agrees with 0.35(1).

**Alternatives.** The ideal composition x = 0 is excluded by the existence of the second line; any x in 0.6-0.7 gives substantial mixing, so the main conclusion does not depend on the digits.

**Strongest reading.** If the assignment holds, the NMR line weights give x = 0.67 +- 0.01 (statistical) and a systematic uncertainty of at least 0.05, which brackets the neutron value; the crystal is close to a random Ga/Zn distribution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, Sec. II p. 4; C-003
- **Would settle it:** a combined analysis stating the systematic uncertainty and comparing x with Ref. 19, or resonant X-ray diffraction on the NMR crystal
- **Summary:** value follows from the weights if the assignment holds; stated uncertainty is statistical only

### B-07: Broad quadrupolar background

**Claim (verbatim).** "where only a broad quadrupolar background is observed beyond the central transition lines, thus signaling a large distribution of quadrupolar frequencies." (Sec. II, p. 3; Fig. 1e)

**Internal evidence.** Fig. 1e shows the 20 K spectrum (H || c) with narrow central lines and a broad background over about +-10 MHz. For nuQ of 1.7 and 3.8 MHz and a Gaussian spread w_Q of 2.7 and 4.2 MHz, first-order satellites at +-nuQ with these widths cover such a range, so the scale is consistent. The central line carries 40 % of the intensity of a fully excited I = 3/2 spectrum; the figure is plotted on a scale where the central lines dominate, and the paper does not give the integrated satellite weight.

**Literature.** Broadening of this size is also reported for the CEF levels by neutrons in Ref. 19 [C-003].

**Alternatives.** Strain, dislocations or other defects would broaden the satellites too; the central-line shape alone cannot separate them.

**Standard practice.** A quantitative check would give the satellite area against the expected 60 % (P-25).

**Strongest reading.** The 71Ga satellites are smeared into a broad background, which requires a wide spread of electric field gradients.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e
- **Summary:** broad satellite background of width comparable to nuQ in Fig. 1e

### B-08: Quadrupolar parameters

**Claim (verbatim).** "νQ = 1.7(2) MHz and wQ" (Sec. II, p. 3; also nuQ(L) = 3.8(5) MHz, wQ(L) = 4.2 MHz, wQ(R) = 2.7 MHz)

**Check.** The paper calls the modelling "qualitative": three Gaussians per site with symmetric satellites at +-nuQ, although it also states that the orientation of the EFG axis is distributed, which a symmetric pair of Gaussians does not represent. The widths carry no uncertainty and the point-charge EFG of the ideal structure is not quoted for comparison. The numbers describe Fig. 1e; they are not an independent measurement of nuQ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** uncertainties on wQ and the calculated EFG for the ideal structure
- **Summary:** qualitative parametrisation of Fig. 1e, no uncertainty on the widths

### B-09: Broad distribution reflects random charge

**Claim (verbatim).** "Such a broad distribution of quadrupolar frequencies reflects an intrinsic random charge distribution within the single crystal." (Sec. II, p. 3)

**Internal evidence.** The width w_Q is comparable to nuQ on both sites (4.2 vs 3.8 MHz and 2.7 vs 1.7 MHz), so the EFG at Ga is strongly inhomogeneous. Replacement of Zn2+ by Ga3+ on neighbouring sites changes the surrounding charge, which gives such an inhomogeneity. The data are from one crystal; the other two crystals were compared only at one temperature and for the line ratio.

**Literature.** Ref. 19 [C-003] shows INS broadening of the three CEF levels "attribute it to heterogeneous coordination of Yb3+ ions due to Ga3+/Zn2+ site mixing" and refines mixing from neutron data.

**Alternatives.** Other defects (strain, vacancies, oxygen non-stoichiometry; Ref. 19 allows O5.05) give a similar spread. "Intrinsic" is not tested by comparing crystals.

**Standard practice.** Comparing the spread across crystals would test whether it is intrinsic (P-8).

**Strongest reading.** A broad spread of EFG at Ga is present and is naturally explained by random Ga/Zn charge.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; C-003
- **Summary:** EFG spread comparable to the mean, naturally explained by mixed charges, as in Ref. 19

### B-10: Clear evidence of Ga/Zn site mixing

**Claim (verbatim).** "providing clear evidence of Ga3+ /Zn2+ site mixing" (Abstract; Sec. II)

**Internal evidence.** Two Ga sites with weights equal to the 4f:2b multiplicity 2:1 (B-02, B-03) plus a broad EFG distribution (B-07). In an ordered structure with Ga only on 2b, the second site would not exist. The 2:1 ratio is what random Ga placement gives.

**Literature.** Ref. 19 [C-003]: Rietveld refinement of neutron powder data finds x = 0.60(1), y = 0.35(1), with the model without mixing "more than 30 % greater" in chi2, and attributes the INS broadening to it. Ref. 16 [C-001] reports "no observable intrinsic chemical site mixing" from a powder refinement, and this paper notes (p. 2) that the Zn/Ga neutron contrast is weak (about 25 %).

**Alternatives.** A different true cell with two Ga sites; a Ga-bearing second phase (excluded by weights and T1/shift behaviour); disorder on the Yb or O sites. NMR of Ga cannot see Zn, so mixing is inferred, not observed. None of these alternatives explains the neutron result of Ref. 19.

**Standard practice.** Resonant X-ray diffraction at the Ga and Zn edges is the direct method (P-13); NMR plus an independent neutron refinement is two independent lines.

**Strongest reading.** The crystal has substantial Ga/Zn site mixing, of the order of a third of each site's cations being the other species; the NMR is "clear evidence" because of the neutron corroboration the paper cites.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a-e; C-003
- **Summary:** NMR and the independent neutron refinement both require substantial mixing

### B-11: Local CEF randomness

**Claim (verbatim).** "clear evidence of Ga3+ /Zn2+ site mixing and local CEF randomness" (Abstract; Sec. I)

**Internal evidence.** The probe is Ga. The data show the electric field gradient at Ga is random (B-07, B-09). The crystal electric field at Yb3+ is determined by the oxygen cage and its neighbours, and the NMR contains no measurement at the Yb site. The paper argues by analogy ("As in similar compounds [9], and in agreement with a recent neutron study [19]").

**Literature.** The CEF broadening is measured by inelastic neutron scattering in Ref. 19 [C-003], which also calculates it with a point-charge model from the mixing. That, not the NMR, shows CEF randomness at Yb.

**Alternatives.** Charge disorder that affects Ga but leaves the Yb cage largely untouched is not excluded by NMR; Ref. 19 shows it does affect the cage.

**Standard practice.** A claim about the Yb CEF needs a probe of Yb or a calculation linking the two (P-8).

**Strongest reading.** NMR shows random charge and EFG at Ga; local CEF randomness at Yb follows from Ref. 19, with NMR consistent with it.

- **Headline:** no (the abstract names it as part of the site-mixing finding; the finding itself, B-10, is the headline; settled here)
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, Sec. II p. 3; C-003
- **Would settle it:** a statement attributing the CEF evidence to Ref. 19, or a point-charge calculation of the Yb CEF from the NMR-derived occupancies
- **Summary:** NMR shows random EFG at Ga; CEF randomness at Yb rests on Ref. 19

## Group B summary

- Verdicts: 8 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-07, B-10
- Registry changes made in this phase: headline flags changed in the registry for B-06 (no) and B-11 (no), as stated in each block
