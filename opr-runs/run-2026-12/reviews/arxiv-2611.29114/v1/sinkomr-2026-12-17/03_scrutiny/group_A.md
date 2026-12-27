# Group A: Platform hardware

### A-01: Orange cryostat base temperature

**Check.** An ILL-type "Orange" cryostat with a base temperature of about 1.5 K is standard at neutron facilities; the 1.6 K here is the authors' stated figure "without laser excitation", with no measured cooling curve or sample thermometry. A search summary of an ORNL instrument page gave 1.5 K for the Orange cryostat, but that page could not be opened in this run, so it is recorded as unverified [C-008]. The statement is a no-load specification and says nothing about the sample under 1 to 3 W of light; that gap is taken up under F-03 and D-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A standard no-load base temperature, stated as such; the source for the typical value could not be opened.

### A-02: Seven-fibre bundle

**Check.** Fig. 1 and the Fig. 2A insets show a stick with fibres and a bundle end face; the 1+6 arrangement and the centre-fibre pump are described, not measured. The description is a construction and is plausible; there is no transmission or low-temperature performance of the fibres. A description of how the stick was built is what a short instrument paper offers; the performance is taken up under A-05 and F-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The construction is described and pictured; no performance data, which this claim does not assert.

### A-03: Collimated beam waist

**Check.** The "waist-size of 2.5 mm" is a design value; no beam profile, no statement whether 2.5 mm is radius or diameter, and no sample size to compare with. For 3 W the mean irradiance over a 2.5 mm radius disc is about 15 W/cm² (3 W / 0.196 cm²), or about 61 W/cm² (3 W / 0.049 cm²) if 2.5 mm is the full diameter; the peak of a Gaussian beam is about twice these means, so the distinction is large for heating. The value is an ordinary specification of a collimator and nothing in the paper conflicts with it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** A specification of the collimator, not measured; whether 2.5 mm is a radius or a diameter is not stated.

### A-04: Diode wavelengths and resonance

**Check.** Wavelengths of 940 nm and 975 nm lie in the Yb3+ 2F7/2 to 2F5/2 absorption band, and 940 nm is the usual pump line for Yb:YAG and a 975-980 nm line for Yb perovskites; this agrees with search summaries of the literature but none of those sources could be opened here, so it is recollection and is recorded at Low confidence. The sentence is about the Yb-Al-O test materials; the data in Fig. 2 are on YbFeO3, which also contains Fe3+, and the paper gives neither the wavelength used there nor an absorption spectrum (taken up under F-03 and D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Standard Yb3+ pump wavelengths for the Yb-Al-O materials named; not checked against an opened source.

### A-05: Backscatter pickup fibres

**Internal evidence.** The text says six fibres carry backscattered light to "an NIR spectrometer or highbandwidth photodiode" and that the optical signal "can be logged with experiment metadata". Fig. 1 draws a spectrometer. No optical spectrum or time trace is shown anywhere in the paper, so the statement is a capability asserted without a demonstration; the wording "can be" leaves it as a capability, not a result.

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** A capability claim for a diagnostic is normally accompanied by one example trace (P-9, P-12).

**Strongest reading.** The platform is built with six return fibres and a spectrometer position in the schematic.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.A p. 2, Fig. 1, Fig. 2 (no optical data)
- **Would settle it:** one backscatter spectrum or photodiode trace recorded during a Fig. 2D-type cycle, shown with the neutron frame timing.
- **Summary:** The optical-diagnostic capability is described and drawn, but no optical signal is shown.

### A-06: Diode modulation

**Check.** A current-driven, temperature-controlled diode with 100 kHz modulation bandwidth is a routine component specification; the paper's later pulses are milliseconds to tens of milliseconds apart, so 100 kHz bandwidth is far more than needed. No pulse shape is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A routine component specification, plausible for the use made of it.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-04, A-06 (F-01, F-03), A-05 (none)
- Registry changes made in this phase: none
