# Phase 3: Group B: Anomalous Hall effect

### B-01: Two-stage Hall resistivity

**Check.** Fig. 3b shows plateaus near 0.31 and 0.42 mΩ cm for φ ≤ 60°. The raw ρyx, the ordinary-term subtraction and the measurement temperature are not given (P-2, P-6); reproducibility in other crystals rests on Fig. S4, not seen.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** The two plateaus are plainly visible in Fig. 3b; the subtraction that defines the anomalous part is not described.

### B-02: Collapse against Bz

**Check.** The right panel of Fig. 3b shows the collapse. With current along y and voltage along x, only Bz produces a Lorentz-force or Berry-curvature Hall signal of this component, so ordinary multi-carrier or quantum-limit Hall effects would collapse the same way.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** Shown; it follows from Hall geometry and does not by itself identify a mechanism.

### B-03: Multi-band origin excluded

**Claim (verbatim).** "the large deviation between the fitting lines and experimental results excludes the possibility of multiple band effect" (Results, p. 4; Fig. S5)

**Internal evidence.** Fig. S5 was not available. Calculation (reasoning): a semiclassical two-band formula assumes field-independent densities and mobilities, which cannot hold above the quantum limit the paper places at 2.6 T (p. 5); a poor fit above that field is expected even for ordinary carriers.

**Alternatives.** Quantum-limit Hall plateaus or a field-dependent chemical potential in a low-density pocket; neither is tested.

**Standard practice.** Alternatives to an anomalous term tested with models valid in the field range used (P-5).

**Strongest reading.** At most, constant-parameter two-band fits do not describe the data.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: p. 4
- **Would settle it:** Fig. S5, and fits that include quantum-limit carrier redistribution (field-dependent densities).
- **Summary:** The fits are in the unavailable supplement; failure of a constant-density fit would not exclude all ordinary band effects.

### B-04: Steps persist to 300 K and 57 T

**Claim (verbatim).** "The stage-like behavior in Hall resistivity surviving at high temperature (up to 300 K) and strong magnetic field (up to 57 T)" (Results, p. 4; Fig. S6)

**Internal evidence.** Fig. S6 was not available. The calculated structures that are said to cause the steps lie within about 20 meV of each other (Figs. 3d,e), below kB*300 K = 26 meV, so persistence to 300 K would itself need explaining.

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 4
- **Would settle it:** Fig. S6 with raw ρyx(B) at each temperature.
- **Summary:** Evidence is only in the unavailable supplement.

### B-05: No magnetic domains

**Check.** Bi, Br and I carry no local moments, so intrinsic ferromagnetism is implausible. Figs. S7-S8 (KPFM, which maps surface potential, not magnetization) were not available, and no susceptibility is mentioned.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, p. 8
- **Would settle it:** Magnetization of the measured crystals.
- **Summary:** No intrinsic magnetic element; impurity magnetism is not tested in anything shown.

### B-06: Steps come from hopping plus Berry terms

**Claim (verbatim).** "the well fitted experimental data in Fig. 3c by Eq. (1) indicates that the step-like feature originates from both scattering dependent localized hopping effect and scattering independent contribution" (Results, p. 4; Fig. 3c)

**Internal evidence.** Fig. 3c uses only the saturated value at each temperature, so it says nothing about why there are two stages. The exponent is fixed at 1.6 and σ spans 1.8-4.9e3 S/cm (a factor 2.6).

**Literature.** The 1.6 law is reported for dirty ferromagnets with σxx < 1e4 S/cm, largely across different samples [C-002, C-003]; it is an empirical and theoretical scaling for magnetization-driven AHE, not for a field-induced response in a nonmagnetic semimetal.

**Alternatives.** A temperature-dependent carrier density or mobility in ordinary transport also makes the Hall conductivity fall faster than σ; not excluded.

**Standard practice.** Exponent free, range of a decade or more (P-16).

**Strongest reading.** σxy^A grows faster than linearly with σyy between 20 and 300 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-07
- **Basis:** paper: Fig. 3c; Eq. (1); C-002; C-003
- **Would settle it:** Anomalous conductivity against σ over a much wider σ range (doping series or more crystals), with exponent free.
- **Summary:** A fit of one saturated value against temperature cannot explain the step shape, and it does not fix the decomposition.

### B-07: 169 S/cm scattering-independent part

**Claim (verbatim).** "the nonzero interception value (~ 169 S/cm) is a direct reflection of the scattering independent contribution" (Results, p. 4; Fig. 3c)

**Internal evidence.** The curve in Fig. 3c reaches σyy = 0 at about -180 S/cm: the intercept is negative while every measured σxy^A is positive; the text gives "~169 S/cm" without sign or uncertainty. Calculation (this review): points read from Fig. 3c (±30 S/cm in σxy), fitted as a*σyy^n + c. Unweighted: n = 1.6 gives c = -200 S/cm (rms 24 S/cm); n = 2.0 gives c = -5 S/cm (rms 11 S/cm); free n = 1.92, c = -40 S/cm. Weighted by approximate error bars (25-100 S/cm), n = 1.6 with offset and n = 2 with no offset both lie within the errors (chi-square about 1.2 and 1.4 for 9 points). The intercept can therefore be anywhere from about -200 to 0 S/cm.

**Literature.** [C-003] notes the 1.6 law for the dirty limit without an added constant.

**Alternatives.** σxy ∝ σyy^2 with no offset is what a nearly temperature-independent Hall resistivity in the small-angle limit gives.

**Standard practice.** Stated uncertainty on intercept and exponent (P-3, P-7). Fig. S9, said to compare exponents, was not available.

**Strongest reading.** The data allow, but do not require, a constant term of up to about 200 S/cm, negative relative to the signal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c; Eq. (1)
- **Would settle it:** The fit with exponent free and its covariance, on the tabulated points; or a wider σ range.
- **Summary:** The intercept depends on the assumed exponent, is consistent with zero, and is drawn with sign opposite to the measured effect.

### B-08: Anomalous Hall angle 20.8°

**Claim (verbatim).** "The anomalous Hall angle (AHA) standing for the deflection angle induced by" (Results, p. 4; Fig. 3c inset)

**Internal evidence.** atan(1.85/4.86) = 20.8°, which reproduces the value. But the deflection angle at field is atan(ρyx/ρ_longitudinal). With ρ^A = 0.42 mΩ cm (Fig. 3b, temperature unstated) and σyy = 4.86e3 S/cm (ρ = 0.21 mΩ cm), the ratio is 2.0 (64°). The two agree if σxy = ρxy/(ρ^2+ρxy^2) is divided by a zero-field σyy = 1/ρ. The inversion and the ρ along a are not given.

**Alternatives.** Definition difference rather than error.

**Standard practice.** State the tensor inversion (P-2).

**Strongest reading.** The ratio of the two plotted conductivities is 20.8° at 20 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c; Fig. 4a
- **Would settle it:** ρxx(B), ρyy(B) and ρyx(B) at the same temperature and field, with the tensor inversion written out.
- **Summary:** 20.8° reproduces from σxy/σyy of Fig. 3c but is not clearly the current deflection angle at field.

### B-09: Steps are Berry curvature of a gapped Weyl mode

**Claim (verbatim).** "Specifically, under a magnetic field with broken mirror symmetry, anomalous Hall effect with step feature results from the large Berry curvature for the gapped Weyl mode." (Abstract, p. 1; Fig. 3)

**Internal evidence.** Observed: two plateaus (B-01). Offered link: Zeeman-only band calculations (Figs. 3d-f). Four gaps in the link. (1) Fermi level: the calculation uses E_F 0.02 eV from the crossings; Fig. 2c says 0.14 eV (A-03). (2) Size: calculated σxy at the dashed E_F is about 140 S/cm at 4 T against a total of about 1850 S/cm at 20 K. The paper assigns only about 169 S/cm to the scattering-independent part, which the calculated value matches in size; but that constant enters Fig. 3c with the opposite sign to the signal and is not determined by the data (B-07), and if it is taken at face value about nine tenths of the 20 K signal is not the calculated quantity. (3) Steps: the calculation gives two field values (about 35 and 140 S/cm, ratio 0.25) and no curve; the measured plateau resistivities stand at 0.74. These are not like-for-like quantities if most of the signal is the hopping part, which is then not calculated at all. (4) Field scale: Bz = 2 and 4 T are mapped to Zeeman energies with g = 88.4, fitted for field along the chain (p. 9), not along z. The paper's replies are that E_F moves toward the node with field (p. 5, asserted; A-04) and that the effect of doping level is treated in Supplementary Note 10 and Fig. S12, which were not available; the latter could bear on point (1).

**Literature.** [C-002] gives scaling for ferromagnets; no cited source reports a two-step Berry-curvature Hall effect of this kind.

**Alternatives.** Quantum-limit Hall plateaus in a low-density pocket (the oscillation and quantum-limit fields, 1-3 T, coincide with the steps); field-dependent carrier densities; multi-carrier transport. Only a two-band fit is offered against these, in the unavailable supplement.

**Standard practice.** A mechanism claim of this tier needs quantitative agreement and a test of ordinary Hall explanations (P-5, P-8). No crystal or composition where the effect should vanish is shown (P-4).

**Strongest reading.** A stepped, Bz-controlled Hall resistivity is observed; a Zeeman-split Dirac band would carry Berry curvature, which could contribute.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-03, B-10
- **Basis:** paper: Figs. 2c, 3b-e, 4b; pp. 4-5
- **Would settle it:** A Landau-level calculation at the experimentally determined E_F and g_z that reproduces both plateau positions and magnitudes, plus Hall data against carrier density.
- **Summary:** The stepped Hall signal is observed; the link to Berry curvature is not established in step shape, field positions or Fermi level.

### B-10: Stage I and II assigned from calculated AHC

**Claim (verbatim).** "By comparing the calculated AHC and experimental results, we attribute the small stage I to the Landau band surpassing 𝐸F , corresponding to small and non-saturated 𝛺𝑧 , as shown in Fig. 3d. On the contrary, stage II is robust" (Results, p. 5; Figs. 3d,e)

**Internal evidence.** The paper states the Landau-level effect is not included (p. 5), so a Landau band crossing E_F cannot be what Fig. 3d shows. Values read at the dashed line: about 35 S/cm (2 T) and 140 S/cm (4 T). The 4 T value is close in size to the paper's ~169 S/cm scattering-independent term but far below the total 1850 S/cm at 20 K, and the 2 T to 4 T ratio (0.25) is not that of the measured plateaus (0.74), which by the paper's own decomposition include a hopping part. Only two fields are computed, so no plateau is calculated. Fig. S11, cited for details, was not available. σyz is also non-zero at E_F in the calculation and is not discussed.

**Literature.** None.

**Alternatives.** See B-09.

**Standard practice.** Compare the same quantity, as a curve (P-10, P-11).

**Strongest reading.** The calculated Berry curvature at this chosen E_F is larger at 4 T than at 2 T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-04
- **Basis:** paper: Figs. 3b,d,e; p. 5
- **Would settle it:** The computed σxy(Bz) curve at fixed carrier density, overlaid on the data.
- **Summary:** The calculation has no Landau bands and only two field points, so it cannot show the assignment; no like-for-like comparison is made.

### B-11: Calculated gapped Weyl bands

**Check.** Figs. 3d,e show avoided crossings for a Zeeman field along z. This is a statement about the model, with g_z assumed equal to the value fitted along y.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3d,e
- **Summary:** The Zeeman-model bands show the gaps.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-04, B-09
- Registry changes made in this phase: none
