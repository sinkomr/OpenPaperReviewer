# 03 Scrutiny, group B: Wafer-level baseline

### B-01: Hall bar and MOSFET match at 300 K

**Check.** Fig. 3 shows matching curves over 2 wafers at VB = 0, 1, 2 V; medians 247 +/- 3.9 and 249 +/- 4.3 cm2/Vs differ by 0.8 %. The meaning of the +/- is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Wafer-level curves and peak-mobility medians agree.

### B-02: RT differences are not from device design

**Claim (verbatim).** "we study a common, industrial, high-κ/metal gate stack and confirm that the differences typically observed between the two techniques at room temperature are not related to device design but that wafer-level Split C-V performed on Hall bars reproduce the results of standard MOSFETs" (Abstract, p. 1)

**Internal evidence.** Figs. 3 and 5c: the two device types overlap at 300 K. Fig. 6c: Hall low-N slope 10 to 25 against 105 to 115 for split C-V on both. So the difference goes with the method, not the device layout.

**Alternatives.** Die-to-die spread could hide a device effect smaller than about 5 %; the Hall minus C-V slope difference is far larger.

**Standard practice.** Same-die comparison with both methods (P-3); done.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3, 5c, 6
- **Summary:** Hall-bar split C-V reproduces MOSFET split C-V at 300 K while both differ from Hall.

### B-03: Matched transfer characteristics at cryogenic temperature

**Claim (verbatim).** "the MOSFETs and Hall bars exhibit similar transfer characteristics, with comparable IDS /W and gm L/W as well as similar subthreshold swing (ST S), threshold voltage (VT H ) and area-normalized threshold current (ION L/W at VT H ) values and variability." (Sec. IV-A, p. 4, Fig. 4)

**Internal evidence.** I_DS/W and g_m L/W agree. V_TH(0 V) 0.592 against 0.583 V. Fig. 4c against 4h: STS whiskers at 2 V span 3.5 to 9.5 mV/dec (Hall bar) and about 6.8 to 8 (MOSFET), so 'variability' is not similar. I_ON L/W at V_TH is 1.50 +/- 0.01 uA at every bias, which a derivative-peak V_TH (p. 3) would not be expected to give; the definition used in Fig. 4 should be stated. Panels a and f say 4 K, caption and text 2 K.

**Alternatives.** A constant-current V_TH criterion would make the I_ON agreement automatic.

**Standard practice.** Consistent temperature labels and definitions (P-6).

**Strongest reading.** Central values of current, transconductance and V_TH are similar.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** State the V_TH criterion used for Fig. 4 and the temperature.
- **Summary:** Values are close, but swing variability at VB = 2 V differs severalfold.

### B-04: Three-fold current increase

**Check.** Fig. 4a at 0.9 V about 0.85 (V_DS 10 mV), times 5 = 4.2; Fig. 3a about 1.4 (50 mV); ratio 3.0 +/- 0.3. The linear scaling is as described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Read values give about 3.

### B-05: Back-bias gain from carriers leaving the front interface

**Check.** Fig. 3 e, j: median peak rises from about 248 to about 298 cm2/Vs between 0 and 2 V. The cited work [C-002] simulates the charge shifting to the back half under forward bias, on 22FDX rather than this process.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Observed rise is in Fig. 3; the mechanism is the standard reading and matches the cited simulations.

### B-06: Intersubband scattering dip

**Check.** The dip is in all dies of both device types. Casse et al. [C-008, abstract] correlate the hump with the one- to two-subband transition. No subband calculation for these devices is given, so the assignment is by analogy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Dip is clear and the cited work ties such a hump to two-subband conduction.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
