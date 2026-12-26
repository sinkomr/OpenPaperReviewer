# Group C: Field-on measurement and reconstruction

### C-01: Edge signatures

**Claim (verbatim).** "generating edge-localized magnetic surface charges and pronounced stray-field signatures at opposite disk edges." (Abstract; Fig. 3d)

**Internal evidence.** Fig. 3d shows half-splittings of about 320 and 300 MHz at the lower and upper edges against 64 MHz far away, absent in Fig. 3c. The sides also reach 150-200 MHz, so the signal is a nearly closed ring with two maxima, not two isolated arcs.

**Alternatives.** Topography or PL variation alone would not switch on with field. The charge interpretation is judged in D-01.

**Strongest reading.** As written, for the signatures.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c, 3d
- **Summary:** Strong splitting at the rim with maxima at opposite edges, absent at zero field.

### C-02: Axial inversion formula

**Claim (verbatim).** "The local magnetic-field magnitude is therefore obtained from" (Results, p. 11, Eqs. 5-7)

**Internal evidence.** The formula keeps only Bz. The applied field is 10 mT in plane, and the disk adds in-plane stray field at the edges.

**Literature.** The cited imaging work uses (f+ − f−)/2γ for a field along the c-axis [C-002]; the spin Hamiltonian [C-004] has transverse terms too.

**Internal check (calculation).** Diagonalizing D Sz² + E(Sx² − Sy²) + γB·S with D = 3480, E = 61.5 MHz, γ = 28 MHz/mT over all orientations of E: at Bz = 11.2 mT, a transverse 10-20 mT changes Eq. 7 by −0.3 to +0.3 mT; at Bz = 0 it returns 0 to 1.4 mT (10 mT transverse) or 0 to 3.0 mT (20 mT).

**Strongest reading.** Good to a few percent at the maxima; not quantitative in weak-field regions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 5-7; C-004; C-002
- **Would settle it:** Fit of f+ and f- with the full spin Hamiltonian including the known in-plane field, and the D map at 10 mT.
- **Summary:** Neglects in-plane fields: small at the peak, mT-level in weak-field pixels.

### C-03: Adaptive filtering

**Claim (verbatim).** "was adaptively filtered before taking the square root, thereby suppressing noise amplification in regions where the magnetic field approaches zero." (Results, p. 11)

**Internal evidence.** No kernel, threshold or parameter is given; the map that carries the 11.2 mT is filtered and no unfiltered |Bz| map is shown.

**Strongest reading.** Fig. 3d (unconverted) already shows the edge maxima, so they are not a product of the filter.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 11
- **Would settle it:** The filter definition, parameters and the unfiltered map.
- **Summary:** The filter is not defined in the main text.

### C-04: Residual bias field

**Claim (verbatim).** "The residual out-of-plane bias field was estimated from the far-field ODMR response to be approximately 0.9 mT" (Results, p. 11)

**Internal evidence.** The far-field half-splitting is about 64 MHz at 10 mT and 61 MHz at zero (colour readings, ±8 MHz). A 0.9 mT axial field adds 25 MHz in quadrature, giving 66 MHz. The 10 mT in-plane field alone shifts the half-splitting by up to (280 MHz)²/(2 × 3480 MHz) ≈ 11 MHz, either way depending on the orientation of E.

**Alternatives.** The transverse field is not excluded; S7 is not available and the main text does not mention the term.

**Strongest reading.** A small out-of-plane component, of order 1 mT or less, may exist; the value and its sign are not established in the main text.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11, Fig. 3c, 3d; C-004
- **Would settle it:** Field calibration with the magnet far from the disk, using D as well as E, or a field reversal.
- **Summary:** The far-field shift that would encode 0.9 mT is no larger than the effect of the 10 mT in-plane field.

### C-05: Peak field

**Claim (verbatim).** "revealing peak fields of approximately 11.2 mT." (Abstract; p. 11; conclusion, p. 15; Fig. 4a)

**Internal evidence.** The largest half-splitting in Fig. 3d is about 320-330 MHz; √(E² − 61²)/28 gives 11.2-11.6 mT before any bias subtraction. The corrected map, Fig. 4a, reaches only about 10.4 ± 0.3 mT in its visible cells, although its colour bar labels 11.2. The Fig. 4c profile reaches 11.4 mT. No uncertainty is stated (C-07).

**Alternatives.** It is an average over the optical spot and depends on the unstated standoff (A-03), so it is a property of this sensor position, not of the disk alone.

**Standard practice.** An uncertainty would be expected (P-2); "approximately" covers the precision the conclusions use.

**Strongest reading.** The maximum |Bz| at the sensor is about 10-11 mT, which "approximately 11.2" covers at the precision the conclusions use.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, Fig. 4a, Fig. 4c, p. 11
- **Summary:** Holds to about 1 mT: raw splitting gives 11.2-11.6 mT, the corrected map about 10.4 mT.

### C-06: Signed dipolar map

**Claim (verbatim).** "The resulting signed reconstruction is presented in Figure 4(b), revealing the expected dipolar field distribution with opposite magnetic polarities at the upper and lower edges of the disk." (Results, p. 11; Fig. 4b)

**Internal evidence.** The paper states that the sign is assigned from the edge-charge model (p. 11; caption "Model-assisted"). The dipolar polarity in Fig. 4b is therefore the input. The sentence that the known bias direction "provides the reference required to determine the global polarity" is not backed: the direction is not stated and 0.9 mT is not established (C-04).

**Alternatives.** Magnitude data alone are equally compatible with any sign pattern.

**Defence.** The paper says on p. 11 that the inversion does not determine polarity, and the Fig. 4b caption says "Model-assisted". The abstract and conclusion claim no measured polarity, so the finding is a wording correction.

**Standard practice.** Sign from a bias larger than the signal [C-002].

**Strongest reading.** Fig. 4b is the measured magnitude coloured by the expected sign. Magnetostatics makes that pattern very likely; the data do not show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 11, Fig. 4b
- **Would settle it:** A map with an out-of-plane bias larger than the stray field (as in the paper's own Fig. 4d), or reversal of a known axial bias.
- **Summary:** The signs are taken from the model, so the map cannot reveal the polarity.

### C-07: Signed extrema

**Claim (verbatim).** "The reconstructed extrema reach approximately +11.2 mT and -10.2 mT." (Results, p. 11; Fig. 4b)

**Internal evidence.** Fig. 4b makes the upper edge positive and the lower negative. In its visible cells the upper edge reaches about +9.7 mT and the lower about −9.9 mT (±0.3), so +11.2 is not shown. Fig. 4a gives 9.7 (upper) and 10.4 mT (lower), Fig. 4c 10.7 and 11.4 mT, and Fig. 3d about 303 and 330 MHz. Every plot puts the larger magnitude on the lower edge. Subtracting 0.9 mT from the magnitude of the Fig. 3d values at both edges (about 9.7 and 10.7 mT) roughly reproduces the maps. The quoted pair is instead close to adding 0.9 mT on the upper edge and subtracting it on the lower, as a signed correction would (Eq. 6).

**Alternatives.** A hidden cell is unlikely: each map cell is larger than the dashed line is wide. The adaptive filter or an unstated difference between plotted and quoted data could explain the gap.

**Strongest reading.** Edge magnitudes of about 10-11 mT; the signed pair +11.2/−10.2 is not what Fig. 4b shows.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, Fig. 4a, Fig. 4b, Fig. 4c
- **Would settle it:** The numerical arrays behind Fig. 4a and 4b with the sign convention of the bias subtraction.
- **Summary:** Fig. 4b reaches only about +9.7 mT where +11.2 is quoted; all plots put the larger magnitude on the lower edge.

### C-08: Circle fit

**Claim (verbatim).** "A circular fit to the reconstructed edge signal yields a disk at the center of (6.07, 2.96) μm and a radius of 1.94 μm, in good agreement with the device geometry." (Results, p. 11)

**Check.** 1.94 µm is within 3% of the design radius and 8% of the AFM 4.2 µm diameter; no fit uncertainty is given, and the drawn circles in Figs. 3d and 4a look somewhat larger.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** The fitted radius is close to the nominal 2.0 µm.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04, C-05, C-06
- Registry changes made in this phase: none
