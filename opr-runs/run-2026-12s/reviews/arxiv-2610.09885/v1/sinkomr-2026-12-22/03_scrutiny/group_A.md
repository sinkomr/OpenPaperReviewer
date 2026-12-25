# Scrutiny, group A: Film structure and Co2MnGa properties

### A-01: CMG lattice constant

**Claim (verbatim).** "diffraction peaks corresponding to CMG (002) and (004) appear at 30.58° and 62.91°, giving a lattice constant of c=5.84 Å." (p. 3; Fig. 1(b))

**Internal evidence.** Recomputed with Cu Kα1 (1.5406 Å, assumed; the source is not stated): c = 2λ/(2 sin 15.29°) = 5.842 Å from (002) and 4λ/(2 sin 31.455°) = 5.905 Å from (004). The two orders differ by 0.06 Å (1 %).

**Literature.** Bulk Co2MnGa is 5.767 Å as quoted in [C-001].

**Alternatives.** A zero offset or sample-height error would shift both angles and could explain part of the difference; the (002) peak sits next to an unlabelled sharp line near 31.7°. Neither is discussed.

**Standard practice.** A fit of both orders, or a Nelson–Riley extrapolation, with an uncertainty (P-3).

**Strongest reading.** The CMG film is (001) oriented with c between about 5.84 and 5.91 Å.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, Fig. 1(b)
- **Would settle it:** Refit both reflections with a stated wavelength and zero correction.
- **Summary:** The (004) angle gives c = 5.90 Å, not 5.84 Å.

### A-02: L10 MnGa

**Check.** The angle gives c = 3.50 Å; with perpendicular anisotropy this is consistent with tetragonal MnGa.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b)
- **Summary:** The angle gives c = 3.50 Å; with perpendicular anisotropy this is consistent with tetragonal MnGa.

### A-03: L21 order

**Claim (verbatim).** "the {111} reflection exhibits a distinct fourfold symmetry, confirming that the CMG layer has the highest-order L21 structure" (p. 3; Fig. 1(c))

**Internal evidence.** Four sharp {111} peaks are shown, 45° from the {220} set, as expected for a cubic (001) film. No intensity ratio or order parameter is given, and the sample of the φ scan is not stated.

**Literature.** [30] is cited. That a {111} superstructure reflection signals L21 order is standard crystallography; no source was opened for it.

**Alternatives.** Partial L21 order also gives {111} peaks.

**Standard practice.** An order parameter from superlattice to fundamental intensity ratios (P-3).

**Strongest reading.** L21 ordering is present in the measured CMG.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c)
- **Would settle it:** Quote the L21 order parameter and name the measured sample.
- **Summary:** A {111} reflection shows L21 order is present; the degree of order is not measured.

### A-04: Epitaxial relationship

**Check.** CMG and GaAs {220} peaks share azimuths, which gives cube-on-cube epitaxy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c)
- **Summary:** CMG and GaAs {220} peaks share azimuths, which gives cube-on-cube epitaxy.

### A-05: Anomalous Hall conductivity

**Check.** Text, Fig. 1(d) and Fig. S1 agree within reading error.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1(d), S1(c)
- **Summary:** Text, Fig. 1(d) and Fig. S1 agree within reading error.

### A-06: Intrinsic origin of AHC

**Claim (verbatim).** "This large AHC originates from the nontrivial band structure associated with a significant Berry curvature" (p. 4; S1)

**Internal evidence.** S1 argues from a weak temperature dependence, weak scaling with σxx and a 5–6 % Hall angle. σxy changes by 23 % while σxx changes by 6 % (Fig. S1b), so the scaling argument does not work as written (A-07).

**Literature.** [30] attributes the large AHE of Co2MnGa films to Berry curvature [C-009].

**Alternatives.** Skew-scattering and side-jump contributions are not separated.

**Standard practice.** A σxy versus σxx² analysis over films of different disorder.

**Strongest reading.** An intrinsic contribution is likely, on the strength of earlier work on this compound.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S1, S2(a); C-009
- **Would settle it:** Separate intrinsic and extrinsic terms with a thickness or disorder series.
- **Summary:** Berry-curvature origin is plausible and reported in the literature, but the scaling argument in S1 does not show it.

### A-07: Conductivity regime

**Claim (verbatim).** "The σxy remains nearly constant over the measured range of σxx, corresponding to the intermediate conductivity regime with σxx on the order of 105 Ω-1" (S1, pp. 16–17; Fig. S1(b))

**Internal evidence.** Fig. S1(b) spans σxx = 12000–12750 Ω⁻¹cm⁻¹ and σxy = 607–749 Ω⁻¹cm⁻¹. Fig. S2(a) gives ρ = 83.4 µΩ cm at 300 K, so σ = 1.20×10⁴ Ω⁻¹cm⁻¹. The stated order 10⁵ is 8 times larger, and σxy is not nearly constant relative to the σxx range.

**Literature.** Not needed.

**Alternatives.** A typing slip for 10⁴ would repair the first part only.

**Standard practice.** Axes and text should agree (P-12).

**Strongest reading.** σxx is about 1.2×10⁴ Ω⁻¹cm⁻¹ and σxy rises with σxx on cooling.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1(b); paper: Fig. S2(a)
- **Would settle it:** Correct the order of magnitude and redo the scaling discussion.
- **Summary:** Fig. S1(b) shows σxx of 1.2×10⁴, not 10⁵, and σxy rising 23 % over a 6 % range of σxx.

### A-08: Meaning of negative AMR

**Claim (verbatim).** "This negative AMR indicates that charge transport is dominated by a single spin channel, implying a high degree of spin polarization" (p. 4; Fig. 1(e))

**Internal evidence.** MR versus field angle is negative by 0.21 %. No spin polarization is measured.

**Literature.** One cited work reports negative AMR and reads it as possible half-metallicity [C-012]; another cited work [33] reports AMR mostly positive for current along [100] and negative along [110], explained by s–d scattering with crystal-field effects [C-007]. The main text does not state the current direction.

**Alternatives.** Crystal-field-dependent s–d scattering, which [33] invokes.

**Standard practice.** AMR along both [100] and [110], or a direct polarization measurement.

**Strongest reading.** The film shows negative AMR at 300 K for the measured current direction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(e); C-007; C-012
- **Would settle it:** Measure AMR with current along [100] and [110], or the spin polarization.
- **Summary:** The AMR sign in this compound depends on current direction, so one sign at one direction does not show half-metallicity.

### A-09: Negative MR and Weyl nature

**Claim (verbatim).** "The negative MR with a linear field dependence is a notable feature, further supporting the magnetic Weyl semimetal nature of our CMG films." (S2, p. 17; Fig. S2(b))

**Internal evidence.** Linear negative MR to 70 kOe at 10 K and 300 K, current parallel to field.

**Literature.** A nearly linear, non-saturating high-field negative MR in 3d ferromagnets is attributed to suppression of electron–magnon scattering (earlier work as reported in [C-008]).

**Alternatives.** Magnon MR, which nothing in the paper excludes; it would be weaker at 10 K than at 300 K, which the plotted slopes allow.

**Standard practice.** Angle and temperature dependence that separates a chiral-anomaly term.

**Strongest reading.** The CMG film has a linear negative MR.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2(b); C-008
- **Would settle it:** Show the angle dependence of the MR and subtract the magnon term.
- **Summary:** Non-saturating linear negative MR is the ordinary signature of field suppression of spin-wave scattering in ferromagnets.

### A-10: In-plane anisotropy fields

**Claim (verbatim).** "we find that CMG has a superposition of in-plane fourfold anisotropy (Hk4=130.6±4 Oe) and uniaxial anisotropy (Hku=26.7±2 Oe)" (S4, p. 19; Fig. S4(b))

**Internal evidence.** Eq. (3) is HK = (1/2)Hku sin2(…) + (1/4)Hk4 sin4(…). With 26.7 and 130.6 Oe the amplitudes are 13 and 33 Oe, at most 46 Oe combined. Fig. S4(b) shows a fit with fourfold amplitude 140 ± 20 Oe and extremes of +180 and −195 Oe. The quoted numbers match the curve only if the prefactors 1/2 and 1/4 are dropped.

**Literature.** Not needed.

**Alternatives.** A different definition of the constants in the fitting code would explain it.

**Standard practice.** The fitted function should reproduce the plotted curve (P-13).

**Strongest reading.** CMG has mainly fourfold in-plane anisotropy with a weaker uniaxial term.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4(b) and supplement Eq. (3)
- **Would settle it:** State the fitted function actually used.
- **Summary:** Eq. (3) with the quoted values gives at most 46 Oe, but the plotted data and fit swing by about ±190 Oe.

## Group A summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
