# Group C: Interference analysis and mechanism

### C-01: The model accurately reproduces the experiment

**Claim (verbatim).** "the model accurately reproduces the experimental observations, including the emergence of caustics and the characteristic dependence of the magnetic contrast on the probe–sample distance" (p. 2)

**Internal evidence.** Fig. 1c is labelled LH = 300 nm while the measurement it is paired with, Fig. 1b, is at 200 nm; the text calls it the corresponding simulation. At 50 nm the two images differ to the eye: Fig. 1e is a regular lattice with strong fringes parallel to the antenna, Fig. 1d is an irregular oblique criss-cross with weak parallel fringes. No line cut, FFT overlay of model on data, or number is given. No caustic comparison with Fig. 3a is shown. The sources used to produce scattered waves in Fig. 1e, and Ms, A and field angle, are not stated. Stripe spacing read from Fig. 1b gives 3.5 ± 0.1 rad/µm and from Fig. 1c 3.2 ± 0.1.

**Literature.** The near-field diffraction method [22], [23] was developed for diffraction patterns; its use here is an adaptation and was not checked in those sources.

**Alternatives.** Agreement in gross features (parallel fringes; more oblique content at low height; an FFT contour of similar shape in Figs. 2d,e) would follow from any dispersion-based simulation with scatterers added.

**Standard practice.** Same height, same parameters, quantitative comparison (P-19).

**Strongest reading.** The simulations reproduce qualitatively that lowering the probe brings in oblique and high-k structure, and their contour shape matches the FFT branches.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1b–e
- **Would settle it:** simulation at 200 and 50 nm with stated parameters, compared by FFT line cuts.
- **Summary:** Qualitative resemblance only; heights mismatched.

### C-02: Three interference terms

**Check.** Expanding |Σ fields|² gives these cross terms plus constants. Eq. (2) treats fields as in-phase scalars, whereas NV ESR is driven by one circular component of the transverse field [C-002], and it uses one scattered wave vector, omitting scattered × scattered terms. As a leading-order form for the wave vectors present it holds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 1–2; C-002
- **Would settle it:** writing S in terms of the NV-resonant complex component, with phases.
- **Summary:** Correct wave-vector content; simplified amplitudes and phases.

### C-03: The difference vector can approach zero

**Check.** For two wave vectors on one contour, kscat → kexc gives Δk → 0, and Δk traces the contour translated by kexc, which passes through the origin.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 2
- **Summary:** Elementary and correct.

### C-04: The cross term reproduces the shifted contour

**Claim (verbatim).** "The latter case accurately reproduces the shifted butterfly contour and the anomalous k ≈ 0 signal, confirming its origin as magnon–magnon interference." (Fig. 2 caption)

**Internal evidence.** Fig. 2e shows a contour through the origin, as Eq. (2) requires, and the data branches (Fig. 2b) lie on a shifted contour. Read from a 400 dpi crop, the dashed curve is the solid one moved by 2.7 ± 0.2 rad/µm (lobe maxima 10.6 against 13.3). Eq. (2) requires the shift to equal |kexc|. The solid curve gives |kexc| = 3.3 ± 0.15 and the measured DE peaks in Fig. 2a give 3.76 ± 0.1. The shift is 20–30 % smaller, and correspondingly the dashed curve crosses kx = 0 about 0.7 rad/µm from the origin, not at it. The label "shifted fit" suggests the offset was adjusted to the data; the paper gives neither its value nor how it was chosen. No overlay of Fig. 2e on Fig. 2b is shown.

**Literature.** Simon et al. saw standing patterns from scattered waves in YIG with this technique [C-001]; they do not analyse a shifted contour.

**Alternatives.** Nonlinear contrast produces sum and difference components too (the paper invokes this for Figs. 2a, d). A field or FFT-scale calibration error would affect the comparison but would not by itself remove the shift. Neither is quantified.

**Standard practice.** State the shift and compare it with the measured kexc (P-13, P-17); vary field or frequency and check the shift tracks kexc.

**Strongest reading.** The branches have the form expected for interference between scattered waves and a wave of fixed, finite wave vector. That is good qualitative evidence. The quantitative identification of that vector with kexc is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, b, e
- **Would settle it:** the fitted shift at several fields or frequencies against the independently measured kexc.
- **Summary:** Shape matches; offset is smaller than the excited wave vector.

### C-05: Origin of the low-k signal

**Claim (verbatim).** "we identify their origin as coherent mixing between directly excited Damon–Eshbach waves and defect- or transducer-scattered spin waves" (Abstract)

**Internal evidence.** Supporting: the shifted-contour shape (Fig. 2b), absence of an unshifted contour, strong oblique content only at small lift height, and the simulated decomposition (Figs. 2c–e). Weak points: the offset mismatch (C-04); no experiment that changes one wave's amplitude while holding the other; one frequency and one pair of heights for the FFT analysis; defect and antenna sources not separated (B-11).

**Literature.** Scattered coherent waves forming standing patterns in YIG under NV imaging are reported [C-001].

**Alternatives.** Contrast nonlinearity mixing the antenna-referenced fringes; FFT background. Drive-power dependence would separate these; none is shown.

**Standard practice.** A power series and a second frequency (P-7, P-11).

**Strongest reading.** Coherent mixing of a dominant finite-k wave with scattered waves is the likely origin of the branches through the origin.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1–3; C-001
- **Would settle it:** frequency and drive-power series showing the branch offset follows the DE wave vector.
- **Summary:** Plausible and partly shown; not quantitatively closed.

### C-06: Ghost lines arise from anharmonicity and nonlinearity

**Check.** Fig. 2d is a simulation; whether it includes ODMR nonlinearity is not stated. A field made of antenna plus many scattered waves already has scattered × scattered difference vectors in |B|², which the explanation does not mention. No test separates the causes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 2d
- **Would settle it:** the panel recomputed with linear detection and with scattered–scattered terms removed.
- **Summary:** Attribution of ghost lines not tested.

### C-07: Dominance when scattered field exceeds antenna field

**Claim (verbatim).** "Our simulations (see Supplemental Material [28]) show that this term dominates when the spin-wave stray field exceeds the antenna field (BSW,scat > Bant)" (p. 3)

**Internal evidence.** The supplement has the model derivation and the corrugation geometry. It has no simulation that varies or reports the ratio of spin-wave to antenna field, and no value of either field at the NV. The condition itself follows from Eq. (2): third term / second term = BSW,exc/Bant and third / first = BSW,scat/Bant. The scattered wave is weaker than the primary one (Fig. 4g: amplitude ratio 0.11 at 1 % and 0.41 at 4 % corrugation, at one wave vector), so BSW,scat > Bant implies BSW,exc > Bant, and the cross term then exceeds both antenna-referenced terms.

**Literature.** Not needed.

**Alternatives.** A film or wave vector where the scattered wave is stronger than the primary one; the condition would then need both fields to exceed Bant. Nothing shown suggests this case here.

**Standard practice.** A simulation that is cited should be shown, with field magnitudes (P-2).

**Strongest reading.** The dominance condition holds by Eq. (2) for a scattered wave weaker than the primary one. The simulations said to show it are absent, and the field ratio in the experiment is not given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, Eq. 2, Fig. 4g; supplement pp. 1–4
- **Would settle it:** the simulations referred to, with field magnitudes at the NV position.
- **Summary:** The condition follows from Eq. 2; the simulations cited for it are not in the supplement.

### C-08: Low-k features absent in backward-volume geometry

**Claim (verbatim).** "these low-k features are absent, in both experiment and simulation, in the backward-volume geometry" (p. 3)

**Internal evidence.** No backward-volume-geometry map, FFT or simulation appears in the text or supplement. Fig. 3b is DE geometry at a frequency where only backward-volume-like modes exist, which is a different thing. The text then says this "confirms" the regime of the mechanism.

**Literature.** Simon et al., in backward-volume geometry on 235 nm YIG, report standing patterns from scattered waves and conclude the direct antenna field is too weak to explain them [C-001]. Film and conditions differ, so this is not a contradiction, but it shows suppression cannot be assumed.

**Alternatives.** Not applicable without data.

**Standard practice.** This is the control for the mechanism and needs to be shown (P-6).

**Strongest reading.** Nothing is established by what is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3, no figure; C-001
- **Would settle it:** the backward-volume maps, FFTs and simulations at matched height and power.
- **Summary:** The stated control is not shown.

### C-09: Backward-volume excitation efficiency

**Check.** Bhaskar et al. find backward-volume waves transduced less efficiently than DE waves, and describe DE modes as surface-confined, in 30 nm CoFeB with electrical detection [C-004]. Same trend, different material, thickness and measurement; in a 140 nm YIG film at these k the surface confinement is weak (kL about 0.5).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** calculated excitation efficiencies for this film and antenna.
- **Summary:** Trend from a different system.

### C-10: Same dominance with GSG transducers

**Check.** No data or simulation. A ground–signal–ground line's far field partly cancels, but above and near its conductors the field is not negligible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, asserted
- **Would settle it:** a near-field calculation or measurement for a stated GSG geometry.
- **Summary:** Untested extrapolation.

### C-11: "Unambiguous" standing-wave signature

**Check.** Standing patterns from coherent scattered waves are credible and reported before [C-001]. "Unambiguous" goes beyond the evidence given the offset mismatch (C-04) and untested alternatives (C-05).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 2; C-001
- **Would settle it:** as for C-05.
- **Summary:** Likely standing-wave interference, not unambiguous.

### C-12: Perspective for addressing NV centres

**Check.** No estimate of the field amplitude, resolution or state preparation is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 3–4
- **Would settle it:** a measured Rabi frequency at a standing-wave antinode and its spatial width.
- **Summary:** Outlook asserted without estimate.

## Group C summary

- Verdicts: 1 Supported, 7 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05
- Registry changes made in this phase: none
