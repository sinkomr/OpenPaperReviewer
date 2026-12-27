# Phase 3: Group B

### B-01: thicker film carries less current when hot

**Check.** Fig. 2a, b: at 400 K and 3 MV/cm about 2 A/cm2 (5 nm) against 30 A/cm2 (3.5 nm); at 2 K about 5e-3 against 5e-2, and near 1 MV/cm the two are within a factor of about 2. One device per thickness in these panels; Fig. S6 gives one more.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, b; Fig. S6
- **Summary:** The plotted data show the ordering as stated.

### B-02: exponential rise at large field below 100 K

**Check.** The 2 K and 100 K curves are close to straight on a log scale above about 2 MV/cm (5 nm) and 0.5 MV/cm (3.5 nm).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, b
- **Summary:** Visible in the plotted data.

### B-03: temperature dependence

**Check.** Figs. 2a-d and S5 show curves close together below 100 K and spreading strongly above about 200 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a-d, S5
- **Summary:** Visible in the plotted data.

### B-04: seen in multiple devices

**Check.** Fig. S6 shows one further device of each thickness with data distinct from Fig. 2 and the same main features. 'Multiple' therefore means two per thickness as shown; the number fabricated and measured is not given (P-13).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S6
- **Summary:** A second device of each thickness reproduces the features.

### B-05: Arrhenius activation energy

**Claim (verbatim).** "the barrier height over which the thermally activated electron must overcome can be extracted from fitting the Arrhenius behavior to the data in the high-T limit at small field, which turned out to be around 0.31 eV for all devices." (p. 3)

**Internal evidence.** Fig. 2c, d give 0.32 and 0.30 eV at 0.2 MV/cm. Recomputed from Fig. 2c (ln J 1.7 at 320 K to 4.05 at 400 K): slope 3760 K, 0.32 eV. The fit is to ln J. The model the paper then uses, Eq. 8, has a T^2 prefactor; fitting ln(J/T^2) to the same points gives (2.35 - 0.446)/6.25e-4 = 3050 K, 0.26 eV. The linear range is short (about 300-400 K) and the curves bend continuously. 'All devices' is two.

**Literature.** No outside source is needed.

**Alternatives.** A curved Arrhenius plot is also what a sum of channels or multiphonon trap-assisted tunneling gives; a slope then is an effective energy, not a barrier.

**Standard practice.** An activation analysis uses the prefactor of the model being argued for and quotes an uncertainty (P-3, P-11). The paper does say the value is a rough estimate.

**Strongest reading.** The high-temperature current has an apparent activation energy of about 0.25-0.32 eV at 0.2 MV/cm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c, d; Eq. 8
- **Would settle it:** Fit ln(J/T^2) over a stated range with uncertainties.
- **Summary:** The slope is as quoted for ln J, but the paper's own T^2 model gives about 0.26 eV; it is an apparent energy from a short range.

### B-06: T^2 law agrees with tunneling theory

**Claim (verbatim).** "which leads to the J vs. T 2 behavior34. This expectation is consistent with experiment as shown in Figs. 2e and f." (p. 3)

**Internal evidence.** Fig. 2e, f show a rise from 2 to 80 K, flat below about 20 K. Sizes: 5 nm 2.8 to 4.4 at 1.5 MV/cm (+57%), 1.8 to 2.65 at 1 MV/cm (+47%), 1.22 to 1.52 at 0.6 (+25%); 3.5 nm +36% and +30%. The axis says A/cm2, about 1e4 times the currents of Fig. 2a at the same field and temperature.

**Literature.** The paper uses the Stratton form J(T)/J(0) = 1 + (pi c kB T)^2/6 [C-007, not opened beyond its record]. c is the energy derivative of the barrier exponent, so the form fixes the size as well as the power.

**Alternatives.** Calculation from Eqs. 5-7 with the Table I barriers (no image term, m1 = m0) gives J(80 K)/J(2 K) = 1.02-1.06 for 5 nm and 1.01-1.03 for 3.5 nm over 0.2-1.5 MV/cm. The observed rise is about ten times larger. Thermally assisted trap conduction or a hopping channel would give such a rise; nothing excludes it. The paper's own Fig. S9 calculation is nearly T independent.

**Standard practice.** Compare the fitted coefficient with the predicted one (P-16).

**Strongest reading.** The low-temperature current rises with temperature, roughly linearly in T^2 above 20 K. Its size is far beyond what direct tunneling through the fitted barrier gives.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2e, f; Eqs. 5-7; Table I
- **Would settle it:** Extract c from each field and compare with the value computed for the fitted barrier.
- **Summary:** The rise is about ten times what the paper's own tunneling model gives, so it does not support direct tunneling.

### B-07: ohmic and cubic terms

**Check.** Fig. 2g is flat in each branch for 5 nm; Fig. 2h rises with E^2 for 3.5 nm, with scatter of about ±0.4e-4 µS/cm at low field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2g, h
- **Summary:** Visible in the data.

### B-08: no Fowler-Nordheim crossover

**Claim (verbatim).** "The crossover from direct QT to F-N tunneling is not seen, suggesting that the tunnel barrier in these devices does not simply evolve from a trapezoidal to triangular profile within the experimental range of E values" (p. 4)

**Internal evidence.** Table I barriers are 0.61 eV (5 nm) and 0.50 eV (3.5 nm). A rectangular barrier becomes triangular when qEd exceeds the barrier: E = 0.61 V/5 nm = 1.2 MV/cm and 0.50 V/3.5 nm = 1.4 MV/cm. The data reach 3 MV/cm (1.5 and 1.05 V). SM Sec. 7 itself says the small-bias condition is not met at the highest bias for U0 of 0.5-0.6 eV. So the model the paper fits does evolve to a triangular barrier within the measured range.

**Literature.** [35] is cited for absence of crossover elsewhere and was not opened; no verdict rests on it.

**Alternatives.** A crossover can be smooth and hard to see in ln J against E, or hidden under another channel. A barrier much higher than 1.5 eV would explain its absence directly.

**Defence.** SM Sec. 7 (p. 10) states that the small-bias condition fails at the highest bias, and the fits integrate the full WKB form (Eqs. 5-7). No headline or later conclusion uses the p. 4 sentence, so rewording it is enough.

**Standard practice.** Show ln(J/E^2) against 1/E or the model's own predicted crossover.

**Strongest reading.** No sharp crossover is visible. That does not show that the barrier stays trapezoidal; with the fitted barriers it cannot.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; SM Sec. 7; Fig. 2a, b
- **Would settle it:** Plot the fitted QT term as ln(J/E^2) against 1/E over the data.
- **Summary:** The fitted barriers are exceeded by qEd above about 1.2-1.4 MV/cm, so the barrier must turn triangular in range.

### B-09: J against E overlaps at low temperature

**Claim (verbatim).** "The curves of J vs. E are seen to overlap at sufficiently high E (Figs. S8c and S8e) but not when plotted against V (Figs. S8d and S8f), which is a feature of bulk limited electrical transport." (SM Sec. 6)

**Internal evidence.** Figs. S8a, c, e have arbitrary-unit ordinates, so the curves can be placed anywhere vertically; they meet at 3 MV/cm. In absolute units (Figs. 2a, b and 3a, b) at 3 MV/cm and 2 K the current density is about 3.8e-3 (5 nm) and 5e-2 A/cm2 (3.5 nm), a factor of 13; at 100 K and 200 K the factor is about 10. J does not overlap.

**Literature.** No outside source is needed.

**Alternatives.** Matching slopes against E with offset amplitude is compatible with field-controlled conduction, with a thickness-dependent prefactor, or with coincidence in two devices.

**Standard practice.** Scaling is tested with absolute current densities and more than two thicknesses (P-5, P-12).

**Strongest reading.** At high field the two curves have similar slopes against E. Their current densities differ by about an order of magnitude.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. S8, 2a, b, 3a, b
- **Would settle it:** Plot absolute J for at least three thicknesses and several devices each.
- **Summary:** The overlap exists only with arbitrary offsets; the measured current densities differ about tenfold.

### B-10: curves overlap against voltage when hot

**Claim (verbatim).** "the two curves nearly overlap when plotted as a function of the voltage across the barrier (V ) (Figs. S7b and S7d)." (SM Sec. 6)

**Internal evidence.** Fig. S7 ordinates are arbitrary units. In absolute units at V = 1.0 V and 400 K (Fig. 3c, d: E = 2 and 2.86 MV/cm) J is about 0.45 (5 nm) and 25 A/cm2 (3.5 nm), a factor of about 50 (±50%). Separately, the curves in panel a (400 K) coincide with those in panel c (300 K), and b with d: after rescaling each panel to a common frame, about 97% or more of the coloured pixels of each curve lie within 5 pixels in 600 of the other panel's, noise and loop splitting included. The same comparison between a and b gives only about 20-70%. A second measurement on 2026-12-24 read the data points: the two panels of each pair differ by a median of 0.002-0.003 decades (one image pixel is 0.008-0.009). In shape, panel a follows the 300 K curves of Fig. 2a, b (rms difference 0.012 decades for 5 nm, 0.007 for 3.5 nm) and not the 400 K curves (0.17, 0.16); see `07_verification.md`, section 8.

**Literature.** No outside source is needed.

**Alternatives.** Identical panels may come from plotting one temperature's data twice. The shape matches the 300 K data of Fig. 2, so the panels labelled 400 K appear to be the wrong ones. How it arose cannot be told from the figure.

**Standard practice.** Panels labelled as separate temperatures show separate data (P-12).

**Strongest reading.** Normalised curve shapes at one temperature are similar against V. Current densities differ by about 50, and the 300/400 K pair is not shown as two data sets.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. S7, 3c, d
- **Would settle it:** Replot S7 in A/cm2 from the data for each temperature.
- **Summary:** Absolute currents differ about fiftyfold, and the panels labelled 400 K repeat the 300 K curves.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
