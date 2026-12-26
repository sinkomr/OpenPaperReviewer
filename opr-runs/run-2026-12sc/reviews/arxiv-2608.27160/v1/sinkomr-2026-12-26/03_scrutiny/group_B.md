# Group B: thermometry

### B-01: calibration fit

**Check.** The method is stated and Fig. 1f is monotonic over 10–120 K, so the conversion is single-valued there. The reference thermometer, sweep conditions, excitation current and residuals are not given (P-3, P-11); those gaps limit the absolute accuracy, which is judged under C-05 and B-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A monotonic R(T) over the fitted range makes the stated conversion well defined.

### B-02: NV thermometry is weak when cold

**Check.** The zero-field splitting has a weak temperature dependence at very low temperature [C-005]. This is established and matches the cited set.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The zero-field splitting becomes a weak thermometer at low temperature.

### B-03: laser heating seen by the BDD film

**Claim (verbatim).** "The BDD thermometer detected laser-induced local heating that was not clearly resolved by a stage-mounted thermometer." (abstract)

**Internal evidence.** Fig. 2a: BDD rises from 12.08 K at 0 mW to 16.41 K at 300 mW (4.3 K), steadily, while the stage reads 11.57–11.77 K. Mean slope 4.33 K / 300 mW = 14 mK/mW. Figs. 3i–l and 4b show the BDD 2.8–4.1 K above the stage under 300 mW, the difference shrinking as temperature rises, as expected if thermal conductances improve.

**Literature.** No outside source needed.

**Alternatives.** Light-induced voltage or photoconduction in the film rather than heating: not tested by a measurement (for example, a time response to switching the laser). The fall of the offset with temperature and the size of the effect favour heating.

**Standard practice.** One sweep is shown; no repeat or return to zero power (P-9). These are optional for the qualitative claim.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The BDD reading rises 4.3 K with laser power while the stage thermometer stays within 0.2 K.

### B-04: origin of the zero-power offset

**Claim (verbatim).** "The small offset between the two thermometers before laser irradiation was attributed to uncertainties in the resistance-to-temperature calibration of the BDD thermometer." (p. 3)

**Internal evidence.** The offset is 0.3 K at 0 mW (Fig. 2a). No calibration uncertainty or residual is given.

**Literature.** None cited.

**Alternatives.** A real temperature difference between the diamond and the brass stage (window radiation, heating by the excitation current of the thermometer); either would give the same sign.

**Standard practice.** State the calibration residual and vary the excitation current (P-3, P-11).

**Strongest reading.** An offset of 0.3 K is small; its cause is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a; p. 2
- **Would settle it:** calibration residuals and a current-reversal and current-dependence test with the laser off.
- **Summary:** No calibration uncertainty is given against which the 0.3 K offset could be compared.

### B-05: monitoring near the NV region

**Claim (verbatim).** "the BDD thermometer monitors the thermal environment near the NV sensing region" (abstract)

**Internal evidence.** Fig. 1b places the film on a side face of the diamond; from Fig. 1a (50 µm bar) it is of order 200 µm from the antenna (projected, roughly ±50 µm), an estimate the paper does not give. It responds to laser power (Fig. 2a). The stage thermometer is on a different metal body.

**Literature.** None needed.

**Alternatives.** The film could read a diamond temperature that differs from the sample's: the crystals sit in vacuum on the top face and are dark absorbers. The claim as written concerns the thermal environment, not the sample temperature.

**Standard practice.** Give the distance and bound the gradient to the sample (P-13).

**Strongest reading.** The claim as written. It does not extend to the sample temperature.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The film sits on the same diamond, within a few hundred micrometres, and follows laser heating.

### B-06: thermal coupling

**Check.** A film grown on the diamond is well coupled to it; Fig. 2a is consistent with this. No time response or gradient measurement is offered, and the text words it as an expectation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A stated expectation that is physically ordinary and consistent with Fig. 2a.

### B-07: non-unique inversion over the full range

**Check.** Fig. 1f falls from about 134 Ω to a minimum near 220 K and rises to about 94 Ω at 300 K, so resistances near the minimum correspond to two temperatures. Over 10–300 K the inversion is not unique.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1f shows the resistance minimum.

### B-08: boron concentration and monotonic R(T)

**Check.** Ref. [32] could not be opened. The preprint of [17] shows a lightly doped film whose resistance rises monotonically on cooling and metallic films that behave differently [C-003], which supports the general statement; whether a given doping gives a usable monotonic response up to the high temperatures mentioned is not shown here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A related preprint shows that doping changes the form of R(T), including a monotonic case.

## Group B summary

- Verdicts: 7 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-05
- Registry changes made in this phase: none
