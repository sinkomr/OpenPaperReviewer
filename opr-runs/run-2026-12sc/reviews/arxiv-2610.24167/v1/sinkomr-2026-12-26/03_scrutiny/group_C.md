# Group C: Liquid film dynamics

### C-01: Four regimes

**Check.** Gradual steps, dip-and-recover, repeated oscillation and saturation are all visible in the one filling run shown; the time between segments is cut.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2a shows four distinct behaviours.

### C-02: Uniform wetting

**Claim (verbatim).** "uniform wetting that saturates near 20 nm" (Abstract (first part: uniform wetting))

**Internal evidence.** The frequency falls gradually, about 0.5 MHz per dose, over three doses. One resonator mode gives one average over its field volume.

**Literature.** [C-015] maps neon on several resonators and finds coverage that differs from resonator to resonator (NbTiN on silicon, solid films).

**Alternatives.** Capillary filling of the trench corners, or droplets, would give the same gradual shift. The paper itself writes 'consistent with' and later that the liquid is not completely uniform (III).

**Standard practice.** A uniformity claim needs spatial information. (P-6)

**Strongest reading.** Small doses load the resonator gradually and reproducibly, as a thin adsorbed film would.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a, III
- **Would settle it:** A second sensing geometry or several resonators across the chip.
- **Summary:** Gradual monotonic loading is shown; uniformity over the surface is not measured.

### C-03: Saturation at 20 nm

**Claim (verbatim).** "This film saturates to a thickness of approximately 20 nm (inferred from the model described below), after which regime II begins." (III, p. 3; abstract)

**Internal evidence.** Fig. 2a inset: steps of about 0.4, 0.55 and 0.5 MHz, total 1.5 MHz. The third step is as large as the first two, so the data shown do not saturate. Regime II starts at 5317 MHz, about 30 MHz (45 % of Δfmax, about 0.6 µm) below the start; the doses in between are not shown. A 1.5 MHz shift is 2 % of Δfmax, consistent with roughly 20 to 30 nm on Fig. 2b.

**Literature.** No cited source gives this number for this device.

**Alternatives.** Saturation may have occurred in data not shown; the value also depends on f0, temperature and the uniform-film model (B-03).

**Standard practice.** No uncertainty is given. (P-3, P-9)

**Strongest reading.** The liquid film grew gradually to at least about 20 nm effective thickness in three doses.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Fig. 2b
- **Would settle it:** Show the doses between regimes I and II with shift per dose tending to zero.
- **Summary:** The three doses shown give equal steps with no levelling off, and the next data start near 0.6 µm.

### C-04: Drainage of thick films

**Check.** Fig. 2a II: dips to about 5285 MHz recover to 5309-5311 MHz after each of three doses. Gas-injection heating moves the bare resonator only about 2.5 MHz/K (Fig. 5), too little to explain a 25 MHz excursion, so loss of neon from the sensing volume is the natural reading. Where the neon goes is not observed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Each dose gives a large shift that relaxes within minutes to a nearly common level.

### C-05: Spontaneous oscillations

**Check.** Fig. 2a III: excursions of up to about 25 MHz persist between and well after doses. They are too large for a bare-resonator temperature effect (about 2.5 MHz/K). All shown follow a first dose in the segment, and no temperature or pressure record is given, so the drive of the oscillation is open (C-06).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Large periodic excursions continue for tens of minutes between doses.

### C-06: Evaporative mechanism

**Claim (verbatim).** "This susceptibility is plausibly related to the enhanced evaporative response of a thin film near saturation" (III, p. 3)

**Internal evidence.** None beyond the trace.

**Literature.** [C-016] (heat-flux threshold in oscillating menisci) could not be opened.

**Alternatives.** Refluxing in the fill capillary, temperature-controller cycling or bulk liquid moving in the cell would also give periodic changes; none is excluded.

**Standard practice.** The abstract's 'extreme sensitivity' rests on this; it is not treated as a headline claim because no conclusion uses the mechanism. (P-6)

**Strongest reading.** A possible mechanism, hedged by the authors.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: III
- **Would settle it:** Record cell temperature and pressure with the oscillation and vary the heat load.
- **Summary:** No heat flux, temperature or pressure data connect the oscillation to evaporation.

### C-07: Full fill in regime IV

**Check.** 5347.5 − 5280 = 67.5 MHz, against 67.99 measured maximum and 66.96 simulated (Table I).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The floor repeats and matches the simulated full-fill shift.

### C-08: Whole thickness range explored

**Claim (verbatim).** "to systematically explore dynamics across the entire range of liquid neon thicknesses in the resonator’s modal sensing volume" (VI, p. 5)

**Internal evidence.** Regime I ends at about 20 nm; regime II begins near 0.6 µm. Fig. 2c starts at 0.5 µm, Fig. 3b and the liquid points of Fig. 4 at about 0.8 µm. That interval holds about a third of the full frequency shift.

**Literature.** Not a literature question.

**Alternatives.** The interval may be unstable or skipped by the dose size; the paper does not say.

**Standard practice.** P-2. (P-2, P-7)

**Strongest reading.** Liquid behaviour is shown below about 20 nm and above about 0.5 µm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 2c, 3b, 4
- **Would settle it:** Show liquid data between 20 nm and 0.5 µm, or state that doses jump across it.
- **Summary:** No liquid data between about 20 nm and 0.5 µm appear in any figure.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-08
- Registry changes made in this phase: none
