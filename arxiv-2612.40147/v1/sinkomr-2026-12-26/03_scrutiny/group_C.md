# Phase 3: Group C

### C-01: Pristine CNT peaks at 0 V

**Check.** Fig. 3c: the E11 intensity is high only from −1 to +1 V, maximum at 0 V, consistent with gated suspended tubes [C-005]. The excitation is E22 with a different polarisation angle (90°) from Fig. 1 (125°), so this is probably a different tube.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c; C-005
- **Summary:** The pristine response is as described.

### C-02: Neutrality point shifted positive

**Claim (verbatim).** "the charge-neutrality point of the CNT E11 emission is shifted toward positive gate voltages" (Abstract; Fig. 3b)

**Internal evidence.** Fig. 3b: E11 under EA excitation steps from 14.5 at −1 V to 32.8 at 0 V, has its largest point (40.5) at +3 V and stays between 25 and 41 up to +8 V. The shift to positive voltage is visible; a single neutrality voltage is not well located (no uncertainty, one sweep, point scatter of several units).

**Reply from the data.** E11 falls from 40.5 at +3 V to about 15 at +9 V, where the transfer curve is flat, so this fall is probably the tube's own response and favours a positive shift. The broad high region (0 to +8 V, against −1 to +1 V for the pristine tube) still leaves the neutrality voltage unlocated, and the rise near 0 V coincides with the donor's change.

**Literature.** The earlier study reports, for a gated (10,5)/3L device under the donor resonance, a charge-neutral point moving from 0 to 2.9 V [C-001], which supports that such shifts occur.

**Alternatives.** Under EA excitation E11 is the product of WSe2 exciton supply, transfer and CNT quantum yield. The transfer curve (Fig. 3d) shows WSe2 changing from heavily hole-doped to depleted between −2 and +2 V, so the step near 0 V can come from the donor, not from neutralising the tube. A conducting WSe2 sheet may also change the gate field at the tube. Neither is tested.

**Standard practice.** P-10: the neutrality point of the tube is normally read under E22 excitation of the same device; the pristine reference uses E22 on a different tube while the heterostructure uses EA.

**Strongest reading.** The gate voltage at which donor-excited E11 emission is largest is positive.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b-d; p.3-4; C-001
- **Would settle it:** E11 against gate voltage under E22 excitation on the same heterostructure, both sweep directions.
- **Summary:** The maximum is measured through the gate-dependent donor, so it does not isolate CNT neutrality.

### C-03: CNT hole doping by WSe2

**Claim (verbatim).** "Given the p-type transport characteristics of WSe2, we attribute this shift to hole doping of the CNTs through interfacial charge transfer." (Abstract; p.4)

**Internal evidence.** The attribution rests on the positive shift (C-02) and on WSe2 being p-type (Fig. 3d).

**Literature.** The earlier study, published version, attributes the same 2.9 V shift to charging of the tube through the metal in contact with WSe2 and to p-type doping by defects in WSe2 [C-001]; this is the reading offered here, and it is not an independent test.

**Alternatives.** Donor-side gate dependence (C-02); charge traps or adsorbates from the transfer; direct doping of the tube by the Pt contacts, which also touch it (p.2).

**Standard practice.** P-3: no heterostructure without electrodes is gated, and no E22 gate sweep on the heterostructure is shown, so the WSe2 route is not separated from the others.

**Strongest reading.** Hole doping of the tube, plausibly from the contacted WSe2, is consistent with the data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,d; p.2; C-001
- **Would settle it:** An E22-excited gate sweep on heterostructures with and without electrodes.
- **Summary:** Consistent with the data but not isolated from other causes of the shift.

### C-04: WSe2 is p-type

**Check.** Fig. 3d: current falls by about a factor of 20 from negative to positive gate voltage, as for hole conduction. The CNTs also bridge the electrodes (p.2), and their share of the current is not separated; this does not change the polarity read for the WSe2-dominated device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** Hole-type transfer curve.

### C-05: E11 nearly gone when WSe2 is on

**Check.** From Fig. 3b, E11 at negative voltages is 4 to 16 (mean 10.5 for −10 to −2 V) against 32 (mean for 0 to 8 V) and a maximum of 40.5. That is a fall to about a third of the mean, about a quarter of the peak, comparable with the XT signal. E11 also falls toward +10 V, where WSe2 is off.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Background-subtracted intensities with uncertainties.
- **Summary:** Suppressed to about a third, not almost completely.

### C-06: XT insensitive to gate

**Claim (verbatim).** "Unlike the E11 emission, however, the XT emission is largely insensitive to the gate voltage (Fig. 3b)." (p.4)

**Internal evidence.** Read from Fig. 3b: mean XT area is 8.6 (standard deviation 2.5, nine points, −10 to −2 V) and 16.5 (4.3, nine points, 0 to +8 V), a ratio of 1.9 with a Welch t of 4.8. XT follows E11 (r = 0.74 over 21 points). E11 changes by a factor of 3.0 over the same ranges, so XT depends on gate voltage less than E11, not negligibly. Reading error is about ±0.5 per point, far below the difference.

**Literature.** The earlier study reports trion emission largely insensitive to gate voltage on a different device [C-001]; that does not change what Fig. 3b shows here.

**Alternatives.** A K sideband (A-03) would follow E11, as observed in part.

**Standard practice.** P-2: no uncertainties or background treatment are given for the integrated areas.

**Strongest reading.** XT is less gate-dependent than E11 and remains visible near +3 V.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Fitted XT areas with background and uncertainties over repeated sweeps.
- **Summary:** XT roughly doubles between negative and positive gate voltages in the paper's own data.

### C-07: Trions formed in WSe2

**Claim (verbatim).** "positive trions are generated in WSe2 and subsequently transferred to the CNT, rather than formed within the nanotube" (p.4)

**Internal evidence.** The argument is that XT persists at the neutrality point and is gate-insensitive, together with the stronger WSe2 trion deficit (B-04), which comes from a different device ((9,7), 1L).

**Literature.** The earlier study proposes transfer of WSe2 trions, supported there by resonance, imaging and lifetimes [C-001]. That makes the mechanism plausible; the present data add little to it.

**Alternatives.** Trions formed in a tube that is not neutral under donor excitation (C-02 does not fix neutrality); K sideband (A-03).

**Standard practice.** P-3: E22 excitation of the same heterostructure at the same gate voltages would separate tube-formed from transferred trions.

**Strongest reading.** Transfer of donor trions is a reasonable hypothesis taken from earlier work; this paper's gate data do not establish it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-06
- **Basis:** paper: Fig. 3b; p.4; C-001
- **Would settle it:** XT gate dependence under E22 and EA excitation on one device.
- **Summary:** Rests on a gate insensitivity the data do not show and on a different device's fit ratio.

### C-08: Same device as Fig. 1

**Check.** Fig. 3a has E11 at 1.040 eV and XT at 0.896 eV; Fig. 1d,f has them at 1.016-1.018 and 0.872-0.875 eV, a shift of about 23 meV in both. Count rates differ widely (Fig. 3a scale 5-50 counts/s at 2 µW; Fig. 1d about 600 counts/s at 1 µW). Fig. 1d has a weak shoulder near 1.04 eV. The identity may be right with a changed state of the sample, gating history or measurement; the paper does not say.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d,f; Fig. 3a
- **Would settle it:** A zero-bias spectrum from the gate run next to the Fig. 1f spectrum, with dates and conditions.
- **Summary:** Peak energies and intensities differ from Fig. 1 without explanation.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-06
- Registry changes made in this phase: none
