# Phase 3: Group D, Penetration depth and gap structure

### D-01: Conversion to penetration depth

**Claim (verbatim).** "The measured resonant frequency shift was converted to the change in penetration depth Δλ using the geometric calibration factor G = 2.27 Å/Hz" (III.e, p. 9)

**Internal evidence.** No dimensions, orientation or calibration procedure are given. The absolute scale of Delta lambda enters rho_s directly.

**Literature.** The TDO conversion factor depends on the sample's effective dimension and demagnetization [C-004]. Reference [53], a study of a 2H-TaSeS crystal, quotes the same 2.27 [C-013], as does a study of 2H-NbSeS [C-007]; neither is a calibration of this crystal.

**Alternatives.** G wrong by a factor would rescale Delta lambda and every gap value.

**Standard practice.** G is determined for each sample (P-25).

**Strongest reading.** The frequency shift tracks the penetration depth up to a scale factor.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: III.e; C-004; C-007; C-013
- **Would settle it:** The dimensions of the crystal measured and the calculation or measurement of G for it.
- **Summary:** G depends on sample geometry and the paper does not show how it applies to this crystal.

### D-02: BCS-gap exponential fails at intermediate T

**Claim (verbatim).** "The single-band exponential model systematically underpredicts the quasiparticle response at intermediate temperatures" (III.e, p. 10, Fig. 5(a))

**Internal evidence.** The 1.76 curve is above the data from 1.81 K to about 2.3 K and below it above 2.35 K. With lambda(0) = 525 nm, Eq. (9) spans about 170-560 A (Tc = 4.5 K) from 1.81 to 2.62 K with 1.76 and 10-87 A with 3.00; the plotted curves span about 245-850 and 110-950 A, so their prefactors are not the stated lambda(0), by about 1.5 and 11 times. Refits to the digitised points with a free prefactor and offset give rms 20 A for 1.76, 30 A for 3.00, and best 17 A near gap ratio 2.1.

**Literature.** Eq. (9) is the s-wave low-temperature form [C-004].

**Alternatives.** An added offset changes position, not the ratio of spans by this much.

**Standard practice.** State free parameters (P-22).

**Strongest reading.** With the gap fixed at 1.76, the exponential model changes with temperature more weakly than the data: the plotted curve lies below them above about 2.35 K, and its rise from 1.81 K is smaller throughout. It does not lie below them in absolute value under 2.3 K, and a free gap or amplitude removes most of the misfit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(a), Eq. (9)
- **Would settle it:** A statement of which parameters of Eq. (9) were free, and the fitted values.
- **Summary:** The fixed-gap curve rises too slowly, but lies above the data below 2.3 K; its amplitude does not follow from Eq. (9) with 525 nm.

### D-03: Nodal forms ruled out by power laws

**Claim (verbatim).** "The experimental data rules out both scenarios decisively" (III.e, p. 10, Fig. 5(b))

**Internal evidence.** Refitting the 30 digitised points with an offset: T^1 rms 30 A, T^2 20 A, T^3 19 A, best n = 2.60 rms 18 A (n agrees with the paper). Fig. 5(b) shows the curves almost on top of one another. The 'plateau' is a few points between 1.81 and 1.9 K.

**Literature.** Exponential versus power-law behaviour is tested below about Tc/3 [C-006]; the data stop at 0.40 Tc.

**Alternatives.** Point nodes, dirty line nodes (T^2) or a small gap.

**Standard practice.** P-24.

**Strongest reading.** A clean linear (T^1) law fits worse than the other forms; a quadratic law is disfavoured at the lowest points but not excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(b)
- **Would settle it:** Data to well below 1 K with the same fits.
- **Summary:** A quadratic law fits the plotted data nearly as well as the best power law, so it is not decisively excluded.

### D-04: Exponent n = 2.60 implies nodeless

**Claim (verbatim).** "The value n = 2.60 is therefore fully consistent with disordered or multiband nodeless superconductivity, and does not imply nodal behaviour" (III.e, p. 10)

**Internal evidence.** The exponent is recovered. It is obtained over 0.40-0.58 Tc (with Tc = 4.5 K), where power laws do not diagnose gap structure.

**Literature.** See [C-006].

**Alternatives.** Dirty nodal states give exponents near 2.

**Standard practice.** P-24.

**Strongest reading.** The data do not require nodes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b); C-006
- **Would settle it:** Low-temperature data.
- **Summary:** Consistent with nodeless behaviour, but it does not select it.

### D-05: Superfluid density construction

**Claim (verbatim).** "To further elucidate this, the superfluid density is calculated using the formula ρs = [" (III.e, p. 10, Fig. 5(c))

**Internal evidence.** The text says lambda(0) is fixed from Hc2; the only value reported, 525 nm, comes from Hc1 through Eq. (7), with xi taken from Hc2. From Fig. 5(c), rho_s falls from about 0.93 at 0.413 to 0.76 at 0.595 (1.81 and 2.62 K for Tc = 4.4 K), a change of lambda/lambda(0) of 0.11. Fig. 5(a) gives a change of 961 A, implying lambda(0) of about 850 nm; with 525 nm rho_s at 2.62 K would be near 0.67. Tc = 4.5 K gives about 900 nm.

**Literature.** Not needed.

**Alternatives.** Another lambda(0) or G was used; neither is stated.

**Standard practice.** rho_s depends strongly on lambda(0); show the sensitivity (P-4).

**Strongest reading.** rho_s was computed with some lambda(0) larger than the one reported.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: III.e, Fig. 5(a,c), III.d
- **Would settle it:** The lambda(0), Tc and offset used to build Fig. 5(c).
- **Summary:** The plotted rho_s is inconsistent with the plotted Delta lambda and lambda(0) = 525 nm.

### D-06: Gap values and weights

**Claim (verbatim).** "with Δ1/KB Tc = 3.01 and Δ2/KB Tc = 1.45 , and band weights x = 0.72 and (1 − x) = 0.28" (III.e, p. 11; IV)

**Internal evidence.** Computed with Delta(t) = Delta0 tanh(1.82[1.018(1/t-1)]^0.51): printed values give rho_s = 0.91, 0.84, 0.73, 0.57 at t = 0.5, 0.6, 0.7, 0.8; the data and red curve are 0.86, 0.75, 0.64, 0.47 (rms difference over 0.42-0.89: 0.074). The printed model even lies above the paper's own single-gap 1.76 curve, while the figure draws the two-gap curve below it. With the weights exchanged (0.28 on 3.01, 0.72 on 1.45): 0.87, 0.77, 0.64, 0.47, rms 0.010.

**Literature.** Same single-band expression as in [C-004].

**Alternatives.** A transcription slip in the weights. Either way the printed result and the stated dominance of the large gap cannot both match the figure.

**Standard practice.** Uncertainties and parameter correlations (P-3).

**Strongest reading.** The plotted data can be described by gaps 3.01 and 1.45 if the smaller gap carries most of the weight.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. (10)-(11), Fig. 5(c)
- **Would settle it:** The fit code and fitted values with uncertainties.
- **Summary:** Eqs. (10)-(11) with these values give a curve far above the plotted fit and data; swapping the weights reproduces it.

### D-07: Dirty-limit two-band framework

**Claim (verbatim).** "The data were then modelled within a two-band dirty-limit framework [56]" (III.e, p. 10)

**Internal evidence.** Eqs. (10)-(11) use two independent BCS-shaped gaps.

**Literature.** Kogan et al. derive a self-consistent model for clean two-band superconductors and contrast it with the alpha-model, rho = x rho1 + (1-x) rho2 with BCS gap temperature dependence [C-009].

**Alternatives.** None.

**Standard practice.** State it is a phenomenological alpha-model (P-26).

**Strongest reading.** An alpha-model with dirty-limit band expressions was used.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-009
- **Would settle it:** Cite a dirty-limit source and call the fit an alpha-model.
- **Summary:** Reference 56 treats clean superconductors with self-consistent gaps and argues against the model used.

### D-08: Band assignment and dominant weight

**Claim (verbatim).** "The two-band model thus yields two distinct gaps, with the larger gap on the Nb-derived band, which carries the dominant weight" (III.e, p. 11)

**Internal evidence.** Nothing in the fit identifies bands. See D-06 for the weight.

**Literature.** ARPES on pristine NbSe2 reports sheet-dependent gaps [C-008]; penetration-depth work places a reduced gap on Nb sheets [C-006]. The assignment is contested.

**Alternatives.** Large gap on either sheet, or one anisotropic gap.

**Standard practice.** Independent determination of weights.

**Strongest reading.** The fit uses two gap scales.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: Fig. 5(c), Eq. (10); C-006; C-008
- **Would settle it:** A momentum-resolved gap measurement, or a weight from band-structure Drude weights.
- **Summary:** A two-gap fit does not label bands, and the plotted curve needs most weight on the smaller gap.

### D-09: Strong coupling on the Nb sheet

**Claim (verbatim).** "indicating strong electron-phonon coupling on the Nb-derived Fermi sheet" (III.e, p. 11)

**Internal evidence.** The Hc2 couplings (largest eigenvalue 0.27) are weak-coupling values, at odds with strong coupling.

**Literature.** Not needed.

**Alternatives.** Fit degeneracy.

**Standard practice.** Thermodynamic confirmation.

**Strongest reading.** None beyond a fitted gap above 1.76.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-08
- **Basis:** paper: III.e
- **Would settle it:** An independent coupling measurement such as a heat-capacity jump.
- **Summary:** Rests on an unestablished band assignment and on a gap without uncertainty; the fitted couplings are weak.

### D-10: Single-band s, p, d excluded

**Claim (verbatim).** "The low-temperature behaviour of the penetration depth unambiguously rules out single-band s-wave, p-wave, and d-wave pairing symmetries" (IV, p. 11)

**Internal evidence.** A single dirty-limit s gap with Delta/kTc = 1.60 fits the digitised rho_s to rms 0.006 for t <= 0.65, and 1.70 to rms 0.017 over 0.42-0.89; only the fixed 1.76 curve was shown. Two gaps with free weight reach 0.008 overall. Quadratic Delta lambda is not excluded (D-03). In Fig. 5(c) the d and p curves are fixed-parameter comparisons with no dirty or gap-value variation.

**Literature.** [C-004], [C-006].

**Alternatives.** Single isotropic s gap near BCS size; anisotropic s; dirty nodal states. The first is not excluded.

**Standard practice.** Low-temperature data (P-24) and free-parameter comparisons with residuals.

**Strongest reading.** The data are compatible with a nodeless gap; a linear clean d-wave law is disfavoured.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Fig. 5(a-c); C-004; C-006
- **Would settle it:** Delta lambda down to well below Tc/3 with a calibrated G, and fits of single-gap and anisotropic models with free parameters.
- **Summary:** No data below 0.4 Tc, and a single s-wave gap with a free value describes the plotted superfluid density closely.

### D-11: Nodeless two-band s-wave established

**Claim (verbatim).** "firmly establish nodeless two-band s-wave superconductivity in NbSe1.8 Te0.2" (IV; title; III.e)

**Internal evidence.** The penetration-depth data do not discriminate (D-10), the printed two-gap values do not match the figure (D-06), and the Hc2 parameters do not reproduce the data (C-04). Hc2 curvature near Tc is the other line of evidence.

**Literature.** Multiband behaviour in NbSe2 is reported [C-012, abstract] and debated [C-006].

**Alternatives.** One gap, possibly anisotropic, with curvature of Hc2 from other causes.

**Standard practice.** Two independent methods that each require two gaps (P-13).

**Strongest reading.** Consistent with multiband nodeless superconductivity, not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5(c), Eqs. (10)-(11), Fig. 4
- **Would settle it:** Low-temperature penetration depth or heat capacity that a single gap cannot fit.
- **Summary:** The data are compatible with two nodeless gaps but do not require them.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 5 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
