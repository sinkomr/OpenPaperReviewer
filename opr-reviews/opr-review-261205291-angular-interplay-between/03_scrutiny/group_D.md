# Group D: Pulsed d.c. benchmarks and the correspondence (Fig. 3)

Passages re-read: Sec. II.C (pp. 7–8), Fig. 3 rendered at 250 and 300 dpi, Fig. 1(c) at 400 dpi, Methods C. Values below are read from the figures by the reviewer; the polar plots' radial axes start at 10 K (Fig. 3b) and 700 μA (Fig. 3d), as their axis labels show.

### D-01: TBKT(ϕ) is twofold with maxima at 0°/180°

**Claim (verbatim).** "TBKT(ϕ) exhibits a pronounced C2 anisotropy, with maxima along 0°and 180°and minima along 90°and 270°(Fig. 3(b))." (Sec. II.C, p. 7)

**Internal evidence.** Fig. 3(b) shows a figure-of-eight with lobes along 0°/180°. Reading the radial positions (centre 10 K, edge 15 K): TBKT ≈ 14.4 K at 0° and ≈ 11.0 K at 90°, a spread of about 3.4 K, or ±13 % about the mean of 12.7 K. So the twofold pattern is as stated. However, the I–V curves, the α(T) traces and the fits behind each point are not shown, and no uncertainty is given (P-21, P-40, P-41). There is also a tension with Fig. 1(c): along 0° the normalised resistance at 14 K is about 0.1–0.15 (read from the plot), whereas the BKT picture puts the resistance at or near zero at TBKT (Q-7).

**Literature.** The α = 3 criterion follows [22] [C-005], which adopts "the conventional notion" of the BKT transition and reports direction-dependent TBKT in Nd0.8Sr0.2NiO2. Benfatto et al. [C-001] show that in inhomogeneous films "below TBKT a resistive tail arises due to finite-size effects and inhomogeneity", and that the current scale for nonlinear I–V reflects the size of homogeneous regions, so the α = 3 temperature can depart from the thermodynamic TBKT.

**Alternatives.** A spread of local Tc across the disc, or a difference between the two contact pairs, gives a direction-dependent α = 3 crossing without any anisotropy of the stiffness.

**Standard practice.** Show the I–V curves and α(T) for at least the extreme directions, with fit ranges and uncertainties, and compare TBKT with the zero-resistance temperature measured at low current (P-29, P-31).

**Strongest reading.** The temperature at which the fitted exponent reaches 3 is about 3 K higher for current along 0° than along 90°, with twofold symmetry.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: The nonlinear I–V probes the phase stiffness

**Claim (verbatim).** "In the low-current nonlinear regime, the nonlinear I-V response probes phase stiffness, Js, through the Berezinskii-Kosterlitz-Thouless (BKT) transition." (Sec. II.C, p. 7)

**Internal evidence.** Methods C convert TBKT(ϕ) to Js(TBKT, ϕ) = 2kBTBKT(ϕ)/π, the universal-jump relation, which is correctly written. But the universal jump links the stiffness to the transition temperature of the whole two-dimensional system. In a homogeneous film with an anisotropic stiffness tensor, the BKT transition is a single thermodynamic transition (the stiffness entering it is the geometric mean of the principal components), so a different TBKT for each current direction cannot be read as a different stiffness for each direction without further assumptions; the paper states none (this is the reviewer's reasoning from standard BKT theory, not a cited source). The resistance tension noted in D-01 also bears on whether the α = 3 temperature is TBKT here.

**Literature.** [C-005] uses the same identification but does not derive it; [C-001] shows that inhomogeneity controls the I–V nonlinearity and resistive tails in real films.

**Alternatives.** (i) Inhomogeneous Tc with a spatial gradient aligned with one contact pair; (ii) anisotropic normal-state resistance redistributing the current in the disc (the R(T) in Fig. 1c is normalised by R(30 K), which hides any normal-state anisotropy); (iii) uniaxial strain (strain is not measured, P-44).

**Standard practice.** A test that distinguishes a stiffness anisotropy from a Tc distribution, for example the kinetic inductance or two-coil mutual inductance along two directions, or the full α(T) curves showing the universal jump for each direction.

**Strongest reading.** The α = 3 temperature depends on current direction; that this is the anisotropy of the phase stiffness is a model assumption not tested here.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods C; Figs. 1(c), 3(b); C-001; C-005
- **Would settle it:** a direction-resolved superfluid-stiffness measurement (kinetic inductance along 0° and 90°) on the same film, compared with TBKT(ϕ).

### D-03: Low-current rectification has the same twofold symmetry and axis as TBKT(ϕ)

**Check.** Fig. 3(c) shows lobes along 0°/180° and a waist near 90°/270°, as does Fig. 3(b). The comparison holds as stated. Its information content is limited: both quantities are π-periodic by construction (C-03 for the rectification; the I–V is reciprocal for TBKT), and both principal axes lie on contact directions, so the match amounts to the two quantities sharing the same one of two possible axes (0° or 90°). No quantitative comparison (for example, the angular amplitude of each) is given.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: The match supports a phase-coherence origin of the low-current window

**Claim (verbatim).** "The matching twofold symmetry and principal axis support a phase-coherence-related origin of the low-current rectification window." (Sec. II.C, pp. 7–8)

**Internal evidence.** The evidence is D-03 alone: a shared twofold axis. The low-current window at 2 K lies at about 600–950 μA (Fig. 3c), far from the regime in which TBKT is measured (low currents near 11–14 K), and no link between the two regimes is shown: the temperature evolution of the low-current window is said to appear in Figs. S4 and S21, which were not available. No second sample is shown (P-17, P-37).

**Literature.** [C-005] reports a phase-stiffness axis at 160° in Nd0.8Sr0.2NiO2, off the lattice axes; here the axis coincides with a contact axis, which makes a common geometric or inhomogeneity origin harder to exclude.

**Alternatives.** Any C2-breaking factor that affects both measurements gives the same match: a Tc gradient or strain along one axis; a difference between the x and y contact pairs (their widths, contact resistance or the film beneath them). None is excluded by a measurement in the main text.

**Standard practice.** A tier-2 mechanism assignment normally needs a quantitative link (scaling of the window boundary with Js(T) or TBKT(ϕ)), or a control in which the twofold axis is rotated relative to the contacts (a second device patterned at a different angle to the crystal axes).

**Strongest reading.** The low-current window and the α = 3 temperature share a twofold axis along 0°/180°; this is consistent with, but not specific to, a phase-coherence origin.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(b), 3(c); Methods C; C-005
- **Would settle it:** a second device patterned with its contacts rotated (for example by 30°) relative to the crystal axes, showing that both the TBKT and window axes follow the crystal, not the contacts.

### D-05: Ic(ϕ) is fourfold with maxima near 45°

**Check.** Fig. 3(d) shows an X-shaped pattern. Reading radii (centre 700 μA, edge 1100 μA): Ic ≈ 0.83 mA at 0°, ≈ 0.80 mA at 90° and ≈ 1.06 mA at 45°, a max/min ratio of about 1.06/0.815 ≈ 1.3. The observation is as stated; no uncertainty, pulse width or duty cycle is given (P-21, P-27), and the details are in Fig. S22 (not available).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-06: Ic is the depairing critical current

**Claim (verbatim).** "Large pulsed d.c. currents were used to drive the superconducting condensate toward the depairing limit, thereby suppressing superconductivity and restoring normal transport. The depairing critical current, Ic, was identified as the maximum of dV/dI across the resistive jump" (Sec. II.C, p. 8)

**Internal evidence.** The main text gives no device width or thickness after patterning, so the current density at Ic ≈ 0.8–1.06 mA cannot be computed and compared with a depairing estimate (P-13, P-25). It gives no pulse width or duty cycle and no test that Ic is independent of them (P-27). The text points to Fig. S22 and the SM cites depairing literature [56–58]; none was available.

**Literature.** Clem and Berggren [C-002] show that "current crowding, which occurs whenever the current rounds a sharp turn, tends to reduce the critical current", and that measurements with sharp corners "can in general underestimate the critical current". In an eight-terminal disc the measured threshold may be set at the contact junctions rather than by depairing in the film.

**Alternatives.** (i) Vortex entry at edges or corners (Bean–Livingston or geometric barriers); (ii) thermal runaway (hot spot) after a small resistive region forms; (iii) current crowding at contacts. Each gives a sharp dV/dI maximum below the depairing current.

**Standard practice.** Compare the measured critical current density with the Ginzburg–Landau depairing current density estimated from λ and ξ, and show independence from pulse width.

**Strongest reading.** Ic is the current at which the device switches to a resistive state under pulsed drive; whether it is the depairing limit cannot be judged from the material available.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.C p. 8; Methods C; C-002
- **Would settle it:** the device dimensions and the critical current density compared with a GL depairing estimate for this compound, with Ic shown independent of pulse width.

### D-07: High-current rectification reproduces the symmetry and axes of Ic(ϕ)

**Check.** Fig. 3(e) shows an X with lobes near ±45° and ±135°, matching Fig. 3(d). The comparison holds as stated. As in D-03, its weight is limited: a rectification window necessarily lies between the critical currents of the two polarities (C-05), so its radial position must follow whatever sets Ic(ϕ).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-08: The high-current anisotropy follows the angular variation of pairing stability

**Claim (verbatim).** "This correspondence suggests that the high-current rectification anisotropy follows the angular variation of superconducting pairing stability." (Sec. II.C, p. 8)

**Internal evidence.** The correspondence D-07 is expected for any rectifier, since the window is bounded by the polarity-dependent critical currents: it shows that the window follows Ic(ϕ), not what sets Ic(ϕ). The step from Ic(ϕ) to "pairing stability" requires D-06 (Ic is the depairing current), which cannot be evaluated.

**Literature.** [C-002] (current crowding reduces the measured critical current at sharp corners).

**Alternatives.** Geometry of the vector-current scheme: at ϕ = 0° and 90° the whole current I0 passes through one contact pair, at 45° each pair carries I0/√2. If the threshold is set where the current enters the disc, the device Ic in terms of I0 is largest at 45° by up to a factor √2 ≈ 1.41. The measured ratio is about 1.3 (D-05), with maxima at 45° and minima at 0°/90°, which is the pattern and roughly the size this geometric mechanism gives. A C4 anisotropy of the crystal aligned with the contacts would give the same symmetry. The main text does not distinguish these from a pairing anisotropy.

**Standard practice.** An isotropic reference film in the same geometry (C-01), or a device with the contacts rotated relative to the crystal axes.

**Strongest reading.** The high-current window follows the measured switching current Ic(ϕ), which is fourfold with maxima near 45°; the attribution of that anisotropy to pairing stability is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(a), 3(d), 3(e); Methods B, C; C-002
- **Would settle it:** Ic(ϕ) measured with the same vector-current scheme on an isotropic superconductor in the identical geometry; a ratio near 1.3–1.4 with maxima at 45° would show that the fourfold pattern is geometric.

### D-09: Direct correspondence between nonreciprocity, phase coherence and pairing amplitude

**Claim (verbatim).** "These envelopes track the anisotropies of phase stiffness and pairing robustness, respectively, establishing a direct correspondence between superconducting nonreciprocity, phase coherence, and pairing amplitude." (Abstract)

**Internal evidence.** The claim combines C-04, D-03, D-04, D-07 and D-08. What is shown is a symmetry match between the two current regimes of the rectification map and two direction-dependent d.c. thresholds on one device: the α = 3 temperature (twofold, axis 0°) and the pulsed switching current (fourfold, axes 45°). "Track" implies more than a symmetry match; no quantitative tracking (as a function of temperature, field or angle-resolved amplitude) is shown in the main text. Each identification (α = 3 temperature as stiffness, switching current as depairing) is itself not established (D-02, D-06). All results come from one sample (Methods C, "on the same sample"; P-17, P-37, P-38).

**Literature.** [C-001], [C-002], [C-005] as above.

**Alternatives.** The geometric and inhomogeneity explanations in C-01, D-04 and D-08 would produce the same pair of symmetry matches without involving the phase and amplitude of the order parameter.

**Standard practice.** For a tier-3 claim (C-EVIDENCE 1, P-10): reproduction on more than one device, a control that separates material anisotropy from geometry, and a quantitative link between each window and its benchmark.

**Strongest reading.** In one device, the low-current and high-current rectification regimes share their dominant angular symmetries and axes with, respectively, the direction dependence of the α = 3 temperature and of the pulsed critical current.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3; Methods C ("on the same sample"); C-001; C-002
- **Would settle it:** the same analysis on a second device with contacts rotated relative to the crystal axes, plus an isotropic reference film in the identical geometry.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-09 (F-05)
- Registry changes made in this phase: none
