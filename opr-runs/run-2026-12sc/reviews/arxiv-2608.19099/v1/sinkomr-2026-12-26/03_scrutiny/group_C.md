# Group C: Field dependence

### C-01: Nonmonotonic sign changes

**Claim (verbatim).** "the SDE efficiency first reaches a maximum positive value of 45.3% at around −10 mT, then rapidly undergoes a sign change, ultimately reaching −35.7% at 0 mT, showing nonmonotonic polarity reversals." (p.2, Fig. 2(c))

**Internal evidence.** Forward sweep: maximum about +45 % near -10 mT, crossing near -3.6 mT, about -36 % at 0, then decay toward zero by 50 mT. Fig. 2(a) shows the same pattern in the maps.

**Field scale.** The Fig. 2(a) maps do not share the axis of Fig. 2(b,c). Their field axis runs to about +/-100 mT, and the zero-resistance edges at map values of -90, -50, -10, +10, +50 and +90 mT follow the critical currents of Fig. 2(b) at -9, -5, -1, +1, +5 and +9 mT (a nearly constant offset of about 40 uA between edge and peak). One of the two axes is wrong by a factor of ten; the paper does not say which. Fig. 4(b) draws Bcf and Bcb near -33 and +23 mT, which agrees with the map axis.

**Literature.** Sign-changing, peaked eta(Bz) is also seen in nonmagnetic or weakly magnetic films through Meissner and vortex edge effects [C-003], so the shape alone is not unusual.

**Alternatives.** A field-axis offset shifts the curve but does not remove the nonmonotonic shape.

**Standard practice.** One device, one sweep each way shown; device #2 is in the missing supplement.

**Strongest reading.** eta changes sign nonmonotonically with field, with the stated efficiencies; the field at which this happens (around -10 mT, or around -100 mT) is not settled by the paper.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(a), Fig. 2(b,c), Fig. 4(b)
- **Would settle it:** Correct whichever field axis is wrong and give the raw field-current data.
- **Summary:** The nonmonotonic sign changes are shown, but the field values conflict by a factor of ten between Fig. 2(a) and Fig. 2(b,c).

### C-02: Backward sweep mirrors forward

**Claim (verbatim).** "During the reverse sweep from 50 mT to −50 mT, the behavior mirrors that of the forward sweep" (p.2)

**Internal evidence.** Time reversal requires eta_b(B) = -eta_f(-B). Read values: forward maximum +45 % at -10 mT against backward minimum about -37 % at +9 mT; forward minimum -37 % at +3 mT against backward maximum +47 % at -4 mT; crossings -3.6 and +1.8 mT (mirror would be equal magnitudes). The midpoint offset of about -1 mT suggests a constant field offset or irreproducibility.

**Strongest reading.** Qualitative mirroring.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b,c)
- **Would settle it:** Overlay eta_backward(B) with -eta_forward(-B) with repeat sweeps.
- **Summary:** The two branches are similar in shape but not mirror images: peaks and crossings differ under B to -B.

### C-03: Hysteretic response

**Claim (verbatim).** "demonstrating a hysteretic SDE response, as illustrated in Fig. 2(c)." (p.2; Abstract)

**Internal evidence.** Both |Ic+|(B) and |Ic-|(B) peaks move by about +5 to +6 mT from forward to backward sweep (Fig. 2b: -7 to -2 mT, -1.5 to +4.5 mT). The whole pattern translates; the separation between the two peaks (about 5.5 to 6.5 mT) keeps its sign in both directions.

**Literature.** A superconducting magnet's remanence is directed opposite to the last strong field and gives apparent inverted hysteresis, with up to about 3 mT remanence in a 7 T system [C-001]. That implies up to about 6 mT between branches.

**Defence.** The 3 mT figure follows excursions to high field, and loops confined to +/-50 mT would be expected to leave less; the paper does mention field training before the zero-field value, and states no sweep history. On the Fig. 2(a) axis (ten times larger, C-01) the shift would be about 50 mT, which remanence cannot explain, and hysteresis of the sample would be established.

**Alternatives.** Magnet remanence; vortex pinning in NbSe2; CrBr3 domains (the paper's reading). The sweep range and history before the plotted +/-50 mT window are not stated.

**Standard practice.** Report the field protocol and calibration (P-4, P-16).

**Strongest reading.** eta depends on sweep direction of the magnet. Hysteresis of the sample itself is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a,b,c); C-001
- **Would settle it:** The same sweeps with a Hall probe or paramagnetic field standard at the sample position.
- **Summary:** A branch shift of about 5 mT (Fig. 2b) or 50 mT (Fig. 2a axis) is seen; only the smaller reading is within reach of magnet remanence.

### C-04: Inverted crossing fields

**Claim (verbatim).** "It is found that Bcb > 0 and Bcf < 0." (p.2)

**Internal evidence.** Crossings read at +1.8 +/- 0.5 and -3.6 +/- 0.5 mT.

**Literature.** Remanence of the magnet produces this ordering [C-001].

**Field scale.** These are Fig. 2(c) values. On the Fig. 2(a) axis (C-01) they would be about +18 and -36 mT, too large for magnet remanence, and the ordering would stand.

**Alternatives.** Subtracting a history-dependent offset of +/-2.7 mT or more would remove or reverse the inversion.

**Strongest reading.** As written, for the nominal field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a,c); C-001
- **Would settle it:** Field calibration at the sample to better than 1 mT.
- **Summary:** True on the set-field axis; whether the signs survive field calibration depends on which of the two plotted field scales is right.

### C-05: Reproduced in device #2

**Check.** The evidence is only in the Supplemental Material, which is not on arXiv. Replication of the field dependence cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.2
- **Would settle it:** The supplementary figures for device #2.
- **Summary:** The data are in supplementary material that was not supplied.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
