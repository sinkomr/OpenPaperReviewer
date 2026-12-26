# Group E: Conclusions and significance

### E-01: reproducible method

**Claim (verbatim).** "These results establish a reproducible method for selecting Dewar geometry under coupled constraints" (Abstract)

**Internal evidence.** The equations, material constants and limits are given and reproduce the hold-time contours (A-01). The mass constraint, which fixes the selected point, cannot be reproduced without undisclosed dimensions (A-04). Code is available only on request. No second design was built.

**Literature.** None needed.

**Alternatives.** A reader with their own vessel drawing could apply the same procedure; that is the narrower claim.

**Standard practice.** Full inputs or code (P-1).

**Strongest reading.** A described scan-and-constrain procedure whose thermal part is reproducible from the text.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-04
- **Basis:** paper: Eq. 4; paper: Data Availability
- **Would settle it:** publication of the G10 dimensions or the code.
- **Summary:** The thermal calculation is reproducible; the mass constraint is not.

### E-02: compatibility with long-endurance, low-noise systems

**Claim (verbatim).** "demonstrate compatibility with long-endurance and low-noise HTS-SQUID magnetometer systems." (Abstract)

**Internal evidence.** Endurance is shown for one vessel with no stated probe or sensor load (B-01). Low noise is shown for one spectrum whose conditions are unstated and which also appears in Ref. 26 (D-03). No measurement is shown of hold time with the SQUID installed, or of noise against a baseline (D-05).

**Literature.** Probe rod and wiring are heat paths in comparable Dewar models [C-006].

**Alternatives.** The endurance run may have included the probe; the paper does not say.

**Standard practice.** An integrated test (P-4).

**Strongest reading.** The Dewar holds LN2 for at least 137 h, and a SQUID from this process reaches about 41 fT/√Hz at LN2 temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: Secs. 2.4, 3.4; C-001
- **Would settle it:** a hold-time run with the operating SQUID installed, recording noise during it.
- **Summary:** Endurance and noise are shown separately, not as one working system.

### E-03: no system-level penalty

**Claim (verbatim).** "indicates that the lightweight nonmagnetic G10 architecture introduces no evident system-level penalty to the HTS-SQUID measurement chain." (Sec. 4)

**Internal evidence.** A null claim with no comparison (D-05). Below 30 Hz the spectrum rises very steeply (amplitude slope about f^−2.7 between 10 and 20 Hz, steeper than 1/f^0.5 flux noise), and nothing shows whether boil-off vibration, the vessel or the setup contributes.

**Literature.** None needed.

**Alternatives.** The low-frequency rise may be environmental; not tested. The sentence is hedged ("no evident"), and the authors could say that a noise level inside the published range rules out a gross penalty. That does not bound a smaller one, or one below 100 Hz.

**Standard practice.** Baseline comparison (P-4).

**Strongest reading.** No comparison is reported, so a penalty is neither shown nor excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: Sec. 4; paper: Fig. 4b
- **Would settle it:** the paired measurement of D-05, down to 1 Hz.
- **Summary:** Absence of a penalty needs a comparison that is not there.

### E-04: transferable framework

**Claim (verbatim).** "the approach provides a transferable framework for designing cryogenic enclosures in compact HTS magnetometers" (Sec. 4)

**Internal evidence.** Applied to one envelope and one vessel. Sec. 4 itself says repeated measurements on more units are needed to establish transferability of the model.

**Literature.** None needed.

**Alternatives.** The scan-and-constrain idea is general in form.

**Standard practice.** A second application (P-10).

**Strongest reading.** The procedure could be tried on other enclosures; this is not demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4
- **Would settle it:** a second design built and tested from the workflow.
- **Summary:** Transferability is asserted, not tested.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
