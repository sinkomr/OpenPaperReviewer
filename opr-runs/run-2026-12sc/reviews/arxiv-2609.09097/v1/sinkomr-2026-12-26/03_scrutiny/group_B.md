# Group B: Zero-field diode

### B-01: field-free rectification

**Claim (verbatim).** "A field-free diode rectification effect is realized" (Abstract; Fig. 4)

**Internal evidence.** Fig. 4b,d show zero voltage for one current sign and about 6 µV for the other over six periods, after ±1 T premagnetization, consistent with Fig. 4a,c (window 0.219–0.253 mA and 0.203–0.254 mA around the 0.24 mA drive). The margin to the dissipationless edge is about 5 %. The magnet's remanent field is not reported.

**Literature.** A prior work already reports premagnetization-controlled zero-field rectification in an F3GT/NbSe2 junction-free device [C-005]. A published NbSe2 diode study removed a −2.5 mT offset from its field axis [C-001].

**Alternatives.** A remanent field of the superconducting magnet after a 1 T excursion. Fig. 3c shows the diode changes strongly within tens of mT of zero, so an offset of that order or less matters. Not excluded (P-18). In reply, the sharp sign change near ±0.28 T (Fig. 2b) is not what a smooth magnet remanence would be expected to give (judgement), so an offset is more likely a contributor than the whole cause.

**Standard practice.** Null or measure the field (Hall sensor, demagnetizing sequence) before calling the state field-free.

**Strongest reading.** Rectification occurs with the magnet set to zero after premagnetization.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. 3c; C-001
- **Would settle it:** Repeat Fig. 4 after nulling the residual field with a calibrated sensor, or in a device without F3GT run through the same field history.
- **Summary:** Rectification at nominal zero field is shown; absence of a residual applied field is not.

### B-02: polarity set by F3GT spin

**Claim (verbatim).** "with diode polarity that is tunable by the F3GT spin polarization" (Abstract; Fig. 2, 4)

**Internal evidence.** The sign of ΔIc follows the premagnetization in Figs. 2a, 2b, 3a, 3b, 4. That shows magnetic-history control. Against it, Fig. 3d sweeps ±1.5 T in both directions, saturating F3GT each way, yet the two maps look the same near B = 0. With ΔIc(0) ≈ ±0.04 mA from Fig. 2b the two should differ by about 0.08 mA there; reading the map boundaries at B = 0 gives about 0.03 mA between them, of the opposite sense (contour map, coarse).

**Literature.** Field history can set vortex and magnet states as well as F3GT magnetization; non-volatile diodes with a ferromagnet arise from stray-field screening currents [C-002].

**Alternatives.** Magnet remanence; trapped vortices in NbSe2; F3GT stray field. Signs: an up-magnetized flake produces a downward stray field outside its footprint, and negative applied field gives ΔIc > 0 (Fig. 3c), matching +1 T premagnetization. So stray field is a natural alternative to exchange proximity. A stray field is still an effect of F3GT polarization, so it bears on E-01, not on this claim.

**Standard practice.** Correlate ΔIc with a magnetization measurement of the same flakes (P-8).

**Strongest reading.** Diode polarity is set by the magnetic-field history.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 3c, 3d, 4; C-002
- **Would settle it:** ΔIc(0) against premagnetization with simultaneous anomalous-Hall readout of F3GT and a nulled magnet; explain Fig. 3d.
- **Summary:** History control is shown; assignment to F3GT spin polarization is not, and Fig. 3d does not show the expected hysteresis.

### B-03: zero-field efficiency 11.1 %

**Check.** From Fig. 4c, |0.254 − 0.203|/0.457 = 11.2 %; from Fig. 4a, 7.2 % against 7.1 % printed. Values refer to an onset criterion that is not stated; at 5 µV I read about 8 % and 5.5 % (±2 points). No uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The value recomputes from Fig. 4c at voltage onset.

### B-04: sign change with premagnetization

**Check.** Fig. 2b: ΔIc from about −0.05 to +0.05 mA in both sequences, saturating beyond about 0.5 T, with point scatter of 0.01–0.02 mA.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2b shows it.

### B-05: agreement with the Hall response

**Claim (verbatim).** "a hysteretic behavior that is consistent with the Hall response of F3GT [Fig. 1(d)]" (p. 3)

**Internal evidence.** Fig. 2b changes sign at −0.277 and +0.282 T. The hysteresis steps in Fig. 1d at 7, 10 and 20 K lie at |B| ≈ 0.50–0.55 T (read from the panel, ±0.05 T), nearly twice as large. No 1.7 K Hall loop is shown.

**Literature.** Not needed.

**Alternatives.** Coercivity depends on temperature, but hard ferromagnets generally have larger coercivity on cooling (recollection), which would widen the gap. A different field-history origin of the 0.28 T scale (magnet or vortex state) is not excluded.

**Standard practice.** Compare both quantities at the same temperature (P-3, P-4).

**Strongest reading.** Both ΔIc and the F3GT Hall signal above Tc are hysteretic. The loops are from different temperatures (1.7 K against 7–20 K, p. 3), so the mismatch is not a like-for-like contradiction, and agreement is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d and Fig. 2b
- **Would settle it:** Anomalous-Hall loop of each F3GT flake at 1.7 K beside Fig. 2b.
- **Summary:** Both are hysteretic, but Fig. 1d (7–20 K) switches near 0.5 T and the diode (1.7 K) near 0.28 T; matching switching is not shown.

### B-06: "direct verification" of proximity origin

**Claim (verbatim).** "This is a direct verification of the diode effect originating from the magnetic-proximity effect induced by F3GT." (p. 3)

**Internal evidence.** The argument is the hysteresis of ΔIc and its claimed match to the Hall loop, which is not shown (B-05).

**Literature.** Diode hysteresis follows a ferromagnet's loop also when the mechanism is stray-field screening currents [C-002].

**Alternatives.** Stray field, vortex trapping, magnet remanence.

**Standard practice.** A control without F3GT (P-7, P-20).

**Strongest reading.** ΔIc depends on magnetic history.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, 2b; C-002
- **Would settle it:** Bare NbSe2 control, and a device with a thin insulating spacer that blocks exchange but keeps stray field.
- **Summary:** Hysteresis does not distinguish proximity exchange from stray or residual fields.

### B-07: larger switching field than a junction

**Check.** Ref. [16] was read only as an abstract, which gives no switching field [C-006]. A switching field reflects the magnetic flake, not the robustness of the diode.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** The value in ref. [16] with flake thickness and temperature.
- **Summary:** The comparison value could not be read.

### B-08: Ic equals retrapping current

**Check.** Figs. 2a and 4 show outward and return branches within about 0.01 mA. 'Overdamped' is junction language, but the absence of hysteresis is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Branches nearly coincide.

### B-09: more than 100 cycles

**Check.** The data are in Fig. 4 of the unavailable supporting information.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** The supporting figure.
- **Summary:** Endurance data are not available.

### B-10: stability and durability

**Check.** The main text shows six periods (120 s); the longer record is not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-09
- **Would settle it:** The supporting figure and repeated thermal cycles.
- **Summary:** Rests on the missing endurance data.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05
- Registry changes made in this phase: none
