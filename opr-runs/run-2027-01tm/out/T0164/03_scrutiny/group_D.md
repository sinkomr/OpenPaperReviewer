# Group D: Below-TN control

### D-01: Below-TN pulse does not reverse

**Check.** Fig. 3b shows +0.74 before and +0.47 relaxing to +0.39 after the pulse. This is a statement about the net signal only, from one run.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** The net signal goes from 0.74 to about 0.4 without changing sign.

### D-02: Partial thermal activation below TN

**Claim (verbatim).** "Heating below TN only partially reduces the existing order (likely due to thermal activation over the reduced barrier) but does not erase it sufficiently to allow a weak field to impose a new orientation." (p. 3)

**Internal evidence.** In Fig. 3b the signal falls from 0.74 to +0.05 and then -0.03 while the thermocouple reads about 409 K, then recovers to about 0.4. The paper's own Fig. 1c has hysteresis (B0 ≈ 3 mT) at 410 K, so order exists at this temperature.

**Literature.** In Mn3Sn crystals in the geometry used here (zy) the anomalous Hall conductivity at 400 K is still about 33 S/cm, about 0.4 of its 250 K value of about 80 S/cm, and the resistivity changes little [C-006]. A plateau signal of very roughly 0.2-0.4 would be expected if the order stayed aligned at 409 K, less the closer TN is. This is an estimate from another crystal.

**Alternatives.** (a) Part of the sample exceeded TN and reversed in +0.2 mT: 0.74(1 - 2f) = 0.4 gives f ≈ 0.23. (b) A readout artefact while the heater is on. (c) Thermal randomization below TN followed by partial recovery. Nothing shown separates these.

**Standard practice.** P-11, P-4.

**Strongest reading.** After a 409 K pulse a net signal of the original sign remains at about half its value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; paper: Fig. 1c; C-006
- **Would settle it:** Repeat at several temperatures between 400 and 430 K in zero and ±0.2 mT, with the plateau signal explained.
- **Summary:** Signal is lost almost entirely during the 409 K pulse, and partial reversal of a locally hotter fraction would give the same final value; neither is addressed.

### D-03: Crossing TN is essential

**Claim (verbatim).** "crossing TN is essential for the weak field to control the final state." (Conclusion, p. 5)

**Internal evidence.** One run at 438 K reverses and one at 409 K does not, both at +0.2 mT. By Fig. 1c B0 falls below 0.2 mT only within a few kelvin of TN, so the test does not say whether that window or TN itself is the condition.

**Literature.** Heating close to or above the ordering temperature was found to govern switching in films [C-003].

**Alternatives.** Any threshold between 409 and 438 K, including one below TN where B0 is already below the cooling field, fits both runs.

**Standard practice.** A temperature series bracketing TN (P-5).

**Strongest reading.** With +0.2 mT, a 438 K pulse reverses the state and a 409 K pulse does not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: Fig. 1c
- **Would settle it:** State after annealing versus peak temperature in 2-3 K steps from 415 to 435 K.
- **Summary:** Two temperatures 29 K apart show 438 K works and 409 K does not; the boundary is not located at TN.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
