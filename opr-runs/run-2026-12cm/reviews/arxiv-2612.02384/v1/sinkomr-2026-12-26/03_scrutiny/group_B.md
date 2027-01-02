# Group B: Current-voltage results

### B-01: Negligible hysteresis in device H

**Claim (verbatim).** "The nearly identical J-V characteristics obtained from the two sweep directions indicate negligible hysteresis" (pp. 8-9; abstract)

**Internal evidence.** In Fig. 2d the sweeps coincide above about 1.5 V and differ by of order 0.1 V near turn-on. Reverse current is at the instrument floor, so hysteresis below about 1e-6 A/cm2 cannot be resolved. The earlier device showed a reverse branch reaching about 7e-6 A/cm2 (Fig. S10).

**Literature.** Ref 35 reports reverse-bias hysteresis [C-001].

**Alternatives.** A floor-limited reverse current would hide a small loop, not one of the earlier size.

**Standard practice.** Sweep rate and delay are not stated; a note only.

**Strongest reading.** As written, for device H.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d, Fig. S10
- **Summary:** The two sweeps of device H nearly coincide, far closer than the earlier reverse-bias loop.

### B-02: Other diodes show negligible hysteresis

**Claim (verbatim).** "the negligible hysteresis observed in three additional representative diodes (Fig. S7)" (p. 9)

**Internal evidence.** Device D: at about 1 V the sweeps differ by roughly a factor of ten in current (read from Fig. S7, uncertain to a factor of 3), about 0.2 V horizontally. G: about 0.1-0.15 V. Above about 2 V all coincide.

**Alternatives.** Charging or instrument settling could produce the loop; neither is tested.

**Strongest reading.** Hysteresis is small above turn-on and at most about 0.2 V below it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S7
- **Would settle it:** Report the voltage shift between sweeps at fixed current for all 11 diodes.
- **Summary:** Devices F and G show small loops; device D differs by about 0.2 V near turn-on.

### B-03: Minimum ideality factor 1.46

**Claim (verbatim).** "The ideality factor of device H was extracted from the J-V characteristics [Fig. S6(a)], with a minimum value of 1.46 obtained from the bias-dependent analysis [Fig. S6(b)]." (p. 9)

**Internal evidence.** Fig. S6a: current is flat at about 8e-13 A at 0.48 and 0.52 V, then 2.3e-12 A at 0.56 V. Calculation: n = dV/((kT/q) dln I) = 0.04/(0.02585 x ln(2.3/0.81)) = 1.48, reproducing the quoted minimum from that one pair. Later points give 2.1, 2.5, 3.6, 3.0, 3.8, 3.9, 2.8, 4.6, 4.7.

**Alternatives.** Floor crossover: the slope between a floor point and the first signal point is not a junction property.

**Standard practice.** An ideality factor is quoted over a linear region (P-8); Fig. S6 has none with n near 1.5.

**Strongest reading.** The bias-dependent n is about 2 to 5 between 0.56 and 0.9 V. The value is not used in the abstract or Conclusion (p. 15), whose results rest on current, rectification and on-resistance, so those stand without it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6
- **Would settle it:** Repeat with a low-noise preamplifier and fit n where ln J is linear over at least two decades.
- **Summary:** The 1.46 point is the single step out of the current floor; other points run from 2 to 4.7.

### B-04: Rectification 1.86e6

**Claim (verbatim).** "The fabricated diodes exhibit a high rectification ratio of 1.86 × 10⁶ at ±5 V" (Conclusion, p. 15; p. 9)

**Internal evidence.** Calculation: 0.307/1.65e-7 = 1.86e6. The -5 V point lies in noise spanning about 1e-8 to 3e-7 A/cm2 (Fig. 2d), so the true ratio is uncertain upward. Across 11 diodes the ratio is 1.1e5 to 3.4e6, median about 1.4e6 (Fig. S8b). The plural "diodes exhibit" quotes device H.

**Alternatives.** Leakage below the floor only raises the ratio.

**Standard practice.** The floor should be stated (P-2).

**Strongest reading.** Device H reaches at least about 1e6; typical devices are of the same order.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1, Fig. S8b
- **Summary:** 3.07e-1 over 1.65e-7 gives 1.86e6; the floor-limited reverse current only understates it; median of 11 is about 1.4e6.

### B-05: Leakage current density

**Claim (verbatim).** "a low reverse leakage current density of 1.65 × 10⁻⁷ A/cm² at −5 V [Fig. 2(d)]" (p. 9)

**Internal evidence.** Reverse current oscillates over more than a decade. Calculation: a 28 um anode gives A = 6.16e-6 cm2, so 1.65e-7 A/cm2 is 1.0e-12 A, the level of the flat floor in Fig. S6a.

**Alternatives.** The reading is instrument noise.

**Strongest reading.** Reverse leakage at -5 V is below about 1e-6 A/cm2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d, Fig. S6a
- **Would settle it:** Show an open-probe sweep and averaged reverse current.
- **Summary:** The value is one reading inside instrument noise; it supports an upper bound of order 1e-6 A/cm2.

### B-06: Ron and Von of device H

**Claim (verbatim).** "The specific on-resistance (R 𝑜𝑜𝑜𝑜,𝑠𝑠𝑠𝑠 ), extracted at +5 V, and the turn-on voltage (𝑉𝑉𝑜𝑜𝑜𝑜 ), determined from the linear-scale J-V characteristics, are 8.77 Ω·cm² and 2.28 V" (p. 9)

**Internal evidence.** Calculation: (5 - 2.28 V)/0.307 A/cm2 = 8.86 ohm cm2; the slope of the linear curve from 4 to 6 V is about 8 ohm cm2 (±1). The procedure is not stated, and Fig. S8c has no point at 8.77 (nearest 8.45 and 8.96); see B-07.

**Alternatives.** The value includes contact and series resistance.

**Standard practice.** State the extraction formula (P-4).

**Strongest reading.** As written, to about 10%.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d, p. 9
- **Summary:** Both follow from the linear-scale curve: (5 - 2.28)/0.307 gives 8.9 ohm cm2.

### B-07: Uniform Von and Ron

**Claim (verbatim).** "These results reveal consistent rectification behavior and relatively uniform 𝑉𝑉𝑜𝑜𝑜𝑜 and R 𝑜𝑜𝑜𝑜,𝑠𝑠𝑠𝑠 values across fabricated devices." (p. 9)

**Internal evidence.** Ron spans a factor 3.4. Table S1 gives 4.58e1 for device J, while (5 - 2.44)/0.555 = 4.61, so the exponent is off by one. Table S1 values 14.5, 9.62, 11.1 and 8.77 have no matching point in Fig. S8c (differences up to about 1 ohm cm2). Fig. S5c marks 11 of 40 sites "functional"; the rest are not described.

**Alternatives.** Selecting functional devices narrows the spread.

**Strongest reading.** Among the 11 reported diodes, Von is within 0.4 V and Ron within a factor of about 3.4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S8, Table S1, Fig. S5c
- **Would settle it:** Tabulate all 11 diodes, state yield and selection rule, and correct Table S1.
- **Summary:** Von spans 2.27-2.65 V and Ron 4.8-16.5 ohm cm2 for 11 of 40 sites; Table S1 disagrees with Fig. S8c.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04, B-06
- Registry changes made in this phase: none
