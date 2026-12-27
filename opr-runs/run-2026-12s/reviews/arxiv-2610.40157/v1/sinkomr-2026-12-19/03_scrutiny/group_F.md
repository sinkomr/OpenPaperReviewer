# Group F: Forward Raman scattering and the phonon-polariton regime

### F-01: Three novel features at any x, absent in backward RS, genuine PPs

**Claim (verbatim).** "At any x, cross-polarized zb-Zn1-xMnxTe forward-RS spectra taken with the 632.8 nm laser line manifest three novel features (Figs. S3-S4), absent in backward-RS. The three consist of genuine PPs since they disperse and strengthen/collapse by changing θ." (p. 5)

**Internal evidence.** Angle series exist for x = 0.37 (Fig. 4a) and x = 0.67 (Fig. S3a); for x = 0.12 only raw θ ~ 0° spectra versus azimuth (Fig. S4a); for x = 0.51 nothing. PP^- (≈ 138 cm-1) clearly appears and shifts with θ, and PP^int+ (≈ 187 to 188 cm-1) intensifies and sharpens at small θ (Fig. 4a). PP^int- (≈ 167 to 168 cm-1) is different: it sits within about 3 cm-1 of the Zn-Te mTO peak that is present in the θ = 180° trace of the same figure, so it is not "absent in backward-RS". The Methods (p. 12) say the forward spectra contain an mTO signal from reflection of the laser at the top face: "the mTO modes are visible on top of the PP modes in the forward-RS spectra". The paper shows no component analysis separating that signal from PP^int-, and the shift of PP^int- with θ is a few cm-1 at most. The polarisation check for "all three" (SI p. 24, Fig. S4) is a set of raw spectra, with an intensity-versus-α plot only for PP^- (Fig. 4a inset). The θ values are model-derived (F-09).

**Literature.** Ref. 29 (abstract, C-004) reports a sequential softening of phonon-polaritons on reducing the scattering angle in Cd1-xZnxTe, so the PP phenomenology is not new here; the novelty claim is about the third feature.

**Alternatives.** PP^int- as leakage of the backward-scattered mTO signal; a two-oscillator (MREI) scheme already gives three PP branches (PP^-, PP^int, PP^+) by the paper's own description (p. 11).

**Standard practice.** Resolve the putative extra mode with a component fit and an angle-resolved intensity law (P-24, P-27).

**Strongest reading.** At x = 0.37 and 0.67, PP^- and PP^int+ are shown to be angle-dependent PPs. A third feature near the Zn-Te mTO frequency is present at θ ~ 0°, but it is not shown to differ from the reflected mTO signal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, p. 21; Fig. S3a, S4, pp. 28-29; Methods p. 12
- **Would settle it:** fits of the forward spectra with the reflected-mTO component fixed from the backward spectrum, and the α-dependence of the PP^int- intensity.
- **Summary:** PP^- and PP^int+ are shown to be PPs; PP^int- lies at the backward mTO position and is not separated from it; only two compositions have angle series.

### F-02: The three PPs support a change of paradigm from MREI to percolation

**Claim (verbatim).** "Altogether, the three PPs support an effective change of paradigm from MREI/2-mode to percolation/3-mode for zb-Zn1-xMnxTe (x ≤0.7)." (p. 5; repeated in the Conclusion, p. 8)

**Internal evidence.** The argument counts features: three PPs observed, therefore three oscillators. But the paper's Methods say that p oscillators give p+1 PP branches (one oscillator gives PP^- and PP^+; "multiple intermediary PP^int branches" in alloys, p. 11), so a two-oscillator MREI system already gives three branches (PP^-, PP^int, PP^+). The percolation scheme has four. What the data must show is the extra intermediate branch, PP^int-, which is the feature of F-01 that lies at the Zn-Te mTO position. For the other two, the observed positions are compatible with an MREI picture: my recomputation of the two-oscillator LO modes from the paper's parent parameters (ZnTe 177.5/207.0 cm-1, MnTe 188.0/214.5 cm-1, ε∞ 7.3/7.0, with ω_T read from Fig. 1) gives LO^- ≈ 181 cm-1 and LO^+ ≈ 211.6 cm-1 at x = 0.37, against ≈ 183.5 and ≈ 213 cm-1 read from Fig. 1; the PP^int+ at ≈ 188 cm-1 then lies on the S-branch between that LO^- (≈ 183) and the Mn-Te mTO (≈ 194, Fig. 1). The paper never fits a two-oscillator model, with equal freedom, to the same forward spectra, so the claim that the MREI scheme fails is untested (Q-14). Further, the model-data agreement it shows for PP^- (Fig. 4b: ≈ 133.5 cm-1 for the nominal three-mode curve, ≈ 138 cm-1 observed, ±1 cm-1) is obtained only after the hetero Zn-Te oscillator is deleted (F-06, F-07), which makes the model a two-oscillator one for that mode. The anomalies the paper discusses are of 2 to 5 cm-1 (Fig. 4), within what the adjusted inputs and the angular spread could produce (F-04).

**Literature.** Refs. 6 and 14 (opened, C-002, C-001) present the MREI case as the limit of the percolation model for well-matched alloys, so "paradigm change" must be shown against a fitted MREI, which the paper does not do. The abstract of Ref. 27 (C-003) already describes the optical modes as intermediate between one- and two-mode and uses an isodisplacement model; the abstract of Ref. 24 (C-006) says agreement needed next-nearest-neighbour force constants, so the historical picture was not strictly environment-blind.

**Alternatives.** MREI with disorder broadening; reflected-mTO leakage in the forward geometry; model-input errors (F-04).

**Standard practice.** Compare competing models on the same data with the same freedom (P-28, P-17).

**Strongest reading.** The narrower statement that stands: the forward spectra can be described with the three-mode scheme plus an imposed decoupling (F-06). They do not discriminate it from a two-oscillator description, which is not fitted, so a "change of paradigm" is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods p. 11; Fig. 4a,b, p. 21; Fig. 1, p. 18; C-001; C-002; C-006
- **Would settle it:** fit both a two- and a three-oscillator model, with the same number of free parameters and the same uncertainties on inputs, to the forward series at x = 0.37 and 0.67, and compare.
- **Summary:** three features also arise in a two-oscillator system; the extra branch is at the reflected-mTO position; no MREI fit is shown.

### F-03: PP^int+ and LO+ are sharper than their native mTO modes

**Check.** Fig. 4a shows LO+ with a width of a few cm-1 and a narrower PP^int+ at small θ than the weak broad Mn-Te band at θ = 180°. No widths are given, but the observation is plain in the figure; LO+ is equally sharp in the backward traces. Sharper collective modes than the single-oscillator band are known in disordered systems (see F-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** visible in Fig. 4a; no widths quoted.

### F-04: Anomalies 2 and 3: PP^int± below prediction, PP^int- outside the mTO band

**Claim (verbatim).** "Second (anomaly 2), at θmin PP^int− and PP^int+ emerge at lower frequencies than predicted by theory (PP-RCS) even in perfect forward-RS (θ=0°, Fig. 4 – double-arrows). This happens to such extent that PP^int− even disperses (slightly) outside the Zn-Te mTO duo/band, and not inside it (anomaly 3)." (p. 6)

**Internal evidence.** The offsets in Fig. 4 are about 2 to 5 cm-1 (read, ±2 cm-1) and no numbers are given. "Outside the band" means a peak about 2 to 3 cm-1 below the mTO^Zn-Te peak whose width is about 12 cm-1. The model's inputs are partly fitted ("adjusted ... so as to best fit", p. 12) and its refractive-index dispersion comes from epitaxial films, not these crystals (p. 12). The paper estimates Δθ ≈ ±0.5° (from a GaN set-up, p. 7). Order-of-magnitude (speculation, assumptions stated; corrected in Phase 7): the PP^- sits where the scan line q ≈ n_g ω/c (n_g the group index) meets the dispersion, i.e. where ε(ω) = n_g² for θ = 0, and for a cone angle θ where ε(ω) = n_g² + (n ω_i θ/ω)² in the same units. A two-oscillator toy model with the paper's parent parameters, ε∞ = 7.2 and ω_T = 170.3/194.2 cm-1 (x = 0.37), n = 3.0 and ω_i = 15 800 cm-1 gives PP^- ≈ 127, 143 and 148 cm-1 at θ = 0 for n_g = 3.5, 3.8 and 4.0, and for n_g = 3.8 shifts of +1.4, +6.9 and +15 cm-1 at θ = 0.1°, 0.25° and 0.5°. So the PP^- position is very sensitive to n_g (about 50 cm-1 per unit, i.e. ≈ 4 cm-1 for a 2% error, from films, p. 12) and to the angular spread (the paper's Δθ ≈ ±0.5° gives a mean upward shift of a few cm-1, one-sided because q cannot go below q_min). Either alone is of the size of the +4.5 cm-1 difference between observed and nominal PP^- at x = 0.37 in Fig. 4b (about 10 cm-1 at x = 0.67, Fig. S3b). The toy model is not the paper's three-mode model, so the numbers show sensitivity, not a prediction; the first version of this estimate (y ≈ 3.8 at the PP^- frequency, slope 10 to 15 cm-1 per unit y) mis-stated y, which at 138 cm-1 is n_g·138/177.5 ≈ 3.0. The paper uses Δθ to explain widths (p. 7), not shifts.

**Literature.** Not needed.

**Alternatives.** Cone averaging, n(ω) from films, adjusted inputs, and the reflected-mTO overlap (F-01).

**Standard practice.** An uncertainty budget for q_min and the model inputs before attributing a few-cm-1 offset to physics (P-3, P-4, P-27).

**Strongest reading.** Offsets of a few cm-1 between theory and experiment are seen at θ_min; with no uncertainty budget they are not shown to be outside input and angular uncertainties.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b, p. 21; Methods p. 12; p. 7
- **Would settle it:** a θ_min determined independently (for example by an angle scan through the photon-line extinction) and an uncertainty budget on q_min and model inputs.
- **Summary:** offsets of 2-5 cm-1 are seen; no uncertainty budget, and film-derived n_g or the angular spread can each shift PP^- by a comparable amount.

### F-05: Anomaly 1 is an intramode oscillator-strength transfer mediated by E_T

**Claim (verbatim).** "To our view, anomaly 1 reflects an intramode transfer of oscillator strength mediated by ET. This presupposes some fine structuring of the native mTO modes of the PPs. The fine structure originates from local x-fluctuations inherent to alloying, impacting the Raman frequencies." (p. 6)

**Internal evidence.** The support is a simulation in which the Mn-Te oscillator is split "arbitrarily" into "three equally-spaced sub-mTO oscillators – sufficient to fix ideas" with weights 30%-40%-30% (p. 6; Fig. 3 top). The spacing, number and weights are not fitted to data and are not independent of the result. The paper notes that for PP^int- the same recipe "repeatedly turned out to be a sterile exercise" (p. 7, "not shown"). Whether broadening of the TO band and narrowing of the collective polar mode follow from any inhomogeneous distribution of oscillators is the generic collective-mode narrowing of a coupled ensemble; the assumed discrete structure adds nothing testable.

**Literature.** Refs. 39, 40 are cited for the transfer of strength (unopened).

**Alternatives.** Generic motional narrowing of an inhomogeneously broadened polar oscillator ensemble; instrument and angular averaging (F-04).

**Standard practice.** Fit an inhomogeneous-broadening model with free parameters and compare linewidths with the measured ones (P-7, P-8).

**Strongest reading.** A coupled-ensemble narrowing is a reasonable qualitative explanation; the discrete 3-oscillator structure and its link to local x-fluctuations are assumed.

**Severity note (Phase 7).** The paper itself presents the structure as an assumption and an illustration (p. 6: "This presupposes some fine structuring"; "arbitrarily comprising three equally-spaced sub-mTO oscillators – sufficient to fix ideas"), and no headline claim rests on the sharpness of PP^int+ (the three-PP count of F-02 and the duo of H-01 are argued from PP^-, PP^int- and the Zn-Te mTO structure). Under the rubric a limitation the paper states is at most Minor; the explanation stays Unsupported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; Fig. 3, p. 20
- **Would settle it:** fit the linewidth and shift of PP^int+ versus θ with an inhomogeneous-broadening model whose parameters are fitted, and show the resulting distribution is consistent with the composition spread.
- **Summary:** the fine structure is assumed, not measured or fitted; the paper says so ("presupposes", "arbitrarily", "sufficient to fix ideas"). Severity lowered in Phase 7: Minor.

### F-06: PP-decoupling: the homo/hetero difference prevents E_T-coupling

**Claim (verbatim).** "the slight homo/hetero difference in local lattice distortions around the Zn-Te bonds, at the origin of the mTOZn(Zn-Te) − mTOMn(Zn-Te) percolation mTO-duo, suffices to prevent an effective ET-coupling between the related PP− and PPint− modes." (p. 7)

**Internal evidence.** The calculation uses one dielectric function with all oscillators, and in it all oscillators couple through the macroscopic field automatically. The "uncoupled" PP^- and PP^int+ curves in Fig. 4b are obtained by deleting oscillators ("Truncated 2-mode ... descriptions", caption), so the decoupling is an imposed model variant, and the data's preference for it is a 4.5 cm-1 effect with no uncertainty budget (F-04). The same paper treats the E_L coupling of the very same Zn-Te duo as strong ("intra-bond/duo (Zn-Te) LO transfers", p. 8; the duo is merged into a singlet in the MREI form, p. 8); no mechanism says why E_T should not couple what E_L couples. The nominal three-mode PP^- at q_min (≈ 133.5 cm-1) lies ≈ 4.5 cm-1 below the observed ≈ 138 cm-1; the truncated curve (≈ 138) agrees because the hetero Zn-Te strength (14% of the Zn-Te strength at x = 0.37 by the fractions, recomputed) is removed. That is a one-parameter adjustment. The paper calls decoupling "a positive surprise".

**Literature.** Ref. 29 (abstract, C-004) describes E_T coupling that sequentially softens PPs; it does not describe decoupling.

**Alternatives.** Angular averaging and input errors shift PP^- upward by about the same amount (F-04); a plain two-oscillator model with a smaller Zn-Te strength would also fit.

**Standard practice.** A mechanism or a calculation that produces decoupling without deleting the oscillator (P-7, P-8, P-28).

**Strongest reading.** The observed PP^- frequency is closer to a model without the hetero Zn-Te oscillator than to the nominal three-mode curve; this does not show that E_T-coupling is absent.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7; Fig. 4b, p. 21; p. 8
- **Would settle it:** a model in which the hetero and homo Zn-Te oscillators are both present, coupled through the macroscopic field, reproduces the PP^- and PP^int- positions within a stated uncertainty, or a measurement distinguishing the two.
- **Summary:** decoupling is imposed by deleting an oscillator; it is not derived or tested, and conflicts with the paper's treatment of E_L.

### F-07: Truncated PP-RCS "fairly support" the PP-uncoupling at x = 0.37 and 0.67

**Check.** The truncated 2-mode curves in Fig. 4b and S3b are the full model with the hetero Zn-Te oscillator deleted, so they are a legitimate competitor to the full 3-mode curves, not circular: the observed PP^- is closer to them. What is missing is a margin. The red 3-mode PP^- is ≈ 4.5 cm-1 low at x = 0.37 (read, ±1 cm-1) and ≈ 10 cm-1 low at x = 0.67 (≈ 128 against ≈ 138 cm-1, Fig. S3b, read), while n(ω) from films, adjusted inputs and the angular spread can each move PP^- by several cm-1 (F-04), and no figure of merit is given for "fairly". The narrower statement that stands: the observed PP^- (and PP^int-) lie nearer the truncated than the full three-mode curves at x = 0.37 and 0.67.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, S3b; p. 8
- **Would settle it:** see F-06.
- **Summary:** data lie nearer the truncated curves, but the 4.5 to 10 cm-1 margin has no uncertainty budget. Verdict changed in Phase 7 from Unsupported to Partially Supported.

### F-08: The θ_c coincidence "proves" the broad-to-sharp transition is photon-line crossing

**Check.** SI p. 24: PP^- appears only at θ ≤ 0.85° and not at ≥ 0.95°, and PP^int+ changes from broad to sharp across the same pair, with θ_c ~ 0.90° from the model. The θ per spectrum comes from the model (F-09) and spectra are separated by 0.1°, while the setup spread is ±0.5° (p. 7). That two features change across the same consecutive pair of spectra is a real observation; "proving on an experimental basis" is stronger than a model-assigned θ scale allows. The same coincidence "independently observed" at x = 0.37 (Fig. 4) is stated, not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI p. 24; Fig. S3a
- **Would settle it:** an angle series with θ measured independently.
- **Summary:** the coincident transitions are seen; "proves" depends on a model-assigned θ.

### F-09: θ per spectrum derived from the model

**Check.** The Methods (p. 12) assign θ so that the scan line crosses the calculated PP dispersion at the observed frequency. This makes every θ-dependent comparison partly circular: θ is an output of the model it is used to test, and for the θ_min spectra θ ~ 0° is assumed (S3 labels it 0.12°, its caption 12°), not derived. It is a defensible way to place spectra on a common axis, but it removes θ as an independent test. The paper does not say how this affects the anomalies of F-04.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 12; Fig. S3
- **Summary:** disclosed, but θ is a fit output that is then used to define anomalies.

### F-10: A fast, long-lived PP^int+ of interest for THz photonics

**Check.** The claim of speed and lifetime rests on Raman linewidth and "photon-like" character. The measured width is convolved with the angular spread and instrument resolution (p. 7), no lifetime, group velocity or damping is extracted, and no THz propagation is measured. It is a suggestion about applications, not a result.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** deconvolved linewidth and group velocity from the dispersion.
- **Summary:** no lifetime or velocity is measured.

## Group F summary

- Verdicts: 1 Supported, 7 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-02
- Registry changes made in this phase: none
