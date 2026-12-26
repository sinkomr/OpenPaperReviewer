# Group B: Background expectations

### B-01: flexible PCB largest radioactive contribution

**Check.** Fig. 7 gives 35 % for the MDM PCB, the largest slice; the slices sum to 100 %. This is a simulation result, fed partly by upper limits (Table 2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches Fig. 7.

### B-02: Kapton and 210Pb as the dominant origin

**Claim (verbatim).** "and is expected to be dominated by intrinsic contamination of the Kapton substrate, primarily from the decay chains of 228Th, 226Ra, and 210Pb." (p. 13)

**Internal evidence.** Table 2 screens the flex PCBs as whole Kapton–copper pieces, not Kapton alone, and its 210Pb entry for both PCB rows is "-", so no measured 210Pb activity for the PCB is shown (P-6). 228Th and 226Ra have values.

**Literature.** No source for Kapton 210Pb is cited.

**Alternatives.** Contamination could sit in solder, adhesive or connectors rather than Kapton.

**Standard practice.** State the 210Pb input to the simulation and its source.

**Strongest reading.** The flex PCB contribution has measured 228Th and 226Ra activity; attribution to Kapton and to 210Pb is an expectation without shown data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2, p. 13
- **Would settle it:** The 210Pb activity assumed for the PCB and a screening of bare Kapton.
- **Summary:** Table 2 has no 210Pb value for the PCB.

### B-03: radioactive share of the total background

**Claim (verbatim).** "radioactive contamination from the setup components contributes (27.4 ± 0.4) counts/(kg keV day) … accounting for approximately 20 % of the total predicted background of (137.2 ± 1.5) counts/(kg keV day)" (p. 14)

**Internal evidence.** 27.4/137.2 = 20.0 %, as stated. The errors are simulation statistics only. No component table of the Technical Run budget is given, and the treatment of upper limits and unscreened parts is not stated here (P-2).

**Literature.** Ref. [16] describes the procedure and, for the physics configuration, finds the material contribution modest and cosmic-ray neutrons dominant [C-005].

**Alternatives.** Unscreened fibres, sapphire spheres and COV cables could add; the paper says they are not expected to.

**Standard practice.** A budget table by source with systematic uncertainties.

**Strongest reading.** The simulation gives a 20 % radioactive share, with statistical errors.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 14; C-005
- **Summary:** Arithmetic agrees; inputs partly follow the cited procedure.

### B-04: Technical Run rate five times the physics-phase rate

**Claim (verbatim).** "The predicted background rate for the Technical Run is approximately five times as high as that of the physics phase [16]." (p. 14)

**Internal evidence.** No Technical Run rate in the 10–100 eV region is given in this paper; only a 0–10 keV total (137.2) appears.

**Literature.** The preprint of Ref. [16] (v2) gives the physics-configuration rate (about 250 per day kg keV) and no Technical Run prediction [C-005]; the factor of five cannot be checked from it.

**Alternatives.** Not applicable.

**Standard practice.** Give both rates in the same energy window.

**Strongest reading.** The Technical Run lacks the cryogenic neutron shield and is expected to see more background; the factor is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 14; C-005
- **Would settle it:** The Technical Run and physics-phase rates in 10–100 eV.
- **Summary:** The factor of five is not documented here or in the cited preprint.

### B-05: signal-to-background about one in the physics phase

**Check.** Ref. [16] predicts a signal-to-background ratio of at least about 1 in 10–100 eV for the shielded configuration [C-005]; the claim states its LEE-suppression condition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches the cited prediction, conditional as written.

### B-06: module not a dominant background

**Claim (verbatim).** "Geant4-based simulations indicate that radioactive contaminations of the module and its immediate surroundings are not expected to dominate the Technical Run background." (Sec. 6)

**Internal evidence.** Simulated radioactive contamination is 20 % of the predicted total (B-03), dominated overall by neutrons and ambient gammas; the MDM PCB is 35 % of the contamination part, about 7 % of the total.

**Literature.** Ref. [16] finds material radioactivity modest in the physics configuration [C-005].

**Alternatives.** The low-energy excess is expected to dominate the measured spectrum (Introduction); the statement concerns radioactivity only.

**Standard practice.** Unscreened components are disclosed (Appendix).

**Strongest reading.** Radioactivity of the module and surroundings is not expected to dominate, in simulation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7, p. 14; C-005
- **Summary:** Supported by the simulation shown, with a wide margin.

## Group B summary

- Verdicts: 4 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
