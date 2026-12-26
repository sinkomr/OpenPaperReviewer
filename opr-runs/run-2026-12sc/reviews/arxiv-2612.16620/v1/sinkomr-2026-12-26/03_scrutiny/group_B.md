# Group B: channel reconstruction

Reviewer's computations used below: H = 4EC n² + U(φ) with U of Eq. 2, charge basis -35…35, ng = 0, EC/h = 200 MHz, Δ/h = 43 GHz. Transmissions and anharmonicities are the vector marker coordinates of Figs. 2b, 2c; f01 at each gate is the abscissa of the matching Fig. 3 point (matched through S1, S2, S3). Details in `05_methods.md`, Topic 2. Phase 7 re-digitised the figures and recomputed with its own code (`07_verification.md`).

### B-01: choice of EC and Δ

**Claim (verbatim).** "We select EC/h = 200 MHz and ∆/h = 43 GHz, which minimize the mean fit RMSE." (p. 2)

**Internal evidence.** Fig. S3b shows three (EC, Δ) pairs, with the nominal pair lowest by a small margin. The search range and grid are not given. The three pairs keep EC·Δ nearly fixed (8740, 8600, 8400 MHz·GHz), and S1 depends on that product (Eq. 7).

**Literature.** The device paper cited as Ref. 10 lists a simulated charging energy of 220 MHz for its grounded design [C-006], outside the 190-210 MHz shown.

**Alternatives.** Another minimum outside the three pairs is not excluded.

**Standard practice.** An independent value of EC or Δ, or the RMSE surface over both (P-4, P-8).

**Strongest reading.** Of the three pairs shown, the nominal one fits best.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: supp. Fig. S3b; C-006
- **Would settle it:** RMSE map over a wide (EC, Δ) range, or an independent EC.
- **Summary:** Only three pairs are shown, and an independent design value of EC lies outside them.

### B-02: two channels suffice at low frequency

**Claim (verbatim).** "we first consider the low-frequency regime, where two dominant channels are sufficient to reproduce the measured spectrum." (p. 2)

**Internal evidence.** Fig. S3b (left, nominal): mean RMSE about 1.3 MHz, maximum 3.5 MHz, and 10 of 30 gates above 1.5 MHz, the criterion the paper itself uses to add channels in the other regime (supp. p. 8). Recomputation: the Fig. 2c values with the stated EC and Δ reproduce the level spacings to about 1 MHz but miss f01 and every f0n/n by a common offset, median about -45 to -49 MHz (from about -86 to between +18 and +46 MHz, depending on which gates can be matched to an f01). At the gate of the Fig. 2a inset (Vg ≈ -3.46 V, τ = 0.904, 0.202) the model gives f01 = 4.276 GHz; the inset peak is at 4.31 GHz. The Fig. 3a inset shows the same thing: the fit S1 lies below the perturbative S1 by about 0.025, far more than the formula's error (0.004). A two-channel refit with the stated EC and Δ does reproduce the data (RMSE 0.1 to 2.4 MHz at the gates tried), with second transmissions 0.00 to 0.04 away from the plotted ones.

**Literature.** Not at issue.

**Alternatives.** Different EC or Δ for the plotted low-regime fit would explain part of the offset (best Δ/h about 43.8 GHz, still 19 MHz residual). A wrong reading by the reviewer is unlikely: the inset is an independent check.

**Standard practice.** Show the fitted frequencies against the data at all gates (P-10).

**Re-rating (Phase 7).** The claim is that two channels suffice (p. 2). Refits with the stated EC and Δ keep the same two-channel pattern and reach the per-gate residuals plotted in Fig. S3b (left), so the mismatch of the plotted values calls for a correction of numbers or inputs, after which the conclusion stands. Severity lowered from Major.

**Strongest reading.** A two-channel short-junction model can describe these gates to a few MHz; a third channel did not lower the residual at the two gates tried (-3.64, -3.56 V). The plotted values do not do so under the stated parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a inset, Fig. 2c, Fig. 3a inset, supp. Fig. S3b
- **Would settle it:** A table of fitted τ and model frequencies against measured ones, with the exact EC, Δ and ng used for this regime.
- **Summary:** Refits work to a few MHz, but the plotted transmissions miss f01 by tens of MHz under the stated inputs.

### B-03: low-frequency trajectories

**Claim (verbatim).** "The reconstruction reveals a strongly nonuniform opening of the weak link: one channel rapidly approaches unit transmission, while the second remains less transparent and evolves more gradually." (pp. 2-3)

**Internal evidence.** Fig. 2c left: τ1 goes from 0.52 to 0.96, not monotonically, and τ2 stays at 0.20 to 0.33. With N = 2 fixed, the two values follow from two moments and are identifiable; refits give the same pattern.

**Literature.** Two-to-three channel descriptions of few-mode gatemons are established [C-001].

**Alternatives.** N = 2 is an assumption; a third weak channel changes τ2 (at -3.46 V: 0.215 with two, 0.174 plus 0.038 with three, both within 0.2 MHz). Offset charge is not stated; at the lowest gates my computation gives a shift between ng = 0 and 0.5 of 16 MHz on f04/4 and 79 MHz on f05/5 (τ = 0.52, 0.25), consistent with the general rule that dispersion grows quickly with level [C-005]. The large α345 residual there (about 13 MHz median) may come from this.

**Standard practice.** Uncertainties on τ (P-3); charge dispersion handled (P-16).

**Defence (Phase 7).** The sentence is written within the two-channel description that the paragraph sets up (p. 2), and the pattern is the same for the three parameter pairs of Fig. S3a (left), in the finite-length fit (Fig. 4, left) and in refits. A weak third channel does not change it. The offset of the plotted values is judged under B-02, and model dependence of the values is stated on p. 5.

**Strongest reading.** Within a two-channel short-junction model, one transmission is high and rising and the other low and nearly flat. Individual values are model values with unstated uncertainty of at least a few hundredths.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 2c left, supp. Fig. S3a; C-005
- **Would settle it:** Two- and three-channel fits with ng treated, with uncertainties on each value.
- **Summary:** The two-channel pattern survives refits and changes of EC, Δ and length; the values carry no uncertainties.

### B-04: convergence from different starts

**Check.** Only asserted (supp. p. 8). My refits with N fixed at the paper's value converge to one solution from 40 random starts at six gates. Convergence at fixed N does not show that the data fix the values (see B-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Independently reproduced at fixed channel number.

### B-05: channel numbers at high frequency

**Claim (verbatim).** "Four or five channels are sufficient at 93 gate voltages, while six-channel configurations are selected at the remaining 17 points." (p. 3)

**Internal evidence.** The counts match Fig. 2c (9 four-, 84 five-, 17 six-channel gates). But Fig. 2b shows at most five transition frequencies per gate; at the 17 six-channel gates the markers give at most five (five at 12 or 13 gates, fewer at the rest, some only three). Six free values are fitted to at most five numbers. The count is also tied to Δ: S1 ≤ N, and S1 computed with EC/h = 200 MHz and Δ/h = 43 GHz exceeds 5 near the top of the range.

**Literature.** None needed.

**Alternatives.** Count set by the 1.5 MHz threshold, the assumed Δ, or the short-junction form (the finite-length fit needs five where this needs four).

**Standard practice.** Number of channels justified against the number of independent data (P-9) and varied threshold (P-8).

**Re-rating (Phase 7).** The paper states that it takes the minimum number passing its criterion (p. 3) and that the channel count is model dependent (p. 5). The counts themselves match Fig. 2c. What is left is a caveat; severity lowered from Major.

**Strongest reading.** At least ceil(S1) channels, four to six, are needed within the assumed Δ and EC; larger numbers are not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, Fig. 2b, Fig. 2c, supp. p. 8
- **Would settle it:** Channel counts against threshold and Δ, with the number of data per gate.
- **Summary:** These are minimum numbers under fixed assumptions, and six values are fitted to at most five data.

### B-06: individual transmissions reconstructed

**Claim (verbatim).** "we use multilevel spectroscopy of a qubit with a gate-tunable semiconductor weak link to reconstruct individual channel transmissions." (Abstract)

**Internal evidence.** For 110 of the 140 gate voltages (Fig. 2c right) four to six transmissions are fitted to at most five frequencies. Three checks:
1. In Fig. 2c, all but one of the plotted values coincide. For four- and five-channel gates the set is, to a median 0.001, "N-1 equal values plus one", and these two numbers follow exactly from S1 and S2: with k = N-1, a = [S1 + sqrt(((k+1)S2 - S1²)/k)]/(k+1), b = S1 - k a. This holds within 0.01 at 9 of 9 four-channel and 80 of 84 five-channel gates (six-channel: 10 of 17). So the plotted "individual" values carry two numbers, essentially f01 and α012.
2. This set is the one with the smallest S3 that N transmissions can have for the given S1 and S2. The data ask for still lower S3 (C-05). The equal values are therefore where the fit stops at the edge of what Eq. 2 allows, not a measured degeneracy of channels.
3. The sensitivity matrix d(f0n/n)/dτ at Vg ≈ 0.30 V has singular values of about 5400, 75, 0.02, 2e-6 and 3e-7 MHz per unit τ. At a point with equal channels the small values are forced by symmetry, but at unequal points the third is still only about 1 to 2 MHz per unit τ, comparable to the fit residuals. Very different sets fit the same digitised frequencies within the paper's own 1.5 MHz criterion, for example at Vg ≈ -0.08 V: (0.946 ×4, 0.231), RMSE 0.33 MHz, and (0.996 ×3, 0.750, 0.276), RMSE 0.44 MHz; at Vg ≈ 0.30 V: (0.975 ×4, 0.376), 0.52 MHz, and (1.00 ×3, 0.888, 0.387), 0.54 MHz; at Vg ≈ 1.10 V: (0.922 ×5, 0.032), 0.44 MHz, and (1.00 ×3, 0.923, 0.580, 0.141), 0.66 MHz. The plotted-type set is the best of those found; the others are not excluded at the level of the residuals.

**Literature.** The leading anharmonicity depends on the ratio S2/S1 [C-001], consistent with the low sensitivity to anything else.

**Alternatives.** Smooth trajectories without continuity constraints (p. 2) do not show identifiability: S1 and S2 vary smoothly, so any function of them does.

**Standard practice.** Uncertainties or degeneracy analysis, and recovery of known channels from synthetic multi-channel data (P-3, P-5, P-15). The only synthetic test (Fig. 1e) has one channel.

**Strongest reading.** The data fix S1 and S2/S1 (given EC, Δ and the model): transmission is concentrated in channels close to unity. They do not fix the individual values in the high regime. In the low regime, two values are fixed once N = 2 is assumed (B-03).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b, Fig. 2c, p. 3; C-001
- **Would settle it:** Recovery tests on synthetic spectra with known unequal channels, with noise as measured, and the set of all solutions within noise at representative gates.
- **Summary:** Individual values are obtained only under an assumed two-channel model at low frequency; at high frequency they are not determined.

### B-07: sequential opening at high frequency

**Claim (verbatim).** "reveal a predominantly sequential opening of the weak link: four channels are already appreciably transmitting at the beginning of this regime, followed by the increase of a fifth channel toward high transmission and the subsequent opening of a sixth." (p. 3)

**Internal evidence.** The pattern is read off Fig. 2c right. By B-06 that panel is the "N-1 equal plus one" solution computed from S1 and S2. In that family, raising S1 at S2/S1 near 1 necessarily makes one value rise while the others stay equal, and then a new one start. The sequence therefore comes from which solution the optimizer returns. Sets with two partly open channels also fit (B-06, item 3), so the order and the values drawn in Fig. 2c are not fixed.

**Literature.** Maximal packing, one partly open channel, is a model assumption used for comparison in [C-001], not a measured result there for this regime.

**Alternatives.** Several channels partly open at once: not excluded.

**Standard practice.** Show that non-sequential distributions fail (P-6, P-15). Not done.

**Defence (Phase 7).** S1 and S2, which the data do fix within the model (p. 4, Fig. 3a-b), bound the number of partly open channels: S1 - S2 = Σ τ(1 - τ) is between about 0.19 and 0.47 over this range. Two channels at half transmission would need 0.5, so no two channels can be near half transmission together, while S1 rises from about 3.5 to 5. The rise is therefore not a collective opening, and channels pass through intermediate transmission essentially one at a time. This narrower statement stands, so the verdict is Partially Supported and the severity Major, not Unsupported and Critical. It does not extend to strictly one channel at a time (two channels near 0.8, or near 0.75 and 0.3, fit) or to the particular sequence in Fig. 2c.

**Strongest reading.** Transmission is mostly in high-τ channels, the number needed to carry S1 grows with gate voltage, and the opening is not collective. The order drawn and the individual values are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: p. 3, Fig. 2b, Fig. 2c, p. 4, Fig. 3a-b
- **Would settle it:** A quantity sensitive to the third and higher moments measured well enough to reject two partly open channels.
- **Summary:** Opening is not collective, but the specific sequence drawn in Fig. 2c is one solution among several.

### B-08: robustness to EC and Δ

**Claim (verbatim).** "Despite the variation of EC by about 10%, the extracted channel trajectories remain qualitatively unchanged. … the inferred number of active channels and their qualitative gate evolution are robust." (supp. p. 8)

**Internal evidence.** Fig. S3a: three pairs give similar curves. All three keep the "equal values plus one" form (reviewer's check: median spread of the N-1 largest 0.001 to 0.002). The pairs vary EC and Δ along the direction that keeps S1 nearly unchanged. Low-regime residuals exceed 1.5 MHz at a third to a half of gates for all three.

**Literature.** None needed.

**Alternatives.** Stability across the three fits reflects the same solution family, not independent confirmation.

**Standard practice.** Vary Δ and EC independently; vary N and the threshold (P-8).

**Re-rating (Phase 7).** The paper says the pairs are representative compensated choices (supp. p. 8, Fig. S3), so the limit of the test is stated there. The lack of identifiability is counted under B-06. Severity lowered from Major.

**Strongest reading.** For three compensated pairs, the optimizer returns similar curves.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: supp. Fig. S3
- **Would settle it:** Fits with EC and Δ varied independently and with N+1 channels.
- **Summary:** Robust only along the compensated direction and within one solution family.

## Group B summary

- Verdicts: 2 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06, B-07
- Registry changes made in this phase: none
