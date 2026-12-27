# Group E: Mechanism

### E-01: No measurement shows a piezoelectric

**Claim (verbatim).** "the device produces a hybrid output: the piezoelectric response of the strained BaTiO3 is supplemented by a triboelectric contribution from contact electrification." (Abstract)

**Internal evidence.** No poling step is described. A dispersion of randomly oriented, unpoled ferroelectric grains has no net piezoelectric coefficient to first order, since domain and grain orientations cancel. The paper speaks of 'an already oriented polarization' without saying what oriented it. No PDMS-only device, poled/unpoled comparison, reversed-lead test or separated-mode measurement.

**Literature.** Suo et al. varied poling and measured hybrid, triboelectric and piezoelectric modes separately [C-004]; Yan and Jeong examined aligned and poled BaTiO3 nanofibre composites [C-003].

**Alternatives.** Triboelectric and electrostatic induction, flexoelectricity, trapped charge or cable motion can each give impact-synchronous pulses of volts.

**Standard practice.** P-5, P-15.

**Strongest reading.** The device gives a voltage under impact; its mechanism is undetermined.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Experimental, devices (no poling step); paper: Fig. 7b; C-004
- **Would settle it:** PDMS-only control; same devices before and after poling in both directions, where a piezoelectric signal must reverse; a no-gap clamped measurement.
- **Summary:** No measurement shows a piezoelectric channel.

### E-02: Subtracting powers of different devices does not separate

**Claim (verbatim).** "this value approximates the non-piezoelectric contribution, which is only ~11% of the heterostructure power." (Results, device)

**Internal evidence.** 2.78/24.31 = 11.4%. Signals add as voltages, not powers. If the HFO load voltage (1.91 V) is taken as an in-phase non-piezoelectric part of the 5.66 V, the remainder alone gives 3.75²/(4.7e6 × 0.28) = 10.7 µW/cm3, so removing the non-piezoelectric part would cost 56%, not 11%. Both figures assume HFO reproduces the other device's tribo-electret response, which is untested.

**Literature.** No outside source needed.

**Alternatives.** Filler-dependent permittivity, roughness and trap states change the triboelectric output.

**Standard practice.** P-5, P-15.

**Strongest reading.** The HFO device, assumed non-piezoelectric, gives 2.78 µW/cm3.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: Fig. 7c
- **Would settle it:** Same as E-01.
- **Summary:** Subtracting powers of different devices does not separate channels.

### E-03: Neither the distortion nor an electromechanical origin of the gain is

**Claim (verbatim).** "These results link interface-driven lattice distortion to improved electromechanical output" (Abstract)

**Internal evidence.** The link needs an interfacial distortion (B-01), its effect on polarization (C-03) and a piezoelectric output (E-01); none is shown. No series varies interface density or strain.

**Literature.** No outside source needed.

**Alternatives.** Fibre diameter, morphology, permittivity and surface charging differ between the devices.

**Standard practice.** P-8, P-9.

**Strongest reading.** The two-phase filler device gave a larger output in one test.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-01, C-03, E-01
- **Basis:** paper: Results, XRD; paper: Fig. 6; paper: Fig. 7
- **Would settle it:** A composition and interface-density series with a physical-mixture control and poled devices.
- **Summary:** Neither the distortion nor an electromechanical origin of the gain is established.

### E-04: Attribution by exclusion, with untested

**Claim (verbatim).** "Its higher power output (Figure 7b, c) is therefore attributed mainly to the strain-modified TiO6 environment and to more stable, less easily depolarized domains" (Results, ferroelectric)

**Internal evidence.** Excluding reduced leakage does not select strain. Depolarization under load is never measured. Not marked headline: E-03 is the abstract statement of the same link.

**Literature.** No outside source needed.

**Alternatives.** Triboelectric differences between fillers.

**Standard practice.** P-6.

**Strongest reading.** Reduced leakage is not the cause, as the paper says.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: Fig. 6; paper: Fig. 7
- **Would settle it:** As E-03.
- **Summary:** Attribution by exclusion, with untested alternatives.

### E-05: No endurance or depolarization measurement is

**Claim (verbatim).** "a harder polarization resists back-switching and depolarization under repeated loading." (Results, ferroelectric)

**Internal evidence.** Fig. 7b covers 5 s per device. No long-cycle test, and no poled state to lose.

**Literature.** No outside source needed.

**Alternatives.** Not applicable without a measurement.

**Standard practice.** P-8.

**Strongest reading.** A general expectation for hard ferroelectrics.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7b
- **Would settle it:** Output of poled devices over many cycles.
- **Summary:** No endurance or depolarization measurement is reported.

### E-06: Average field in the film is far below the peak fields of Fig.

**Check.** 8 V across 700 µm is 0.11 kV/cm, about 30 times below 3.5 kV/cm; a high-permittivity filler in PDMS sees less than the average.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7b; paper: Experimental
- **Summary:** Average field in the film is far below the peak fields of Fig. 6.

## Group E summary

- Verdicts: 1 Supported, 0 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
