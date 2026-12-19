# Group B: The main observation in Ti/Ni

### B-01: A thermally induced, magnetization-dependent voltage that scales with the gradient

**Claim (verbatim).** "we detect a thermally induced voltage that depends on the magnetization direction and scales linearly with the temperature gradient" (Abstract)

**Internal evidence.** Fig. 3a shows steps in V(H) at about zero field, growing with I_DC; Fig. 3b gives ΔV = 0.25 ± 0.03, 0.68 ± 0.03, 1.10 ± 0.05 and 1.35 ± 0.05 µV at 6, 10, 12 and 13 mA (read), and the inset shows ΔV ∝ I_DC². Fig. 4c shows ΔV linear in ⟨dT/dx⟩ with slope 3.7 ± 0.2 µV per K/µm (read). Fig. 3c shows the step for H ∥ y and none for H ∥ x. The step is defined as the difference of plateau means over −60 to −20 mT and +20 to +60 mT (p. 8), and the data are averaged over ±I_DC and several runs, so a current-odd component is removed. The data come from one device; no uncertainty on ΔV is given, and the number of repeated sweeps is not stated (P-3, P-20). The plateaus in Fig. 3a are flat, so ΔV does not depend on the plateau windows (P-11). "Linear in the temperature gradient" is the same statement as "∝ I_DC²", because ⟨dT/dx⟩ is itself ∝ I_DC² (Fig. 2f); it does not select the in-plane gradient from any other Joule-heating quantity.

**Literature.** None needed for an observation.

**Alternatives.** None for the existence of a voltage; the attribution is judged in Groups C to F.

**Standard practice.** Raw traces, a stated noise level and more than one device (P-3, P-20). Only the first is shown.

**Strongest reading.** In one Ti(10)/Ni(8) device, the ±I_DC-averaged voltage between the two Ni electrodes has a step odd in M ∥ y, absent for M ∥ x, of size 0.68 ± 0.03 µV at 10 mA, scaling as I_DC² and so linearly with the junction-averaged in-plane gradient.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a–c, Fig. 4c, p. 8
- **Summary:** the voltage step, its field-direction dependence and its I_DC² scaling are shown in Figs. 3 and 4c; one device, no stated uncertainty.

### B-02: Magnetization-dependent potential difference

**Check.** Fig. 3a shows plateaus of different level at positive and negative field, with a sharp transition within a few mT of zero field, at every I_DC from 6 mA up, and none at 0 mA. The traces for different currents have different shapes of the switching spikes and different noise, so they are not repeated data (P-19).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3a shows field-odd plateaus that grow with current.

### B-03: Quadratic in heating current

**Check.** Fig. 3b reads 0.25, 0.68, 1.10 and 1.35 µV (± 0.05) at 6, 10, 12 and 13 mA. A pure I_DC² law through the 10 mA value gives 0.24, 0.68, 0.98 and 1.15 µV, so the 12 and 13 mA readings lie 12 to 17% above it, about two to three times my reading uncertainty. The paper's quadratic fit passes through them. The deviation is small and does not matter for the claim as written. The scaling is a statement about Joule heating in general (see B-01); the paper treats it as evidence of a "thermal origin", which it is, and no more.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** quadratic scaling is shown; it fits any Joule-heating effect, which is all the claim says.

### B-04: ΔV vanishes for H along x

**Check.** Fig. 3c at 10 mA: the H ∥ x trace stays within ± 0.1 µV of zero at |µ0H| > 10 mT, against plateaus at ± 0.35 µV for H ∥ y. Large switching spikes appear within ± 8 mT in both. The null is what an M_y-odd effect gives, whether orbital or not (an anomalous-Nernst or thermal-injection effect that is linear in M_y shows the same).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3c shows no step for H ∥ x within about 0.1 µV.

### B-05: ΔV ≈ 680 nV at 10 mA

**Check.** Fig. 3b and Fig. 5d read 0.68 to 0.69 ± 0.03 µV at 10 mA, Fig. 4c gives 0.69 ± 0.03 µV at 0.197 K/µm, equivalent to 10 mA (⟨dT/dx⟩ = 0.19 K/µm, p. 7). The three readings agree with each other and with the text. No uncertainty is quoted for the value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Figs. 3b, 4c and 5d agree with the quoted 680 nV; no uncertainty quoted.

## Group B summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04, B-05
- Registry changes made in this phase: none
