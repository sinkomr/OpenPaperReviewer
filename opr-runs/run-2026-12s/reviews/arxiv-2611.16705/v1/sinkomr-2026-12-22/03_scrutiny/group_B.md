# Group B: Induced gap and MAR

### B-01: Gap from tunneling peaks

**Claim (verbatim).** "In this regime, the superconducting gap is extracted from the position of the conductance peaks, yielding ∆∗ ≈ 55 µeV (Fig. 2(b))." (p. 3, Fig. 2b)

**Internal evidence.** Fig. 2b has inner peaks at about -55 and +60 µV, marked as separated by 2Δ*, and outer peaks near ±120 µV of similar height, with negative differential conductance between them. For two superconducting banks in the tunneling limit the quasiparticle edges sit at eV = ±2Δ, a separation of 4Δ; the inner peaks would then be the second-order Andreev process at ±Δ, or something else. The paper does not say what either pair is.

**Literature.** The MAR relation eV = 2Δ/n, with n = 1 at 2Δ, is used by the cited PtSiGe work [C-008] and by the paper itself for Fig. 2d.

**Alternatives.** If the outer peaks are n = 1, then Δ ≈ 60 µeV and the inner peaks are n = 2, which gives the same number. If instead resonant levels produce the inner pair, 55 µeV is not a gap.

**Standard practice.** Assign every peak before reading a gap (P-15). The negative differential conductance shows that a simple MAR series does not describe the trace. (P-2, P-15)

**Strongest reading.** The trace has structure at about ±60 and ±120 µV, compatible with a gap near 60 µeV if these are n = 2 and n = 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-008
- **Would settle it:** An assignment of all four peaks, or their evolution with temperature and gate.
- **Summary:** Value is plausible, but the peak pair used is not identified and the convention is not stated.

### B-02: Gap and Tc from MAR

**Claim (verbatim).** "Their temperature evolution (Fig. 2(d)) is used to extract both the induced superconducting gap ∆∗0 = 76 µeV and the superconducting critical temperature Tc = 550 mK by fitting the BCS relation" (p. 3, Fig. 2c,d)

**Internal evidence.** Fig. 2d: n = 1, 2, 3 at about 152, 76 and 50 µV, so neΔ/2 gives 76, 76 and 75 µeV. The three orders agree. 2Δ/(kB Tc) = 152 µeV / 47.4 µeV = 3.2. No uncertainties are quoted; the n = 3 points lie below the fitted curve at high T.

**Literature.** Comparable MAR values in PtSiGe junctions: about 60 µeV [C-008], 70.6 µeV [C-007].

**Alternatives.** A mis-assigned order would break the 1 : 1/2 : 1/3 ratio, which holds.

**Standard practice.** Uncertainties on Δ and Tc would help. (P-2, P-15)

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Summary:** Three MAR orders give the same gap.

### B-03: Agreement across devices and literature

**Claim (verbatim).** "The extracted parameters are similar in two different devices (cf. S2) and in agreement with reported values for PtSiGe JJs [33, 36]." (p. 3; SI S2)

**Internal evidence.** Device C MAR gives 82 µeV and 560 mK (p. 13) against 76 µeV and 550 mK.

**Literature.** [33] reports about 70.6 µeV [C-007]; [36] about 60 µeV from MAR and 48 µeV from spectroscopy [C-008]. The present values are higher by 10-70 %, the same order.

**Alternatives.** Different process or gate settings account for the spread.

**Standard practice.** Uncertainties would make 'agreement' testable. (P-9)

**Strongest reading.** Device-to-device agreement to about 10 %, and the same order as earlier PtSiGe values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 13; C-007; C-008
- **Summary:** Device values agree; literature values are of the same order.

### B-04: Gap depends on gate

**Claim (verbatim).** "The varying gap size is also consistent with previous studies reporting an increase in the induced gap with increasing channel transmission and carrier density [66, 67], highlighting the dependence of the induced superconducting properties on the electrostatic tuning of the semiconductor channel." (p. 3)

**Internal evidence.** The variation is between 55 µeV (peak pair near pinch-off, unassigned, B-01) and 76 µeV (MAR at -0.6 V): two methods at two gate voltages. If the outer peaks of Fig. 2b are read as 2Δ, the near-pinch-off gap is about 60 µeV.

**Literature.** [67] reports a hard gap and conductance doubling in an InAs 2DEG; no statement that the gap rises with transmission or density was found in its preprint [C-015]. [66] shows gate control of the proximity coupling in InSb/Al/Pt nanowires, where the gate voltages that accumulate carriers at the superconductor interface give the strong coupling [C-016]; it is not a transmission dependence in an SQPC.

**Alternatives.** Different extraction methods, or one of the two numbers not being a gap, would give the difference with no gate dependence.

**Standard practice.** One method over a range of gate voltage. (P-10, P-15)

**Strongest reading.** Two features measured differently at two gates give different energy scales.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,d; C-015; C-016
- **Would settle it:** Δ from one method (for example MAR) at several gate voltages.
- **Summary:** Gate dependence rests on two different methods; one cited source does not report it.

### B-05: Device C tunneling gap

**Claim (verbatim).** "The tunneling spectroscopy reveals a comparable induced superconducting gap of ∆∗ ≈ 30 µeV" (SI S2, p. 13)

**Internal evidence.** 30 µeV is 0.55 of the 55 µeV found the same way in device A (a ratio of 1.8) and 0.37 of the 82 µeV from MAR in device C itself (a ratio of 2.7). Fig. S5b has a pair near ±30 µV, off the top of the scale, and further peaks near ±120 µV.

**Literature.** None needed.

**Alternatives.** The inner pair may be a higher-order or resonant feature and not the gap edge.

**Standard practice.** Assign the peaks (P-15). (P-9, P-15)

**Strongest reading.** Device C has a low-bias peak pair near ±30 µV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI S2, Fig. S5b,d
- **Would settle it:** A peak assignment for Fig. S5b.
- **Summary:** 30 µeV is not comparable with 55 or 82 µeV.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
