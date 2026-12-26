# Scrutiny, group D: Z-scan measurements

### D-01: ZnO null

**Check.** The four ZnO scans show no feature at focus, only a slow baseline slope of about 2 %. This also serves as a useful null for the cuvette, solvent and detection chain at these powers.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 12a
- **Summary:** Fig. 12a is flat within a few percent at all four intensities.

### D-02: Nd-ZnO SA and RSA

**Claim (verbatim).** "This behavior demonstrates the coexistence of RSA, as evidenced by the transmission valley, and SA, as evidenced by the two transmission humps" (Sec. 3.6.2)

**Internal evidence.** Fig. 12b varies between about 1.00 and 1.07; the valley at focus is visible at most weakly at 14.5 and 20 kW/cm2, and the data are asymmetric about z = 0. Table 2 has no Nd-ZnO row.

**Literature.** Not needed.

**Alternatives.** Baseline drift and scattering.

**Standard practice.** Repeats. Checklist: P-2.

**Strongest reading.** Nd-ZnO shows a weak increase in transmission near focus.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 12b
- **Would settle it:** Repeated scans with error bars and fitted parameters for Nd-ZnO.
- **Summary:** The Nd-ZnO features are a few percent, comparable to the point scatter and baseline slope, with no parameters reported.

### D-03: Scattering control

**Claim (verbatim).** "The linear transmittance of each dispersed solution was adjusted to approximately 70% at 650 nm in order to minimize contributions from nonlinear scattering effects" (Sec. 2.6)

**Internal evidence.** No scattering measurement is shown. The thin-sample condition z0 = 2.57 mm > L = 1 mm is met (the calculation π(23.05 µm)²/650 nm = 2.57 mm agrees); Sec. 3.6.1 states "L ≫ z0", the reverse.

**Literature.** Thermal and collection effects in CW Z-scan are discussed in [C-002].

**Alternatives.** Heating, bubbles, convection.

**Standard practice.** P-9. Checklist: P-3, P-9.

**Strongest reading.** Samples were compared at matched linear transmittance, which is good practice for ranking.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.6
- **Would settle it:** Scattered-light detection during the scan, or a collection-aperture dependence.
- **Summary:** Fixing linear transmittance does not limit or measure nonlinear scattering.

### D-04: Table 2 fit parameters

**Claim (verbatim).** "The experimental Z-scan results are fitted by equation (11), and the calculated nonlinear absorption coefficients (β), and saturable intensity (𝐼𝑠 ) are summarized in Table 2" (Sec. 3.6.2; Table 2; Fig. 13)

**Internal evidence.** Calculation at z = 0 with L = 0.1 cm and α0L = ln(1/0.7) = 0.357: T = (1 − α0L·Is/(Is+I0) − βI0L)/(1 − α0L). For B at 20 kW/cm2 (β = 0.7608, Is = 88.62): βI0L = 1.52, T = (1 − 0.291 − 1.522)/0.643 = −1.26; the figure shows 0.19. For A at 20 kW/cm2: −1.23 against 0.245. For ZnO-rGO at 20 kW/cm2: 1.16 (a peak) against 0.50 (a dip). For C at 2.63 kW/cm2: 1.56 against 1.17. A change of L or α0 by tens of percent does not remove these. Fitted Is also jumps by orders of magnitude within one sample (B: 37.5, 27.1, 0.06, 88.6).

**Literature.** The standard open-aperture result for a two-photon absorber, with q0 = βI0Leff, is given in [C-001]. For a CW Gaussian beam the radial average of 1/(1+q) gives T = ln(1+q0)/q0 (derivation). With Table 2 values this predicts T = 0.64 for B and 0.98 for ZnO-rGO at 20 kW/cm2, against 0.19 and 0.50.

**Alternatives.** A unit or transcription error, a different fitting function, or a different L. None reconciles all rows: matching Fig. 13 at 20 kW/cm2 would need β about 11 times larger for ZnO-rGO but 0.39 times as large for B, with L, α0 and Is as given (calculation).

**Standard practice.** Eq. (11) is a first-order expansion, invalid once βI0L is of order 1; Eq. (4) also counts α0 twice at low intensity, unlike Eq. (9) (P-8). Checklist: P-4, P-8.

**Strongest reading.** The curves in Fig. 13 are some fits to the data; the Table 2 numbers cannot be taken as the parameters of those curves.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (11); paper: Table 2; paper: Fig. 13; C-001
- **Would settle it:** Release the raw z-T data and fit script; refit with an open-aperture expression valid at large βI0Leff.
- **Summary:** Table 2 put into Eq. (11) does not give the plotted curves; for B and A at 20 kW/cm2 it gives negative transmittance.

### D-05: ZnO-rGO RSA

**Claim (verbatim).** "ZnO–rGO displayed strong reverse saturable absorption" (Abstract; Sec. 3.6.2)

**Internal evidence.** Fig. 13a shows valleys to 0.50-0.60 at all four intensities, so depth barely changes over a 7.6-fold change in intensity. The text calls the response "moderate" and the abstract "strong". Wings differ from the fits by up to 0.15.

**Literature.** In metal-nanoparticle composites, cumulative heating adds a thermo-optical term to the measured nonlinear absorption [C-002].

**Alternatives.** Thermal lensing clipped by the detector, nonlinear scattering, bubbles.

**Standard practice.** Controls of P-9. Checklist: P-3, P-9.

**Strongest reading.** ZnO-rGO dispersion, unlike ZnO, shows reduced transmission at focus.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 13a; paper: Sec. 2.6
- **Would settle it:** Collect all transmitted and scattered light, and chop the beam to see whether the dip develops on a thermal timescale.
- **Summary:** A transmission dip to about 0.5 is measured; that it is absorption rather than lensing or scattering is not shown.

### D-06: ZnO-rGO intensity trend

**Claim (verbatim).** "As the incident intensity increases, the nonlinear absorption coefficient also increases gradually" (Sec. 3.6.2)

**Internal evidence.** Fig. 13f draws an S-shaped curve through these four points. Sec. 3.6.3 uses the "gradual" increase to argue for ESA or sequential TPA in ZnO-rGO.

**Literature.** Not needed.

**Alternatives.** Fit scatter.

**Standard practice.** P-6. Checklist: P-6.

**Strongest reading.** No clear intensity trend in β for ZnO-rGO.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 2; paper: Fig. 13f
- **Would settle it:** Replicate scans at more intensities.
- **Summary:** For ZnO-rGO, Table 2 gives 0.0108, 0.0179, 0.0108, 0.0204 cm/kW: not a gradual increase.

### D-07: Modulation depth

**Claim (verbatim).** "Figure 13c shows the open-aperture (OA) Z-scan curves of sample B (Eg = 2.95 eV), which exhibits a maximum modulation depth of approximately ~18.7%" (Sec. 3.6.2)

**Internal evidence.** Fig. 13c minimum T ≈ 0.19 at 20 kW/cm2. The same pattern holds for A (quoted 23.8 %, Tmin ≈ 0.245), C (36.4 %, ≈ 0.36), D (36.7 %, ≈ 0.37) and ZnO-rGO (50.7 %, ≈ 0.50). Read this way, the text ranks the samples backwards.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** P-6. Checklist: P-6.

**Strongest reading.** B has the deepest dip at 20 kW/cm2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 13b-e
- **Would settle it:** Define modulation depth and give 1 − Tmin.
- **Summary:** About 19 % is the remaining transmittance at focus; the depth of B's dip is about 81 %.

### D-08: Sample A response

**Claim (verbatim).** "The NLO response of sample A (Eg = 3.06 eV) is dominated by RSA, with weak competition from SA at low incident intensities" (Sec. 3.6.2)

**Internal evidence.** Tmin is about 0.30, 0.30, 0.27, 0.245 for 2.63 to 20 kW/cm2. A peak near z = +5 mm (to 1.24) and a trough near +18 mm have no counterpart at negative z and are not reproduced by the fits.

**Literature.** Not needed.

**Alternatives.** Beam steering, thermal lensing or convection produce asymmetry.

**Standard practice.** P-4. Checklist: P-4.

**Strongest reading.** Sample A transmits much less at focus than ZnO-rGO.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 13b
- **Would settle it:** Repeated symmetric scans with fits that follow the data.
- **Summary:** A shows deep dips, but the asymmetric side peaks are not fitted and the depth hardly changes with intensity.

### D-09: Sample B shape

**Check.** The data for B are close to symmetric with no humps above the scatter. Note that the width changes strongly with intensity (see E-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 13c
- **Summary:** Fig. 13c shows smooth, nearly symmetric valleys without side peaks.

### D-10: B is highest

**Claim (verbatim).** "Among the investigated samples, sample B exhibits the highest nonlinear absorption coefficient (β) and the lowest optical limiting threshold" (Abstract; Conclusion)

**Internal evidence.** β(A) against β(B): 0.3095 v. 0.2821 (2.63), 0.4624 v. 0.3281 (9.21), 0.5203 v. 0.5291 (14.5), 0.7421±0.098 v. 0.7608±0.028 (20). In Fig. 13 the dips of A and B are similar below 20 kW/cm2 (B 0.30, 0.28, 0.26; A 0.30, 0.30, 0.27) and B is deeper at 20 (0.19 v. 0.245).

**Literature.** Not needed.

**Alternatives.** Batch-to-batch or concentration differences; one preparation each.

**Standard practice.** Replicates (P-7). Checklist: P-2, P-7.

**Strongest reading.** B and A are the strongest of the series, with B deepest at the highest intensity and first to reach T = 0.5 in Fig. 16.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 2; paper: Fig. 13
- **Would settle it:** Replicate preparations of A and B with scans repeated, refitted consistently.
- **Summary:** Table 2 puts A above B at two intensities and equal within error at 20 kW/cm2; only the raw dip at 20 kW/cm2 favours B.

### D-11: Tenfold enhancement

**Claim (verbatim).** "nearly an order of magnitude higher than ZnO–rGO" (Abstract)

**Internal evidence.** β(B)/β(ZnO-rGO) from Table 2: 26, 18, 49, 37 at the four intensities. From the data at 20 kW/cm2, T = 0.19 v. 0.50: −ln T = 1.66 v. 0.69, a ratio of 2.4 (calculation; an indicative absorbance ratio, not a β). Neither is "nearly an order of magnitude". Because Table 2 does not reproduce the curves (D-04), the factor cannot be established from β.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** P-6. Checklist: P-6.

**Strongest reading.** B blocks clearly more light than ZnO-rGO at matched linear transmittance.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 2; paper: Fig. 13a,c
- **Would settle it:** Refit all scans with one valid model and give the ratio with its uncertainty.
- **Summary:** The paper's own β values give 18 to 49 times, and the raw dips differ by far less than tenfold.

### D-12: SA to RSA in C, D

**Check.** The change from peak to valley is visible in the raw data for C (1.17 to 0.36) and, more weakly and noisily, for D. It is measured once; the cause of the low-intensity peak is not tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 13d-e
- **Summary:** C and D show transmission peaks at 2.63 kW/cm2 and dips at 14.5 and 20 kW/cm2.

### D-13: Transitions across the series

**Claim (verbatim).** "the Nd³⁺-doped ZnO–rGO nanocomposites exhibit pronounced intensity-dependent transitions between SA and RSA" (Conclusion)

**Internal evidence.** Table 2 β is positive for A and B at all intensities; the conclusion's later sentence restricts the sign change to C and D.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** P-6. Checklist: P-6.

**Strongest reading.** C and D show the transition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 13b-c; paper: Table 2
- **Would settle it:** Restrict the statement to C and D.
- **Summary:** Only C and D change sign; A and B do not.

### D-14: Nd strengthens response

**Check.** At every intensity the Nd-doped A and B dispersions transmit about 0.4 to 0.65 times as much at focus as ZnO-rGO, a difference far above the scan scatter. Fig. 16, which omits ZnO-rGO, disagrees with Fig. 13b for A at low intensity (see F-02). This supports a stronger nonlinear transmission response of the 0.4 % sample. It says nothing about the mechanism (E-02), rests on one preparation per composition, and does not hold for C and D at low intensity.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 13a-c
- **Summary:** A and B dips reach 0.19-0.30 at matched linear transmittance, against 0.50-0.60 for ZnO-rGO.

## Group D summary

- Verdicts: 4 Supported, 5 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05, D-10, D-12, D-14
- Registry changes made in this phase: none
