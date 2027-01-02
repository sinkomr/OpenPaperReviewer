# Group A: Line concept, inductance and heat load

### A-01: Full-range control through one line

**Claim (verbatim).** "We tune and control the qubit over its full frequency range" (Abstract; Sec. IV, Fig. 4)

**Internal evidence.** Fig. 4a shows Ramsey frequencies spanning both flux-insensitive points (4.30, 5.76 GHz) with a transmon-dispersion fit; Fig. 4b shows pi pulses at ten frequencies from 4.31 to 5.71 GHz. Gate fidelity is benchmarked at 4.30 GHz only, and that is stated.

**Literature.** Combined lines exist (C-008 reports one); the claim is about this device.

**Alternatives.** A second line could not have provided the control: Fig. 7b shows one coaxial line per qubit below the diplexer.

**Standard practice.** Demonstrated on the characterized qubit; the text states all three qubits can be tuned and driven, without data for QB1.

**Strongest reading.** As written, for QB2.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a,b
- **Summary:** Ramsey tuning and pi-pulse calibration cover 4.30 to 5.76 GHz through the one line on QB2.

### A-02: Mutual inductance more than ten times conventional

**Claim (verbatim).** "with a mutual inductance more than ten times larger than in conventional setups" (Abstract; Sec. II, IV)

**Internal evidence.** 62.6/5 = 12.5 and 62.6/2.4 = 26. Even a 1 dB (12 %) calibration error leaves the factor above 10.

**Literature.** C-009 reports 4.5 and 0.44 pH for two samples, which is within the 0.4 to 5 pH range quoted. Ref. 47 was not accessible and Ref. 49 was not checked for its 0.7 pH.

**Alternatives.** A mis-calibrated attenuation would shift M, not the order of magnitude; simulation agrees.

**Standard practice.** The comparison is with published values, which is adequate.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II; Sec. IV; C-009
- **Summary:** 62.6 pH against 0.4 to 5 pH for conventional lines is at least 12 times larger.

### A-03: Measured M and current per flux quantum

**Claim (verbatim).** "The flux period gives M = 62.6 pH, in agreement with the simulated value, so that one flux quantum requires 33 µA on chip" (Sec. IV; App. E)

**Internal evidence.** App. E converts voltage to chip current with the 1.11 kohm bias-T resistor, the 41 dB low-frequency attenuation and a factor 2 for the shorted end. Recomputed with 1.98 V per flux quantum (Fig. 9 caption): I = 2 x 1.98 V / 1110 ohm x 10^(-41/20) = 31.8 uA, M = 65 pH; with 1.16 kohm (source sees 50 ohm) I = 30.4 uA, M = 68 pH. The quoted 62.6 pH needs about 40.7 dB with 1110 ohm, inside the rounding of "41 dB". Fig. 4a tick spacing gives 33 uA per flux quantum, consistent with the text.

**Literature.** No outside source needed.

**Alternatives.** Attenuation measured at room temperature with the Eccosorb filter replaced (Sec. IV) may differ cold; App. D itself quotes 41 to 48 dB between 10 MHz and 1 GHz.

**Standard practice.** No uncertainty on M (P-2). A +/-1 dB calibration error is +/-12 %, larger than the 4 % "agreement".

**Strongest reading.** M is consistent with the simulated 65 pH to roughly 10 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. E; Fig. 4a; Fig. 9 caption
- **Would settle it:** A cold DC calibration of the current at the chip, or a stated attenuation uncertainty propagated to M.
- **Summary:** The value rests on a room-temperature attenuation calibration with no stated uncertainty.

### A-04: Dissipation reduced by nearly three orders of magnitude

**Claim (verbatim).** "Relative to it, the XYZ line reduces the power dissipated in biasing the SQUID with Φ0 by nearly three orders of magnitude" (Sec. II, Fig. 2a)

**Internal evidence.** (65/2.4)^2 = 733 for one 50 ohm resistance at the on-chip current, as the paper states. As wired (Fig. 7) the XYZ line also has a 20 dB attenuator at 100 mK.

Reviewer calculation, one flux quantum (I = 33 uA XYZ, 862 uA conventional). A matched 20 dB T attenuator with shorted output draws 5.05 I and dissipates 1250 ohm x I^2; loaded by about 50 ohm it draws 10 I and dissipates 4950 ohm x I^2.

| Stage | XYZ | Conventional (Fig. 7a) | Ratio |
|---|---|---|---|
| 4 K | 4950 x (167 uA)^2 = 138 uW | 1250 x (862 uA)^2 = 929 uW | 0.15 |
| 100 mK | 1250 x (33 uA)^2 = 1.36 uW | 0.42 ohm x (862 uA)^2 = 0.31 uW | 4.4 |
| mixing chamber, 0.15 ohm | 0.16 nW | 111 nW | 0.0015 |
| total | 139 uW | 929 uW | 0.15 |

**Literature.** C-003 gives the residual resistances.

**Alternatives.** Ref. 8's own flux lines used 10 dB at 4 K, which would lower the conventional 4 K entry.

**Strongest reading.** About 700 times for equal series resistance; as wired, about 7 times in total DC dissipation, with more at 100 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II; Fig. 2a; Fig. 7; App. D; C-003
- **Would settle it:** A per-stage heat-load table.
- **Summary:** Holds for one resistance carrying the chip current; as wired, total DC dissipation falls about sevenfold and rises at 100 mK.

### A-05: Reduced bias current and heat load

**Claim (verbatim).** "reducing the bias current and heat load" (Abstract)

**Internal evidence.** Current falls 26 times (A-02, A-03). Total DC dissipation per line falls about 7 times (A-04). Only the 100 mK DC entry rises. No heat load is measured. Replacing two lines by one (Sec. V) also removes a cable's passive load.

Reviewer calculation at 100 mK, adding the measured passive loads of Ref. 8, Table 2 (drive-line wiring 0.4(2) uW, flux-line wiring 0.29(3) uW) and taking the XYZ cable as a drive cable:

| Static bias | XYZ (one line) | Drive plus flux lines |
|---|---|---|
| Φ0 | 0.4 + 1.36 = 1.76 uW | 0.4 + 0.29 + 0.31 = 1.00 uW |
| Φ0/2 | 0.4 + 0.34 = 0.74 uW | 0.69 + 0.08 = 0.77 uW |

At the mixing chamber the same sum at Φ0 is 0.013 against 0.149 uW. Any frequency of a tunable transmon is reached within Φ0/2 of an upper flux-insensitive point, apart from static offsets.

**Literature.** C-003 (budgets 200 uW at 140 mK, 19 uW at 20 mK; passive loads). C-007 reports about 500 uW at the mixing chamber for a low-attenuation XYZ scheme.

**Alternatives.** A second attenuator of another value or stage would change the 100 mK entry.

**Strongest reading.** As written: the larger M lowers bias current and dissipation at given wiring, and the one-line wiring as built has no higher per-qubit load at any stage for bias up to Φ0/2 (within the error of the passive loads).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract; Sec. II; Fig. 7; App. D; C-003
- **Summary:** Current falls about 26 times and total dissipation falls; including the removed cable, per-qubit load is not higher for bias up to half a flux quantum (reviewer estimate, not measured).

### A-06: No significant heating

**Claim (verbatim).** "This is what allows the line to carry 20 dB more attenuation without significant heating, see App. E." (Sec. IV)

**Internal evidence.** App. E describes DC control, predistortion, cryoscope, drive calibration and RB; it has no heating estimate or thermometry. The operating qubit is indirect evidence that heating of one biased line is tolerable.

**Literature.** None cited.

**Alternatives.** A low residual population (3.86 %) could coexist with sizeable per-stage heating; it was measured at zero-current-like bias (QB2 sits at its lower point at zero current).

**Standard practice.** Stage temperatures versus bias current would be expected.

**Strongest reading.** Operation of the device with the extra attenuation is demonstrated; "without significant heating" is asserted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. E
- **Would settle it:** Stage temperatures against bias current on the XYZ lines.
- **Summary:** The appendix cited contains no heating estimate or temperature measurement.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03
- Registry changes made in this phase: none
