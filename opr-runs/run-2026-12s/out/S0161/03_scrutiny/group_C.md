# Group C: graphene bilayer

### C-01: Gate-tunable bilayer mode

**Claim (verbatim).** "A prominent mode near 120 GHz at high densities (Vgate ≈ −5 V) drops sharply as the gate voltage is reduced, and eventually broadens considerably at charge neutrality." (p.4, Fig. 3b)

**Internal evidence.** Fig. 3b shows a faint ridge near 120-125 GHz at -5 V that moves down to roughly 105 GHz toward 0 V and blurs, on a large sloping background. 'Prominent' and 'sharply' are stronger than the colour map shows (read ±5 GHz). The ~40 GHz feature is barely distinguishable. No line cuts.

**Literature.** Gate tuning of graphene plasmons at GHz frequencies has been reported [C-005].

**Alternatives.** A background change with gate voltage is disfavoured by the V-shaped behaviour near neutrality, also in the simulation (Fig. 3d).

**Standard practice.** Line cuts or background-subtracted data would normally be shown (P-9).

**Strongest reading.** A weak mode near 120 GHz shifts down and broadens as density falls.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** Line cuts at several gate voltages with fitted centre and width.
- **Summary:** Trend is visible but weak; prominence is overstated.

### C-02: Bilayer harmonic assignment

**Claim (verbatim).** "We respectively identified the 40 and 120 GHz modes as the λ/2 and 3λ/2 SNGP modes." (p.4)

**Internal evidence.** 40 and 120 GHz are in the ratio 1:3 and the simulation in Fig. 3d shows both branches.

**Literature.** Consistent with cavity plasmons in graphene capacitors [C-005].

**Alternatives.** Coupler or circuit resonances could mimic one feature; gate dependence argues for graphene origin.

**Standard practice.** Assignment rests on simulation and ratio (P-6).

**Strongest reading.** The gate-dependent features are screened graphene plasmon harmonics.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3d
- **Summary:** Frequency ratio, gate dependence and simulation agree.

### C-03: RPA agreement with velocities

**Claim (verbatim).** "we found good agreement between the RPA model and the velocity data points for ε = 3.5ε0 and Lk,NbN = 37 pH/sq." (p.5, Fig. 3c)

**Internal evidence.** Fig. 3c: data follow the solid curve within the scatter from about 1e12 to 7e12 cm^-2. Lk,NbN = 37 pH/sq and ε = 3.5ε0 are chosen to give agreement. No error bars.

**Literature.** Nonlocal and interaction corrections of this size were measured by near-field imaging [C-002].

**Alternatives.** A Drude curve with a different Lk or ε might also follow the data; the comparison shown does not exclude it, so it is consistency, not a test of RPA.

**Standard practice.** Uncertainties and independent values of Lk and ε (P-11).

**Strongest reading.** The RPA model with two chosen parameters is consistent with the velocities.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Summary:** Consistent as a fit; it does not discriminate RPA from Drude.

### C-04: Velocity within factor of 2 of vF

**Check.** The lowest data points in Fig. 3c are about 2.1e6 m/s, a factor of about 2 above vF = 1e6 m/s and less against the renormalised vF at low density that the paper uses; the curve continues lower inside the region marked as strongly damped.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Summary:** Data reach about twice the Fermi velocity, as stated.

### C-05: Relaxation time 10 ps

**Claim (verbatim).** "We found reasonable agreement between experiment and simulations when the relaxation time τ is taken to be 10 ps (Fig. 3d)" (p.5, Fig. 3d)

**Internal evidence.** Only one simulation value (10 ps) is shown beside the data; the bound from shorter τ is in the Supplementary Information. The measured features (Fig. 3b) look at least as broad as the simulated ones by eye. No linewidth is fitted.

**Literature.** Resonant GHz measurements give τ of order 7 ps (my conversion of Q = 1.69 at 38 GHz) [C-005], so 10 ps is not implausible.

**Alternatives.** Width can come from coupling, inhomogeneous density and background subtraction; a visual match bounds none of these.

**Standard practice.** A fitted linewidth with uncertainty and a τ sweep (P-11, P-13).

**Strongest reading.** Cannot be judged from the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, p.5
- **Would settle it:** Fits of measured line cuts with τ as a free parameter and its interval.
- **Summary:** The lifetime bound rests on unsupplied material and a visual comparison.

### C-06: Comparable to longest reported

**Claim (verbatim).** "We note that this plasmon lifetime is comparable to or exceeds the longest reported lifetimes in the literature [28, 49]." (p.5)

**Internal evidence.** Depends entirely on C-05.

**Literature.** Ni et al. report record propagation length for infrared plasmons at cryogenic temperature [C-003], a different frequency range; Kipp et al. report a mean free path of about 9 µm, limited by device width [C-004] (about 9 ps at vF = 1e6 m/s, my conversion); Graef et al. imply about 7 ps [C-005].

**Alternatives.** The comparison mixes frequencies and temperatures.

**Standard practice.** Name the values compared (P-8).

**Strongest reading.** If τ is 10 ps it is comparable to the longest GHz-THz values found here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: p.5; C-003; C-004; C-005
- **Would settle it:** Establish τ (C-05) and list the literature values.
- **Summary:** Stands or falls with the lifetime itself.

### C-07: Edge-scattering limit

**Claim (verbatim).** "we find vp τ /L ≈ 1 at high doping, where L is the cavity length, suggesting that the mode quality factor and lifetime are limited by edge scattering." (p.5)

**Internal evidence.** The argument uses the plasmon phase velocity: vp τ = 2.7e6 x 10e-12 = 27 µm against L = 34 µm. Momentum relaxation by edges is set by carriers moving at vF: vF τ = (1.0-1.1)e6 x 10e-12 = 10-11 µm (15-17 µm for 15 ps), one third to one half of L. The device width, which would set the scattering length, is not given. No second size is measured (P-5).

**Literature.** Kipp et al. infer a width-limited rate from the electronic mean free path, not the plasmon velocity [C-004].

**Alternatives.** Phonons, charge disorder, dielectric loss, loss into the couplers, or edge scattering across a ~10 µm width. The authors could mean loss of the plasmon wave at the cavity ends, for which vp τ of order L would be the natural scale; that reading needs a large loss per reflection and a mechanism for it, and vp τ/L near 1 alone does not identify one.

**Standard practice.** A size series, or width compared with vF τ (P-5, P-6).

**Strongest reading.** Edge scattering remains possible (at the cavity ends, or at the sides if the width is near 10-17 µm); the stated estimate does not show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.5-6; C-004
- **Would settle it:** Device width and τ versus size at fixed density.
- **Summary:** vp τ/L near 1 does not establish an edge limit; carrier scattering is set by vF and no size series is shown.

### C-08: 30-40 times longer than metal-gated devices

**Claim (verbatim).** "prior realizations used highly conductive and dissipative normal metal counter-plates, which resulted in plasmon lifetimes lower by a factor of 30 to 40 relative to the inverse linewidths we observe." (p.5)

**Internal evidence.** No linewidth for the present device is quoted. With τ = 10-15 ps a factor of 30-40 implies earlier lifetimes of 0.25-0.5 ps.

**Literature.** Barcons Ruiz et al. measure 0.5-1 ps with THz photocurrent nanoscopy at room temperature [C-001], a factor of 10-30 against 10-15 ps, so 30 is reached only at one end. Lundeberg et al. image plasmons over an AuPd metal layer at about 3 THz in ambient conditions; the arXiv main text read here states no lifetime [C-002]. A cryogenic GHz device with a metal top electrode implies about 7 ps (my conversion) [C-005], outside the paper's THz comparison but showing that a metal electrode alone does not impose sub-ps lifetimes.

**Alternatives.** Room-temperature phonon scattering, higher frequency and device quality differ between the studies; none isolates the metal counter-plate as the cause.

**Standard practice.** Compare like temperature and frequency, or a metal-plate control (P-6, P-8).

**Strongest reading.** Lifetimes here, if correct, exceed those of room-temperature THz devices; the factor and its cause are not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.5; C-001; C-002; C-005
- **Would settle it:** A normal-metal counter-plate control measured at the same temperature and frequency.
- **Summary:** Compares with room-temperature THz data and attributes the whole difference to the metal.

### C-09: Underdamped polaritons at 0.04 THz

**Claim (verbatim).** "With an integrated graphene layer, we observe underdamped cavity plasmon polaritons at frequencies as low as 0.04 THz" (Abstract)

**Internal evidence.** Near 40 GHz the evidence is a faint, broad brightening in the 18-times-saturated panel of Fig. 4b (colour range 0-0.01) and a barely visible band in Fig. 3b. No line cut shows a peak or width. Underdamping at 40 GHz follows from the model τ: ωτ = 2π x 4e10 x 1e-11 = 2.5.

**Literature.** A resonant GHz graphene plasmon with Q near 2 at 40 GHz was reported in 2018 [C-005].

**Alternatives.** A sloping background or coupler response could produce a broad feature.

**Standard practice.** A line cut with fitted Q (P-4, P-13).

**Strongest reading.** Gate-dependent graphene plasmon features are seen, more clearly near 120 GHz; underdamping at 40 GHz is model inference.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 4b
- **Would settle it:** Background-subtracted line cuts near 40 GHz with fitted width.
- **Summary:** Underdamping of the 40 GHz mode is not shown by the data.

### C-10: Wavevector used for velocities

**Check.** For the 3λ/2 mode q = 3π/L, not π/L. With f = 120 GHz and L = 34 µm, q = 3π/L gives 2.7e6 m/s, matching Fig. 3c, whereas the printed q = π/(34 µm) gives 8.2e6 m/s. The same passage says the peak was tracked in Fig. 3c where Fig. 3b is meant.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.5, Fig. 3c
- **Would settle it:** Correct q to 3π/(34 µm) and the panel label.
- **Summary:** Printed q is three times too small; the plot used the right one.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: C-10 added; C-05 set to Headline no
