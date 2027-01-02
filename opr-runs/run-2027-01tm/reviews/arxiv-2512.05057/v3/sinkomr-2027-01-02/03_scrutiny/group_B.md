# Group B: Tip moment and its size

### B-01: moment ratio 0.13

**Claim (verbatim).** "By comparing this ratio for the Cr and SmB6 tips we find that mSm/mCr ∼ 0.13 at a bias voltage of ∼ 35 mV (see Methods)." (p. 8, Eq. 2)

**Internal evidence.** The values entering the ratio at 35 mV are not given. From Fig. S1 (±30 mV): SmB6 40/10 ≈ 4, Cr 155/4 ≈ 39, ratio ≈ 0.1 (the Te peaks are small, so 0.06–0.2). Eq. 2 needs (a) contrast ∝ tip moment rather than spin polarization at the tunnelling energy, (b) the Te atomic corrugation to be the same fraction of the current for both tips. The q = 0 replacement by Q_Te (Eq. 47) does not follow from Eq. 45: corrugation at Q_Te depends on apex orbital and sharpness. Fig. 2c gives SmB6 ratios of ≈ 1.5 at +40 mV and ≈ 6.5 at −40 mV, a factor of about 4 that a single value hides.

**Literature.** No source is given for the calibration method.

**Alternatives.** Different apex orbital, gap or sharpness between the two tips changes the Te corrugation and the ratio independently of any moment.

**Standard practice.** Calibrate with the same set-point, both polarities, several tips, and quote a range.

**Strongest reading.** The SmB6 Te-normalized AFM contrast is roughly an order of magnitude below the Cr one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. 45-47; paper: Fig. S1c; paper: Fig. S1f
- **Would settle it:** Report I(V,Q), I(V,Q_Te) for both tips at both polarities for several tips.
- **Summary:** A Te-normalized contrast ratio near 0.1 is consistent with Fig. S1; reading it as a ratio of tip moments rests on untested assumptions and has no uncertainty.

### B-02: bulk Cr moment 3.6 µB

**Claim (verbatim).** "Bulk Cr has a staggered magnetization of 3.6µB" (p. 8)

**Internal evidence.** No source. The number multiplies the measured ratio directly: 0.13 × 3.6 = 0.47 µB, but 0.13 × 0.41–0.58 = 0.05–0.08 µB.

**Literature.** High-pressure x-ray work measures 0.39 ± 0.02 µB at ambient pressure and quotes the accepted 0.41 µB r.m.s. [C-002]; a sinusoidal wave of that r.m.s. value has amplitude ≈ 0.58 µB (calculation).

**Alternatives.** A Cr tip apex atom may carry a larger local moment than bulk Cr; the paper says "Bulk Cr", and no apex value is given.

**Standard practice.** State the apex moment assumed and its source.

**Strongest reading.** The calibration moment is unknown; bulk Cr does not supply 3.6 µB.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002; paper: p. 8
- **Would settle it:** Cite the moment used and justify it as a tip-apex value.
- **Summary:** The accepted ordered moment of bulk Cr is about 0.4 µB r.m.s. (about 0.6 µB peak), six to nine times below the value used.

### B-03: tip moment 0.4 µB

**Claim (verbatim).** "our results indicate a tip magnetization of order 0.4µB per Sm atom at this voltage." (p. 8)

**Internal evidence.** 0.13 × 3.6 = 0.47 µB, quoted as 0.4. With bulk Cr values the same arithmetic gives 0.05–0.08 µB. It is also called a moment "per Sm atom" although the paper says the terminal atom is not identified (p. 17). It exceeds the paper's own largest Eq. 3 estimate (0.15 µB) by about three.

**Literature.** See B-02 [C-002].

**Alternatives.** Any error in Eq. 2 assumptions propagates directly.

**Standard practice.** An uncertainty range.

**Strongest reading.** No calibrated tip moment is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-01, B-02
- **Basis:** paper: p. 8; C-002
- **Would settle it:** A tip-moment calibration independent of the Cr comparison.
- **Summary:** The value is the measured ratio times a bulk Cr moment that is several times too large.

### B-04: tip moment 0.1 µB at 30 mV

**Claim (verbatim).** "small (∼ 30 mV) voltages are sufficient to generate tip magnetizations of about 0.1µB which reverse with the bias voltage." (p. 3)

**Internal evidence.** The paper gives 0.1 µB (p. 3), 0.4 µB (p. 8, ~35 mV) and 0.01–0.15 µB (p. 9, ~40 mV).

**Literature.** None.

**Alternatives.** Static magnetization (A-02).

**Standard practice.** One value with uncertainty.

**Strongest reading.** No established value.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-02, B-01
- **Basis:** paper: p. 3; paper: p. 8; paper: p. 9
- **Would settle it:** Give one derivation and one value.
- **Summary:** This differs by a factor of four from the 0.4 µB derived on p. 8 and rests on the same unestablished calibration and interpretation.

### B-05: Eq. 3 moment scale

**Check.** With a = 4.1 Å and E = 10⁸–10⁹ V/m, M a³ with M = e²E/2h gives 0.014–0.14 µB.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 3
- **Summary:** With a = 4.1 Å and E = 10⁸–10⁹ V/m, M a³ with M = e²E/2h gives 0.014–0.14 µB.

### B-06: fields of 1e8–1e9 V/m

**Claim (verbatim).** "V ∼ 40 mV and deff on a sub-Ångström to Ångström scale give a local field of order E ∼ 108 –109 V/m." (p. 9)

**Internal evidence.** 40 mV / 1 Å = 4×10⁸ V/m; 10⁹ V/m needs 0.4 Å. STM vacuum gaps at these currents are usually several ångströms (recollection, not checked); 5 Å gives 8×10⁷ V/m. The magnetoelectric M depends on the field inside the material, and a metal with surface states screens the normal field: by D continuity it falls roughly as 1/ε_eff and decays over the screening length (unverified judgement).

**Literature.** None cited.

**Alternatives.** Field enhancement at an atomically sharp apex could raise the local vacuum value; not estimated.

**Standard practice.** An estimate of gap and screening with ranges.

**Strongest reading.** The vacuum field is of order 10⁷–10⁸ V/m for plausible gaps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 9; paper: Eq. 25
- **Would settle it:** An electrostatic calculation of the field inside the apex with a measured or fitted gap.
- **Summary:** The division is right for 0.4–4 Å, but no evidence fixes the gap that small, and this is a vacuum field, not the screened field inside the tip.

### B-07: field large enough to account for the magnitude

**Claim (verbatim).** "We show that the atomic-scale tip to substrate distances generate strong electric fields – about 108 − 109 V/m – large enough to account for the magnitude of the voltage-controlled magnetization." (p. 3; abstract ("magnitude … consistent"))

**Internal evidence.** Measured 0.4 µB needs E ≈ 2.7×10⁹ V/m in Eq. 3 (0.4/0.15 × 10⁹), i.e. d_eff ≈ 0.15 Å at 40 mV. Replacing 3.6 µB by 0.41–0.58 µB gives 0.05–0.08 µB, which needs (3.5–5.5)×10⁸ V/m, d_eff ≈ 0.7–1.1 Å, and no screening. Eq. 3 also assigns the bulk θ response of one unit cell to the apex atom. Authors' reply: the corrected 0.05–0.08 µB lies inside the p. 9 range, and p. 9 calls this an order-of-magnitude check. The arithmetic then allows it; the gap, screening, calibration and spin use of θ remain unshown.

**Literature.** Cr moment [C-002]. The quantized θ response is an orbital coupling [C-011]; its use for an apex spin moment is not justified (E-06).

**Alternatives.** A static moment of 0.05–0.5 µB on an apex cluster would give the same contrast without any field.

**Standard practice.** A prediction with uncertainties compared with a calibrated measurement, and the V/d scaling tested.

**Strongest reading.** A bulk-formula estimate reaches 0.1 µB only for fields near 10⁹ V/m.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: pp. 8-9; C-002
- **Would settle it:** Vary the gap at fixed bias and test whether the contrast scales with V/d.
- **Summary:** The quoted 0.4 µB exceeds the paper's largest estimate of 0.15 µB; a corrected Cr moment falls within range, but only with an uncalibrated ratio and an unmeasured, unscreened field.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-07
- Registry changes made in this phase: none
