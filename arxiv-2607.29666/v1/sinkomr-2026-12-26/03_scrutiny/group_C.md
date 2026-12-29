# Phase 3: Group C, Cryogenic standalone devices

### C-01: Frequency shift on cooling

**Check.** Fig. 14 gives about 60 MHz; the Fig. 3b and 4b LNOS resonances differ by about 110 MHz, if they are the same device, which is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. H, Fig. 14a; C-007
- **Summary:** Fig. 14 gives about 60 MHz; the Fig. 3b and 4b LNOS resonances differ by about 110 MHz, if they are the same device, which is not stated.

### C-02: Q of 1e4 at high power

**Check.** Fig. 4d,e reach 1.02e4 and 1.00e4 at the highest drive; one selected mode per substrate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4d,e
- **Summary:** Fig. 4d,e reach 1.02e4 and 1.00e4 at the highest drive; one selected mode per substrate.

### C-03: Abstract: Q above 1e4

**Claim (verbatim).** "our lithium niobate phononic crystals reach quality factors above 10^4 at millikelvin temperature on both silicon and sapphire substrates" (Abstract)

**Internal evidence.** Read from the vector source of Fig. 4 (reading about ±30): the highest LNOS point is 1.02e4; the highest LiSa point is 9.98e3, so no plotted sapphire value is above 1e4. No fit uncertainty. Below one phonon the values are 7.0e3 and 8.5e3; between about 1 and 1e4 phonons most points are 9e3 to 1e4. The modes are 'the best performing' ones. Sec. V itself words the result as 'reaching Qi = 10^4 at high average phonon occupation'.

**Literature.** No literature needed; the values are modest against suspended devices (C-002).

**Alternatives.** 'Above 10^4' may be loose rounding of 'about 10^4'.

**Standard practice.** P-3, P-19, P-21: no uncertainty, no device count, selected best mode.

**Strongest reading.** Selected modes on both substrates reach Qi ≈ 1.0e4 at high drive. The narrowing is in wording and conditions; the result itself stands. Rated Major because the rubric requires it of a headline claim that holds only in narrower form.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4d,e; paper: Sec. V; paper: Table II
- **Would settle it:** Qi with uncertainty for all cooled devices at stated phonon number.
- **Summary:** LNOS reaches 1.02e4 but the highest sapphire point is 9.98e3: about 1e4 at high drive, not above it on both substrates.

### C-04: Low-power loss and fluctuations

**Check.** Fig. 13 shows telegraph switching at below one phonon; TLS as the cause agrees with prior work.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 13; C-005
- **Summary:** Fig. 13 shows telegraph switching at below one phonon; TLS as the cause agrees with prior work.

### C-05: Coupling rates on cooling

**Claim (verbatim).** "γc/(2π) increasing from 54 kHz (119 kHz) to 117 kHz (509 kHz) for the LNOS (LiSa) devices in Fig. 4" (Sec. V)

**Internal evidence.** Reviewer reading of the rasterised insets. LNOS: full width of 1−|S11|² is 0.64 ± 0.06 MHz; minimum |S11| = 0.49, so for an undercoupled resonance γc/γ = (1−0.49)/2 = 0.25, γc/2π ≈ 160 to 170 kHz (two reviewer readings), γi/2π ≈ 480 to 500 kHz, Qi ≈ 1.0e4. With γc = 117 kHz and Qi = 1e4 the dip would be only about −4.2 dB. A fit phase cannot deepen the dip to −6 dB at γc/γ = 0.19. LiSa: depth −25 dB and width 1.1 to 1.3 MHz agree with 509 kHz within reading error.

**Literature.** None.

**Alternatives.** The inset may belong to a different drive power or a different normalisation from the one behind the quoted number.

**Standard practice.** P-16, P-17.

**Strongest reading.** γc rises roughly two- to four-fold on cooling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 4b,c
- **Would settle it:** The fit parameters (γc, γi, φ) and drive power of the two insets.
- **Summary:** The LNOS inset (dip −6.1 dB, width about 0.64 MHz) implies γc near 160 to 170 kHz, not 117 kHz; LiSa agrees within reading error.

### C-06: Cause of the coupling increase

**Claim (verbatim).** "we attribute the increased coupling to a difference in the microwave environment between the dilution refrigerator compared to the room-temperature measurement setup" (Sec. V, App. H)

**Internal evidence.** Fig. 14c shows γc nearly flat from 100 K to 4 K at 200 to 300 kHz, against 150 kHz at room temperature. The gap lies between the two setups.

**Literature.** None.

**Alternatives.** Standing waves or parasitic impedance of bond wires and PCB, calibration plane, frequency dependence of the background, or a change in the device; none is tested.

**Standard practice.** P-5, P-7.

**Strongest reading.** The change is not tied to superconductivity of the electrodes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 14c
- **Would settle it:** Measure one device at room temperature in the cryostat wiring, or de-embed with calibration standards.
- **Summary:** Fig. 14c excludes a sharp transition, but no measurement or model of the two environments tests the attribution.

### C-07: Near critical coupling

**Check.** The LiSa dip of about −25 dB shows near-critical coupling; LNOS remains undercoupled.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Summary:** The LiSa dip of about −25 dB shows near-critical coupling; LNOS remains undercoupled.

### C-08: Cryogenic material-loss limits

**Claim (verbatim).** "From literature we expect material loss to limit internal quality factor to Qmat ≈ 5 · 10^4 at low phonon numbers and Qmat ≈ 2 · 10^5 at high phonon numbers (App. G)" (Sec. V)

**Internal evidence.** App. G derives no 5e4 or 2e5 for this structure. It says 'reliable quantitative data on material loss in lithium niobate hybrid systems remains limited', gives low-excitation literature values 'down to Qi ∼ 10^4', and calls the high-power cryogenic regime 'radiation- and metal-loss-limited'. Table II has no entry above 1e5, and its [27] low-power entry is 7.0e3.

**Literature.** [27] (C-002, preprint): 2 GHz suspended resonators at 10 mK; its Fig. 3 shows about 1.4e5 with aluminium on the defect and about 2e5 with electrodes off it, at high drive; the authors suspect aluminium grain-boundary loss sets the former. [45] (C-006) reports LN SAW Qi of 2e3 to 12e3 across surface treatments.

**Alternatives.** The high-power figure may come from [27]'s off-defect devices, whose electrode layout differs from this one.

**Standard practice.** P-23, P-24.

**Strongest reading.** Literature supports high-drive values of order 1e5 in some LN devices; it does not fix 5e4 and 2e5 as material limits for this one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: App. G; C-002; C-006
- **Would settle it:** A stated source and scaling to 5 GHz and this electrode participation, or a measured control.
- **Summary:** App. G derives neither number; its own low-power benchmarks are near 1e4, not 5e4, and it names metal loss as a limit.

### C-09: Devices radiation limited

**Claim (verbatim).** "Our devices are therefore likely limited by radiation loss, either from design or fabrication disorder" (Sec. V)

**Internal evidence.** The argument is elimination: weak power dependence removes saturable TLS, C-08 removes material loss. Fig. 14b shows Qi still rising down to 4 K for another device (1e3 to 3e3), which is a material-like temperature dependence.

**Literature.** [27] (C-002, preprint): the authors suspect aluminium on the defect imposes an approximately temperature-independent limit, and see higher Q with electrodes off it. That limit is about 1.4e5 at 2 GHz (their Fig. 3), far above 1e4. Here the IDT covers every cell, with 12 to 20% of elastic energy in Al (App. G).

**Alternatives.** Aluminium loss in this film; non-saturable surface or interface loss from milling, transfer and annealing; TLS relaxation; radiation. None separated by measurement. At 12 to 20% participation, Al alone would set Qi = 1e4 if its cryogenic Q were 1.2e3 to 2e3. The authors could reply that [27]'s on-defect devices reach 1.4e5, so Al is not that lossy; the film, deposition, frequency and participation differ, so this lowers the odds without excluding it.

**Standard practice.** No control with electrode coverage, cavity length or metal varied (P-7, P-24).

**Strongest reading.** Saturable TLS loss is not dominant at high drive; radiation is one candidate, not established. 'Likely' is a hedge, and App. G also names metal loss, but Sec. VII drops it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-08
- **Basis:** paper: Sec. V; paper: Sec. VII; paper: App. G; C-002
- **Would settle it:** Qi against number of mirror cells or electrode periods (radiation, electrode), and a device with Nb or no electrode on the defect.
- **Summary:** Elimination rests on unsourced material limits; non-saturable electrode or surface loss is not excluded by any control.

### C-10: Temperature dependence

**Check.** Fig. 14c stays between about 200 and 300 kHz from 4 to 100 K on a log axis.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 14
- **Summary:** Fig. 14c stays between about 200 and 300 kHz from 4 to 100 K on a log axis.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06, C-09
- Registry changes made in this phase: none
