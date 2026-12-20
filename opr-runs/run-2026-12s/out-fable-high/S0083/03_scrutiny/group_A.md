# Group A: Platform and contacts

### A-01: On-chip sampling platform

**Check.** The Methods (pp. 11-12) describe the switch material, the laser, the pump and probe paths and the lock-in detection, and Fig. 1a shows the layout. This is an established technique [C-003 uses the same scheme on MoS2]. The geometry of the lines and the distance to the switch are not given (P-24), which matters for A-05, not for whether the platform was built.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The sampling scheme is described in the Methods and is a standard one; missing circuit details bear on A-05, not on this statement.

### A-02: Device fabrication

**Check.** The Methods give substrate, lithography, metals, thicknesses, rates and base pressure. Fig. 1a is consistent with them. The WSe2/Au comparison device of Fig. 2b is not described in the Methods, and no flake thickness is given for any device in Figs. 1 to 3 (P-15, P-19); both are taken up under C-03 and E-10.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fabrication of the MoS2 and MoSe2 devices is described in enough detail; the WSe2 device and all flake thicknesses for Figs. 1 to 3 are missing.

### A-03: Sub-picosecond temporal resolution

**Claim (verbatim).** "whose defect-assisted non-equilibrium carrier lifetime of <2 ps enables sub-picosecond temporal resolution [18]" (Results, p. 4)

**Internal evidence.** Asserted. No instrument response is shown and none is described. A switch lifetime of "<2 ps" does not by itself give a resolution below 1 ps. The traces argue for a slower response: in Fig. 1b the MoS2/Au trace climbs from 0.19 at -12 ps to its peak at 0 ps, and the MoSe2/Ag trace from 0.14 at -8 ps to its peak at 1.5 ps. The 10% to 90% rise above the pre-pulse level is about 8 to 9 ps and 6 to 7 ps (±2 ps); Figs. 2c and 3a show about 8 ps from onset to peak. The traces thus look like a system response of roughly 6 to 8 ps, unless the rise is a property of the sample.

**Literature.** A comparable circuit on MoS2 reports a resolution of about 1 ps and compares its fastest component with it [C-003]. Sub-picosecond resolution is therefore ambitious and needs to be shown.

**Alternatives.** The slow rise could be intrinsic to the sample. That reading conflicts with D-04, where carriers leave "prior to energy relaxation": a prompt mechanism measured with sub-picosecond resolution should rise in about a picosecond.

**Standard practice.** A measured response function, with the method used to obtain it (P-5, P-23). The claim needs this; nothing optional is involved.

**Strongest reading.** The switch material is fast enough in principle for picosecond sampling; the resolution actually reached is not shown, and the data suggest several picoseconds.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 1b; Fig. 2c; Fig. 3a; C-003
- **Would settle it:** the measured instrument response of the circuit (for example the transient from a source known to be faster than 1 ps), plotted with the data.
- **Summary:** No instrument response is shown; the plotted traces rise over about 6 to 9 ps, several times slower than the stated sub-picosecond resolution.

### A-04: Evaporated contacts are free of barriers and built-in fields

**Claim (verbatim).** "The thermally evaporated contacts ensure intimate metal-semiconductor interfaces with minimal interfacial defect states, thereby eliminating built-in electric fields and parasitic Schottky barrier effects." (Results, p. 4)

**Internal evidence.** Asserted. The paper shows no current-voltage curve, no contact resistance, no barrier height and no surface-potential map. Fig. 2a is a schematic. The only transport-like data are Fig. 3f, where the slow photocurrent is linear in bias over ±1 V; that shows the illuminated channel conducts symmetrically, not that the contact has no barrier. A zero-bias photocurrent of fixed sign (Fig. 3a-d) needs some asymmetry at the contact; a residual built-in field would provide it.

**Literature.** The two references cited with the Ohmic claim in the Introduction and Results do not support it. [C-012] (the paper's [20]) states that ideal junctions are rarely realized "because of the inevitable chemical disorder and Fermi-level pinning at typical metal–semiconductor interfaces", and obtains clean interfaces by laminating pre-formed metal films, not by evaporation. [C-011] (the paper's [12]) describes deposited Au on MoS2 as forming a hybridized interlayer in which "the hybridization causes a shift in the Schottky barrier through Fermi-level pinning", and reports "different Schottky junctions at the Au electrodes and MoS2 interface". [C-001] works with a Schottky barrier of 100 to 300 meV at metal-MoS2 junctions.

**Alternatives.** Simply that a barrier exists.

**Standard practice.** Contact type is shown by transport data (P-27): linear output curves at low temperature, a barrier height from temperature dependence, or a potential map. The claim needs one of these, because C-03, D-01 and D-02 start from it.

**Strongest reading.** Contacts were made by slow thermal evaporation; their electrical character is not documented.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 2a; C-011; C-012
- **Would settle it:** dark current-voltage curves of the same devices (two-probe and, if possible, four-probe) at room and low temperature, with the extracted barrier height.
- **Summary:** No transport data show the contacts are Ohmic or field-free, and the paper's own references [12] and [20] describe deposited metal contacts as pinned Schottky junctions.

### A-05: Parasitic delays eliminated, intrinsic response captured

**Claim (verbatim).** "by combining on-chip terahertz optoelectronic sampling with thermally evaporated Ohmic contacts, we eliminate external parasitic delays and directly capture the intrinsic interfacial photoresponse in unencapsulated TMDCs under zero bias" (Abstract)

**Internal evidence.** Shown: photocurrent transients at zero bias with a rise of several picoseconds and a decay of tens of picoseconds, on two devices (Fig. 1b), read out on-chip. That is far faster than any external amplifier chain, so the nanosecond delays of conventional read-out are indeed avoided. Not shown: that what is recorded is free of the circuit. The paper gives no instrument response (A-03), no line geometry, no distance between device and switch, no device resistance or capacitance (P-24), and "Deconvolution" (p. 4) is not described (P-8). The traces sit on a constant level of about 0.12 of the peak that is present before the pulse as well (Fig. 2b; P-25), which the paper does not mention.

**Literature.** On-chip sampling of MoS2 photocurrents is established and does resolve picosecond dynamics [C-003]; that work reports the resolution of its circuit and the line dimensions, and separates and assigns a long-lived offset.

**Alternatives.** (1) A local time constant of the device and its electrodes. A product of 48.5 ps needs, for illustration, 50 kΩ and 1 fF; neither quantity is reported, so this cannot be checked. Against it: Fig. 4c has the lifetime rising with flake thickness, while a thicker flake should be less resistive. Nothing else in the paper tests it. (2) The response of the sampling circuit itself, for the fast MoSe2 signal: a 14 ps decay recorded with a rise of 6 to 7 ps is not far above the apparent resolution. (3) The "Ohmic" premise is A-04.

**Standard practice.** The response function shown with the data (P-23); the circuit described (P-24); the baseline assigned (P-25). The word "intrinsic" needs the first two.

**Strongest reading.** Zero-bias photocurrent transients were recorded on-chip with a time resolution of a few picoseconds, without the nanosecond limits of external read-out. That the recorded shapes are intrinsic to the interface, and that the contacts are Ohmic, is not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; Fig. 2b; p. 4; pp. 11-12; C-003
- **Would settle it:** the instrument response and circuit description, the dark resistance of each device, and an account of the constant level under the pulse.
- **Summary:** Zero-bias picosecond transients are recorded on-chip, but no instrument response, circuit description or contact characterization backs the words "eliminate parasitic delays", "intrinsic" and "Ohmic".

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (B-03), A-04 (C-03, D-01), A-05
- Registry changes made in this phase: none
