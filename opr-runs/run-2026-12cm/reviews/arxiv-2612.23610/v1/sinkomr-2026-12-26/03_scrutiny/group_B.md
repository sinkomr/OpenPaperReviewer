# Group B scrutiny

### B-01: Domain size falls with thickness

**Check.** Fig. 1i: mean width about 300 to 450 nm at 33 to 70 nm and 60 to 160 nm below 13 nm. A log-log refit of digitized points gives a positive slope (0.70 ± 0.07). Chen et al. reported the same trend [C-004].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The trend is large compared with its scatter and agrees with prior work.

### B-02: Domain density rises

**Check.** No density is plotted, but for a domain pattern of similar shape a smaller mean width implies more domains per area (roughly as 1/w²); Fig. 1c,d agree qualitatively.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the width trend.

### B-03: Intercept-method analysis

**Claim (verbatim).** "We extracted the average ferroelectric domain size from the PFM phase maps using the mean linear intercept method ... with error bars reflecting the variance in the measurement statistics" (p.5–6)

**Internal evidence.** The method is named but S8 is not supplied. The number of images, flakes and intercept lines, the binarization threshold and what 'variance' the bars show are not stated. The bars are about as large as the values.

**Literature.** Intercept methods are standard; refs 24 and 25 were not checked.

**Alternatives.** Noise speckle in low-contrast images could set the measured width in thin flakes.

**Standard practice.** P-2, P-15, P-16.

**Strongest reading.** An intercept analysis was applied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.5–6
- **Would settle it:** Supply S8 with counts, thresholds and binarized images.
- **Summary:** Procedure details are in missing material.

### B-04: Fitted exponent 0.723 ± 0.154

**Check.** Digitized points from Fig. 1i give 0.73 ± 0.08 (weighted linear fit), 0.70 ± 0.07 (log-log) and 0.63 ± 0.11 (unweighted linear fit), all compatible with the quoted value. The fit method and the meaning of ± are not stated (Minor gap, P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The value is reproduced from the plotted points within its uncertainty.

### B-05: Exponent exceeds LLK value

**Claim (verbatim).** "exceeding the expected n=0.5 from the Landau-Lifshitz-Kittel (LLK) theory" (p.6; conclusion p.10)

**Internal evidence.** The quoted 0.723 ± 0.154 lies 1.45 uncertainties above 0.5. Refits of the digitized points give a tighter result: all 14 points 0.70 ± 0.07, and the ten Au points alone 0.69 ± 0.09, so pooling two substrates does not produce the excess. A bootstrap of the log-log slope gives 0.59 to 0.88 (95%), treating each point as independent. Within sub-ranges the slope is poorly constrained: 0.49 ± 0.18 for the nine points at 13 nm or less, 0.04 ± 0.34 for the five at 33 nm or more. The fit therefore leans on the contrast between two groups with no data from 13 to 33 nm. The error bars in Fig. 1i are about as large as the values, and p.5 implies that widths below 10 nm on Au include images the paper calls unclear (S5).

**Literature.** Chen et al. report about 0.65 for CIPS [C-004].

**Alternatives.** Imaging signal-to-noise and background differing between thin and thick groups; fit weighting; flake history.

**Standard practice.** More flakes between 13 and 33 nm, one substrate, stated fit (P-20).

**Strongest reading.** The pooled fit lies above 0.5, as the point estimates here and in earlier CIPS work do; an excess is suggested rather than established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1i
- **Would settle it:** A denser thickness series filling 13 to 33 nm, with counted domains and standard errors.
- **Summary:** Excess over 0.5 is suggested, but modest against the quoted uncertainty and unsampled from 13 to 33 nm.

### B-06: Consistency with earlier CIPS exponents

**Check.** Chen et al. give about 0.65 [C-004]; a review quotes 0.65 and a rough 0.91 estimate from earlier images [C-003]. Both are compatible with 0.72 ± 0.15.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Prior CIPS values are of similar size.

### B-07: Fundamental 2D–3D difference

**Claim (verbatim).** "indicates a fundamental difference in the thermodynamics driving domain equilibration in 2D CIPS compared to conventional 3D ferroelectric materials" (p.6; conclusion p.10)

**Internal evidence.** The inference rests only on the exponent, which is weakly separated from 0.5 (B-05). No wall energy, dielectric constant or polarization is measured against thickness, and no 3D comparison is made.

**Literature.** Chen et al. conclude that their CIPS exponent shows no essential difference between 2D and 3D systems [C-004]. Catalan et al. report an exponent near 3/4 (preprint) in thin films of the perovskite BiFeO3, linked to rough, fractal walls [C-005]. So an exponent above 0.5 does not by itself single out 2D materials.

**Alternatives.** Wall roughening from disorder (possible in any thin ferroelectric), screening differences between substrates, non-equilibrium domains set by cooling history, thickness-dependent dielectric constant.

**Standard practice.** P-6, P-20.

**Strongest reading.** CIPS domain widths in this data set may scale faster than the square root of thickness.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 1i; C-004; C-005
- **Would settle it:** A wall-roughness analysis and controlled equilibration showing the exponent cannot arise in the same way in 3D films.
- **Summary:** The exponent cannot carry a claim of different 2D thermodynamics.

### B-08: Cu+ screening cannot explain it

**Claim (verbatim).** "Screening of the depolarization field by out-of-plane Cu+ ion motion cannot explain the increased exponent alone" (p.6)

**Internal evidence.** Asserted with no model, estimate or citation.

**Literature.** None offered.

**Alternatives.** Screening by ions could change the exponent in either direction; not analysed.

**Standard practice.** A screening model with its predicted w(t).

**Strongest reading.** Nothing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6
- **Would settle it:** A calculation of w(t) with ionic screening.
- **Summary:** No argument is given.

### B-09: Wandering, fractal walls

**Claim (verbatim).** "weak dipole interactions and mobile Cu+ ion vacancies allow domain walls to wander laterally within the plane, roughening domain walls and increasing their fractal dimension" (p.6)

**Internal evidence.** No perimeter-area, roughness or fractal analysis of the images is shown; no in-plane vacancy measurement.

**Literature.** Catalan et al. established this route for BiFeO3 by measuring the fractal dimension [C-005].

**Alternatives.** Irregular mosaic domains can result from quenched disorder, phase boundaries with IPS, or noise in thin-flake images.

**Standard practice.** Fractal-dimension analysis of the existing PFM maps (P-6).

**Strongest reading.** A plausible hypothesis, untested here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.6
- **Would settle it:** Measure the fractal dimension against thickness and test the predicted exponent.
- **Summary:** The mechanism is stated as fact without the analysis that would test it.

### B-10: Cheaper to proliferate and broaden walls

**Claim (verbatim).** "as CIPS gets thinner, it rapidly becomes energetically less expensive to proliferate and broaden domain walls" (p.6)

**Internal evidence.** No wall width or wall energy is measured. 'Broaden domain walls' has no data.

**Literature.** None.

**Alternatives.** Smaller domains are expected from LLK alone.

**Standard practice.** P-3.

**Strongest reading.** Thinner flakes have smaller domains.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.6
- **Would settle it:** Wall-width and wall-energy data.
- **Summary:** Wall broadening and energetics are not measured.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-05, B-07
- Registry changes made in this phase: none
