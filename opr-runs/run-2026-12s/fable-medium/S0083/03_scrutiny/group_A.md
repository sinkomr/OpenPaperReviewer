# Group A: Platform, devices and method

### A-01: Ohmic contacts by thermal evaporation

**Claim (verbatim).** "source and drain electrodes deposited via vacuum thermal evaporation to establish high-quality Ohmic interfaces (Ni/Au for MoS2 and Ag for MoSe2) [12, 16]" (Results, p. 4)

**Internal evidence.** The Methods give the metals, thicknesses, base pressure and deposition rates (p. 11). No current-voltage curve, contact resistance, temperature dependence or barrier height is shown for any device. The only electrical datum that bears on it is Fig. 3f, where the slow photocurrent component is linear in bias between −1 V and +1 V; that is a photocurrent amplitude from a fit, not a dark current-voltage curve, and a linear photoconductive response does not by itself establish a barrier-free contact.

**Literature.** The paper cites [12] and [16], which were not opened. The paper's own ref. [20] (C-003, abstract read) states that typical metal-semiconductor interfaces show "inevitable chemical disorder and Fermi-level pinning"; it reports ideal behaviour for metal films laminated onto the semiconductor, which is a different process from the evaporation used here.

**Alternatives.** A contact with a finite Schottky barrier and a built-in field, which nothing in the paper excludes.

**Standard practice.** Contact type is normally shown by output curves, preferably against temperature (P-30). The claim needs this; it is not optional, because C-03 and D-01 rest on the absence of a barrier.

**Strongest reading.** Contacts were evaporated under the stated conditions. Whether they are Ohmic is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Results p. 4 and Methods p. 11, no current-voltage data in any figure; C-003
- **Would settle it:** dark current-voltage curves of the measured devices at several temperatures, with the extracted barrier height or contact resistance.
- **Summary:** Ohmic character is asserted; no current-voltage or barrier measurement is shown for any device.

### A-02: No built-in fields at the evaporated contacts

**Claim (verbatim).** "The thermally evaporated contacts ensure intimate metal-semiconductor interfaces with minimal interfacial defect states, thereby eliminating built-in electric fields and parasitic Schottky barrier effects." (Results, p. 4)

**Internal evidence.** Asserted. No interface characterisation is shown. The device gives a photocurrent of fixed sign at zero bias (Fig. 1b, Fig. 3e), which requires some asymmetry at the illuminated contact; the paper attributes it to a temperature gradient, but a built-in field would give the same sign rule.

**Literature.** C-003 (the paper's ref. [20], abstract) describes disorder and Fermi-level pinning as the usual state of metal-semiconductor interfaces and reports their absence only for laminated metal films. The abstract does not name evaporation, so it does not contradict the claim outright; it does not support it.

**Alternatives.** Residual band bending at the contact, giving a photovoltaic current at zero bias. Not excluded (see D-01).

**Standard practice.** P-30, P-7: a statement that a field is absent needs a measurement that would detect it, for example the photocurrent sign and size against gate voltage, or scanning photovoltage maps.

**Strongest reading.** None beyond A-01: the interface quality is not measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Results p. 4, asserted without data; C-003
- **Would settle it:** gate-dependent zero-bias photocurrent together with the dark transfer and output curves of the same device.
- **Summary:** Absence of built-in fields is asserted without interface or transport data; the paper's own ref. [20] describes pinning as typical.

### A-03: Sub-picosecond resolution of the sampling circuit

**Claim (verbatim).** "The on-chip readout circuit incorporates a 2-μm-thick MBE-grown LT-GaAs layer, whose defect-assisted non-equilibrium carrier lifetime of <2 ps enables sub-picosecond temporal resolution [18]." (Results, p. 4)

**Internal evidence.** No instrument response is shown. A switch with a carrier lifetime "<2 ps" gives a sampling window of that order, which is not sub-picosecond on the paper's own number. The traces in Fig. 1b rise from 10% to 90% in about 7 ± 2 ps (MoS2/Au) and 5 ± 2 ps (MoSe2/Ag), read from the 300 dpi crop. Either the response of the circuit or the device sets this rise; the paper does not say which.

**Literature.** [18] was not opened; the technique is standard.

**Alternatives.** Dispersion of the transmission line, the device capacitance, or the switch lifetime could each set a resolution of a few picoseconds.

**Standard practice.** P-5, P-22: a measured response, for example from a second LT-GaAs switch as source. For decay times of 14 to 70 ps the difference between sub-picosecond and few-picosecond resolution changes little, so the gap is a caveat.

**Strongest reading.** The circuit resolves features on the scale of a few picoseconds, as the rise in Fig. 1b shows.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Results p. 4; Fig. 1b (rise of 5 to 7 ps)
- **Would settle it:** the measured instrument response of the sampling circuit.
- **Summary:** No instrument response is shown; the stated switch lifetime (<2 ps) and the 5 to 7 ps rise in Fig. 1b do not show sub-picosecond resolution.

### A-04: Parasitic delays removed, intrinsic response captured

**Claim (verbatim).** "we eliminate external parasitic delays and directly capture the intrinsic interfacial photoresponse in unencapsulated TMDCs under zero bias" (Abstract)

**Internal evidence.** The method samples the current on chip with a photoconductive switch (Fig. 1a, Methods p. 11), which in principle removes the bandwidth limit of external cables and amplifiers. Fig. 1b shows transients at zero bias with a rise of 5 to 7 ps and decays of tens of picoseconds, so the readout is fast enough to see them. That part stands. What is not shown is that the measured decay is intrinsic to the interface. The device's own resistance and capacitance are not given, and no instrument response is shown (A-03). Order of magnitude: a contact or channel resistance of 10 kΩ with a pad capacitance of 5 fF gives RC = 10⁴ Ω × 5 × 10⁻¹⁵ F = 50 ps, the size of the reported lifetimes; both values are assumptions, and the result scales linearly with each. The paper gives no number that would exclude this. The dependence of the decay on thickness (Fig. 4c) and material is at least as easily a property of the device (resistance changes with thickness and metal) as of the interface.

**Literature.** C-001 (the paper's ref. [7], full text) addresses this point for its own devices, stating that "the device intrinsic resistances and capacitances are not expected to fundamentally limit the device speed"; the present paper makes no comparable estimate.

**Alternatives.** A device RC time; a carrier-lifetime-limited response (D-02). The first is not addressed; the second is discussed under D-02.

**Standard practice.** P-22, P-5. The claim needs either the device RC estimate or a reference measurement.

**Strongest reading.** On-chip sampling at zero bias resolves photocurrent transients with a rise of a few picoseconds and decays of 14 to 70 ps, free of the limits of an external readout. That these decays are free of the device's own circuit response is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, 1b; Methods p. 11 (no device resistance, capacitance or instrument response given); C-001
- **Would settle it:** the instrument response, and the device resistance and capacitance, measured or estimated, for each device.
- **Summary:** External readout limits are removed, but no instrument response or device RC estimate shows that the tens-of-picosecond decay is intrinsic.

### A-05: Laser source for the sampling experiment

**Check.** A routine statement of the source (680 nm, about 100 fs, 80 MHz), consistent with the Fig. 1 caption (680 nm, 1 mW). Nothing depends on values finer than those given. Note for D-02 and P-25: the pump spot size is not stated; if the focus were diffraction limited (about 0.7 µm for NA 0.5), 1 mW at 80 MHz is 12.5 pJ per pulse and a fluence of order 1 mJ/cm².

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Routine description of the source, consistent between Methods and the Fig. 1 caption.

### A-06: Laser source for the pump-probe experiment

**Check.** A routine statement, consistent with the Fig. 4 caption (pump 400 nm, probe 680 nm). Note for E-05: the pump photon energy here (3.1 eV) differs from that of the photocurrent experiment (1.82 eV), and absolute fluences are not given (P-29).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Routine description of the source, consistent with the Fig. 4 caption.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02 (C-03, D-01), A-03, A-04 (B-03)
- Registry changes made in this phase: none
