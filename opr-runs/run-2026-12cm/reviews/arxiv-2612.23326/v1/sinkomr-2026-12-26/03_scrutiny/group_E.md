# Group E: Field dependence and photocarriers

### E-01: Quadratic field scaling

**Claim (verbatim).** "The magnon amplitude follows the square of the THz E-field up to 0.6 MV/cm, consistent with the ISRS process." (Results, p. 3; also Abstract)

**Internal evidence.** Fig. 3b vector values: from 0.16 to 0.44 MV/cm the log-log slope is 2.1. From 0.44 to 0.63 MV/cm it is 0.84. Extrapolating E² from 0.44 gives 0.512×(0.625/0.443)² = 1.02 at 0.63, against 0.684 measured. The dashed E² curve in the figure itself passes near 1.0 there. The abstract states the scaling with no upper limit. With the Fig. 3a peak heights, or a linewidth-corrected time-domain amplitude (γ times peak height to the 1/2), the break is also above 0.44 MV/cm.

**Literature.** A quadratic law is what a second-order drive gives [C-010].

**Alternatives.** None.

**Standard practice.** Error bars and a fitted exponent.

**Strongest reading.** The amplitude grows about as E² from 0.16 to 0.44 MV/cm (four points), then saturates.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** More points between 0.44 and 0.9 MV/cm with errors.
- **Summary:** Quadratic only up to 0.44 MV/cm; at 0.63 the point is a third below the E² curve.

### E-02: Definition of the plotted amplitude

**Claim (verbatim).** "Figure 3(b) shows the amplitude of the FFT peak (the squared root of the intensity in (a))." (Results, p. 3)

**Internal evidence.** Peak heights in Fig. 3a give square roots, scaled at 0.44 MV/cm, of 0.117, 0.210, 0.512, 0.596, 0.601, 0.543 (0.22-1.3 MV/cm); Fig. 3b has 0.128, 0.217, 0.512, 0.684, 0.794, 0.804. The square root of fitted peak height times γ (peak area) gives 0.125, 0.220, 0.512, 0.685, 0.743, 0.732: within 0.5 to 3% up to 0.63 and 6-9% above.

**Literature.** None needed.

**Alternatives.** "Intensity" may mean integrated intensity; the text does not say so.

**Standard practice.** State the definition and processing.

**Strongest reading.** Fig. 3b is, approximately, the square root of the integrated (not peak) intensity. The low-field quadratic law and the break above 0.44 MV/cm appear under either measure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 3b
- **Would settle it:** The formula used for Fig. 3b.
- **Summary:** Fig. 3b follows Fig. 3a only if "intensity" means peak area; peak heights give a different high-field curve.

### E-03: Broadening and redshift with field

**Claim (verbatim).** "With increasing THz E-field strength, the linewidth γ broadens and the center frequency ω0 redshifts, consistent with a transient reduction in the antiferromagnetic order parameter." (Results, p. 3)

**Internal evidence.** ω0 falls from 0.59 to 0.46 THz. γ is 0.090, 0.085, 0.079 at the three lowest fields and rises to 0.147 above. The two lowest-field spectra are very weak and carry no error bars.

**Literature.** Frequency softening with loss of order is seen on heating (Fig. 2).

**Alternatives.** Pump heating; transient carriers; FFT-window effects.

**Standard practice.** Error bars.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c, 3d
- **Summary:** Trends are visible; the reading is worded as consistency only.

### E-04: Saturation matches the tunneling threshold

**Claim (verbatim).** "the threshold field strength is estimated as Eth ≈ 0.91 MV/cm. This value qualitatively agrees with the onset of saturation in Fig. 3(b)." (Discussion, p. 4)

**Internal evidence.** Arithmetic: 0.1 V/(2×5.5e-10 m) = 0.91 MV/cm. But 5.5 Å is the tetragonal cell edge; the Ir-Ir spacing is 5.5/√2 = 3.89 Å, giving 1.29 MV/cm. The saturation begins at 0.44-0.63 MV/cm (E-01).

**Literature.** The threshold is Δ/2ξ with ξ the doublon-hole correlation length [C-005]; setting ξ to the lattice spacing is an approximation [C-006]. The field is the one inside the material. With the phonons of [C-003], filtering the Fig. 1c waveform by 2/(1+n) gives an internal peak of 0.39-0.48 of the incident one (reviewer estimate; substrate ignored).

**Alternatives.** Saturation from heating, order-parameter depletion, or the probe response.

**Standard practice.** Use the internal field (P-10).

**Strongest reading.** An order-of-magnitude estimate puts tunneling somewhere near MV/cm internal fields; it does not show agreement with an onset near 0.5 MV/cm incident (internal at most about 0.3).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-005; C-006; C-003; paper: Fig. 3b
- **Would settle it:** A carrier-sensitive probe against field.
- **Summary:** Uses the wrong spacing and compares with the incident, not internal, field.

### E-05: Carriers cause the saturation

**Claim (verbatim).** "our results combined with the previous studies using higher photon energies clearly indicate its importance." (Discussion, p. 4)

**Internal evidence.** The only evidence is saturation of the amplitude and E-04. The same paper argues elsewhere that excess charge is absent (F-04) without limiting that to low fields.

**Literature.** Zener physics is established in general [C-005]; nothing measures it here.

**Alternatives.** Phonon anharmonicity, heating, probe nonlinearity.

**Standard practice.** Transient reflectivity or THz conductivity against field.

**Strongest reading.** Saturation is observed; its cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Discussion; C-005
- **Would settle it:** Pump-probe reflectivity or THz-probe conductivity against field.
- **Summary:** No carrier measurement; the supporting estimate does not hold.

### E-06: Tunneling in the mid-infrared case

**Claim (verbatim).** "In the case of the mid-infrared excitation, the Zenner tunneling would be more efficient, but the absence of saturated behavior is not consistent with the picture above" (Discussion, p. 4)

**Internal evidence.** The threshold formula used is a quasi-static one. A 9 µm photon is 138 meV, above the paper's Δ = 0.1 eV.

**Literature.** [24] calls 9 µm below gap and sees no saturation up to 0.92 mJ/cm² [C-001].

**Alternatives.** Higher frequency suppresses field-driven tunneling relative to the static limit.

**Standard practice.** A field and frequency estimate (Keldysh parameter).

**Strongest reading.** The mid-IR data show no saturation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Discussion; C-001
- **Would settle it:** A tunneling estimate at 33 THz with the mid-IR fields.
- **Summary:** No estimate supports the premise; 9 µm photons exceed the 0.1 eV gap the paper quotes.

### E-07: Parametric magnon-pair process excluded

**Claim (verbatim).** "this process is very unlikely in our case of THz driving because the magnon energy at (π/2, π/2) and (3π/2, 3π/2) is approximately 25 THz (100 meV) [33]" (Discussion, p. 4)

**Internal evidence.** Energy argument.

**Literature.** 110 meV at (π/2,π/2) [C-007].

**Alternatives.** Pairs of low-energy magnons at small opposite momenta have energies within the pump band; the dispersion rises from a gap of about 2 meV toward 100 meV.

**Standard practice.** Address all pairs summing to zero momentum.

**Strongest reading.** Pairs at (π/2,π/2) cannot be excited by this pulse.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** Field-dependence or theory for low-momentum pairs.
- **Summary:** Excludes those momenta only, not low-energy pairs near the zone centre.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-05
- Registry changes made in this phase: none
