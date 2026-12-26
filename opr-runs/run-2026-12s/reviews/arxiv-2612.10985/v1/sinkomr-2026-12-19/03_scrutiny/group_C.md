# Group C: Low-field oscillation period and the effective-area model

### C-01: Measured period 0.44 G against 1.29 G from the hole area

**Claim (verbatim).** "the periodicity of the oscillations, ∆B = 0.44 Gauss, does not scale with Ahole ≡ (M · a)2, which for this device would result in ∆B = 1.29 Gauss." (Sec. V, p. 5)

**Internal evidence.** Recomputed: Phi0 / (M a)^2 = 2.068e-15 Wb / (20 x 200 nm)^2 = 2.068e-15 / 1.6e-11 m^2 = 1.29e-4 T = 1.29 G (with M + 1 in place of M, 1.17 G; B-01). The measured 0.44 G is printed in Suppl. Fig. S7h (Au, 40/20) and S7c (TI, 40/20), and the ripples in S7h are regular, at a spacing of roughly 0.4-0.5 G. The lattice constant is tied to the data by B0: Phi0 / a^2 = 51.7 mT, with dips in Fig. 3a at f = -1 and -2 near -52 and -104 mT (+-2 mT). No uncertainty on 0.44 G is given. The ratio is 2.9, far above any reading uncertainty.

**Literature.** Not needed.

**Alternatives.** A field calibration error cannot account for a factor of 2.9, given the B0 check.

**Standard practice.** An uncertainty on the period (P-3).

**Strongest reading.** For the Au 40/20 device the oscillation period is about 0.44 G, about 2.9 times smaller than the hole area gives.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 1.29 G recomputes; 0.44 G is printed and visible in the data.

### C-02: Concentric-ring effective area, Eq. (1)

**Claim (verbatim).** "This effective area can be described by treating the array as a set of concentric rings, where each of these rings contributes to the oscillations." (Sec. V, p. 5; Eq. 1; Suppl. Sec. D)

**Internal evidence.** The derivation (Suppl. Eqs. S10-S31) takes each ring as a loop with I_max/Ic = 1 - pi^2 (n - N_i^2 f)^2 / N_i^2, adds the rings and minimises over one common vortex number n, which gives period 1/N_eff^2 (small s, f near 0, independent rings). The matching test is Eq. (1) without A_ff against the paper's own simulations of the same geometry, which contain all rings and no flux focusing (calculations in 07_verification.md, section 2). (a) Suppl. Fig. S1 (R = 5, N = M + 10): the dots lie at 0.88 M^-2 (M = 12) rising to about 0.95 M^-2 (M >= 25); Eq. (1) with ring sides M + 2, ..., N is below them by factors 1.8, 1.7, 1.5, 1.4, 1.3 at M = 12, 15, 22, 27, 37 (+-0.05). (b) Fig. S10 (N = 40, M = 20): the envelope ripple near f = 0, before the kink at f = 0.012, has a spacing of 0.00198 +- 0.0001, Eq. (1) gives 0.00116: factor 1.7. The printed n_hole = 5 and 8 labels (0.0098, 0.0144) straddle the kink, where the period shortens, and are not used. (c) Fig. S11b (N = 66, M = 46): 0.00042 +- 0.00002 against 0.000317: factor 1.3. Counting junctions or starting the rings at M gives 1.15 to 1.6; none removes the gap. The simulated area is 1.05 to 1.3 times the hole's, Eq. (1) gives 1.3 to 2.2 times. Rings 22, 24, ..., 40 give N_eff = 29.36, not the stated 29.63. With the simulated ring term of the 40/20 device (20 um^2) and the A_ff implied by the paper (14.7 um^2, C-03) the period would be 0.59 G, 34% above the measured 0.44 G.

**Literature.** None opened for the ring model.

**Alternatives.** The agreement in Fig. 3c uses A_ff as well (C-03), so it does not test Eq. (1) alone. Likely reply: Eq. (1) is a small-f, independent-ring estimate for the experiment with flux focusing, and Sec. III states M^-2 only for large simulated arrays. Answer: the comparison is Eq. (1) alone against simulations without focusing, the gap exceeds the reading error (5%) under every convention tried, and M^-2 (B-04) is not an effective area several times the hole's.

**Standard practice.** Test an analytical area model against a full simulation (P-24).

**Strongest reading.** Eq. (1) gives a period too small by 20 to 80% for the simulated arrays; its form (an area between the hole and the outer ring) is plausible and the simulated area is indeed larger than the hole's.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (1); Suppl. Fig. S1; Suppl. Fig. S10; Suppl. Fig. S11b; Suppl. Eqs. S27-S31
- **Would settle it:** evaluate Eq. (1) for the simulated devices of Figs. S1, S10 and S11 and report the periods side by side, with fit values and uncertainties.
- **Summary:** Eq. (1) gives periods 1.2 to 1.8 times smaller than the paper's own simulations of the same geometries (Suppl. Figs. S1, S10, S11b), under every ring convention tried.

### C-03: Flux-focusing area added to the effective area

**Claim (verbatim).** "The first term denotes flux focusing effects that push the magnetic field from the big current leads into the array" (Sec. V, p. 5; Suppl. Sec. E)

**Internal evidence.** Suppl. Sec. E models the leads as perfect screens in COMSOL with transparent islands, shows an excess-field map (Fig. S4; under 1% mid-array) and derives A_ff = L W - W^2/2 + (1/2)(L - W)^2 tan(alpha)/(1 + tan(alpha)/tan(2 alpha)) (Eqs. S1-S3, approximate) from the geometry of Fig. S5. Fig. S5 is drawn to scale (1 um bar) for an array that matches the 54/34 device; L is the array side and W the lead width. L, W and alpha are not given as numbers and the estimate is not compared with the COMSOL map. The 'theory' points of Fig. 3c (read +-0.01 G) with N_eff of Eq. (1) imply A_ff = 13, 15, 18, 23, 24, 28, 43 um^2 for M = 18 to 50 (+-1 to 4 um^2 up to M = 30, +-5 at M = 34, +-12 or more beyond), about 0.23 (N a)^2 for M = 18 to 30. Because L = N a and the green triangles scale with (L - W)^2, an A_ff growing with the array area is expected and does not by itself indicate a free fit. Measuring the blue and green regions of Fig. S5 against its scale bar gives 20 um^2 (+-2) for the drawn 54/34 array, against 24 um^2 (19 to 29) implied at M = 34: consistent for that device. The other devices' L, W, alpha and the check against COMSOL are not shown.

**Literature.** None opened.

**Alternatives.** Any additive area growing with N gives similar numbers, but this one is tied to a stated geometry.

**Standard practice.** Tabulate L, W, alpha and A_ff per device and check the formula against the COMSOL map, or use a closed-hole array (P-28).

**Strongest reading.** A positive area correction from lead screening is physically plausible and computed from a drawn geometry, consistent with the Fig. 3c theory point for one device; per-device inputs and the check against COMSOL are not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Suppl. Sec. E, Figs. S4, S5; Fig. 3c
- **Would settle it:** per-device lead dimensions L, W, alpha with the resulting A_ff, and the formula checked against the COMSOL map or a closed-hole control.
- **Summary:** A_ff follows from a drawn, scaled geometry (Fig. S5: 20 um^2 against 24 implied for M = 34), but per-device inputs and a check against the COMSOL map are not given.

### C-04: Good correspondence, 0.44 G against 0.42 G

**Claim (verbatim).** "we find a good correspondence between the experimental and theoretical oscillation periods, where for the latter we find 0.42 Gauss." (Sec. V, p. 5)

**Internal evidence.** Measured 0.44 G (Fig. 3b inset values; Suppl. S7h), theory 0.42 G (Fig. 3c point at M = 20): a 5% difference, with no uncertainties on either. The theory value is Phi0 / (A_eff + A_ff) with A_eff = (29.36 a)^2 = 34.5 um^2 (from Eq. 1; the paper's 29.63 gives 35.1 um^2), which alone gives 0.60 G, and an A_ff that the number implies to be 14.7 um^2 (C-03). Eq. (1) is not supported by the simulations (C-02): with the simulated ring term (20 um^2) and the same A_ff the period would be 0.59 G, 34% above the measurement. The number was computed after the measurement (Sec. V, "we had to rescale the x-axis" for the simulation).

**Literature.** Not needed.

**Alternatives.** An unconstrained A_ff, or any area between the hole and the outer array, gives 0.42 G (C-06). Likely reply from the authors: the agreement holds for the whole series (Fig. 3c, theory against measurement within 11% for M = 20 to 50, rms 8.5%). Answer: that is true for the plotted values and is the same level of agreement as a one-parameter offset (C-06), so it does not single out Eq. (1).

**Standard practice.** Predictions from inputs fixed before the measurement, with uncertainties (P-3, P-21).

**Strongest reading.** For one device, the measured period (0.44 G) and a computed value (0.42 G) differ by 5%; the computation uses a ring model the paper's simulations do not support and an area term that is not tabulated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 3c (M = 20); Sec. V; Suppl. Secs. D, E; Suppl. Fig. S10
- **Would settle it:** the theoretical period from stated lead dimensions and a ring term checked against simulation, with uncertainties, for each device.
- **Summary:** The 5% agreement rests on an area term that is not tabulated and a ring model the simulations do not support.

### C-05: Agreement for all devices except one outlier

**Claim (verbatim).** "The extracted experimental oscillation period matches well with the theoretically predicted period for all devices except for the outlier at {M = 18, ∆B = 0.3 Gauss}" (Sec. V, p. 6; Fig. 3c)

**Internal evidence.** Within Fig. 3c (read +-0.01 G) the measured and theory points agree within 11% for M = 20, 24, 30, 34, 46, 50 (theory/measured 0.95, 1.10, 1.09, 1.07, 1.11, 0.91). At M = 18 there are two measured points, 0.60 (25% above the theory 0.48) and 0.30 (38% below); the text names only the second as an outlier. The periods printed in Suppl. Fig. S7 (said to be "plotted as data points in the main text's figure") differ from the plot (S7 panels checked against Fig. S6 titles: a = TI 36/16, b = TI 38/18, c = TI 40/20, d = TI 44/24, e = TI 50/30, f = Au 54/34, g = TI 70/50, h = Au 40/20, i = TI 54/34): M = 18: S7b 0.46 (4% below theory), Fig. 3c 0.60 and 0.30; M = 24: S7d 0.42 (27% above the theory 0.33), Fig. 3c 0.30; M = 50: S7g "no oscillations", Fig. 3c 0.12 (theory 0.11); M = 16: S7a 0.36, absent from Fig. 3c; M = 46: no period in the supplement (Fig. S11a spacing 0.128, Fig. 3c 0.12). The two M = 20 devices (S7c, h) both print 0.44 and the two M = 34 devices (S7f, i) both print 0.19, so their points would coincide in Fig. 3c and the number of plotted devices cannot be told. The outlier at M = 18 is explained post hoc by disorder (Fig. S6b); S6b/S7b is the 0.46 G device. No error bars; the criterion for excluding the outlier is not stated.

**Literature.** Not needed.

**Alternatives.** A transcription mix-up is possible; the paper does not say. Likely reply from the authors: Fig. 3c is the summary and S7 prints raw readings. Answer: the supplement says its values "are plotted as data points in the main text's figure"; the mismatch for M = 18, 24, 50 stays unexplained.

**Standard practice.** One table of devices, periods and uncertainties (P-16, P-20, P-22).

**Strongest reading.** In Fig. 3c the measured and predicted periods agree within about 11% for M = 20 to 50; for M = 18 there are two measured points, 25% above and 38% below theory, and for M = 18, 24 and 50 the supplement prints periods that differ from the plotted ones.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 3c; Suppl. Fig. S7 (panels a, b, d, g); Suppl. Fig. S6; Suppl. Fig. S11a
- **Would settle it:** a table of every device with N, M, film, temperature, extracted period and uncertainty, and the theory value.
- **Summary:** Fig. 3c and Suppl. Fig. S7 give different periods for the M = 18, 24 and 50 devices; the M = 18 pair has two points off theory.

### C-06: Period needs an effective hole size and flux focusing

**Claim (verbatim).** "We find that the oscillation period does not directly scale with the hole size, but it rather requires the concept of an effective hole size in combination with the standard flux focusing." (Sec. VII, p. 7)

**Internal evidence.** What is shown: the measured period is below the hole-area prediction for every device (0.44 against 1.29 G at M = 20, a factor 2.9; 0.12 against 0.21 G at M = 50, 1.7) and decreases with M more slowly than M^-2: a power-law fit of the Fig. 3c measured points for M = 20 to 50 gives M^-1.4, as does the paper's theory column (M^-1.43; my calculation from the plot). What is not shown: that the specific model is required. A one-parameter form Phi0 / (a^2 (M + c)^2) with c = 16.7 reproduces the measured Fig. 3c values (M = 20 to 50) to 7.8% rms in log ratio; with c = 15.7 it reproduces the paper's theory column to 4.3%; the paper's full model reproduces the measured values to 8.5% (six devices). The whole-array area Phi0 / (N a)^2, with N = M + 20 and no parameter, gives a measured/prediction ratio of 1.07, 1.08, 1.02, 1.15 at M = 30, 34, 46, 50 (+-0.05). Because N = M + 20 in every device (A-05), hole, ring and array areas all vary together; M ranges only over 16 to 50, a factor of 3.

**Literature.** None opened.

**Alternatives.** Interference of loops other than the hole (whole array, outer rings, lead region); a fitted additive area. Likely reply from the authors: an offset M + c is itself "an effective hole size", so the first half of the claim is shown. Answer: agreed, and the review says so under Strongest reading; what is not shown is that the effective size is the ring sum plus lead focusing (C-02, C-03).

**Standard practice.** Vary M at fixed N and N at fixed M to separate areas (P-25); a control array with a closed hole.

**Strongest reading.** The Ic(B) period of these devices corresponds to an area clearly larger than the hole's, 1.7 to 2.9 times as large as M goes from 50 down to 20; which area it is cannot be determined from this series.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02, C-05
- **Basis:** paper: Fig. 3c; Suppl. Fig. S7; Eq. (1); Sec. VII
- **Would settle it:** devices with M varied at fixed N, and N at fixed M, with periods and uncertainties.
- **Summary:** The period departs from hole-area scaling, but the series cannot tell the paper's model from a simpler area offset.

### C-07: Low-field periodicity explained by vortices entering the hole

**Claim (verbatim).** "the periodicity observed in the low-field regime can be explained from vortices entering the central hole of the device." (Sec. V, p. 4; Fig. 3b)

**Internal evidence.** Fig. 3b overlays simulated n_hole branches on the measured Ic(B). The caption says the simulation "has been rescaled for improved visibility" and the text says "We had to rescale the x-axis for the simulations to have a good overlap with the experimental data and hence observe that the periodicity ... does not scale with Ahole": the rescaling is stated and used as the paper's result, but its factor is not given. The unrescaled simulation of this geometry has a ripple spacing of 0.00198 +- 0.0001 in f near f = 0 (Fig. S10), i.e. 1.02 +- 0.05 G at B0 = 517 G, against the measured 0.44 G: a factor of about 2.3 (N = 66, M = 46: 0.213 G in Fig. S11b against 0.128 G in S11a, 1.7). The measured ripples are about 15 uA on 575 uA (2.6%, S7h) and the S10 envelope ripple about 2% (+-1%), the same order; the paper does not compare them. Fig. S11a shows about 50 regular oscillations (n = 0 at -1.67 G to n = 49 at -7.95 G), which supports a sequence of hole vortices. The simulation has no flux focusing and no disorder.

**Literature.** The earlier work [18] (C-004) reports simulation in good agreement (abstract).

**Alternatives.** Interference of whole-array or outer loops (C-06) cannot be told apart from the ripple in Fig. 3b alone. Likely reply: the rescaling is announced in the caption and text and its meaning (an area larger than the hole's) is the paper's result. Answer: accepted; the claim then concerns the mechanism and the sequence of states, not the period value.

**Standard practice.** Report the rescaling factor and compare amplitude, not only period (P-9, P-24).

**Strongest reading.** The regular low-field ripple has the form of the simulated n_hole sequence, with depth of the same order; the period matches only after a stated x-axis rescaling of about 2.3 whose value is not given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Sec. V; Suppl. Fig. S10; Suppl. Fig. S11a
- **Would settle it:** the unrescaled simulation next to the data with the factor stated and the depths compared, for devices with M and N varied independently.
- **Summary:** The simulated n_hole sequence matches the ripple in form; the period matches only after a stated but unquantified x-axis rescaling (about 2.3 by my reading).

### C-08: Oscillations attributed to different geometric areas

**Claim (verbatim).** "We carefully investigate oscillations in different magnetic field regimes and attribute them to the different geometric areas of our samples." (Abstract)

**Internal evidence.** Three regimes are shown (Figs. 3, 4). High field: plaquette peaks at f = -1, -2 (one Au device; D-01, D-02). Low field: a period tied to an effective area plus flux focusing (C-04 to C-06). Intermediate field: oscillations with "a slightly larger oscillation period" that "does not match any particular area", with the suggestion that rings no longer contribute (D-06), for which no number is given. So of three regimes, the high-field one follows the lattice area (B0 within about 4%, one device); the low-field one is attributed to an effective area on the basis of an area model that the paper's own simulations do not support (C-02), with an area term that is not tabulated (C-03); the intermediate one has no area assignment.

**Literature.** Not needed.

**Alternatives.** See C-06.

**Standard practice.** P-8, P-14: abstract matched to specific results.

**Strongest reading.** The low-field period is a few times smaller than the hole-area prediction, consistent with a larger effective area; the high-field peaks follow the lattice constant (to about 4% for f = -1, -2); the intermediate regime is described but not attributed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-06
- **Basis:** paper: Figs. 3a-c; Sec. VI, p. 6 ("does not match any particular area"); Suppl. Secs. D, E
- **Would settle it:** an area assignment with stated inputs for each regime, tested on devices with independently varied hole and array size.
- **Summary:** The high-field regime follows the lattice area; the low-field attribution rests on an unsupported model; the intermediate regime has none.

## Group C summary

- Verdicts: 1 Supported, 6 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-05, C-06
- Registry changes made in this phase: none
