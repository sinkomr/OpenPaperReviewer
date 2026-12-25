# Phase 3: Group D, Three-arc device

### D-01: Three, two, three arcs

**Check.** Fig. 3b-d at 600 dpi: IMVS has no feature near 13 kHz while IS has its dominant arc there, and IMPS has an inverted arc near 20 kHz. The IS "200 kHz" feature is a shoulder, not a maximum.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Directly visible.

### D-02: The mid-frequency process is a transport limitation

**Claim (verbatim).** "The additional intermediate-frequency process in IS is therefore a transport limitation."

**Internal evidence.** A 30.7 Ω cm² arc, the largest in IS, has no counterpart in IMVS (first arc a clean semicircle) and is inverted in IMPS. The reconstructed IMPS (Fig. 3d) matches. The series RC fit follows all three; the circuit gives IMPS −Q″ ≈ −1.76 % at 21 kHz (recomputed; agrees).

**Literature.** Ref. 18 reports contact-related impedance in perovskite cells (abstract) [C-006].

**Alternatives.** A series element of any origin (contact, interface charge transfer, electrode or wiring) gives the same signature; the paper says the location and nature are not determined. A recombination element cannot give an inverted IMPS arc with no IMVS arc in this circuit.

**Standard practice.** One device (P-9); competing topologies not fitted (P-11). The size of Rtr is a separate question (D-03).

**Strongest reading.** An extra series-path RC process exists in this device at the measurement condition.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b-e; SI S1
- **Summary:** Absent in IMVS and inverted in IMPS: the signature of a series element.

### D-03: Transport limitation and the lower FF

**Claim (verbatim).** "The additional transport limitation, which may arise from charge transport through a selective layer or charge transfer at an interface, is consistent with the lower FF of this device"

**Internal evidence.** A series element is seen only in the lower-FF device (D-02), so the direction agrees. The magnitude is not tested. The DC limit of the fitted circuit is RS + Rtr + Rrec ≈ 56 Ω cm², against a JV slope at Voc of about 7 ± 1 Ω cm² (Fig. 3a). The FF gap to the two-arc cell (72.8 against 80.8 %) corresponds to roughly 5 Ω cm². The JV curve was taken under AM1.5G at 104.3 mW cm⁻², the spectra under 37.83 mW cm⁻² blue light (p. 23), so the two need not agree: Rtr scaled as 1/current to Jsc would be about 6-18 Ω cm². RS = 17.3 Ω cm² alone still exceeds the JV slope (milder in the other two cells: 5.5 against 3, 5.4 against 4), which the paper does not discuss.

**Literature.** Linear response: the small-signal DC resistance equals the local JV slope only for the same device state and illumination.

**Alternatives.** Light-dependent RS or Rtr, or a change in the device between JV and spectroscopy.

**Standard practice.** JV under the spectroscopy light, or spectra under 1 sun (P-13).

**Strongest reading.** A series process in this device is qualitatively compatible with its lower FF; how much of the FF loss it explains is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Table S1; Experimental Section p. 23
- **Would settle it:** Measure JV under the same LED on the same day and compare dV/dJ at Voc with RS + Rtr + Rrec.
- **Summary:** Direction agrees; the size is not compared, and RS alone exceeds the JV slope.

### D-04: Lower Rrec means more interfacial recombination

**Claim (verbatim).** "The lower 𝑅𝑟𝑒𝑐 and 𝑅𝑖𝑜𝑛 are consistent with increased interfacial recombination associated with the absence of the passivation interlayer [36], resulting in a lower VOC."

**Internal evidence.** Rrec 8.2 against 14.0 Ω cm² and Rion 19.3 against 22.3 were measured at 37.83 and 14.18 mW cm⁻². Per unit incident flux, Rrec×Φ is 116 against 74.5 (arbitrary units from mW/cm² ÷ 2.666 V × Ω cm²) and Rion×Φ 274 against 119: the ordering reverses. Using the fitted internal currents, Rrec×j_ph is 39 against 53 mV, which relies on the ηsep questioned in F-01. At open circuit R = n kT/(qJ) for a diode, independent of the recombination prefactor J0, so a smaller R at matched J indicates a smaller n, not more recombination.

**Literature.** Pockett et al. [C-007] used recombination resistance against light intensity to obtain ideality factors. Ref. 36 [C-003] concerns passivation and mobile ions, not these resistances.

**Alternatives.** The difference follows from the 2.7-fold higher intensity; the devices also differ in area and Cu thickness.

**Standard practice.** Comparison at matched photocurrent (P-12).

**Strongest reading.** Voc is lower in the unpassivated cell, and passivation commonly reduces recombination; these resistances do not show it. Neither the abstract nor §4 draws this cross-device comparison, so no conclusion changes if the sentence is dropped.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1; Experimental Section p. 23; C-007
- **Would settle it:** Measure both devices at the same absorbed flux, or give Rrec against intensity.
- **Summary:** Resistances compared across unequal light intensities.

### D-05: Contact optimization may avoid it

**Check.** One device each, differing in passivation, Cu thickness, area and intensity of measurement. The hedge "may" is appropriate, but which change matters is unknown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs 2, 3; Experimental Section
- **Would settle it:** Vary passivation and Cu thickness separately on several devices.
- **Summary:** A single pair suggests an association with the contact stack, not which change removes the process.

### D-06: Fit of the three-arc data

**Check.** Fig. 3b-d: lines follow all arcs including the inverted IMPS arc; recomputed circuit agrees. The low-frequency arc is small and truncated at 1 Hz (τion 36 ± 33 ms).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plotted fit follows the data.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
