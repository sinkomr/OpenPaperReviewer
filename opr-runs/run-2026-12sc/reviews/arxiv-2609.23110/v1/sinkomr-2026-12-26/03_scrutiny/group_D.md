# Phase 3: Group D, Background discrimination

### D-01: Rejects the low-energy excess

**Claim (verbatim).** "Beyond single-charge detection, the device rejects the low-energy excess background that limits existing cryogenic low-threshold technologies" (Abstract)

**Internal evidence.** Fig. 4 shows non-ionizing events separated from the gamma band above about 100-200 eVee. The x axis is electron-equivalent: from Eq. (C3) at 70 V, a heat-only event has E_NTD equal to its phonon energy divided by about 23, so 120 eVee is about 2.8 keV of phonon energy. The rejected population is therefore keV-scale heat-only events seen by the NTD. No rejection efficiency or leakage fraction is quoted.

**Literature.** The excess that limits low-threshold detectors is reported below a few hundred eV of deposited energy [C-004]. In Ge-NTD detectors heat-only events are counted as part of it and extend to keV energies [C-005]. EDELWEISS had already identified heat-only events by their missing ionization down to 15 eVee with a 33 g Ge detector [C-005][C-001].

**Alternatives.** Heat-only events from the NTD glue or holder stress: consistent with what is rejected, but not the eV-scale excess seen by TES calorimeters.

**Reply from the paper.** The TES channel is itself nearly blind to phonon-only events away from the sensor (Sec. II; App. D: eps_R below 1e-3 at large distance, against an NTL gain of about V/3), so such events cannot mimic pairs there. That is a real, passive suppression. It is not a demonstrated rejection of the excess: no spectrum or leakage figure tests it, events near or within the TES remain (Sec. V), and the rejection the paper shows and quantifies is the two-channel one above 120 eVee.

**Standard practice.** Needs a quoted leakage fraction against energy, and a data point in the sub-keV phonon-energy range (P-22, P-23). (P-12, P-14, P-22, P-23)

**Strongest reading.** The device separates NTD-triggered heat-only events from fully collected gamma events above about 120 eVee (about 3 keV of phonon energy) at 70 V. It does not show rejection of the excess below a few hundred eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V; Eq. (C3); Fig. 4; C-004; C-005; C-001
- **Would settle it:** Heat-only leakage fraction against phonon energy, with TES-triggered data extending below 1 keV phonon energy.
- **Summary:** Two-channel rejection is shown for heat-only events above about 3 keV phonon energy; suppression of the eV-scale excess is not demonstrated.

### D-02: Separation down to about 120 eVee

**Claim (verbatim).** "At an NTL bias of 70 V, phonon amplification during charge drift provides sufficient gain to reject the low-energy excess down to approximately 120 eVee ." (Sec. V, p. 6)

**Internal evidence.** 5 x 600 eV / (1 + 70/3) = 123 eVee, so the figure is a 5 sigma NTD threshold. Fig. 4 shows the M line separated from the zero-ionization cluster. No efficiency or leakage number is given, and the source of the 600 eV resolution is not described.

**Literature.** Not applicable.

**Alternatives.** Intermediate events (Fig. 4b) show some leakage between populations.

**Standard practice.** Quote efficiency and leakage. (P-19, P-22)

**Strongest reading.** As written, read as the energy above which the two populations are separated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Sec. V
- **Summary:** Matches a 5 sigma NTD threshold and the visible separation in Fig. 4.

### D-03: Intermediate events are charge trapping

**Claim (verbatim).** "an intermediate population between the electron-recoil and non-ionizing bands, attributed to charge trapping." (Fig. 4 caption; Sec. V)

**Internal evidence.** Fig. 7(a) shows that building space charge moves line events downward, which supports trapping as one source. Sec. V also names reduced TES collection, and no run split or position study separates them in Fig. 4.

**Literature.** Trapping tails are common in Ge heat-ionization detectors.

**Alternatives.** Position-dependent collection, pile-up with heat-only events.

**Standard practice.** Compare Fig. 4 just after regeneration with later data. (P-8)

**Strongest reading.** Incomplete collection contributes to the intermediate population.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(a); Sec. V
- **Would settle it:** Intermediate-event fraction against time since regeneration.
- **Summary:** Trapping is plausible and partly supported; its share is not determined.

### D-04: Charge injection needs sub-eV heat resolution

**Claim (verbatim).** "Achieving robust separation between charge-injection and electron-recoil events, however, would require sub-eV phonon-sensor resolution" (Sec. V, p. 7)

**Internal evidence.** Injected pairs give ionization/E_NTD = 1/3 + 1/V = 0.348 at 70 V against 0.333 for gammas; the difference is the 3 eV per pair of recoil energy, so single pairs need about eV resolution or better.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** Adequate. (P-16)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (C3)
- **Summary:** Follows from the energy balance.

### D-05: Pathway to recoil discrimination below 100 eV

**Claim (verbatim).** "establishing a pathway towards discrimination between electron- and nuclear-recoil events below 100 eV." (Abstract)

**Internal evidence.** No nuclear recoils are measured (the 252Cf exposure is pre-cooldown activation). Shown separation is gamma against heat-only above 120 eVee. Sec. V states that this needs 1-10 eV phonon resolution, nearly two orders better than the present 600 eV, and that non-ionizing events near the TES can mimic recoils.

**Literature.** 1 eV baseline resolution has been reached with a 0.6 g sapphire TES calorimeter [C-009]; reaching it on a 40 g Ge crystal is not shown. EDELWEISS had 17.7 eV with Ge-NTD at 33 g [C-001].

**Alternatives.** Not applicable.

**Standard practice.** A pathway statement needs a quantified requirement, which Sec. V gives in part; NR discrimination power needs a quenching model and the heat resolution together. (P-12, P-14)

**Strongest reading.** The two-channel concept is a route to discrimination if the heat channel improves by about two orders of magnitude. Sec. V states that requirement and Sec. VI calls the improvement future work, so the claim of a pathway holds as written. It is not a demonstration.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. V; Abstract; C-001; C-009
- **Would settle it:** A neutron-source calibration and a projected band overlap at the target heat resolution.
- **Summary:** Supported as a proposed route with its conditions stated in Secs. V and VI; no nuclear-recoil data, and about 100 times better heat resolution is needed.

### D-06: Effective discrimination for sub-100-eV spectroscopy

**Claim (verbatim).** "Achieving single e-h sensitivity together with effective background discrimination represents a significant advance for sub-100-eV spectroscopy" (Sec. VI, p. 8)

**Internal evidence.** Single-pair sensitivity is in the TES channel; discrimination needs the NTD channel, whose demonstrated range starts at about 120 eVee. The two are not available together below 100 eV.

**Literature.** See D-01. The TES channel's weak response to bulk phonon-only events (Sec. II; App. D) suppresses them passively, but this is not shown on data as discrimination.

**Alternatives.** Not applicable.

**Standard practice.** Demonstrate both on the same events in the claimed range. (P-13, P-14)

**Strongest reading.** Single-pair sensitivity is an advance for sub-100-eV ionization spectroscopy; event discrimination there is not yet available.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V; Fig. 4
- **Would settle it:** TES-triggered data below 100 eVee with a heat channel able to classify them.
- **Summary:** Discrimination starts near 120 eVee, so active discrimination is not shown below 100 eV.

### D-07: Simultaneous recoil energy and ionization yield

**Claim (verbatim).** "this enables simultaneous reconstruction of the recoil energy and ionization yield, allowing efficient separation of distinct event populations." (Sec. VI, p. 8)

**Internal evidence.** Two channels and Eq. (C3) give both quantities. It is exercised for gamma and heat-only events, with the gamma ratio fixed near 1/3 by calibration, and only above the NTD threshold.

**Literature.** Heat-ionization reconstruction is long established [C-001].

**Alternatives.** Not applicable.

**Standard practice.** No quenching measurement yet. (P-5, P-22)

**Strongest reading.** Reconstruction and separation above about 120 eVee.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-001
- **Would settle it:** State the range and resolution of the reconstructed yield.
- **Summary:** Holds above the heat-channel threshold.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
