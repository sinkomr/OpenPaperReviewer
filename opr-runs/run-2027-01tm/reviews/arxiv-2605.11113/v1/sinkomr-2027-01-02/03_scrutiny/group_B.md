# Phase 3: Group B, Films and measurement

### B-01: Films are stoichiometric, centrosymmetric PdTe

**Claim (verbatim).** "The PLD technique, owing to its highly nonequilibrium growth conditions, enables reliable transfer of target stoichiometry to the deposited films." (Sec. II)

**Internal evidence.** No diffraction, composition, thickness, orientation or transport data are shown for any film. The introduction calls the material 'polycrystalline' (p. 2); thicknesses are 'nominal'.

**Literature.** PdTe single crystals are reported in the P63/mmc NiAs structure [C-003, C-004]. That does not establish what these films are.

**Alternatives.** Off-stoichiometry, a second phase (for example PdTe2), preferred orientation or a discontinuous film would change which current components are allowed.

**Standard practice.** XRD, composition, measured thickness and resistivity of the films measured (P-13).

**Strongest reading.** The films were grown from a PdTe target by a method often able to keep stoichiometry.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Would settle it:** XRD and composition analysis of the three films.
- **Summary:** No characterization of the films is shown, although every symmetry argument depends on their phase and orientation.

### B-02: Substrate

**Claim (verbatim).** "Thin films of the Dirac semimetal PdTe with varying nominal thicknesses were deposited on single-crystal Al2 O3 substrates" (Sec. II)

**Internal evidence.** The text says Al2O3; the Fig. 1 schematic labels the substrate SiO2.

**Literature.** Not a literature question.

**Alternatives.** The schematic may be generic.

**Standard practice.** One substrate throughout (P-7).

**Strongest reading.** One of the two labels is right.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II and Fig. 1
- **Would settle it:** A corrected figure or text.
- **Summary:** Text and Fig. 1 name different substrates.

### B-03: Thermoelectric background reduced by centring the beam

**Claim (verbatim).** "By positioning the beam at the device center, the sample is heated symmetrically, thereby minimizing lateral temperature gradients and reducing the PT background." (Sec. III, p. 2)

**Internal evidence.** No position scan is shown. At normal incidence, where C and L1 vanish, Fig. 3d still shows a polarization-independent current of about 1.2 nA cm^2/W, about twice the largest C in the same angle series. A current vector along y at normal incidence is not allowed for an in-plane isotropic film, so something other than the film's optical response drives it.

**Literature.** McIver et al. [C-005] mapped position and worked at the centre, where thermoelectric current should be minimal, and still found D and L2 currents of bulk origin, L2 being D modulated by polarization-dependent absorption. Centring therefore does not by itself show what D is.

**Alternatives.** Contact asymmetry, off-centre spot, spot walk with theta or waveplate angle, and thickness gradients all give currents at the nominal centre.

**Standard practice.** A position scan, and absorption measured against polarization (P-10).

**Strongest reading.** Centring reduces the part of the photothermoelectric current that is odd in position; the reported reversal toward the contacts (p. 2) supports this, and a thermal current alone would not explain a helicity term odd in theta.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d; C-005
- **Would settle it:** Line scans of the current across the channel at several theta, and absorptivity against waveplate angle.
- **Summary:** A large current remains at normal incidence and no position data show the thermal part was removed.

### B-04: Reversal of current with spot position

**Claim (verbatim).** "At this position, the photocurrent remains finite but reverses its polarity when the laser spot is moved toward either contact" (Sec. III, p. 2)

**Internal evidence.** No figure shows the scan. As worded, a signal finite at the centre that reverses toward 'either' contact is also unclear: one expects opposite signs at the two ends.

**Literature.** Position reversal of a thermoelectric current is standard [C-005].

**Alternatives.** Not testable without data.

**Standard practice.** Show the scan (P-10).

**Strongest reading.** A thermoelectric contribution exists, as the authors say.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** The position-scan data.
- **Summary:** The scan is described but not shown.

### B-05: Period of the QWP traces

**Check.** All QWP traces repeat after 180 degrees, as a second-order response behind a quarter-wave plate should.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b
- **Summary:** The traces show it.

### B-06: Traces described by Eq. (1)

**Claim (verbatim).** "The polarization angle (α) dependence of the photocurrent at different angles of incidence is well described by the following expression" (Sec. III, Eq. (1))

**Internal evidence.** The fits follow the data closely. A reviewer fit to the digitized theta = -50 trace leaves a cos2a term of +0.10 nA cm^2/W, about as large as L1 in that trace (0.12). It is visible directly: at a = 0, 90, 180 degrees the light is P-polarized in each case, yet Jy is about 0.42, 0.25 and 0.43.

**Literature.** Eq. (1) is the form used by McIver et al. [C-005]; it has no cos2a term because a second-order response behind a QWP cannot produce one.

**Alternatives.** Beam displacement or transmission change as the plate rotates, or drift during a scan.

**Standard practice.** Report residuals; check that equivalent polarizations give equal current (P-11).

**Strongest reading.** Eq. (1) captures most of the modulation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** Residuals, and scans with the beam position monitored.
- **Summary:** Equivalent P settings give different currents, a term Eq. (1) omits and the optics do not allow.

### B-07: Amplitude grows with angle

**Check.** At both signs of theta the 50 degree traces swing more than the 25 degree traces.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b
- **Summary:** The traces show it.

### B-08: Polar panels show the same data

**Claim (verbatim).** "(c,d) Polar plots of the same data shown in panels (c) and (d), respectively." (Fig. 2 caption)

**Internal evidence.** The panel labelled theta = -50, -25 (c) has lobes near 110 and 290 degrees, where the theta = +50 Cartesian trace (b) has its maxima; panel (d), labelled +50, +25, has lobes near 45 and 225 degrees, where trace (a), labelled -50, peaks. Fig. 4b, for theta = -50, peaks near 45 and 225 degrees, agreeing with (a). The caption also says '(c) and (d)' where (a) and (b) are meant.

**Literature.** Not a literature question.

**Alternatives.** A mislabelled legend.

**Standard practice.** Panels of the same data agree (P-7).

**Strongest reading.** The polar plots repeat the traces with the angle labels exchanged.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a-d
- **Would settle it:** Corrected panels.
- **Summary:** The polar legends are exchanged relative to the Cartesian traces.

### B-09: Second-order, linear power regime

**Claim (verbatim).** "All extracted components (C, L1 , L2 , and D) scale linearly with power over the range 0–40 mW, confirming operation within the linear regime" (Sec. III, Fig. 5)

**Internal evidence.** Fig. 5b plots 'Current / Intensity (nA cm^2/W)', and Fig. 5a is in the same units. A current linear in power gives a value of current/intensity that does not change with power. The plotted values rise in proportion to power: digitized D in Fig. 5a is 0.135, 0.30, 0.65 at 10, 20, 40 mW, and C is 0.12, 0.27, 0.55. Read literally, the current goes as power squared.

**Literature.** McIver et al. [C-005] show current linear in intensity as the signature of a photocurrent.

**Alternatives.** The likely explanation is a wrong axis label: the Fig. 5 caption calls the quantity 'Photocurrent' and its 'components', so it is the current, or the current over one fixed intensity. The Fig. 2 caption says 'normalized by the incident light intensity', so the units need correcting.

**Standard practice.** State how intensity was computed and plot raw current against power (P-12).

**Strongest reading.** The plotted amplitudes are proportional to power. If they are photocurrent, as the Fig. 5 caption says, the response is linear.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a,b
- **Would settle it:** Raw current in nA against measured power, and the definition of the normalization.
- **Summary:** The plotted amplitudes are proportional to power, showing linearity only if the current-per-intensity axis label is wrong, as the caption suggests.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-06, B-09
- Registry changes made in this phase: none
