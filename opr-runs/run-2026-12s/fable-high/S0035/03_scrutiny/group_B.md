# Group B: Open-gate switching and the headline quantities

### B-01: Forward blocking and snapback

**Claim (verbatim).** "… this multijunction architecture exhibits thyristor-like nonlinear switching, including forward blocking, abrupt snapback, …" (Abstract 3; Fig. 1d)

**Internal evidence.** Fig. 1d shows, under current sourcing, a high-voltage branch that rises to 184 ± 2 V at 15.5 ± 0.5 µA, then a fall in voltage to 5 ± 1 V by about 22 µA, then a steep low-voltage branch to 100 µA. The same S shape, at lower voltages and nanoampere currents, appears in Fig. 1g, 2a, 2c, 2f, 2h, 3a and 4b, and the box plots carry 6 to 20 points each. The shape is therefore reproduced many times in this paper. "Abrupt" describes voltage against current: the fall takes place over a finite current interval (about 15 to 22 µA in Fig. 1d), as it must under current control.

**Literature.** An S-shaped voltage-current curve of this kind is what a thyristor gives [C-004]. The same source shows it is not unique to four-layer junction devices; that bears on G-01, not on this observation.

**Alternatives.** An instrument artefact (compliance or range switching of the source) could make a single trace fold back; the repetition across conditions, the smooth dependence on gate, temperature and light, and the constant snapback current argue against that.

**Standard practice.** A representative trace plus statistics is what the paper gives (P-13). The identity of the device behind each panel is not stated (P-20), which matters for the quantities, not for the existence of the effect.

**Strongest reading.** The claim as written: the devices show a blocking branch followed by a current-controlled fall in voltage to a conducting branch.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d, 1g, 2a, 2c, 2f, 2h, 3a, 4b, 2d
- **Summary:** A blocking branch followed by snapback to a low-voltage branch is shown in Fig. 1d and reproduced in seven further panels and the statistics.

### B-02: Forward-blocking voltage of about 183 V

**Claim (verbatim).** "The device exhibits a forward-blocking voltage of ~183 V …" (Abstract 4; p. 4; Fig. 1d)

**Internal evidence.** Read from Fig. 1d, the turning point is at 184 ± 2 V, in agreement with the text. The text calls it "~183V (maximum)". It is one trace from one device. The statistics at CG = 0 V in Fig. 2d have a median of 68 V and a range of 45 to 86 V over about 20 points, so the device of Fig. 1d lies at more than twice the highest of them and is not among them. Its snapback current, 15.5 µA, is about a thousand times that of the other panels (5 to 30 nA). No repeat sweep of this device is shown, and whether it survived is not stated. The value is within what the stated instruments can source.

**Literature.** None cited for comparison in the main text.

**Alternatives.** An outlying device with a different geometry or a degraded junction would give an outlying voltage. The inset shows a device with four electrodes, of which three are labelled; nothing says the other devices share this layout.

**Standard practice.** Reporting the best device is common, provided it is labelled as the maximum and the distribution is shown (P-22). The paper does both, in the text and Fig. 2d, though not in the abstract.

**Strongest reading.** One device reached about 183 V before snapback in one sweep; that is the claim as the abstract words it ("The device exhibits").

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, p. 4, Fig. 2d
- **Summary:** Fig. 1d shows breakover at 184 ± 2 V for one device, stated as the maximum; the other devices at CG = 0 V span 45 to 86 V.

### B-03: Forward-voltage drop of 175 V

**Claim (verbatim).** "… a sharp forward-voltage drop of 175 V …" (Abstract 5; Fig. 1d)

**Internal evidence.** In Fig. 1d the voltage falls from 184 ± 2 V to 5 ± 1 V at the foot of the conducting branch, a drop of 179 ± 3 V; taking the voltage a little further up the branch (about 8 V) gives the stated 175 V. The value belongs to the same single trace as B-02, and the caveats there apply. For the other devices the drop at CG = 0 V is 19 to 66 V (Fig. 2d).

**Literature.** Not applicable.

**Alternatives.** As for B-02.

**Standard practice.** How ΔV is defined (to which point of the conducting branch) is not stated (P-2); the difference this makes is a few volts.

**Strongest reading.** The claim as written, for the device of Fig. 1d.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, Fig. 2d
- **Summary:** The trace of Fig. 1d falls by 175 to 180 V at snapback; the value is from the same single device as B-02.

### B-04: "Such thyristors show VBO = 183 V and ΔV = 175 V"

**Claim (verbatim).** "Such 2D LHS-based thyristors show VBO=183V and ΔV=175V under open-gate conditions." (Conclusion, p. 10)

**Internal evidence.** The plural generalises the single device of Fig. 1d. The paper's own statistics at CG = 0 V give VBO of 45 to 86 V (median 68 V) and ΔV of 19 to 66 V (median 46 V) (Fig. 2d), and the text on p. 4 calls 183 V the "maximum". The paper also uses "open gate" and "CG=0V" for the same data (p. 5), so the two sets cannot be told apart by gate condition.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** A conclusion should carry the typical value and its spread with the best value (P-14, P-22).

**Strongest reading.** One device showed these values; the typical device at CG = 0 V breaks over near 68 V and drops about 46 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, p. 10, Fig. 1d, Fig. 2d
- **Would settle it:** Stating the median and range from Fig. 2d beside the maximum, and saying how many devices reached above 100 V.
- **Summary:** The conclusion presents the single maximum device as typical; the paper's statistics give a median VBO of 68 V and ΔV of 46 V.

### B-05: Critical electric field of about 1 MV/cm

**Claim (verbatim).** "The critical electric field (ECritical=VBO/WDepletion) is estimated to be ~ 1MV/cm (WDepletion: space charge region J2) for the device at CG=0V." (p. 5; Abstract 4)

**Internal evidence.** With the paper's own inputs the quotient is 183 V / 1 µm = 1.83 MV/cm, not about 1 MV/cm. Which VBO was used is not stated and neither input has an uncertainty. The width is a KPFM estimate that is not shown (A-06), taken without bias as far as the text says.

**Literature.** For a two-dimensional junction, "WD has a linear dependence on both ∆V and ε" [C-003]. A width of 1 µm at a built-in potential of at most about 1.6 V (the larger band-gap energy, C-002) becomes about 1 µm × 183/1.6 ≈ 110 µm at 183 V; even the square-root law of a bulk junction gives about 11 µm. The anode-to-cathode spacing read from the inset of Fig. 1d is 15 ± 3 µm.

**Alternatives.** If the depleted region at breakover spans the inner bands, the mean field is of order 183 V / 15 µm ≈ 0.12 MV/cm, and breakover could be set by the depletion region reaching the next junction, not by a critical field. This estimate ignores screening by the silicon substrate, whose bias is not stated.

**Standard practice.** A field needs the length over which the voltage falls at the operating bias (P-29, P-4).

**Strongest reading.** One device sustained 183 V laterally over a channel about 15 µm long; the field inside J2 at breakover is not determined.

Not headline: a quotient of B-02 and A-06 on which no other statement depends.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 1d inset; C-003; C-002
- **Would settle it:** Potential profiles of J2 under reverse bias up to breakover, with the substrate bias stated.
- **Summary:** The paper's inputs give 1.8 MV/cm, not 1, and a zero-bias depletion width is not the length over which 183 V falls in a 2D junction.

### B-06: "Ultralow holding voltage"

**Claim (verbatim).** "… a pronounced current surge and ultralow holding voltage." (Abstract 5)

**Internal evidence.** No benchmark for "ultralow" is given. The holding or on-state voltages in the paper are 5 ± 1 V (Fig. 1d), 17 to 28 V with a median of 23 V at CG = 0 V (Fig. 2d), 19.1 V (Fig. 2a, CG = 0 V), 32.3 V (Fig. 4b, dark), and 1.5 to 3.7 V only in Fig. 1g (21 °C), 2c and 2h. Relative to the breakover voltage the holding voltage is a third at the median (23 V against 68 V).

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** A ranking word needs a comparison value (P-14). Two forward-biased junctions of these materials cannot drop more than about 3 V (C-09), so most of the on-state voltages reported are high, not low, for the mechanism claimed.

**Strongest reading.** In the device of Fig. 1d the on-state voltage is small compared with its 183 V breakover.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d, 2a, 2d, 4b
- **Would settle it:** A stated benchmark, and the holding voltage given as a distribution across devices.
- **Summary:** "Ultralow" has no benchmark, and the paper's own median holding voltage at CG = 0 V is 23 V.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
