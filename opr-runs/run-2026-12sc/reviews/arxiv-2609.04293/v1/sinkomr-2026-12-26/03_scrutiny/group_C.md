# Group C: Commissioning measurements

### C-01: Commissioning validated the system response

**Claim (verbatim).** "Commissioning measurements on bulk Nb and Nb3Sn-Ta-Cu samples validated the system response over a broad range of frequency, temperature, and RF field." (abstract)

**Internal evidence.** FIG 11–14 show that data were obtained over four frequencies, 1.8–9 K and 3–60 mT. No sample of known Rs, no second method on the same sample and no repeat run is reported. The P1 data disagree with themselves: at Bpk ≈ 10 mT, FIG 13 and FIG 14 give (nΩ, read from the plots, about ±5%): 806 MHz 52 and 35 (2.5 K), 83 and 55 (4 K); 1221 MHz 108 and 82, 165 and 108; 400 MHz 43 and 35 (4 K). Gaps of 20–50% exceed the plotted bars (about ±15%), and no difference in conditions is stated.

**Literature.** HZB found that a quadrupole resonator can read high, most at the harmonics, from parasitic heating [C-007]. The paper cites this work but does not discuss such a bias. JN1 reads about 115 nΩ at 1221 MHz and 2 K (FIG 12).

**Alternatives.** Different cooldowns or trapped flux could explain the FIG 13/14 gap; parasitic heating could raise all values. Nothing rules either out.

**Standard practice.** A reference sample or cross-measurement, and repeatability (P-5, P-10, the Type A term of Eq. 8, which is never given a value).

**Strongest reading.** The system operates: all four modes yield Rs values that rise with temperature as expected. Its accuracy and reproducibility are not validated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: FIG 13, FIG 14, Sec. III; C-007
- **Would settle it:** a measurement of the same sample twice, and against a second system or a reference surface.
- **Summary:** Operation is shown, but there is no reference comparison and two P1 datasets differ by up to about 50%.

### C-02: 60 mT reached

**Check.** FIG 11 shows a 400 MHz, 4 K point at 60.2 ± 6.6 mT. 60 mT / 4.26 mT/(MV/m) = 14.1 MV/m, with the TESLA ratio from Aune et al. [C-009].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: FIG 11; C-009
- **Summary:** The point is plotted and the conversion is right.

### C-03: Heater budget, not quench, limited Bpk

**Check.** At 60 mT, ΔP = Rs B²/(2c1μ0²) = 181e-9 × 3.6e-3 / 4.43e-9 = 0.15 W. The 4 K Nb curve of FIG 9 implies PDC1 ≈ 0.16 W (Bpk ≈ 27 mT at 1000 nΩ), so the point sits at the budget.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: FIG 9, FIG 11
- **Summary:** The highest-field point is consistent with the heater budget.

### C-04: Lowest Rs about 15 nΩ at 1.8 K

**Check.** FIG 12 shows the 400 MHz point at 1.8 K at 10.8 ± 2.4 nΩ; about 15 nΩ is the value at 1.85 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: FIG 12
- **Would settle it:** the tabulated FIG 12 values.
- **Summary:** The figure's lowest point is about 11 nΩ, not 15 nΩ.

### C-05: Rs rises fast between 4.0 and 5.5 K

**Check.** FIG 14 at 400 MHz goes from 35 nΩ (4 K) to about 155 nΩ (5.5 K), a factor 4.4, against about 2.4 at 1640 MHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: FIG 14
- **Summary:** Matches the plotted data.

### C-06: Lower Bpk,max of P1 from a smaller heater budget

**Check.** The largest P1 field is 27.7 mT (400 MHz, 4 K, FIG 13), where ΔP ≈ 18 mW; the FIG 9 curve for P1 at 4 K implies PDC1 ≈ 22 mW. The budget limit is consistent with the data (its cause is judged in B-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: FIG 9, FIG 13
- **Summary:** P1 fields stop near the heater budget.

### C-07: Operation from 1.8 K to near Tc

**Claim (verbatim).** "The commissioned system operates from 1.8 K to near the superconducting transition temperature of the sample" (abstract)

**Internal evidence.** JN1 data run from 1.8 to 4.75 K (FIG 12), about half of Nb's 9.25 K. P1 data run from 2.2 to 9 K (FIG 14), about half of the 18 K the paper takes for Nb3Sn (p. 9). No sample is measured near its Tc.

**Alternatives.** Near Tc the heater budget at high Rs still allows low-field measurement in principle (Eq. 5), so the range may be reachable; it has not been shown.

**Strongest reading.** Operation from 1.8 K to 9 K has been demonstrated.

**Defence.** The heater held sample temperatures up to 9 K (FIG 14), which is close to the Tc of Nb, so the range is probably reachable for a Nb sample. No sample was measured near its own Tc, and the claim is worded in terms of the sample.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: FIG 12, FIG 14, p. 9
- **Would settle it:** data approaching Tc for either sample, or the range restated as 1.8–9 K.
- **Summary:** Data reach 9 K, roughly half of Tc for Nb3Sn and nothing above 4.75 K for Nb.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
