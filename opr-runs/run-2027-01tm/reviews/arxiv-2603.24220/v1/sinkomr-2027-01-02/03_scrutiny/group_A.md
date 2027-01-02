# Group A: Device and SET behaviour

### A-01: Coulomb diamonds

**Check.** Figs. 1b, 1d, 4b and S2 show closed diamonds with regular gate periodicity in four devices; the raw files on Zenodo give periodic zero-bias peaks (P-13: the repeated raw files hold separate current channels for separate devices).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard SET signature, seen in all four devices shown.

### A-02: Reproducibility

**Claim (verbatim).** "we report highly reproducible SET devices based on bulk-insulating TI material BiSbTeSe2 (BSTS2) [20] and AlOx tunnel barriers." (Sec. I)

**Internal evidence.** Four devices from one chip show Coulomb blockade (Figs. 1, S2). From the raw line cuts the gate periods are about 5.1-5.3 mV (Device 1), 4.4 mV (Device 2), 3.5 mV (Device 3) and 0.96 mV (Device 4), so the back-gate capacitance e/δVbg ranges from about 30 to 170 aF. The paper gives nominal sizes only as ranges (100-150 nm by 1-2 µm) and does not say how many devices were made or cooled.

**Literature.** No outside source needed.

**Alternatives.** The spread may reflect island size; a factor of five is larger than the stated size ranges suggest, and nothing in the paper accounts for it.

**Standard practice.** Yield (devices tried against devices working) and the parameters of each device would normally be tabulated (P-14).

**Strongest reading.** All four devices shown exhibit Coulomb blockade.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S1, S2; Zenodo FigS2 files [C-006]
- **Would settle it:** A table of all fabricated devices with dimensions, period and charging energy.
- **Summary:** Four same-chip devices show blockade, but gate periods differ fivefold and yield is unstated.

### A-03: Single charging energy

**Check.** Fig. S1 shows one fundamental period with harmonics over 20 V, and Device 1 raw data give 5.08-5.12 mV in all four Fig. 2 segments. Level spacing is not resolved.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Periodic peaks support a classical blockade regime.

### A-04: Total capacitance

**Claim (verbatim).** "we can assume Eadd ∼ 2EC ∼ 0.33 meV. The total capacitance is then CΣ = Cs + Cd + Cg = e2 /2EC ≈ 243 aF." (Sec. II A)

**Internal evidence.** The two sentences disagree. With 2EC = 0.33 meV, e²/2EC = (1.602×10⁻¹⁹ C)/(0.33×10⁻³ V) = 486 aF. The printed 243 aF equals e²/2EC only if EC = 0.33 meV, i.e. 2EC = 0.66 meV. The data decide for the smaller energy: diamond half-heights measured from the raw maps are 0.20-0.35 mV (threshold-dependent), so e²/CΣ ≈ 0.2-0.35 meV and CΣ ≈ 460-800 aF. Table S1 capacitances sum to 280+160+32 = 472 aF.

**Literature.** No outside source needed.

**Alternatives.** A diamond of half-height 0.66 mV would be needed for 243 aF; none is seen in Figs. 1b, 1d or 4b.

**Standard practice.** Recompute from the stated inputs (P-12, P-15).

**Strongest reading.** CΣ ≈ 0.47-0.5 fF, EC ≈ 0.17 meV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II A, Figs. 1b, 1d, Table S1; C-006
- **Would settle it:** Restate EC and CΣ from a documented diamond-height reading.
- **Summary:** CΣ is a factor of two below what the paper's own diamond energy and Table S1 give.

### A-05: Back-gate lever arm

**Check.** α = Cg/CΣ with Cg = 32 aF is 0.13 only for CΣ = 243 aF (A-04). With 2EC = 0.33 meV, 2EC/eδVbg = 0.33/5 = 0.066, and Table S1 gives 32/472 = 0.068. No later conclusion uses 0.13.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II A, Table S1
- **Would settle it:** Correct together with CΣ.
- **Summary:** Lever arm is about 0.067, half the printed value.

### A-06: Gate capacitance

**Check.** e/(5 mV) = 32 aF; raw data give 5.08-5.12 mV (31-32 aF) for Device 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the measured period.

### A-07: Geometric capacitance

**Claim (verbatim).** "For a nanowire of length L = 900 nm and width W = 120 nm with a rectangular cross-section, we obtain Cg,geo = 26.3 aF." (Sec. II A)

**Internal evidence.** The wire thickness, which a rectangular cross-section calculation needs, is nowhere given, nor is the effective dielectric constant used. A parallel plate gives 12 aF and a buried cylinder of 60 nm radius about 80 aF for ε = 3.9, so 26.3 aF is plausible but cannot be reproduced.

**Literature.** [22], the paper's formula source, was not opened; nothing here relies on it.

**Alternatives.** Not applicable.

**Standard practice.** State all inputs (P-12).

**Strongest reading.** An estimate of the same order as the measured 32 aF.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II A
- **Would settle it:** Thickness, ε and the formula used.
- **Summary:** Inputs needed to reproduce 26.3 aF are missing.

### A-08: Side-gate action

**Check.** Fig. S4 shows diagonal resonance lines in the (Vbg, Vsg) plane for two devices with a steeper dependence on Vbg.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Side gate tunes the island with weaker coupling.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01, A-04
- Registry changes made in this phase: none
