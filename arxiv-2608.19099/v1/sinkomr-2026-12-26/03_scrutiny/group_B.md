# Group B: Zero-field diode

### B-01: Asymmetry at zero applied field

**Claim (verbatim).** "The significant asymmetry between |Ic+| and |Ic−| without any magnetic field in Fig. 1(d) confirms the field-free superconducting diode effect" (p.2, Fig. 1(d))

**Internal evidence.** Fig. 1(d) shows dV/dI peaks near 170 and 231 uA after zero-field cooling. Both branches start from zero current, so retrapping hysteresis does not produce the difference. The asymmetry also appears at every criterion (10, 50, 90 % of the high-bias dV/dI: about -21, -17, -15 %).

**Literature.** Zero-field diodes are known in magnetic hybrids [C-005, C-006].

**Alternatives.** A residual field of the magnet or stray field of CrBr3 combined with edge asymmetry [C-003] would also give a diode at zero set current. The claim as written (asymmetry with no applied field) survives this.

**Standard practice.** One device and one cooldown are shown (P-15); a warm-up and second cooldown would be optional.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c,d)
- **Summary:** After zero-field cooling the two branches differ by about 60 uA, far above any reading uncertainty, on zero-to-finite sweeps.

### B-02: Zero-field-cooled efficiency

**Claim (verbatim).** "In contrast, the original efficiency after zero-field cooling is −15.2%, as shown in Fig. 1(d)." (p.2)

**Internal evidence.** (170 - 231)/(170 + 231) = -15.2 %. Digitizing Fig. 1(e) at 0.2 K gives -17 % at the half-height criterion and -21 % at 10 %. The paper states its criterion (peaks), so the value is as defined. No uncertainty is given.

**Strongest reading.** As written, for the peak criterion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d)
- **Summary:** The dV/dI peak positions reproduce -15.2 %; other criteria give -15 to -21 %.

### B-03: Field-free efficiency of 35.7 %

**Claim (verbatim).** "Here we report a field-free SDE with an efficiency reaching 35.7% in a van der Waals NbSe2/CrBr3 heterostructure" (Abstract)

**Internal evidence.** Forward sweep at B = 0: about 103 and 217 uA, giving -36 %, so the number is reproduced. The backward sweep at B = 0 gives +26 %. The value changes by about 10 points per mT near zero (Fig. 2c, slope between -4 and 0 mT).

**Literature.** After a magnet has been to high field, pinned flux leaves a remanent field opposite to the last strong field, up to about 3 mT in a 7 T magnetometer magnet [C-001]. The paper does not say which magnet it used or how zero was set.

**Field scale.** If the Fig. 2(a) axis (ten times that of Fig. 2c) is the right one, a few-mT offset would be small against features tens of mT wide, and the number would stand as measured. The paper does not settle which axis is right (C-01).

**Alternatives.** A true field of a few mT at set zero would make this an in-field diode. The crossings, -3.6 and +1.8 mT, are of that size.

**Standard practice.** Field calibration or nulling is needed for a field-free value measured after field sweeps (P-16). No uncertainty or repeat is given (P-3, P-15).

**Strongest reading.** An efficiency of about 36 % at zero magnet set field in device #1. The zero-field-cooled value of 15 % (B-02) is the less history-exposed number.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b,c); C-001
- **Would settle it:** Repeat the zero-field point with the remanent field measured or nulled, or with the magnet demagnetized and the trained sample state retained.
- **Summary:** About 36 % is measured at zero set field after sweeping; that the field at the sample is zero there is not shown.

### B-04: Persistence to all superconducting temperatures

**Claim (verbatim).** "Figure 1(e) further demonstrates that the SDE persists throughout the whole superconducting regime." (p.2)

**Internal evidence.** Fig. 1(e) stops at 5.5 K, while Fig. 1(b) puts Tc near 6.5 K. Up to 5.5 K the two branches clearly differ. The efficiency does not fall off visibly up to 4 K (half-height criterion: -17 % at 0.2 K and at 4 K).

**Strongest reading.** The asymmetry persists from 0.2 to at least 5.5 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(b), Fig. 1(e)
- **Would settle it:** dV/dI curves between 5.5 K and Tc.
- **Summary:** Data extend to 5.5 K; the transition is near 6.5 K.

### B-05: Polarity programmable by field history

**Claim (verbatim).** "whose polarity is programmable by magnetic-field history" (Abstract)

**Internal evidence.** At set zero, eta is -36 % coming from negative and +26 % coming from positive field (Fig. 2c); +/-6 T training inverts the rectification in device #3 (Fig. 3a).

**Literature.** The remanent field of a superconducting magnet also depends on field history and reverses with it [C-001].

**Alternatives.** (i) State stored in CrBr3 (the paper's reading). (ii) Remanent field of the magnet, which would give the same correlation with the last strong field. Nothing shown separates them. The nonzero zero-field-cooled diode (B-01) does not by itself test programmability.

**Standard practice.** A field-nulled readback or a bare-NbSe2 control with the same training (P-5, P-16).

**Strongest reading.** The polarity at zero set field can be chosen by the preceding field sequence in this apparatus.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c), Fig. 3(a); C-001
- **Would settle it:** Train, then remove the magnet's remanence (or the sample from it) without warming above the CrBr3 ordering temperature, and check that the polarity persists.
- **Summary:** Polarity at set zero follows the field history; whether the memory is in the sample or partly in the magnet is not separated.

### B-06: Half-wave rectification

**Check.** Fig. 3(a) shows 20 cycles at about +/-0.7 mA with zero voltage in one half cycle and about 70 uV in the other, swapped by the training sign. The voltage is plotted as positive during negative current, so it is presumably a magnitude; the paper does not say. Device #3 carries about three times the critical current of device #1; its Ic curves are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a)
- **Summary:** Twenty cycles show on/off voltage that swaps half cycle with the training sign.

### B-07: Sign follows CrBr3 magnetization

**Claim (verbatim).** "establish a strong correlation between the sign of SDE and the magnetization direction of the CrBr3 layer within the heterostructure." (p.3)

**Internal evidence.** Two training signs, two polarities (Fig. 3a). No magnetization measurement of device #3 is shown.

**Alternatives.** Magnet remanence [C-001] or trapped flux also reverse with the training field.

**Strongest reading.** The polarity correlates with the sign of the preceding 6 T field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); C-001
- **Would settle it:** In-situ magnetization or RMCD of the same flake alongside the diode sign, at a calibrated zero field.
- **Summary:** The correlation shown is with the training-field sign; the magnetization was not measured on this device, and magnet remanence also follows that sign.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-05
- Registry changes made in this phase: none
