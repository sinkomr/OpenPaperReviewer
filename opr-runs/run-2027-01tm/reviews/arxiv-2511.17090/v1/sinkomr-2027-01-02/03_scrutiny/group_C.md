# Phase 3: Group C

### C-01: Pinched hysteresis loop

**Claim (verbatim).** "A clear pinched hysteresis loop is observed between the down- and up-sweeps (black and red, respectively)." (p. 8)

**Internal evidence.** Fig. 3a shows two branches that coincide at the origin within the line width, with distinct slopes there (inset ≈ 160 and ≈ 8 kΩ). The voltage is that between two side probes (5 and 4), not across the driven terminals, and the gate is tied to the driven terminal.

**Literature.** The two-terminal use of a floating-gate transistor as a memristive element is established (Ziegler et al. [C-011]). Chua [C-012] defines a memristor as a two-terminal device with a pinched loop under periodic drive.

**Alternatives.** Gate-charge hysteresis is the stated mechanism and is an ordinary one. Because probe voltage and terminal current vanish together, the crossing at the origin is expected for any passive device.

**Standard practice.** Loops at several sweep rates and repeated cycles would normally be shown (P-15, P-10); the two-terminal V–I would show the element as defined. These are notes, not needed for the observation.

**Strongest reading.** A reproducible-looking, history-dependent V45–I loop pinched at the origin in one sweep.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a; C-011; C-012
- **Summary:** The loop is plainly shown; it is a four-probe characteristic from one sweep.

### C-02: Carrier types in the p/n region

**Check.** Fig. 3a labels the region from about -2.8 to -0.9 µA 'p/n' with p in black (down-sweep) and n in red (up-sweep). The text gives the opposite example: p-type for the up-sweep and n-type for the down-sweep. No labelled region has that combination at negative current; at positive current 'gap/n' has n for the up-sweep.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 8; Fig. 3a
- **Would settle it:** Swap 'up' and 'down' in the sentence.
- **Summary:** The text's example reverses the assignment in the figure.

### C-03: Carrier-type assignment of the regions

**Claim (verbatim).** "The color-coded boxes provide the regions with different combinations of carrier types responsible for transport dependent on the sweeping direction" (p. 10)

**Internal evidence.** Regions are assigned from the position relative to the resistance peak. No Hall measurement is shown in memristor mode; the box boundaries have no stated criterion. The figure also labels one region 'p/gap' where the caption and text speak of 'gap/p'.

**Literature.** Consistent with the gate polarity behaviour of Fig. 2 and the usual reading [C-001].

**Alternatives.** Two-carrier conduction near the gap of an inverted structure, so that a region is not of one type; not addressed.

**Standard practice.** Hall voltage under the same sweep would verify types (optional).

**Strongest reading.** The assignment is a reasonable schematic reading, not a measurement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** Hall resistance along both sweep branches.
- **Summary:** Carrier types and boundaries are inferred, not measured.

### C-04: Negative differential resistance

**Check.** Fig. 3a shows voltage falling in magnitude with increasing |I| in the two marked intervals, and Fig. 4a a similar feature. No mechanism is claimed in this sentence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** NDR intervals are visible in the traces.

### C-05: Tunable synaptic weight

**Claim (verbatim).** "… tuned by modulating the charge carrier density and mobility via the bias voltage, effectively enabling a variable conductance analogous to a tunable synaptic weight" (p. 9)

**Internal evidence.** The conductance varies along the sweep. No programming pulse, no set of retained levels and no read after the bias is removed are shown; carrier density and mobility are not measured.

**Literature.** Prior work on edge-state devices demonstrates weights as many retained levels after gate pulses (Chen et al. [C-003]).

**Alternatives.** A conductance that follows the instantaneous gate voltage is ordinary field-effect behaviour and stores nothing.

**Standard practice.** A synaptic weight needs a value that is set and then held (P-14).

**Strongest reading.** The bulk conductance depends on bias and sweep history.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a; C-003
- **Would settle it:** Pulse programming followed by reads over time.
- **Summary:** Bias dependence is shown; a stored, adjustable weight is not.

### C-06: Stable, robust high-resistance state

**Claim (verbatim).** "This regime exhibits a stable resistance value representing a robust state, comparable to a fixed synaptic weight." (p. 9)

**Internal evidence.** No repeated sweep, time trace or second cool-down is shown. In the large device the zero-bias high-state value changes continuously with back-gate voltage and amplitude (Fig. 4c: 13 to 170 kΩ), and at fixed settings it is a peak in bias, not a plateau.

**Literature.** Ref. 30 [C-001] shows that resistance in the gap depends on the gate-sweep history (gate training), which argues against assuming a fixed value.

**Alternatives.** The state may drift or relax with trapped charge; not excluded.

**Standard practice.** Stability is shown by retention and cycle-to-cycle data (P-10, P-14).

**Strongest reading.** One sweep shows a high-resistance region.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c; p. 9; C-001
- **Would settle it:** Resistance of the state against time and over many cycles.
- **Summary:** Stability and robustness are asserted with no time or repeat data.

### C-07: Large device not fully coherent

**Check.** Gap peak resistances of 34 to 230 kΩ (Fig. 2c) are about 3 to 18 times h/2e2 = 12.9 kΩ, so the large device is not ballistic. This agrees with ref. 30's λ of a few µm [C-001] and with similar samples [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2c, 4c; C-001; C-007
- **Summary:** The paper's values and outside work agree.

### C-08: Fig. 4a current scale

**Claim (verbatim).** "Zoom-in of the voltage-current characteristics for back-gate voltages of -2 V (red) and -8 V (black)" (p. 12)

**Internal evidence.** Slopes measured on Fig. 4a at 500 dpi: -8 V down ≈ 0.125 V / 0.077 µA ≈ 1.6 MΩ; -8 V up ≈ 0.09 MΩ; -2 V down ≈ 0.12 MΩ. Fig. 4c gives at the same voltages ≈ 170 kΩ, 7.5 kΩ and 13 kΩ, and the Fig. 3a inset (-10 V) ≈ 160 and 8 kΩ on a current axis of the same ±0.2 µA. Fig. 4a is about ten times steeper throughout (9 to 12).

**Literature.** Not applicable.

**Alternatives.** A mislabelled current axis (±2 µA meant) or rescaled data would produce this; so would an error in Fig. 4c and the Fig. 3a inset, which agree with each other and with the Fig. 3a main panel. The paper does not settle it.

**Standard practice.** One quantity should have one value across panels (P-9).

**Strongest reading.** The qualitative contrast (steep down-sweep at -8 V) stands; the numbers that can be read from Fig. 4a do not agree with the rest of the paper.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a; Fig. 4c; Fig. 3a inset
- **Would settle it:** The raw V–I data behind Fig. 4a.
- **Summary:** Slopes in Fig. 4a are about ten times the differential resistances plotted in Fig. 4c for the same settings.

### C-09: Similar slopes at VBG = -2 V

**Claim (verbatim).** "At VBG = -2 V, the slope of the voltage-current characteristics is almost flat and similar for both sweep directions" (p. 11)

**Internal evidence.** Fig. 4c at -2 V, ±10 V: High ≈ 13 kΩ, Low ≈ 2.5 kΩ; Fig. 4d: ratio ≈ 6. In Fig. 4a itself the two red branches have slopes differing by about a factor of 10 at the origin. The sentence and the following 'small difference in resistances' do not fit these values. The same passage names the traces black and blue, while the legend has red and black.

**Literature.** Not applicable.

**Alternatives.** The sentence may refer to a smaller bias amplitude; none is stated.

**Standard practice.** Text and figures should agree (P-9).

**Strongest reading.** Both slopes at -2 V are small compared with the -8 V down-sweep slope.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a; Fig. 4c; Fig. 4d
- **Would settle it:** State the amplitude of Fig. 4a, or correct the sentence.
- **Summary:** At -2 V the two directions differ by a factor of about six in the paper's own panels.

### C-10: Peak position near zero bias at -8 V

**Check.** Fig. 4b shows the peak position reaching 0 V between about -8.4 and -8 V, in 0.1 V steps. The extraction procedure is not described (P-6).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Plotted positions cross zero near -8 V.

### C-11: Maximum ratio 22.5

**Check.** Fig. 4c at about -8 V gives 170 kΩ / 7.5 kΩ ≈ 23, consistent with Fig. 4d. The value comes from one device with no repeat or uncertainty (P-2, P-10), and no conclusion rests on its precision.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The ratio is consistent between panels.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (E-01, E-02, E-05)
- Registry changes made in this phase: splits or merges, or none: none
